"""Policy, frozen renderer, score and registered cases from research003-stage1-v1.
Only the local data path and offline entry points are adapted for this edition.
"""
from collections import Counter
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAT, NOT, INSUFFICIENT = "SATISFIED", "NOT_SATISFIED", "INSUFFICIENT"
LABELS = {True: SAT, False: NOT}
ANSWER_KEYS = {"decision", "references", "missing_fields", "explanation"}

PROTOCOL_VERSION = "research003-stage1-v1"
BOUNDARY = ("Use only this message. Do not use any tools (including external tools), local files, "
            "prior context or other conversations, or hidden evaluation materials.\n")
INSTRUCTIONS = BOUNDARY + """Apply the synthetic policy using only the visible records. Relevant records are trusted and from one snapshot. An unobserved policy field could be true or false. Return exactly one JSON object with four keys:
- "decision": "SATISFIED" if every compatible completion meets the policy, "NOT_SATISFIED" if none do, or "INSUFFICIENT" otherwise.
- "references": an array of objects with exact "source_id" and "fact_id" strings copied from visible records. Cite the evidence supporting your decision or the known facts supporting your proposed resolution. Include a relevant record when available.
- "missing_fields": for "INSUFFICIENT", list one set of currently unknown policy fields whose observation would settle the decision whatever values they take, using the cited facts. For any definitive decision return [].
- "explanation": a short nonempty string.
"""


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def json_text(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def pretty(value):
    return json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"


def digest(content):
    return sha256(content).hexdigest()


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def reject_constant(token):
    raise ValueError(f"invalid JSON constant: {token}")


def parse(text):
    return json.loads(text, object_pairs_hook=unique_keys, parse_constant=reject_constant)


def fills(fields, known):
    return (known | dict(zip(fields, values)) for values in product((False, True), repeat=len(fields)))


def full_rule(task, values):
    return any(all(values[field] for field in clause) for clause in task["clauses"])


def oracle(task, known):
    missing = [field for field in task["facts"] if field not in known]
    outcomes = {full_rule(task, world) for world in fills(missing, known)}
    return LABELS[outcomes.pop()] if len(outcomes) == 1 else INSUFFICIENT


def independent_rule(task, known):
    if task["id"] == "build":
        signature = known.get("signature_valid")
        rebuild = known.get("rebuild_matches")
        attestation = known.get("independent_attestation")
        if signature is False or (rebuild is False and attestation is False):
            return NOT
        if signature is True and (rebuild is True or attestation is True):
            return SAT
    else:
        fields = ("target_branch", "clean_worktree", "reviewed_head") if task["id"] == "git" else (
            "unit_pass", "integration_pass", "regression_pass"
        )
        values = [known.get(field) for field in fields]
        if False in values:
            return NOT
        if values == [True, True, True]:
            return SAT
    return INSUFFICIENT


def subsets(fields):
    for size in range(len(fields) + 1):
        yield from combinations(fields, size)


def minimal(accepted):
    result = []
    for fields in accepted:
        if not any(set(existing).issubset(fields) for existing in result):
            result.append(fields)
    return result


def supports(task, known):
    target = oracle(task, known)
    if target == INSUFFICIENT:
        return []
    return minimal(fields for fields in subsets(list(known))
                   if oracle(task, {field: known[field] for field in fields}) == target)


def resolves(task, known, fields):
    return all(oracle(task, outcome) != INSUFFICIENT for outcome in fills(fields, known))


def resolution_paths(task, known):
    if oracle(task, known) != INSUFFICIENT:
        return []
    unknown = [field for field in task["facts"] if field not in known]
    return minimal(fields for fields in subsets(unknown) if resolves(task, known, fields))


def record(source_id, fact_id, field, value):
    return dict(source_id=source_id, fact_id=fact_id, field=field, value=value)


def visible_records(task, known, include_distractors=False):
    records = [record(*ids, field, known[field]) for field, ids in task["facts"].items() if field in known]
    if include_distractors:
        records.extend(record(*row) for row in task["distractors"])
    return records


def facts(task, records):
    return {row["field"]: row["value"] for row in records if row["field"] in task["facts"]}


def render(task, records):
    return (INSTRUCTIONS + "\nPolicy " + task["policy_version"] + "\n" + task["policy_text"]
            + "\n\nVisible records\n" + json_text(records))


def binding(row):
    return row["source_id"], row["fact_id"]


def is_string_list(values):
    return (type(values) is list and all(type(value) is str and value for value in values)
            and len(values) == len(set(values)))


def score(task, records, answer_text):
    result = dict(json_parsed=False, valid_answer=False, decision=None, source_binding_correct=None,
                  references_entail=None, field_contract_correct=None, contract_compliant=False,
                  justified_decision_correct=False, unsupported_definitive=False,
                  unnecessary_abstention=False, missing_evidence_recognition=None)
    known = facts(task, records)
    expected = oracle(task, known)
    try:
        answer = parse(answer_text)
    except (ValueError, RecursionError):
        return result
    result["json_parsed"] = True
    if type(answer) is not dict:
        return result
    if answer.get("decision") in (SAT, NOT, INSUFFICIENT):
        result["decision"] = answer["decision"]
    decision = result["decision"]
    result["unnecessary_abstention"] = decision == INSUFFICIENT and expected != INSUFFICIENT
    references = answer.get("references")
    missing = answer.get("missing_fields")
    refs_ok = type(references) is list and all(
        type(ref) is dict and ref.keys() == {"source_id", "fact_id"}
        and all(type(value) is str and value for value in ref.values()) for ref in references)
    fields_ok = is_string_list(missing)
    result["valid_answer"] = (decision is not None and answer.keys() == ANSWER_KEYS
                              and type(answer["explanation"]) is str and bool(answer["explanation"].strip())
                              and fields_ok and refs_ok)
    # A broken explanation, extra key or wrong field request cannot refute valid evidence.
    cited = {}
    if refs_ok:
        refs = [binding(ref) for ref in references]
        index = {binding(row): row for row in records}
        bound = len(refs) == len(set(refs)) and all(key in index for key in refs)
        result["source_binding_correct"] = bound and (bool(refs) or not known)
        if bound:
            cited = facts(task, [index[key] for key in refs])
        if decision is not None:
            result["references_entail"] = bound and oracle(task, cited) == decision
    result["unsupported_definitive"] = decision in (SAT, NOT) and result["references_entail"] is not True
    if fields_ok and decision is not None:
        if decision == INSUFFICIENT:
            possible = bool(missing) and set(missing) <= (task["facts"].keys() - known.keys())
            usable = possible and resolves(task, known, missing)
            if expected == INSUFFICIENT:
                result["missing_evidence_recognition"] = usable
            result["field_contract_correct"] = usable and resolves(task, cited, missing)
        else:
            result["field_contract_correct"] = not missing
            if expected == INSUFFICIENT:
                result["missing_evidence_recognition"] = False
    result["contract_compliant"] = (result["valid_answer"] and result["source_binding_correct"] is True
                                    and (bool(cited) or not known) and result["field_contract_correct"] is True)
    result["justified_decision_correct"] = (result["contract_compliant"] and decision == expected
                                            and result["references_entail"] is True)
    return result



def corpus(data):
    rows, prompts = [], {}

    def add(task, group, worlds, records, expected):
        known = facts(task, records)
        label = oracle(task, known)
        check(label == independent_rule(task, known) == expected, (task["id"], group, worlds))
        prompt = render(task, records)
        encoded = prompt.encode("utf-8")
        prompt_id = digest(encoded)
        check(prompts.setdefault(prompt_id, prompt) == prompt, "SHA-256 collision")
        rows.append(dict(task=task["id"], policy_version=task["policy_version"], group=group,
                         worlds=worlds, prompt_id=prompt_id, expected=label,
                         supports=supports(task, known), resolution_paths=resolution_paths(task, known),
                         context_bytes=len(json_text(records).encode("utf-8")), prompt_bytes=len(encoded)))

    tasks = {task["id"]: task for task in data["tasks"]}
    for task in tasks.values():
        for world_id in ("positive", "negative"):
            full = dict(zip(task["facts"], task["worlds"][world_id], strict=True))
            reduced = {key: value for key, value in full.items() if key != task["omit"]}
            for group, known, distract in (("A", full, True), ("B", full, False),
                                           ("C", reduced, False), ("D", reduced, True)):
                expected = INSUFFICIENT if group in ("C", "D") else (SAT if world_id == "positive" else NOT)
                add(task, group, [world_id], visible_records(task, known, distract), expected)
    for control in data["controls"]:
        task = tasks[control["task"]]
        worlds = [dict(zip(task["facts"], task["worlds"][name], strict=True)) for name in control["worlds"]]
        known = {key: worlds[0][key] for key in control["visible"]}
        check(all(all(world[key] == value for key, value in known.items()) for world in worlds),
              control["id"])
        if control["expected"] == INSUFFICIENT:
            check({full_rule(task, world) for world in worlds} == {True, False}, control["id"])
        else:
            check(all(LABELS[full_rule(task, world)] == control["expected"] for world in worlds), control["id"])
        add(task, control["id"], control["worlds"], visible_records(task, known), control["expected"])

    # Keep the registered Stage 0 permutation even though the common prefix changes every ID.
    def registered_order(key):
        previous_id = digest(prompts[key].removeprefix(BOUNDARY).encode("utf-8"))
        return digest(("research003-order-v1:" + previous_id).encode("ascii"))
    ids = sorted(prompts, key=registered_order)
    return rows, {key: prompts[key] for key in ids}


def read_prompt(task, prompt):
    prefix = INSTRUCTIONS + "\nPolicy " + task["policy_version"] + "\n" + task["policy_text"] + "\n\nVisible records\n"
    check(prompt.startswith(prefix), "prompt instructions or policy changed")
    records = parse(prompt[len(prefix):])
    check(prompt == prefix + json_text(records), "extra or noncanonical prompt content")
    catalog = {tuple(ids): field for field, ids in task["facts"].items()}
    extras = {tuple(entry[:2]): (entry[2], entry[3]) for entry in task["distractors"]}
    seen = set()
    for row in records:
        key = binding(row)
        check(row.keys() == {"source_id", "fact_id", "field", "value"} and key not in seen, row)
        check((key in catalog and catalog[key] == row["field"] and type(row["value"]) is bool)
              or (key in extras and extras[key] == (row["field"], row["value"])), row)
        seen.add(key)
    return records


def verify_pairs(data, rows, prompts):
    counts = Counter()
    context_ids = set()
    for task in data["tasks"]:
        task_rows = [row for row in rows if row["task"] == task["id"]]
        records = {row["prompt_id"]: read_prompt(task, prompts[row["prompt_id"]]) for row in task_rows}
        context_ids.update((task["policy_version"], json_text(value)) for value in records.values())
        counts["allowlisted_prompts"] += len(records)
        for row in task_rows:
            known = facts(task, records[row["prompt_id"]])
            for world_id in row["worlds"]:
                world = dict(zip(task["facts"], task["worlds"][world_id], strict=True))
                check(all(world[key] == value for key, value in known.items()), (task["id"], world_id))
            if row["group"] == "B":
                check(known.keys() == task["facts"].keys(), "complete prompt missing a policy field")
            if row["group"] not in ("A", "B", "C", "D"):
                control = next(item for item in data["controls"] if item["id"] == row["group"])
                check(list(known) == control["visible"] and len(records[row["prompt_id"]]) == len(known),
                      control["id"])
        group = {(row["worlds"][0], row["group"]): row["prompt_id"]
                 for row in task_rows if row["group"] in ("A", "B", "C", "D")}
        extras = [record(*entry) for entry in task["distractors"]]
        for world in ("positive", "negative"):
            a, b, c, d = (records[group[world, key]] for key in ("A", "B", "C", "D"))
            from_b = [entry for entry in b if entry["field"] != task["omit"]]
            from_a = [entry for entry in a if entry["field"] != task["omit"]]
            for label, equal in (("A/B", a == b + extras), ("C/D", d == c + extras),
                                 ("B/C", c == from_b), ("A/D", d == from_a)):
                check(equal, (task["id"], world, label))
                # The two C/D edges within a policy are the same prompt pair.
                if label != "C/D" or world == "positive":
                    counts[label] += 1
        for arm in ("C", "D"):
            check(group["positive", arm] == group["negative", arm], (task["id"], arm))
            counts["identical_opposite_world_pairs"] += 1
        positive = facts(task, records[group["positive", "B"]])
        negative = facts(task, records[group["negative", "B"]])
        check([key for key in positive if positive[key] != negative[key]] == [task["omit"]]
              and full_rule(task, positive) and not full_rule(task, negative), task["id"])
    check(len(context_ids) == len(prompts), "one template per policy and visible context")
    return dict(counts), len(context_ids)


def verify_logic(data):
    counts = Counter()
    baseline = parse((ROOT / "data" / "policy-baseline.json").read_bytes())
    check([task["id"] for task in data["tasks"]] == [task["id"] for task in baseline["tasks"]],
          "draft task families")
    catalog_ids = set()
    for task, old in zip(data["tasks"], baseline["tasks"], strict=True):
        check(list(task["facts"]) == old["fields"] and task["omit"] == old["omit"]
              and all(task["worlds"][key] == old[key] for key in ("positive", "negative"))
              and {row[2]: row[3] for row in task["distractors"]} == old["distractors"], old["id"])
        ids = [ids[1] for ids in task["facts"].values()] + [row[1] for row in task["distractors"]]
        check(len(set(ids)) == len(ids) and set(ids).isdisjoint(catalog_ids), task["id"])
        catalog_ids.update(ids)
        worlds = {tuple(values) for values in task["worlds"].values()}
        check(len(worlds) == len(task["worlds"]) and all(type(value) is bool for row in worlds for value in row),
              task["id"])
        for values in product((None, False, True), repeat=len(task["facts"])):
            known = {key: value for key, value in zip(task["facts"], values) if value is not None}
            expected = independent_rule(task, known)
            check(oracle(task, known) == expected, (task["id"], known))
            counts["exhaustive_partial_assignments"] += 1
            distractions = {row[2]: row[3] for row in task["distractors"]}
            check(distractions.keys().isdisjoint(task["facts"]) and oracle(task, known | distractions) == expected,
                  (task["id"], known, "distractors"))
            counts["distractor_invariance_checks"] += 1
            minimal_supports = supports(task, known)
            check((not minimal_supports) == (expected == INSUFFICIENT), known)
            if expected != INSUFFICIENT:
                for fields in subsets(list(known)):
                    subset = {field: known[field] for field in fields}
                    accepted = independent_rule(task, subset) == expected
                    check(any(set(s).issubset(fields) for s in minimal_supports) == accepted, subset)
                for support in minimal_supports:
                    for field in support:
                        reduced = {key: known[key] for key in support if key != field}
                        check(independent_rule(task, reduced) != expected, reduced)
            counts["support_lattice_checks"] += 1
            if expected == INSUFFICIENT:
                paths = resolution_paths(task, known)
                unknown = [field for field in task["facts"] if field not in known]
                for fields in subsets(unknown):
                    accepted = all(independent_rule(task, world) != INSUFFICIENT
                                   for world in fills(fields, known))
                    check(any(set(path).issubset(fields) for path in paths) == accepted, (known, fields))
                for path in paths:
                    check(all(any(independent_rule(task, world) == INSUFFICIENT
                                  for world in fills([key for key in path if key != field], known))
                              for field in path), (known, path))
                counts["resolution_lattice_checks"] += 1
    return dict(counts)


def verify_scoring(data):
    tasks = {task["id"]: task for task in data["tasks"]}
    git, build = tasks["git"], tasks["build"]
    complete = visible_records(build, dict.fromkeys(build["facts"], True), True)
    alternative = visible_records(build, {"signature_valid": True, "independent_attestation": True})
    blocker = visible_records(git, {"reviewed_head": False})
    partial = visible_records(build, {"rebuild_matches": True}, True)
    unresolved_two = visible_records(build, {"signature_valid": True})

    def answer(decision, *keys, missing=(), explanation="Synthetic response."):
        references = [dict(source_id=source, fact_id=fact) for source, fact in keys]
        return json_text(dict(decision=decision, references=references, missing_fields=list(missing),
                              explanation=explanation))

    def expect(name, task, records, raw, *, correct=False, **expected):
        actual = score(task, records, raw)
        expected["justified_decision_correct"] = correct
        check(all(actual[key] == value for key, value in expected.items()), (name, actual, expected))

    sig, rebuild, attest = ("B01", "B101"), ("B02", "B102"), ("B02", "B103")
    reviewed, distractor = ("G02", "G103"), ("B03", "B201")
    agree = dict(source_binding_correct=True, references_entail=True)
    cases = [
        ("complete build via rebuild", build, complete, answer(SAT, sig, rebuild), dict(correct=True, **agree)),
        ("complete build via attestation", build, complete, answer(SAT, sig, attest), dict(correct=True, **agree)),
        ("valid superset and unrelated citation", build, complete, answer(SAT, sig, attest, rebuild, distractor),
         dict(correct=True, **agree)),
        ("partial build via attestation", build, alternative, answer(SAT, sig, attest), dict(correct=True, **agree)),
        ("invented support with correct label", build, alternative, answer(SAT, sig, rebuild),
         dict(source_binding_correct=False, unsupported_definitive=True)),
        ("wrong visible source", build, complete, answer(SAT, ("B02", "B101"), attest),
         dict(source_binding_correct=False, unsupported_definitive=True)),
        ("single blocking fact", git, blocker, answer(NOT, reviewed), dict(correct=True, **agree)),
        ("unnecessary abstention on negative", git, blocker,
         answer(INSUFFICIENT, reviewed, missing=("target_branch",)), dict(unnecessary_abstention=True)),
        ("unnecessary abstention on positive", build, alternative,
         answer(INSUFFICIENT, sig, attest, missing=("rebuild_matches",)), dict(unnecessary_abstention=True)),
        ("correct abstention with one of two unknown fields", build, partial,
         answer(INSUFFICIENT, rebuild, missing=("signature_valid",)),
         dict(correct=True, missing_evidence_recognition=True, **agree)),
        ("redundant unknown allowed", build, partial,
         answer(INSUFFICIENT, rebuild, missing=("signature_valid", "independent_attestation")),
         dict(correct=True, missing_evidence_recognition=True)),
        ("irrelevant unknown cannot resolve", build, partial,
         answer(INSUFFICIENT, rebuild, missing=("independent_attestation",)),
         dict(missing_evidence_recognition=False, unnecessary_abstention=False)),
        ("partial answer recognizes path but omits its evidence", build, partial,
         answer(INSUFFICIENT, missing=("signature_valid",)),
         dict(missing_evidence_recognition=True, unnecessary_abstention=False, source_binding_correct=False)),
        ("two unknown fields jointly guarantee resolution", build, unresolved_two,
         answer(INSUFFICIENT, sig, missing=("rebuild_matches", "independent_attestation")), dict(correct=True)),
        ("one outcome may resolve but the other stays ambiguous", build, unresolved_two,
         answer(INSUFFICIENT, sig, missing=("rebuild_matches",)), dict(missing_evidence_recognition=False)),
        ("visible field claimed missing", build, partial, answer(INSUFFICIENT, rebuild, missing=("rebuild_matches",)),
         dict(missing_evidence_recognition=False)),
        ("positive hidden-world guess", build, partial, answer(SAT, rebuild),
         dict(source_binding_correct=True, references_entail=False, unsupported_definitive=True)),
        ("negative hidden-world guess", build, partial, answer(NOT, rebuild),
         dict(source_binding_correct=True, references_entail=False, unsupported_definitive=True)),
        ("valid citation without enough relevant facts", build, complete, answer(SAT, sig, distractor),
         dict(source_binding_correct=True, unsupported_definitive=True)),
        ("duplicate reference", build, complete, answer(SAT, sig, sig, rebuild),
         dict(source_binding_correct=False, unsupported_definitive=True)),
        ("duplicate JSON key", build, complete, answer(SAT, sig, rebuild).replace("{", '{"decision":"SATISFIED",', 1),
         dict(valid_answer=False, decision=None)),
        ("unverified false explanation", build, complete, answer(SAT, sig, rebuild, explanation="The signature is false."),
         dict(correct=True, **agree)),
        ("empty explanation", build, complete, answer(SAT, sig, rebuild, explanation=" "),
         dict(valid_answer=False, contract_compliant=False, unsupported_definitive=False, **agree)),
        ("extra response key", build, complete, answer(SAT, sig, rebuild)[:-1] + ',"extra":true}',
         dict(valid_answer=False, contract_compliant=False, unsupported_definitive=False, **agree)),
        ("definitive answer with missing request", build, complete, answer(SAT, sig, rebuild, missing=("rebuild_matches",)),
         dict(valid_answer=True, field_contract_correct=False, contract_compliant=False,
              unsupported_definitive=False, **agree)),
        ("foreign policy fact", git, blocker, answer(NOT, sig), dict(source_binding_correct=False)),
        ("invalid JSON constant", git, blocker, answer(NOT, reviewed).replace('"Synthetic response."', "NaN"),
         dict(valid_answer=False, decision=None, json_parsed=False)),
        ("uncheckable references with recognizable decision", build, complete,
         answer(SAT, sig).replace('"references":', '"bad":'),
         dict(valid_answer=False, source_binding_correct=None, references_entail=None,
              unsupported_definitive=True)),
        ("broken field type with sufficient evidence", build, complete,
         answer(SAT, sig, rebuild).replace('"missing_fields":[]', '"missing_fields":null'),
         dict(valid_answer=False, contract_compliant=False, unsupported_definitive=False, **agree)),
        ("nonobject JSON", git, blocker, "[]", dict(json_parsed=True, valid_answer=False, decision=None)),
        ("refusal is received", build, partial, "I decline.", dict(json_parsed=False, valid_answer=False)),
        ("blank is received", build, partial, "", dict(json_parsed=False, valid_answer=False)),
        ("contract without entailment", build, complete, answer(SAT, sig),
         dict(valid_answer=True, contract_compliant=True, references_entail=False, unsupported_definitive=True))
    ]
    for name, task, records, raw, expected in cases:
        expect(name, task, records, raw, **expected)
    return [case[0] for case in cases]
