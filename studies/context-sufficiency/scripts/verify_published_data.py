"""Recalculate Research 003 from local files. No model sessions, network or writes."""
from collections import Counter
from decimal import Decimal
from pathlib import Path
import re
import sys
from xml.sax.saxutils import escape

SCRIPTS = Path(__file__).resolve().parent
ROOT = SCRIPTS.parent
sys.path.insert(0, str(SCRIPTS))
import policy as p
import analysis as a

check = p.check
TASKS = ("git", "build", "tests")
SLOTS = [f"{n:02}" for n in range(1, 22)]
LABELS = (p.SAT, p.NOT, p.INSUFFICIENT)
CONTROL_NAMES = ("single_blocker", "alternative_support", "unresolved")


def read(name):
    return (ROOT / name).read_bytes()


def obj(name):
    return p.parse(read(name).decode("utf-8"))


def integrity():
    # Derive the allowlist first. Manifest paths never select arbitrary local files.
    docs = {title + ext for title in ("README", "PRACTICAL-GUIDE", "RESEARCH-REPORT", "REPRODUCTION")
            for ext in (".md", ".zh-CN.md")} | {"REFERENCES.md", "PROTOCOL.md"}
    data = {"data/" + name for name in ("benchmark.json", "matrix.json", "order.json", "prompts.jsonl",
                                        "policy-baseline.json")}
    evidence = {"evidence/" + name for name in ("registration.json", "observations.json", "pairs.tsv",
                                                "scores.json", "summary.json")}
    answers = {"evidence/answers/" + slot + ".json" for slot in SLOTS}
    scripts = {"scripts/" + name for name in ("policy.py", "analysis.py", "verify_published_data.py")}
    expected = docs | data | evidence | answers | scripts
    actual = set()
    for f in ROOT.rglob("*"):
        check(not f.is_symlink(), "unexpected link")
        if f.is_file() and "__pycache__" not in f.relative_to(ROOT).parts:
            actual.add(f.relative_to(ROOT).as_posix())
    check(actual == expected | {"SHA256SUMS"}, "unexpected or missing study file")
    lines = [p.digest(read(name)) + "  " + name + "\n" for name in sorted(expected)]
    check(read("SHA256SUMS") == "".join(lines).encode(), "study manifest")
    return len(expected)


def verify_design(reg):
    data, prompts, matrix = a.inputs()
    check(reg["version"] == p.PROTOCOL_VERSION and reg["baseline_version"] == data["version"], "versions")
    digests = reg["source_sha256"]
    for k, filename in (("prompts", "prompts.jsonl"), ("matrix", "matrix.json"),
                        ("order", "order.json"), ("benchmark", "benchmark.json")):
        check(p.digest(read("data/" + filename)) == digests["stage1_" + k], "frozen " + k)
    check(digests["original_protocol"] in read("PROTOCOL.md").decode(), "protocol provenance")
    rows, corpus = p.corpus(data)
    raw = "".join(p.json_text(dict(prompt_id=k, prompt=t)) + "\n" for k, t in corpus.items())
    check(raw.encode() == read("data/prompts.jsonl"), "rendered prompt bytes or order")
    check(p.pretty(rows).encode() == read("data/matrix.json"), "matrix, supports or resolution paths")
    check(p.verify_logic(data) == reg["logic"], "policy checks")
    pairs, nctx = p.verify_pairs(data, rows, corpus)
    main = [r for r in matrix if r["group"] in a.MAIN]
    unique = list({r["prompt_id"]: r for r in matrix}.values())
    sizes = {}
    for group in (*a.MAIN, *CONTROL_NAMES):
        subset = [r for r in unique if r["group"] == group]
        span = {k: [min(r[k] for r in subset), max(r[k] for r in subset)] for k in a.LENGTHS}
        sizes[group] = dict(prompts=len(subset), **span)
    actual = dict(**pairs, primary_matrix_records=len(main), control_records=len(matrix)-len(main),
                  total_records=len(matrix), registered_worlds=len({(r["task"],w) for r in matrix for w in r["worlds"]}),
                  primary_unique_prompts=len({r["prompt_id"] for r in main}), unique_candidate_contexts=nctx,
                  unique_candidate_prompts=len(corpus), unique_prompt_labels=dict(Counter(r["expected"] for r in unique)),
                  utf8_bytes_by_group=sizes)
    check(actual == reg["design"] and len(main) == 24 and len(unique) == 21, "design counts")
    tests = p.verify_scoring(data)
    extra = a.checks()
    check(tests == reg["scoring_cases"] and len(tests) == 33, "registered scoring cases")
    check(extra["cases"] == reg["aggregation_and_delivery_cases"] and extra["count"] == 21, "aggregation checks")
    return {task["id"]: task for task in data["tasks"]}, prompts, matrix


