"""Reconcile the public Stage 4 numerical projections and both report tables."""

import json
import math
from pathlib import Path
import re
from statistics import median
import sys


ROOT = Path(__file__).resolve().parents[1]
TOKEN_FIELDS = (
    "input_tokens", "cached_input_tokens", "cache_write_input_tokens",
    "output_tokens", "reasoning_output_tokens", "total_tokens",
)
UNCACHED = "uncached_input_tokens"
CASES = ("A-01", "A-02", "A-03", "B-final-01")
AS = CASES[:3]
B = CASES[-1]
TASKS = ("T01", "T02")
ROUTES = ("shell", "local", "structured", "full")


class ValidationError(Exception):
    """An inconsistent or invalid published value."""


def require(condition, where, explanation):
    if not condition:
        raise ValidationError(f"{where}: {explanation}")


def equal(actual, expected, where):
    require(actual == expected, where, f"expected {expected!r}, found {actual!r}")


def object_keys(value, keys, where):
    require(isinstance(value, dict), where, "expected an object")
    equal(sorted(value), sorted(keys), f"{where} fields")


def records(value, key_fields, where):
    require(isinstance(value, list), where, "expected an array")
    result = {}
    for index, row in enumerate(value):
        label = f"{where}[{index}]"
        require(isinstance(row, dict), label, "expected an object")
        key = tuple(row.get(field) for field in key_fields)
        require(all(type(part) in (str, int) for part in key), label,
                f"expected identifiers in {key_fields!r}")
        require(key not in result, label, f"duplicate key {key!r}")
        result[key] = row
    return result


def integer(value, where, minimum=0):
    require(type(value) is int and value >= minimum, where,
            f"expected an integer >= {minimum}, found {value!r}")


def number(value, where):
    require((type(value) is int or (type(value) is float and math.isfinite(value))) and value >= 0,
            where, f"expected a finite nonnegative number, found {value!r}")


def string(value, where):
    require(isinstance(value, str) and bool(value.strip()), where,
            "expected a nonempty string")


def unique_json_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "JSON object", f"duplicate field {key!r}")
        result[key] = value
    return result


def read_data(name):
    path = ROOT / "data" / name
    try:
        return json.loads(path.read_text(encoding="utf-8"),
                          object_pairs_hook=unique_json_object)
    except (OSError, ValueError, ValidationError) as error:
        raise ValidationError(f"data/{name}: {error}") from error


def token_arithmetic(row, where):
    for field in TOKEN_FIELDS:
        integer(row[field], f"{where}.{field}")
    require(row["cached_input_tokens"] <= row["input_tokens"], where,
            "cached input exceeds total input")
    require(row["reasoning_output_tokens"] <= row["output_tokens"], where,
            "reasoning subset exceeds total output")
    equal(row["total_tokens"], row["input_tokens"] + row["output_tokens"],
          f"{where}.total_tokens (reasoning is included in output)")
    uncached = row["input_tokens"] - row["cached_input_tokens"]
    if UNCACHED in row:
        integer(row[UNCACHED], f"{where}.{UNCACHED}")
        equal(row[UNCACHED], uncached, f"{where}.{UNCACHED}")


def sum_tokens(target, children, fields, where):
    for field in fields:
        equal(target[field], sum(row[field] for row in children), f"{where}.{field}")


