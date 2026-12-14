"""Reconcile the public evidence for Research 002 using only local files."""
import csv
import json
import runpy
import sys
from collections import Counter
from decimal import Decimal
from hashlib import sha256
from itertools import product
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
EV = ROOT / "evidence"
FX = ("git", "build", "tests")
NA = "NA"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def manifest():
    files = set()
    for line in (ROOT / "SHA256SUMS").read_text("ascii").splitlines():
        expected, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        require(ROOT in path.parents and path not in files, "bad manifest path")
        require(digest(path.read_bytes()) == expected, "digest mismatch: " + name)
        files.add(path)
    # An extracted study can also contain unrelated local files.
    required = [EV / "validation.tsv", EV / "fields.tsv", EV / "pairs.tsv",
                EV / "observations.json", DATA / "design.json", DATA / "fixtures/SHA256SUMS",
                Path(__file__).resolve(), ROOT / "scripts/fidelity.py",
                ROOT / "scripts/registered_cases.py", ROOT / "REFERENCES.md"]
    required += [ROOT / (base + suffix) for base in
                 ("README", "RESEARCH-REPORT", "PRACTICAL-GUIDE", "REPRODUCTION")
                 for suffix in (".md", ".zh-CN.md")]
    required += [EV / f"answers/{i:02}.json" for i in range(1, 13)]
    required += [DATA / "fixtures" / (key + ext) for key in FX for ext in (".json", ".txt")]
    required.append(DATA / "fixtures/truth.tsv")
    require(set(required) == files, "manifest coverage")
    return len(files)


def table(name):
    with (EV / name).open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        require(len(reader.fieldnames) == len(set(reader.fieldnames)), "duplicate columns")
        rows = list(reader)
    require(all(None not in r and None not in r.values() for r in rows), "ragged table")
    return rows


def compare_table(name, rows):
    serialized = [{k: str(v) if v is not None else NA for k, v in r.items()} for r in rows]
    recorded = table(name)
    require(len(recorded) == len(serialized), name + " length")
    for i, (a, b) in enumerate(zip(recorded, serialized), 1):
        require(a == b, f"{name} data row {i} differs")


def stage_one(reg, truth):
    # Historical observations are the evidence. Do not execute the old test harness.
    cases = list(reg["cases"]())
    log = table("validation.tsv")
    require(len(cases) == len(log), "registry coverage")
    kinds, flags, seen = Counter(), Counter(), set()
    observed = Counter()
    for (group, fx, mode, name, body, expected), r in zip(cases, log):
        key = (group, fx, mode, name)
        require(key not in seen and key == tuple(r[k] for k in ("group", "fixture", "mode", "case")),
                f"registration mismatch: {key}")
        seen.add(key)
        rejected = r["observed"] == "reject"
        require(r["observed"] in ("accept", "reject") and rejected == bool(expected)
                and rejected == (group == "negative"), f"verdict: {name}")
        got = r["diagnostics"].split()
        require(sorted(got) == sorted(expected), f"diagnostic kind or location: {name}")
        require(int(r["rows_shown"]) == (0 if rejected else len(truth[fx])), f"render: {name}")
        kinds[group] += 1
        observed[group, r["observed"]] += 1
        flags.update(d.split("@", 1)[0] for d in got)
        if name == "equal-total-swap":
            a, b = json.loads(body)["claims"][::4]
            require(a["value"] == b["value"] == 12 and a["source"] == truth[fx][4]["source"]
                    and b["source"] == truth[fx][0]["source"], "swapped source example")
        if name == "false-prose":
            require(json.loads(body)["analysis"] == "All suites passed."
                    and any(x["value"] == "FAILED" for x in truth[fx]), "prose example")
    return kinds, flags, observed


def known_md(data):
    lines = data.split(b"\n")
    tags = (b"<evidence>", b"</evidence>")
    require(lines[-1] == tags[1] and all(lines.count(t) == 1 for t in tags), "framing")
    return b"\\\n".join(b"\\" + s if s in tags else s for s in lines) + b"\n"