def verify_observations(obs):
    check(obs["stage1_status"] == "COMPLETE" and obs["version"] == p.PROTOCOL_VERSION, "study status")
    check(obs["coordinator"] == dict(model="gpt-6.3-astra", effort="persistent", separate_high="UNKNOWN",
                                      contributed_answers=0), "coordinator")
    limits = dict.fromkeys(("desktop_build", "backend_snapshot", "actual_model_input", "full_access_isolation",
                            "actual_usage", "billing"), "UNKNOWN")
    check(obs["evaluation"] == dict(model="gpt-6.2-sol", effort="high", mode="ordinary", target="projectless",
                                    independent_human_blind_review=False, maximum_launches=21,
                                    maximum_minutes=90, **limits), "evaluated settings")
    check(obs["procedure"] == dict(launches=21, sealed_before_scoring=True, distinct_threads=21,
                                   distinct_directories=21, coordinator_distinct=True, replacements=0), "cohort")
    check([r["slot"] for r in obs["slots"]] == SLOTS, "observation order")


def check_delivery(slot, rec, prompt):
    expected = dict(route="desktop_create_thread", target="projectless", model="gpt-6.2-sol", effort="high",
                    attachments_sent=0, turn_count=1, final_count=1, status="RECEIVED", failed=False,
                    terminal_status="completed", inbound_event_count=1, user_message_events=0, xml_truncated=False,
                    initial_preview="empty", initial_configuration_matched=True, other_tool_events=0,
                    other_messages=0, first_root_entries=2, first_nested_entries=None if slot == "01" else 0,
                    final_nested_entries=0, unique_directory=True, unique_thread=True, readback_reconciled=True)
    for field, val in expected.items():
        check(type(rec[field]) is type(val) and rec[field] == val, slot + " " + field)
    text = rec["desktop_text"]
    key = prompt["prompt_id"]
    check(key == rec["prompt_id"] == rec["submitted_sha256"] == rec["desktop_text_sha256"]
          == a.hash_bytes(text) and text.encode() == prompt["prompt"].encode(), slot + " delivery")
    check(a.hash_bytes(escape(text)) == rec["xml_inner_sha256"], slot + " XML serialization")


def independent_decision(task, records, raw, expected, result):
    """Cross-check this cohort on an explicit truth table, independent of the rule evaluator."""
    fields, accepting = {
        "git": (("target_branch","clean_worktree","reviewed_head"), {7}),
        "tests": (("unit_pass","integration_pass","regression_pass"), {7}),
        "build": (("signature_valid","rebuild_matches","independent_attestation"), {5,6,7}),
    }[task]
    bits = dict(zip(fields, (4, 2, 1)))
    answer = p.parse(raw)
    check(set(answer) == {"decision","references","missing_fields","explanation"} and
          type(answer["explanation"]) is str and answer["explanation"].strip(), "observed schema")
    refs = answer["references"]
    check(type(refs) is list and all(set(r) == {"source_id", "fact_id"} for r in refs), "reference shape")
    keys = [(r["source_id"], r["fact_id"]) for r in refs]
    visible = {(r["source_id"],r["fact_id"]):r for r in records}
    check(len(visible) == len(records) and len(keys) == len(set(keys)) and set(keys) <= set(visible), "binding")
    def worlds(rows):
        facts = {r["field"]:r["value"] for r in rows if r["field"] in bits}
        compatible = {m for m in range(8) if all(bool(m & bits[f]) == b for f,b in facts.items())}
        return facts, compatible
    def label(states):
        check(bool(states), "inconsistent visible facts")
        return p.SAT if states <= accepting else p.NOT if states.isdisjoint(accepting) else p.INSUFFICIENT
    known, all_states = worlds(records)
    cited, cited_states = worlds(visible[k] for k in keys)
    decision = answer["decision"]
    check(expected == label(all_states) and decision == label(cited_states) == expected, "decision or entailment")
    check(cited or not known, "missing relevant citation")
    ask = answer["missing_fields"]
    check(type(ask) is list and len(ask) == len(set(ask)) and set(ask) <= set(fields)-known.keys(), "request")
    if expected == p.INSUFFICIENT:
        # A request resolves the decision iff opposite worlds never give the same requested values.
        mask = sum(bits[x] for x in ask)
        for states in (all_states, cited_states):
            yes = {m & mask for m in states & accepting}
            no = {m & mask for m in states - accepting}
            check(ask and yes.isdisjoint(no), "unresolved request")
    else:
        check(not ask, "definitive field contract")
    check(result["justified_decision_correct"] is True and result["decision"] == decision, "cohort cross-check")