def verify_model(data):
    unknown = ("upstream_request_counts", "financial_cost", "subscription_usage",
               "complete_workflow_duration_ms")
    object_keys(data, ("response_records", "turns", "threads", "B_comparisons",
                       "missing_observation", *unknown), "model-usage")
    for key in unknown:
        equal(data[key], None, f"model-usage.{key}")
    equal(data["missing_observation"], {"case": "B-launch-01", "status": "NOT VERIFIED"},
          "model-usage.missing_observation")
    responses = records(data["response_records"], ("case", "turn", "response"), "responses")
    turns = records(data["turns"], ("case", "turn"), "turns")
    threads = records(data["threads"], ("case",), "threads")
    expected_turns = {(case, "T1") for case in CASES} | {("A-01", "T2")}
    equal(set(turns), expected_turns, "turn keys")
    equal(set(threads), {(case,) for case in CASES}, "thread aliases")
    for (case, turn, alias), row in responses.items():
        where = f"response {case}/{turn}/{alias}"
        object_keys(row, ("case", "turn", "response", *TOKEN_FIELDS), where)
        require(isinstance(alias, str) and re.fullmatch(r"R[1-9]\d*", alias) is not None,
                where, "invalid response alias")
        require((case, turn) in turns, where, "response has no matching turn")
        token_arithmetic(row, where)

    settings = ("planned_condition", "actual_condition", "cli", "model", "reasoning_effort",
                "sandbox", "approval_policy", "approvals_reviewer")
    counts = ("prompt_code_points", "duration_ms", "responses", "tool_calls", "command_executions")
    completed = {}
    for (case, turn), row in turns.items():
        where = f"turn {case}/{turn}"
        object_keys(row, ("case", "turn", "status", *settings, *counts, *TOKEN_FIELDS, UNCACHED,
                          "score_out_of_10", "rubric_item_scores"), where)
        for field in settings:
            string(row[field], f"{where}.{field}")
        for field in counts:
            integer(row[field], f"{where}.{field}")
        equal(row["actual_condition"], "B" if case == B else "A", f"{where}.actual_condition")
        token_arithmetic(row, where)
        children = [child for key, child in responses.items() if key[:2] == (case, turn)]
        require(bool(children), where, "no response usage rows")
        equal(row["responses"], len(children), f"{where}.responses")
        sum_tokens(row, children, TOKEN_FIELDS, where)
        if (case, turn) == ("A-01", "T1"):
            equal(row["status"], "ABORTED", f"{where}.status")
            equal((row["score_out_of_10"], row["rubric_item_scores"]), (None, None),
                  f"{where} unscored abort")
            continue
        equal(row["status"], "COMPLETED", f"{where}.status")
        items = row["rubric_item_scores"]
        require(isinstance(items, list) and len(items) == 10, where, "expected 10 rubric scores")
        require(all(type(item) is int and item in (0, 1) for item in items), where,
                "rubric items must each be 0 or 1")
        integer(row["score_out_of_10"], f"{where}.score_out_of_10")
        equal(row["score_out_of_10"], sum(items), f"{where}.score_out_of_10")
        completed[case] = row

    for (case,), row in threads.items():
        where = f"thread {case}"
        object_keys(row, ("case", *TOKEN_FIELDS, UNCACHED, "cli_display_user_reported",
                          "cli_display_scope"), where)
        token_arithmetic(row, where)
        children = [child for key, child in turns.items() if key[0] == case]
        sum_tokens(row, children, (*TOKEN_FIELDS, UNCACHED), where)
        display = row["cli_display_user_reported"]
        expected = {"input": row[UNCACHED], "cached": row["cached_input_tokens"],
                    "output": row["output_tokens"], "total": row[UNCACHED] + row["output_tokens"]}
        object_keys(display, expected, f"{where}.cli_display_user_reported")
        for field, value in display.items():
            integer(value, f"{where}.cli_display_user_reported.{field}")
        equal(display, expected, f"{where}.cli_display_user_reported")
        scope = "thread_including_abort" if case == "A-01" else "completed_turn_and_thread_same"
        equal(row["cli_display_scope"], scope, f"{where}.cli_display_scope")

    comparisons = records(data["B_comparisons"], ("against",), "B comparisons")
    equal(set(comparisons), {(case,) for case in AS}, "B comparison aliases")
    deltas = {}
    for (case,), row in comparisons.items():
        where = f"B versus {case}"
        object_keys(row, ("against", "B_minus_A", "complete_total_reduction_percent"), where)
        fields = (*TOKEN_FIELDS, UNCACHED)
        delta = {field: completed[B][field] - completed[case][field] for field in fields}
        object_keys(row["B_minus_A"], fields, f"{where}.B_minus_A")
        require(all(type(value) is int for value in row["B_minus_A"].values()), where,
                "token differences must be integers")
        equal(row["B_minus_A"], delta, f"{where}.B_minus_A")
        require(completed[case]["total_tokens"] > 0, where, "baseline complete total must be positive")
        reduction = -100 * delta["total_tokens"] / completed[case]["total_tokens"]
        observed = row["complete_total_reduction_percent"]
        number(observed, f"{where}.complete_total_reduction_percent")
        require(math.isclose(observed, reduction, abs_tol=1e-9, rel_tol=0), where,
                f"expected {reduction}% reduction, found {observed}%")
        deltas[case] = (delta["total_tokens"], reduction, delta[UNCACHED])
    equal(deltas["A-03"][2], 4732, "B versus A-03 uncached counterexample")
    return completed, turns, threads, deltas, len(responses)