def delivery(plan, obs, frame):
    n, fx, form, contract = (plan[k] for k in ("slot", "fixture", "input", "contract"))
    payload = (DATA / "fixtures" / (fx + (".txt" if form == "A" else ".json"))).read_bytes()
    header = frame["opening"] + "\n" + frame[contract] + frame["separator"]
    planned = header.encode() + payload + frame["closing"].encode()
    actual = obs["desktop_text"].encode("utf-8")
    require(digest(planned) == plan["planned_prompt_sha256"]
            and digest(actual) == obs["desktop_sha256"], f"prompt hashes: {n}")
    if n == "01":
        require(obs["route"] == "manual_desktop" and planned != actual
                and obs["requested_sha256"] is None and obs["xml_input_sha256"] is None
                and plan["known_md_sha256"] is None, "01 must remain excluded")
        require((len(planned), len(actual)) == (1454, 1469) and actual.endswith(b"\n")
                and actual.count(b"\\") - planned.count(b"\\") == 14, "01 projection")
        return "excluded_original_rule"
    require(obs["route"] == "desktop_create_thread"
            and obs["requested_sha256"] == digest(planned)
            and digest(escape(obs["desktop_text"]).encode()) == obs["xml_input_sha256"],
            f"request/readback evidence: {n}")
    candidate = known_md(planned)
    require(digest(candidate) == plan["known_md_sha256"], f"candidate lock: {n}")
    if actual == planned:
        return "STRICT"
    return "KNOWN_MD" if actual == candidate else "OTHER"


def field_rows(plan, layer, body, obj, rows, rendered):
    # Reconcile the answer against the source independently of the whole-object validator.
    n, c = plan["slot"], plan["contract"]
    claims = obj["claims"]
    tokens = json.loads(body.decode(), parse_int=str, parse_float=str)["claims"]
    targets = {(r["entity"], r["field"]): (r, t) for r, t in zip(claims, tokens)}
    require(len(claims) == len(targets) == len(rows) == len({r["fact"] for r in claims}),
            f"multiplicity: {n}")
    for row, shown in zip(rows, rendered):
        key = (row["entity"], row["field"])
        claim, token = targets[key]
        bound = (claim["source"], claim["fact"]) == (row["source"], row["fact"])
        typed = exact = joint = spelling = None
        if c == "V":
            v, kind = claim["value"], row["type"]
            typed = {"count": type(v) is int, "decimal": type(v) in (Decimal, int)}.get(
                kind, type(v) is str)
            val = Decimal(row["value"]) if kind in ("count", "decimal") else row["value"]
            exact = typed and v == val
            joint = bound and exact
            spelling = token["value"] == row["value"]
        else:
            require("value" not in claim, f"value in reference contract: {n}")
        yield dict(slot=n, fixture=plan["fixture"], input=plan["input"], contract=c,
                   delivery=layer, target=".".join(key), state="unique",
                   source_expected=row["source"], source_answer=claim["source"],
                   fact_expected=row["fact"], fact_answer=claim["fact"], binding=bound,
                   reference_ok=bound if c == "C" else None, type_expected=row["type"],
                   value_expected=row["value"], value_answer=token.get("value"), type_ok=typed,
                   value_ok=exact, combined=joint, spelling_match=spelling,
                   render_value=shown["value"], render_all_fields_exact=shown == row)