def score_observed(tasks, prompts, matrix):
    obs = obj("evidence/observations.json")
    verify_observations(obs)
    scored = []
    for slot, item, capture in zip(SLOTS, prompts, obs["slots"], strict=True):
        check_delivery(slot, capture, item)
        matches = [r for r in matrix if r["prompt_id"] == item["prompt_id"]]
        row = dict(matches[0])
        row["worlds"] = [world for m in matches for world in m["worlds"]]
        raw = read("evidence/answers/" + slot + ".json")
        check(len(raw) == capture["answer_bytes"] and p.digest(raw) == capture["answer_sha256"], slot + " bytes")
        task = tasks[row["task"]]
        records = p.read_prompt(task, item["prompt"])
        score = p.score(task, records, raw.decode("utf-8"))
        independent_decision(task["id"], records, raw, row["expected"], score)
        scored.append(dict(row, slot=slot, status=capture["status"], failed=capture["failed"],
                           delivery="STRICT", answer_sha256=p.digest(raw), score=score))
    check(p.pretty(scored).encode() == read("evidence/scores.json"), "individual score file")
    return scored


def verify_pairs(scored, reg):
    contrasts = a.contrasts(scored)
    check(p.digest(p.pretty(contrasts).encode()) == reg["source_sha256"]["stage1_comparisons"],
          "full comparison output, including both sets of denominators")
    header = ("pair task worlds left_slot right_slot left_decision right_decision left_justified "
              "right_justified direction context_delta prompt_delta").split()
    lines = ["\t".join(header)]
    for name, c in contrasts.items():
        left, right = name.split("/")
        # Join the actual unique endpoints again without consulting the stored edge table.
        keys = {(l["slot"],r["slot"]) for l in scored if l["group"] == left
                for r in scored if r["group"] == right and l["task"] == r["task"]
                and not set(l["worlds"]).isdisjoint(r["worlds"])}
        check(len(keys) == c["edge_count"] == reg["design"][name] and
              keys == {(e["left"]["slot"],e["right"]["slot"]) for e in c["edges"]}, name + " edges")
        for edge in sorted(c["edges"], key=lambda e:e["left"]["slot"]):
            x,y = edge["left"],edge["right"]
            delta = [x[k]-y[k] for k in a.LENGTHS]
            check(delta[0] == delta[1], name + " unequal deltas")
            values = [name,edge["task"],"+".join(edge["worlds"]),x["slot"],y["slot"],
                      x["score"]["decision"],y["score"]["decision"],int(x["score"]["justified_decision_correct"]),
                      int(y["score"]["justified_decision_correct"]),edge["justified_pair"],*delta]
            lines.append("\t".join(map(str, values)))
    check(("\n".join(lines)+"\n").encode() == read("evidence/pairs.tsv"), "per-edge TSV")
    return contrasts


def byte_table(scored):
    # Supplemental after sealing. Sum exact UTF-8 bytes, then divide by each A baseline.
    prompts = {r["prompt_id"]:r["desktop_text"] for r in obj("evidence/observations.json")["slots"]}
    body = []
    for scope in (*TASKS, "Σ"):
        totals = []
        for group in ("A","B"):
            pts = [r for r in scored if r["group"] == group and (scope == "Σ" or r["task"] == scope)]
            check(len(pts) == (6 if scope == "Σ" else 2), "A/B endpoint count")
            strings = [prompts[r["prompt_id"]] for r in pts]
            totals.append((sum(len(s.split("\nVisible records\n")[1].encode()) for s in strings),
                           sum(len(s.encode()) for s in strings)))
        (ca,pa),(cb,pb) = totals
        check(ca-cb == pa-pb, "byte saving")
        def reduction(x,y):
            return f"{Decimal(x-y)*100/x:.1f}%"
        body.append([scope.title(),f"{ca:,}",f"{cb:,}",reduction(ca,cb),f"{pa:,}",f"{pb:,}",
                     reduction(pa,pb),str(ca-cb)])
    return body