def verify_timing(data):
    object_keys(data, ("primary_rows", "persistent_shell_rows", "summaries"), "local-timing")
    samples = range(1, 6)
    primary = records(data["primary_rows"], ("case", "method", "sample"), "primary timing")
    warm = records(data["persistent_shell_rows"], ("task", "round"), "persistent timing")
    equal(set(primary), {(task, route, i) for task in TASKS for route in ROUTES for i in samples},
          "primary timing keys")
    equal(set(warm), {(task, i) for task in TASKS for i in samples}, "persistent timing keys")

    positions = {(task, sample): set() for task in TASKS for sample in samples}
    for (task, route, sample), row in primary.items():
        where = f"primary timing {task}/{route}/{sample}"
        durations = ("total_ms", "git_observed_ms", "residual_ms")
        byte_fields = ("raw_git_bytes", "cli_result_bytes", "prepared_bytes")
        probes = ("validation_probe_us", "serialization_probe_us")
        object_keys(row, ("case", "method", "sample", "position", "status", "process_exit_code",
                          *durations, *byte_fields, *probes), where)
        for field in durations:
            number(row[field], f"{where}.{field}")
        for field in probes:
            if row[field] is not None:
                number(row[field], f"{where}.{field}")
        for field in byte_fields:
            if row[field] is not None or field == "prepared_bytes":
                integer(row[field], f"{where}.{field}")
        integer(row["process_exit_code"], f"{where}.process_exit_code")
        expected_exit = 0 if task == "T01" else (128 if route == "shell" else 1)
        equal(row["process_exit_code"], expected_exit, f"{where}.process_exit_code")
        equal(row["status"], "PASS", f"{where}.status")
        integer(row["position"], f"{where}.position", minimum=1)
        positions[(task, sample)].add(row["position"])
        require(math.isclose(row["total_ms"], row["git_observed_ms"] + row["residual_ms"],
                             abs_tol=0.00015, rel_tol=0), where,
                "total time differs from Git time plus residual beyond recording precision")
        if task == "T01" and route in ("shell", "full"):
            equal(row["raw_git_bytes"], 140, f"{where}.raw_git_bytes")
    for key, values in positions.items():
        equal(values, {1, 2, 3, 4}, f"route positions for {key}")

    for (task, sample), row in warm.items():
        where = f"persistent timing {task}/{sample}"
        object_keys(row, ("task", "round", "exit_code", "total_ms"), where)
        number(row["total_ms"], f"{where}.total_ms")
        integer(row["exit_code"], f"{where}.exit_code")
        equal(row["exit_code"], 0 if task == "T01" else 128, f"{where}.exit_code")

    summaries = records(data["summaries"], ("case", "method"), "timing summaries")
    computed = {}
    for task in TASKS:
        for route in (*ROUTES, "warm-shell"):
            persistent = route == "warm-shell"
            rows = [warm[task, i] if persistent else primary[task, route, i] for i in samples]
            times = [row["total_ms"] for row in rows]
            computed[task, route] = {
                "n": len(times), "median": median(times), "min": min(times), "max": max(times),
                "git_median_ms": None if persistent else median(r["git_observed_ms"] for r in rows),
                "residual_median_ms": None if persistent else median(r["residual_ms"] for r in rows),
                "prepared_median_bytes": 0 if persistent else median(r["prepared_bytes"] for r in rows),
            }
    equal(set(summaries), set(computed), "timing summary keys")
    for key, stats in computed.items():
        row = summaries[key]
        object_keys(row, ("case", "method", *stats), f"summary {key}")
        for field, expected in stats.items():
            where = f"summary {key}.{field}"
            if expected is None:
                equal(row[field], None, where)
            elif field in ("n", "prepared_median_bytes"):
                integer(row[field], where)
                equal(row[field], expected, where)
            else:
                number(row[field], where)
                require(math.isclose(row[field], expected, abs_tol=1e-8, rel_tol=0), where,
                        f"expected {expected} ms, found {row[field]} ms")
    return computed, len(primary), len(warm)


def verify_fixture(data):
    counts = ("frozen_raw_bytes", "frozen_crlf_count", "frozen_lf_normalized_bytes",
              "submitted_payload_bytes", "staged_submitted_artifact_bytes",
              "prompt_reported_prepared_characters", "prompt_actual_code_points",
              "frozen_locked_paths_per_fixture")
    object_keys(data, (*counts, "semantic_equality", "prepared_prompt_exact_text_available",
                       "audited_frozen_commit_prefixes", "equal_fields"), "fixture-equivalence")
    for field in counts:
        integer(data[field], f"fixture-equivalence.{field}", minimum=1)
    require(data["semantic_equality"] is True, "fixture-equivalence", "expected audited semantic equality")
    require(data["prepared_prompt_exact_text_available"] is False, "fixture-equivalence",
            "expected the exact prepared prompt to be unavailable")
    equal(data["frozen_raw_bytes"] - data["frozen_crlf_count"],
          data["frozen_lf_normalized_bytes"], "fixture newline normalization")
    equal(data["staged_submitted_artifact_bytes"] - data["submitted_payload_bytes"], 1,
          "fixture staged artifact terminal newline")
    prefixes = records(data["audited_frozen_commit_prefixes"], ("prefix",), "fixture commit prefixes")
    equal(len(prefixes), 3, "fixture commit prefix count")
    for (prefix,), row in prefixes.items():
        object_keys(row, ("prefix", "full_id"), f"fixture prefix {prefix}")
        full = row["full_id"]
        require(isinstance(full, str) and re.fullmatch(r"[0-9a-f]{40}", full) is not None,
                f"fixture prefix {prefix}", "invalid full Git ID")
        equal(prefix, full[:7], f"fixture prefix {prefix}")
    fields = data["equal_fields"]
    require(isinstance(fields, list) and all(isinstance(item, str) and item for item in fields),
            "fixture-equivalence.equal_fields", "expected an array of field names")
    equal(len(fields), 7, "fixture field count")
    equal(len(set(fields)), len(fields), "fixture unique field count")


