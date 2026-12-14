"""Check one synthetic answer, then render only from the pinned source table."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

TRUTH = Path(__file__).resolve().parents[1] / "data" / "fixtures" / "truth.tsv"
TRUTH_SHA256 = "d4ae54745cd4ce8785570de65e1850a56ec8501fd6120098ccf55f8c8075c007"
REF = {"source": r"S[0-9]{2}", "fact": r"F[0-9]{3}"}


def source_rows(fixture):
    data = TRUTH.read_bytes()
    if sha256(data).hexdigest() != TRUTH_SHA256:
        raise ValueError("truth.tsv differs from the pinned source")
    table = csv.DictReader(data.decode("utf-8").splitlines(), delimiter="\t")
    return [row for row in table if row.pop("fixture") == fixture]


class DuplicateKey(ValueError):
    pass


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise DuplicateKey(f"repeated object key {key!r}")
        obj[key] = value
    return obj


def reject_constant(token):
    raise ValueError(f"{token} is not a JSON number")


def value_matches(row, value):
    text = row["value"]
    if row["type"] == "count":
        return type(value) is int and value == int(text)
    if row["type"] == "decimal":
        return type(value) in (int, Decimal) and Decimal(value) == Decimal(text)
    return isinstance(value, str) and value == text


def issue(kind, at, detail):
    return {"kind": kind, "at": at, "detail": detail}


def reference_error(name, ref, options, expected):
    if not isinstance(ref, str) or not ref.strip():
        return "unverifiable", "use a nonempty string ID"
    if ref == expected:
        return None
    if ref in options:
        return "incorrect", "ID belongs to another source or target"
    if sum(item.startswith(ref) for item in options) > 1:
        return "ambiguous", "prefix matches several IDs, use the full ID"
    if not re.fullmatch(REF[name], ref):
        return "unverifiable", "malformed or shortened ID, use the full ID"
    return "unsupported", "ID is outside this fixture"


def validate(obj, rows, mode):
    errors = []

    def report(kind, at, detail):
        errors.append(issue(kind, at, detail))

    def fields(record, required, prefix=""):
        for name in sorted(required - record.keys()):
            report("missing", prefix + name, "required field absent")
        for name in sorted(record.keys() - required):
            report("unsupported", prefix + name, "field outside the answer contract")

    if not isinstance(obj, dict):
        return [issue("unverifiable", "JSON", "expected one object")]
    fields(obj, {"claims", "analysis"})
    if "analysis" in obj and not (isinstance(obj["analysis"], str) and obj["analysis"].strip()):
        report("unverifiable", "analysis", "provide a nonempty explanation")
    if "claims" not in obj:
        return errors
    if not isinstance(obj["claims"], list):
        report("unverifiable", "claims", "expected a list of claims")
        return errors

    targets = {(r["entity"], r["field"]): r for r in rows}
    allowed = {name: {row[name] for row in rows} for name in REF}
    required = {"entity", "field", "source", "fact"}
    if mode == "value":
        required.add("value")
    seen_targets, seen_facts = set(), set()
    for i, claim in enumerate(obj["claims"]):
        at = f"claims[{i}]"
        if not isinstance(claim, dict):
            report("unverifiable", at, "expected a claim object")
            continue
        fields(claim, required, at + ".")
        target = (claim.get("entity"), claim.get("field"))
        if not all(isinstance(key, str) and key.strip() for key in target):
            if "entity" in claim and "field" in claim:
                report("unverifiable", at, "entity and field must be nonempty strings")
            continue
        row = targets.get(target)
        if row is None:
            report("unsupported", at, "unknown entity/field for this fixture")
            continue
        if target in seen_targets:
            report("ambiguous", at, "repeated entity/field")
        seen_targets.add(target)
        for name in REF:
            if name not in claim:
                continue
            ref = claim[name]
            problem = reference_error(name, ref, allowed[name], row[name])
            if problem:
                report(problem[0], at + "." + name, problem[1])
            if name == "fact" and isinstance(ref, str):
                if ref in seen_facts:
                    report("ambiguous", at + ".fact", "repeated fact ID")
                seen_facts.add(ref)
        if mode == "value" and "value" in claim:
            if claim["value"] is None:
                report("unverifiable", at + ".value", "null supplies no value")
            elif not value_matches(row, claim["value"]):
                report("incorrect", at + ".value", f"check {row['type']} against {row['fact']}")
    for entity, field in targets:
        if (entity, field) not in seen_targets:
            report("missing", entity + "." + field, "required target absent")
    return errors


def check_and_render(body, rows, mode):
    try:
        obj = json.loads(body.decode("utf-8"), parse_float=Decimal,
                         parse_constant=reject_constant, object_pairs_hook=unique_keys)
    except DuplicateKey as exc:
        return {"ok": False, "errors": [issue("ambiguous", "JSON", str(exc))]}
    except (ValueError, InvalidOperation, RecursionError) as exc:
        return {"ok": False, "errors": [issue("unverifiable", "JSON", str(exc))]}
    errors = validate(obj, rows, mode)
    if errors:
        return {"ok": False, "errors": errors}
    # Pinned order and original decimal lexemes. Never interpolate the answer into facts.
    return {"ok": True, "facts": rows, "analysis_unverified": obj["analysis"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", choices=("git", "build", "tests"))
    parser.add_argument("mode", choices=("value", "ref"))
    parser.add_argument("answer", nargs="?", type=Path, help="UTF-8 JSON file (default: stdin)")
    args = parser.parse_args()
    try:
        rows = source_rows(args.fixture)
        body = args.answer.read_bytes() if args.answer else sys.stdin.buffer.read()
    except (OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "errors": [issue("unverifiable", "input", str(exc))]}))
        return 2
    result = check_and_render(body, rows, args.mode)
    print(json.dumps(result, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