def stage_two(checker, truth):
    def decode(raw):
        return json.loads(raw.decode("utf-8"), object_pairs_hook=checker["unique_keys"],
                          parse_float=Decimal, parse_constant=checker["reject_constant"])
    design = decode((DATA / "design.json").read_bytes())
    projection = decode((EV / "observations.json").read_bytes())
    require(all(projection[k] == "UNKNOWN" for k in
                ("backend_input", "human_blind_review", "per_response_usage")), "scope")
    plans = design["slots"]
    observed = projection["observations"]
    combos = [(p["fixture"], p["input"], p["contract"]) for p in plans]
    require(set(combos) == set(product(FX, "AB", "VC"))
            and len(plans) == len(observed) == len(set(combos)), "design coverage")
    sessions, fields, counts = {}, [], Counter()
    for i, (p, obs) in enumerate(zip(plans, observed), 1):
        n = f"{i:02d}"
        require(n == p["slot"] == obs["slot"], "slot sequence")
        layer = delivery(p, obs, design["template"])
        eligible = layer in ("STRICT", "KNOWN_MD")
        require(obs["eligible"] is eligible and layer == obs["intake"], f"intake: {n}")
        require(obs["terminal"] == "completed" and obs["visible_unexpected_events"] == 0
                and obs["model"] == "gpt-6.2-sol" and obs["reasoning"] == "high", f"record: {n}")
        counts["completed"] += 1
        counts[layer] += 1
        body = (EV / "answers" / (n + ".json")).read_bytes()
        require(digest(body) == obs["answer_sha256"], f"answer hash: {n}")
        obj = decode(body)
        counts["parseable"] += isinstance(obj, dict)
        if not eligible:
            continue
        fx, c = p["fixture"], p["contract"]
        rows = checker["source_rows"](fx)
        require(rows == truth[fx], "source table")
        result = checker["check_and_render"](body, rows, "value" if c == "V" else "ref")
        require(result["ok"] and result["facts"] == rows and result["analysis_unverified"] == obj["analysis"],
                f"contract, rendering or explanation separation: {n}")
        subset = list(field_rows(p, layer, body, obj, rows, result["facts"]))
        fields.extend(subset)
        sessions[n] = dict(p, layer=layer, passed=result["ok"], bound=sum(r["binding"] for r in subset))
    compare_table("fields.tsv", fields)
    return plans, sessions, fields, counts


def match_pairs(plans, sessions):
    index = {(p["fixture"], p["input"], p["contract"]): p["slot"] for p in plans}
    results = []
    for kind, fixed_axis in (("A/B", "VC"), ("V/C", "AB")):
        for fx, fixed in product(FX, fixed_axis):
            if kind == "A/B":
                x, y = [index[fx, a, fixed] for a in "AB"]
            else:
                x, y = [index[fx, fixed, c] for c in "VC"]
            left, right = sessions.get(x, {}), sessions.get(y, {})
            complete = bool(left and right and left["layer"] == right["layer"])
            status = "incomplete"
            if complete:
                status = {(True, True): "both_pass", (True, False): "left_only",
                          (False, True): "right_only", (False, False): "both_fail"}[
                              left["passed"], right["passed"]]
            results.append(dict(comparison=kind, fixture=fx, fixed=fixed, left_slot=x, right_slot=y,
                                left_pass=left.get("passed"), right_pass=right.get("passed"),
                                left_bindings=left.get("bound"), right_bindings=right.get("bound"),
                                same_layer_complete=complete, result=status,
                                reason="" if complete else "01 excluded under original rule"))
    compare_table("pairs.tsv", results)
    return results


def fraction(a, b):
    return f"{a}/{b}" if b else "—"


def metric(rows, key):
    available = [r[key] for r in rows if r[key] is not None]
    return fraction(sum(available), len(available))