def verify_report(path, completed, turns, threads, deltas, timings, fixture):
    report = path.read_text(encoding="utf-8")
    rows = [tuple(cell.strip().replace(",", "") for cell in line.strip("|").split("|"))
            for line in report.splitlines() if line.startswith("|")]
    model_rows = [row for row in rows if row[0] in CASES and len(row) == 10]
    comparison_rows = [row for row in rows if row[0] in AS and len(row) == 4]
    timing_rows = [row for row in rows if row[0] in TASKS]
    model_columns = ("input_tokens", "cached_input_tokens", UNCACHED, "output_tokens",
                     "reasoning_output_tokens", "total_tokens", "responses", "tool_calls",
                     "score_out_of_10")
    expected_model = [(case, *(str(completed[case][field]) for field in model_columns)) for case in CASES]
    expected_comparisons = [(case, str(total), f"{percent:.1f}%",
                             f"{uncached:+d}" if uncached > 0 else str(uncached))
                            for case, (total, percent, uncached) in ((case, deltas[case]) for case in AS)]
    equal(model_rows, expected_model, f"{path.name} model table")
    equal(comparison_rows, expected_comparisons, f"{path.name} B comparison table")
    localized = path.name.endswith(".zh-CN.md")
    labels = {"shell": "新 PowerShell" if localized else "New PowerShell",
              "warm-shell": "常驻 PowerShell" if localized else "Persistent PowerShell"}
    expected_timing = []
    for (task, route), stats in timings.items():
        git, residual = ("—", "—") if route == "warm-shell" else (
            f"{stats['git_median_ms']:.1f}", f"{stats['residual_median_ms']:.1f}")
        expected_timing.append((task, labels.get(route, route), str(stats["n"]),
                                f"{stats['median']:.1f}", f"{stats['min']:.1f}–{stats['max']:.1f}",
                                git, residual, str(stats["prepared_median_bytes"])))
    equal(timing_rows, expected_timing, f"{path.name} timing table")
    prose = "\n".join(line for line in report.splitlines() if not line.startswith("|"))
    abort = turns["A-01", "T1"]
    thread = threads["A-01",]
    narrative = [
        f"{deltas['A-03'][2]:,}", f"{abort['total_tokens']:,}", f"{thread['total_tokens']:,}",
        f"{thread['cli_display_user_reported']['total']:,}",
        *(f"{completed[case]['duration_ms'] / 1000:.3f}" for case in CASES),
        *(f"{fixture[field]:,}" for field in (
            "frozen_raw_bytes", "frozen_lf_normalized_bytes", "submitted_payload_bytes",
            "prompt_reported_prepared_characters", "prompt_actual_code_points")),
    ]
    for value in narrative:
        require(re.search(rf"(?<![\d,.]){re.escape(value)}(?!\d)", prose) is not None,
                path.name, f"expected narrative numerical value {value}")


def main():
    try:
        completed, turns, threads, deltas, response_count = verify_model(read_data("model-usage.json"))
        timings, primary_count, warm_count = verify_timing(read_data("local-timing.json"))
        fixture = read_data("fixture-equivalence.json")
        verify_fixture(fixture)
        for name in ("RESEARCH-REPORT.md", "RESEARCH-REPORT.zh-CN.md"):
            verify_report(ROOT / name, completed, turns, threads, deltas, timings, fixture)
    except (OSError, ValueError, ValidationError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"Verified {response_count} response records, {len(turns)} turns and {len(threads)} threads.")
    print(f"Verified {primary_count + warm_count} timing observations and {len(timings)} group summaries.")
    print(f"B versus A-03: {deltas['A-03'][2]:+,} uncached input tokens.")
    print("Verified fixture metadata and selected numerical claims in both reports.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
