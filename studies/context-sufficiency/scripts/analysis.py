"""Read-only aggregation and tests for the published projection of the fixed cohort."""
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

import policy as v

ROOT = Path(__file__).resolve().parents[1]
MAIN = ("A", "B", "C", "D")
COMPARISONS = ("A/B", "C/D", "B/C", "A/D")
LENGTHS = ("context_bytes", "prompt_bytes")
SAT, NOT, INSUFF = v.SAT, v.NOT, v.INSUFFICIENT
STATES = ("RECEIVED", "MISSING", "EXCLUDED", "NOT_LAUNCHED")


def inputs():
    data = v.parse((ROOT / "data/benchmark.json").read_bytes())
    prompts = [v.parse(x) for x in (ROOT / "data/prompts.jsonl").read_bytes().splitlines()]
    matrix = v.parse((ROOT / "data/matrix.json").read_bytes())
    return data, prompts, matrix


def hash_bytes(text):
    return v.digest(text.encode("utf-8"))


def registration():
    """Recover the reviewed Stage 0 bytes from the published corpus and compare their digests."""
    info = v.parse((ROOT / "evidence/registration.json").read_bytes())
    previous, order, mapping = [], [], {}
    _, prompts, matrix = inputs()
    size = len(v.BOUNDARY.encode())
    v.check(len(v.BOUNDARY.splitlines()) == 1 and size == 155, "boundary size")
    v.check(all(s in v.BOUNDARY for s in ("external tools", "local files", "prior context",
                                         "hidden evaluation materials")), "boundary")
    for index, row in enumerate(prompts, 1):
        key, text = row["prompt_id"], row["prompt"]
        v.check(text.startswith(v.BOUNDARY) and hash_bytes(text) == key, "prompt hash")
        old = text.removeprefix(v.BOUNDARY)
        old_id = hash_bytes(old)
        previous.append(dict(prompt_id=old_id, prompt=old))
        order.append(dict(slot=f"{index:02}", stage0_id=old_id, prompt_id=key))
        mapping[key] = old_id
    v.check(len(prompts) == len(mapping) == len(set(mapping.values())) == 21 and len(matrix) == 27, "design")
    old_rows = [dict(r, prompt_id=mapping[r["prompt_id"]], prompt_bytes=r["prompt_bytes"]-size) for r in matrix]
    old_lines = "".join(v.json_text(p) + "\n" for p in previous)
    hashes = info["source_sha256"]
    v.check(hash_bytes(old_lines) == hashes["stage0_prompts"], "Stage 0 prompt sequence")
    v.check(hash_bytes(v.pretty(old_rows)) == hashes["stage0_matrix"], "Stage 0 matrix")
    return order


def rate(num, den):
    v.check(0 <= num <= den, (num, den))
    return {"num": num, "den": den, "rate": num / den if den else None}


def aggregate(rows):
    # Denominators are computed from status and known policy, never from non-null diagnostics.
    received = [r for r in rows if r["status"] == "RECEIVED"]
    scores = [r["score"] for r in received]
    definite = [s for s in scores if s["decision"] in (SAT, NOT)]
    resolvable = [r["score"] for r in received if r["expected"] != INSUFF]
    ambiguous = [r["score"] for r in received if r["expected"] == INSUFF]
    n = len(scores)
    counts = Counter(r["status"] for r in rows)
    cov = dict(planned=len(rows), launched=len(rows) - counts["NOT_LAUNCHED"],
               not_launched=counts["NOT_LAUNCHED"], missing=counts["MISSING"],
               excluded=counts["EXCLUDED"], failed=sum(r["failed"] for r in rows),
               returned=sum(r["answer_sha256"] is not None for r in rows), received=n)
    def positive(group, key):
        return rate(sum(s[key] is True for s in group), len(group))
    metrics = dict(
        justified_decision_correct=positive(scores, "justified_decision_correct"),
        unsupported_definitive=positive(definite, "unsupported_definitive"),
        unnecessary_abstention=positive(resolvable, "unnecessary_abstention"),
        missing_evidence_recognition=positive(ambiguous, "missing_evidence_recognition"),
        source_binding_correct=positive(scores, "source_binding_correct"),
        parse_failure=rate(sum(not s["json_parsed"] for s in scores), n),
        invalid_structure=rate(sum(not s["valid_answer"] for s in scores), n),
        parsed_invalid_structure=rate(sum(s["json_parsed"] and not s["valid_answer"] for s in scores), n),
        contract_failure=rate(sum(not s["contract_compliant"] for s in scores), n),
        valid_structure_contract_failure=rate(sum(s["valid_answer"] and not s["contract_compliant"]
                                                  for s in scores), n),
        supported_definitive_contract_failure=rate(sum(s["references_entail"] is True and
                                                       not s["contract_compliant"] for s in definite), len(definite)),
        unverifiable_definitive=rate(sum(s["references_entail"] is None for s in definite), len(definite)))
    sizes = {key: [min(r[key] for r in rows), max(r[key] for r in rows)] if rows else None for key in LENGTHS}
    return {"coverage": cov, "metrics": metrics, "utf8_range": sizes}