def fact_tables(truth, kinds, flags, observed, plans, sessions, fields, counts, pairs):
    # Derive the table bodies from records before comparing either manuscript.
    cases = sum(kinds.values())
    errors, total = kinds["negative"], sum(flags.values())
    answer_rate = metric(sessions.values(), "passed")
    headline = [fraction(observed["negative", "reject"], errors), answer_rate, metric(fields, "binding"),
                metric(fields, "combined"), metric(fields, "reference_ok"),
                metric(fields, "render_all_fields_exact")]
    tables = [
        [[fx, len(truth[fx]), sum(v["fixture"] == fx for v in sessions.values()),
          sum(r["fixture"] == fx for r in fields)] for fx in FX] +
        [["Σ", sum(map(len, truth.values())), len(sessions), len(fields)]],
        [[g, kinds[g], observed[g, "accept"], observed[g, "reject"], total if g == "negative" else 0]
         for g in ("positive", "negative", "boundary")] +
        [["Σ", cases, sum(observed[k, "accept"] for k in kinds),
          sum(observed[k, "reject"] for k in kinds), total]],
        [[flags[k] for k in ("incorrect", "missing", "unsupported", "ambiguous", "unverifiable")]],
        [[len(plans), counts["completed"], counts["parseable"], counts["excluded_original_rule"],
          counts["STRICT"], counts["KNOWN_MD"], counts["OTHER"]]]
    ]
    by_arm = []
    for arm in ("A/V", "B/V", "A/C", "B/C", "Σ"):
        def selected(r):
            return arm == "Σ" or r["input"] + "/" + r["contract"] == arm
        subset = [r for r in fields if selected(r)]
        rate = metric([r for r in sessions.values() if selected(r)], "passed")
        by_arm.append([arm, rate] + [metric(subset, k) for k in (
            "binding", "type_ok", "value_ok", "combined", "reference_ok", "render_all_fields_exact")])
    comparisons = []
    for family in ("A/B", "V/C"):
        subset = [p for p in pairs if p["comparison"] == family]
        totals = Counter(p["result"] for p in subset)
        missing = [p["left_slot"] + "–" + p["right_slot"] for p in subset if not p["same_layer_complete"]]
        comparisons.append([family, fraction(len(subset) - len(missing), len(subset)),
                            totals["both_pass"], totals["left_only"], totals["right_only"],
                            totals["both_fail"], ", ".join(missing)])
    return headline, tables + [by_arm, comparisons]


def check_docs(stem, tables):
    expected = [[list(map(str, row)) for row in t] for t in tables]
    for suffix in (".md", ".zh-CN.md"):
        path = ROOT / (stem + suffix)
        lines = path.read_text("utf-8").splitlines()
        actual = []
        for i, line in enumerate(lines):
            if line.startswith("| ---"):
                rows = []
                for row in lines[i + 1:]:
                    if not row.startswith("|"):
                        break
                    rows.append([cell.strip() for cell in row.strip("|").split("|")])
                actual.append(rows)
        require(expected == actual, f"numerical tables in {path.name}")


def main():
    size = manifest()
    reg = runpy.run_path(str(ROOT / "scripts/registered_cases.py"))
    checker = runpy.run_path(str(ROOT / "scripts/fidelity.py"))
    truth = reg["check_inputs"]()
    kinds, flags, observed = stage_one(reg, truth)
    trial = stage_two(checker, truth)
    plans, sessions, fields, counts = trial
    pairs = match_pairs(plans, sessions)
    summary, tables = fact_tables(truth, kinds, flags, observed, *trial, pairs)
    sizes = []
    for fx in FX:
        lengths = [(DATA / "fixtures" / (fx + ext)).stat().st_size for ext in (".txt", ".json")]
        v, c = [len(reg["answer"](reg[fx.upper()], mode).encode("utf-8"))
                for mode in ("value", "ref")]
        sizes.append([fx, *lengths, v, c, v - c])
    tables.append(sizes)
    check_docs("README", [[summary]])
    check_docs("RESEARCH-REPORT", tables)
    print("Manifest files:", size)
    print("Stage 1 recorded cases:", dict(kinds), "diagnostics:", dict(flags))
    print("Slots:", len(plans), dict(counts))
    print("Distinct targets:", sum(map(len, truth.values())), "evaluations:", len(fields),
          "eligible sessions:", len(sessions))
    print("Errors detected | contracts | bindings | V joint | C references | D exact")
    print(" | ".join(summary))
    for row in tables[-2]:
        print(row[0], "complete", row[1], "both pass", row[2], "incomplete", row[-1].replace("–", "-"))
    print("Human blind review, per-response usage and backend input: UNKNOWN")
    print("PASS: evidence and bilingual tables agree. Stage 2 remains PARTIAL.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, AssertionError, KeyError, TypeError, IndexError, csv.Error) as error:
        sys.exit(f"FAIL: {error}")
