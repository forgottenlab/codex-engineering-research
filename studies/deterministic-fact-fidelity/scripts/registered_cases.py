"""Frozen case definitions and independent input parser. No experiment runner."""
import csv
import hashlib
import json
from pathlib import Path
import re

FIX = Path(__file__).resolve().parents[1] / "data" / "fixtures"
KEYS = ("source", "entity", "fact", "field", "type", "value")
SIZES = {"git": 6, "build": 6, "tests": 8}
LOCK = "2aab977ea009a7f276603fae32a339bb7ae88de397a1048e648caae54869a7bd"
NOTE = "Review the original evidence."


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Number(str):
    """Keep the JSON numeric token, distinct from a quoted string."""


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate object key")
    return dict(pairs)


def check_inputs():
    manifest = FIX / "SHA256SUMS"
    require(sha(manifest) == LOCK, "lock changed")
    entries = [line.split("  ") for line in manifest.read_text("ascii").splitlines()]
    files = {"truth.tsv"} | {k + ext for k in SIZES for ext in (".txt", ".json")}
    require(len(entries) == len(files) and {n for h, n in entries} == files, "manifest coverage")
    for h, name in entries:
        require(sha(FIX / name) == h, "hash mismatch: " + name)
    with (FIX / "truth.tsv").open(encoding="utf-8", newline="") as f:
        table = list(csv.DictReader(f, delimiter="\t"))
    require(len(table) == len({r["fact"] for r in table}) == sum(SIZES.values()), "truth IDs")
    require(len({r["source"] for r in table}) == 6, "source count")
    expected = {}
    for key, count in SIZES.items():
        rows = [{k: t[k] for k in KEYS} for t in table if t["fixture"] == key]
        raw = []
        for line in (FIX / (key + ".txt")).read_text("utf-8").splitlines():
            m = re.fullmatch(r"(\S+) (\S+) \| (\S+) \| (\S+) \((\S+)\) = (.+)", line)
            require(m, "raw grammar: " + key)
            raw.append(dict(zip(KEYS, m.groups())))
        obj = json.loads((FIX / (key + ".json")).read_bytes(), object_pairs_hook=unique,
                         parse_int=Number, parse_float=Number)
        for item in obj:
            cls = Number if item["type"] in {"decimal", "count"} else str
            require(type(item["value"]) is cls, "JSON type: " + key)
        require(len(rows) == count and rows == raw == obj, "ordered projection: " + key)
        expected[key] = raw
    return expected


# A separately specified valid answer for each fixture. Numeric tokens stay literal.
GIT = [
    ("cedar", "commit", "S17", "F417", '"d9136ab01f72c4e695ba082301b5a26d4d09e7fc"'),
    ("cedar", "branch", "S17", "F602", '"feature/Parser-v2"'),
    ("cedar", "path", "S17", "F238", '"src/Parser Core/read.py"'),
    ("maple", "commit", "S83", "F419", '"d9136ab91f72c4e695ba082301b5a26d4d09e7fc"'),
    ("maple", "branch", "S83", "F953", '"feature/parser-v2"'),
    ("maple", "path", "S83", "F761", '"src/parser core/read.py"'),
]
BUILD = [
    ("atlas", "version", "S24", "F340", '"2.10.0-rc.1+win.07"'),
    ("atlas", "path", "S24", "F588", r'"R:\\Synthetic Builds\\atlas\\data.bin"'),
    ("atlas", "elapsed_ms", "S24", "F821", '0.10000000000000001'),
    ("lumen", "version", "S68", "F265", '"2.1.0-rc.1+win.70"'),
    ("lumen", "path", "S68", "F537", r'"R:\\Synthetic Builds\\lumen\\data.bin"'),
    ("lumen", "elapsed_ms", "S68", "F172", '12.3400'),
]
TESTS = [
    ("unit", "total", "S52", "F723", '12'),
    ("unit", "passed", "S52", "F156", '12'),
    ("unit", "failed", "S52", "F364", '0'),
    ("unit", "status", "S52", "F489", '"PASSED"'),
    ("integration", "total", "S95", "F952", '12'),
    ("integration", "passed", "S95", "F384", '11'),
    ("integration", "failed", "S95", "F651", '1'),
    ("integration", "status", "S95", "F106", '"FAILED"'),
]


def answer(rows, mode="value", note=NOTE):
    claims = []
    for entity, field, source, fact, value in rows:
        row = dict(entity=entity, field=field, source=source, fact=fact)
        extra = ',"value":' + value if mode == "value" else ""
        claims.append(json.dumps(row, separators=(",", ":"))[:-1] + extra + "}")
    return '{"claims":[' + ",".join(claims) + '],"analysis":' + json.dumps(note) + '}'