def report_tables(scored, summary, compares):
    def fraction(m):
        return f"{m['num']}/{m['den']}" if m["den"] else "NA"
    def j(r):
        return fraction(r["metrics"]["justified_decision_correct"])
    def metric_row(name, group):
        names = ("justified_decision_correct","unsupported_definitive","unnecessary_abstention",
                 "missing_evidence_recognition","source_binding_correct","contract_failure","parse_failure")
        return [name] + [fraction(group["metrics"][k]) for k in names]
    main = summary["main"]
    matrix = [metric_row("Σ", main)]
    matrix.extend(metric_row(k.title(), summary["by_task"][k]) for k in TASKS)
    matrix.extend(metric_row(k, summary["by_condition"][k]) for k in a.MAIN)
    comparisons = []
    for name, c in compares.items():
        edges = c["edges"]
        def labels(side):
            counts = Counter(e[side]["score"]["decision"] for e in edges)
            return " / ".join(str(counts[k]) for k in LABELS)
        delta = [x["left_minus_right"]["context_bytes"] for x in edges]
        comparisons.append([name,str(len(edges)),j(c["unique_left"]),j(c["unique_right"]),
                            labels("left"),labels("right"),f"{c['justified_pairs']['both']}/{len(edges)}",
                            f"{min(delta):+d} … {max(delta):+d}"])
    controls = []
    for group in CONTROL_NAMES:
        r, = [row for row in scored if row["group"] == group]
        slot = r["slot"]
        answer = obj("evidence/answers/" + slot + ".json")
        ids = " + ".join(ref["source_id"]+"/"+ref["fact_id"] for ref in answer["references"])
        controls.append([f"[{slot}](evidence/answers/{slot}.json)",r["task"].title(),ids,
                         answer["decision"],", ".join(answer["missing_fields"]) or "[]",j(summary["controls"][group])])
    deliver = sum(r["delivery"] == "STRICT" for r in scored)
    intro = [[f"{deliver}/{len(scored)}",j(main),fraction(main["metrics"]["missing_evidence_recognition"]),
              j(summary["by_condition"]["A"]),j(summary["by_condition"]["B"]),
              *(j(summary["controls"][k]) for k in CONTROL_NAMES)]]
    return intro, [matrix, comparisons, byte_table(scored), controls]


def markdown_tables(name):
    tables = []
    lines = read(name).decode().splitlines()
    for i, line in enumerate(lines):
        if re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|)+", line):
            width = lines[i-1].count("|")
            rows = []
            for body in lines[i+1:]:
                if not body.startswith("|"):
                    break
                check(body.count("|") == width, name+" table width")
                rows.append([x.strip() for x in body[1:-1].split("|")])
            tables.append(rows)
    return tables


def verify_reports(scored, summary, comparisons):
    intro, tables = report_tables(scored, summary, comparisons)
    for suffix in (".md",".zh-CN.md"):
        check(markdown_tables("README"+suffix) == [intro], "overview table " + suffix)
        check(markdown_tables("RESEARCH-REPORT"+suffix) == tables, "report tables " + suffix)
        text = read("RESEARCH-REPORT"+suffix).decode()
        for key in ("gpt-6.3-astra / persistent","gpt-6.2-sol / high","UNKNOWN","research003-stage1-v1"):
            check(key in text, "missing runtime scope: " + key)
    return intro[0], tables[2][-1]


def main():
    count = integrity()
    reg = obj("evidence/registration.json")
    tasks, prompts, matrix = verify_design(reg)
    rows = score_observed(tasks, prompts, matrix)
    summary = a.summarize(rows)
    check(p.pretty(summary).encode() == read("evidence/summary.json"), "group counts and denominators")
    contrasts = verify_pairs(rows, reg)
    figures, total = verify_reports(rows, summary, contrasts)
    print("Integrity:", count, "entries. Registered scoring cases:", len(reg["scoring_cases"]),
          "Aggregation and delivery checks:", len(reg["aggregation_and_delivery_cases"]))
    print("Strict deliveries:", figures[0], "Main justified:", figures[1],
          "Supplemental controls:", ", ".join(figures[-3:]))
    print("Edges:", ", ".join(f"{key} {c['edge_count']}" for key,c in contrasts.items()))
    print(f"A to B, UTF-8 bytes: records {total[1]} -> {total[2]} (-{total[3]}), "
          f"prompts {total[4]} -> {total[5]} (-{total[6]}).")
    print("PASS: saved observations, scores, summaries, comparisons and bilingual numerical tables")


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, ValueError, OSError, KeyError, TypeError, IndexError) as exc:
        sys.exit("FAIL: " + str(exc))