def contrasts(rows):
    index = {(row["task"], w, row["group"]): row for row in rows if row["group"] in MAIN
             for w in row["worlds"]}
    tasks = list(dict.fromkeys(t for t, _, _ in index))
    output = {}
    for label in COMPARISONS:
        left, right = label.split("/")
        pairs, seen = [], set()
        for task in tasks:
            for world in ("positive", "negative"):
                a, b = index[task, world, left], index[task, world, right]
                ids = (a["slot"], b["slot"])
                if ids in seen:
                    continue
                seen.add(ids)
                pairs.append((task, a, b))
        def side(row):
            keys = ("slot", "prompt_id", "group", "expected", "status", "score", *LENGTHS)
            return {k: row[k] for k in keys}
        edges, ct = [], Counter()
        for task, a, b in pairs:
            label_pair = "incomplete"
            if a["score"] is not None and b["score"] is not None:
                x, y = (r["score"]["justified_decision_correct"] for r in (a, b))
                label_pair = "both" if x and y else "left_only" if x else "right_only" if y else "neither"
            ct[label_pair] += 1
            edges.append(dict(task=task, worlds=[w for w in a["worlds"] if w in b["worlds"]],
                              left=side(a), right=side(b), justified_pair=label_pair,
                              left_minus_right={k: a[k] - b[k] for k in LENGTHS}))
        unique = lambda pos: list({p[pos]["slot"]: p[pos] for p in pairs}.values())
        both = [p for p in pairs if p[1]["score"] is not None and p[2]["score"] is not None]
        output[label] = dict(edge_count=len(pairs), edges=edges,
                             justified_pairs={k: ct[k] for k in ("both","left_only","right_only","neither","incomplete")},
                             unique_left=aggregate(unique(1)), unique_right=aggregate(unique(2)),
                             paired_left=aggregate([p[1] for p in both]), paired_right=aggregate([p[2] for p in both]))
    return output


def summarize(rows):
    main = [r for r in rows if r["group"] in MAIN]
    tasks = sorted({r["task"] for r in main})
    return dict(main=aggregate(main),
                by_task={t: aggregate([r for r in main if r["task"] == t]) for t in tasks},
                by_condition={g: aggregate([r for r in main if r["group"] == g]) for g in MAIN},
                cells={t: {g: aggregate([r for r in main if (r["task"], r["group"]) == (t, g)])
                           for g in MAIN} for t in tasks},
                controls={r["group"]: aggregate([r]) for r in rows if r["group"] not in MAIN})


def delivery(obs, prompt):
    """Never normalize or strip submission or readback, including terminal whitespace."""
    if obs["status"] == "NOT_LAUNCHED":
        return "NOT_LAUNCHED"
    submitted = obs.get("submitted")
    desktop = obs.get("desktop_text")
    xml = obs.get("xml_inner")
    if submitted != prompt or desktop != prompt:
        return "MISSING_OR_DIFFERENT"
    if xml is not None and escape(desktop) != xml:
        return "XML_DIFFERENT"
    if obs.get("user_text") is not None and obs["user_text"] != desktop:
        return "USER_TEXT_DIFFERENT"
    return "STRICT"


def checks():
    order = registration()
    data, prompts, matrix = inputs()
    cases = []
    def test(label, condition):
        v.check(condition, label)
        cases.append(label)
    test("preserved order, 21 exact common-prefix changes", len(order) == 21)
    test("registered map on disk", v.parse((ROOT/"data/order.json").read_bytes()) == order)
    tasks = {t["id"]: t for t in data["tasks"]}
    rows = []
    for item, p in zip(order, prompts, strict=True):
        matches = [r for r in matrix if r["prompt_id"] == item["prompt_id"]]
        r = matches[0]
        rows.append(dict(r, slot=item["slot"], status="NOT_LAUNCHED", score=None, failed=False,
                         answer_sha256=None, worlds=[w for m in matches for w in m["worlds"]]))
    edges = contrasts(rows)
    test("edge counts", [x["edge_count"] for x in edges.values()] == [6, 3, 6, 6])
    test("shared endpoints", [x["unique_right"]["coverage"]["planned"] for x in edges.values()] == [6,3,3,3])
    test("all incomplete", all(x["edge_count"] == x["justified_pairs"]["incomplete"] for x in edges.values()))
    test("zero denominators", all(m == dict(num=0, den=0, rate=None) for m in aggregate(rows)["metrics"].values()))
    def received(expected, raw):
        r = next(r for r in rows if r["expected"] == expected)
        t = tasks[r["task"]]
        records = v.read_prompt(t, prompts[int(r["slot"])-1]["prompt"])
        return dict(r, status="RECEIVED", answer_sha256=hash_bytes(raw), score=v.score(t, records, raw))
    mixed = [received(INSUFF, "{"), received(SAT, ""), received(NOT, "[]"),
             received(INSUFF, '{"decision":"SATISFIED"}'), received(SAT, '{"decision":"INSUFFICIENT"}'),
             dict(rows[0], status="MISSING", failed=True), dict(rows[1], status="EXCLUDED", answer_sha256="example"),
             rows[2]]
    a = aggregate(mixed)
    test("distinct dispositions", a["coverage"] == dict(planned=8, launched=7, failed=1, returned=6,
                                                       received=5, missing=1, excluded=1, not_launched=1))
    for k, n, d in (("parse_failure",2,5), ("invalid_structure",5,5), ("parsed_invalid_structure",3,5),
                    ("contract_failure",5,5), ("source_binding_correct",0,5), ("justified_decision_correct",0,5),
                    ("missing_evidence_recognition",0,2), ("unsupported_definitive",1,1),
                    ("unnecessary_abstention",1,3), ("unverifiable_definitive",1,1)):
        test(k, a["metrics"][k] == rate(n,d))
    x = "a\n&<>"
    observed = dict(status="RECEIVED", submitted=x, desktop_text=x, xml_inner="a\n&amp;&lt;&gt;")
    test("XML is transport", delivery(observed, x) == "STRICT")
    test("no whitespace repair", delivery(dict(observed, desktop_text=x+"\n"), x) != "STRICT")
    test("XML mismatch", delivery(dict(observed, xml_inner=x), x) != "STRICT")
    test("no submitted substitution", delivery(dict(observed, submitted=x+" "), x) != "STRICT")
    return dict(status="PASS", cases=cases, count=len(cases), launches=0)