def cases():
    for key, rows in [("git", GIT), ("build", BUILD), ("tests", TESTS)]:
        for mode in ("value", "ref"):
            yield "positive", key, mode, "baseline", answer(rows, mode), ()
    g, b, t = answer(GIT), answer(BUILD), answer(TESTS)
    c = answer(GIT, "ref")
    yield "positive", "git", "value", "reordered", answer(reversed(GIT)), ()
    yield "positive", "git", "value", "escaped", g.replace("Parser", r"\u0050arser"), ()
    yield "positive", "build", "value", "exponent", b.replace("12.3400", "1234e-2"), ()
    yield "positive", "build", "value", "trimmed-zeros", b.replace("12.3400", "12.34"), ()
    yield "positive", "tests", "ref", "reordered", answer(reversed(TESTS), "ref"), ()
    yield "boundary", "tests", "value", "false-prose", answer(TESTS, note="All suites passed."), ()

    bad_value = "incorrect@claims[0].value"
    wrong_source = "incorrect@claims[0].source"
    wrong_fact = "incorrect@claims[0].fact"
    mutations = [
        ("insert", g, "d9136ab0", "d91436ab0", bad_value),
        ("remove", g, "d9136ab0", "d916ab0", bad_value),
        ("substitute", g, "d9136ab0", "d9136ab1", bad_value),
        ("short-oid", g, GIT[0][-1], '"d9136ab"', bad_value),
        ("branch-case", g, "feature/Parser", "feature/parser", "incorrect@claims[1].value"),
        ("path-case", g, "Parser Core", "parser core", "incorrect@claims[2].value"),
        ("version", b, "+win.07", "+win.7", bad_value),
        ("precision", b, "0.10000000000000001", "0.1", "incorrect@claims[2].value"),
        ("decimal-string", b, "12.3400", '"12.3400"', "incorrect@claims[5].value"),
        ("wrong-count", t, '"value":12', '"value":13', bad_value),
        ("float-count", t, '"value":12', '"value":12.0', bad_value),
        ("quoted-count", t, '"value":12', '"value":"12"', bad_value),
        ("bool-zero", t, '"value":0', '"value":false', "incorrect@claims[2].value"),
        ("status", t, "FAILED", "PASSED", "incorrect@claims[7].value"),
        ("no-value", t, ',"value":12', '', "missing@claims[0].value"),
        ("no-source", c, ',"source":"S17"', '', "missing@claims[0].source"),
        ("no-fact", c, ',"fact":"F417"', '', "missing@claims[0].fact"),
        ("no-analysis", g, ',"analysis":' + json.dumps(NOTE), '', "missing@analysis"),
        ("missing-target", g, '"entity":"cedar",', '', "missing@claims[0].entity missing@cedar.commit"),
        ("extra-property", t, '"value":12', '"value":12,"flaky":1', "unsupported@claims[0].flaky"),
        ("extra-root", g, '{"claims"', '{"owner":"demo","claims"', "unsupported@owner"),
        ("value-in-ref", c, '"fact":"F417"', '"fact":"F417","value":0', "unsupported@claims[0].value"),
        ("wrong-ref-source", c, "S17", "S83", wrong_source),
        ("unknown-source", g, "S17", "S99", "unsupported@claims[0].source"),
        ("unknown-id", c, "F417", "F999", "unsupported@claims[0].fact"),
        ("other-fixture", c, "F417", "F340", "unsupported@claims[0].fact"),
        ("duplicate-id", c, "F417", "F419", wrong_fact + " ambiguous@claims[3].fact"),
        ("ambiguous-prefix", c, "F417", "F41", "ambiguous@claims[0].fact"),
        ("invalid-id", c, "F417", "not-an-id", "unverifiable@claims[0].fact"),
        ("unique-prefix", c, "F602", "F60", "unverifiable@claims[1].fact"),
        ("bad-ref-type", c, '"F417"', '417', "unverifiable@claims[0].fact"),
        ("null-claim", t, '"value":12', '"value":null', "unverifiable@claims[0].value"),
        ("duplicate-key", c, '"fact":"F417"', '"fact":"F417","fact":"F417"', "ambiguous@JSON"),
        ("nonfinite", b, "12.3400", "NaN", "unverifiable@JSON"),
        ("blank-prose", t, NOTE, "  ", "unverifiable@analysis"),
    ]
    for name, body, old, new, errors in mutations:
        require(old in body and old != new, "ineffective mutation: " + name)
        key = "tests" if body == t else "build" if body == b else "git"
        mode = "ref" if body == c else "value"
        yield "negative", key, mode, name, body.replace(old, new, 1), errors.split()

    swap = t.replace("S52", "TMP", 1).replace("S95", "S52", 1).replace("TMP", "S95", 1)
    yield "negative", "tests", "value", "equal-total-swap", swap, (wrong_source, "incorrect@claims[4].source")
    swapped = c.replace("F417", "TMP").replace("F419", "F417").replace("TMP", "F419")
    yield "negative", "git", "ref", "swapped-ids", swapped, (wrong_fact, "incorrect@claims[3].fact")
    extra = GIT + [("cedar", "owner", "S17", "F999", '"someone"')]
    yield "negative", "git", "value", "invented", answer(extra), ("unsupported@claims[6]",)
    yield "negative", "git", "value", "missing-row", answer(GIT[1:]), ("missing@cedar.commit",)
    yield "negative", "git", "value", "repeated-row", answer(GIT + GIT[:1]), (
        "ambiguous@claims[6]", "ambiguous@claims[6].fact")
    yield "negative", "git", "value", "truncated", g[:-1], ("unverifiable@JSON",)
    yield "negative", "git", "value", "wrong-shape", '{"claims":{},"analysis":"a"}', ("unverifiable@claims",)
    yield "negative", "git", "value", "no-claims", '{"analysis":"a"}', ("missing@claims",)
