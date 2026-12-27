# Frozen protocol and numerical verification

🌐 **English** · [简体中文](REPRODUCTION.zh-CN.md) · [Overview](README.md) · [Report](RESEARCH-REPORT.md)

## Run the check

From this study directory use a local Python interpreter. The publication package was checked on Windows with Python 3.13.9. All input paths are relative to the verifier file. No package installation, account, Codex process, network or model call is needed. Keep the original UTF-8 bytes and line endings.

```text
python -I -B -S -X utf8 scripts/verify_published_data.py
```

The [entry point](scripts/verify_published_data.py) writes to the console only. Success returns 0, reports the registered tests, results, edge counts and A/B totals, then prints `PASS`. Inconsistent data or an incomplete package gives a nonzero exit. The [manifest](SHA256SUMS) covers the study files except itself. Check the ZIP digest against a separate trusted record when available. A bundled digest can establish internal agreement only.

## Registration

The [Chinese protocol projection](PROTOCOL.md) retains the design, scoring definitions and denominators of `research003-stage1-v1`. It replaces private paths and local packaging instructions, omits subscription information and exact times, and identifies the original by digest. The [registration record](evidence/registration.json) gives source hashes and case names. The study used the following frozen procedure.

1. Use the [three synthetic policies](data/benchmark.json) and facts from one consistent snapshot. Unseen Boolean fields may be true or false. Keep both opposite worlds in the [truth matrix](data/matrix.json). Each A prompt contains all three policy fields and two distractors. B omits the distractors. C also omits one decisive field. D restores the distractors to C. Include the single blocker, alternative support and unresolved controls separately.
2. Deduplicate exact UTF-8 prompts across worlds. Preserve the reviewed [order](data/order.json) after adding the same 155-byte restriction to every prompt. The prompt ID is the SHA-256 of the decoded text. Only that text was supplied, without the outer ID, answer keys, previous answers or feedback. The restriction forbids tools, local files, prior context and hidden evaluation material.
3. Use one fresh ordinary Desktop session per unique prompt. Limit launches to 21 within 90 minutes, with a possible submission consuming the slot. No trial runs, replacements, post-answer corrections, adaptive changes or model comparisons. A material delivery or isolation deviation stops evaluation. Seal all original answers before scoring.
4. For each answer check one JSON object containing exactly `decision`, `references`, `missing_fields` and `explanation`. Reject duplicate keys and nonstandard JSON constants. Require unique, nonempty field names and a nonblank explanation. Require exact source/fact objects in the reference array. Bind distinct pairs to the visible records for this prompt only. At least one relevant citation is required when available.
5. Check the label against every compatible completion, first for the visible evidence and separately for the cited policy facts. A definitive judgment requires an empty request. For `INSUFFICIENT`, require a nonempty subset of unknown fields that settles the outcome for all possible values, once with all known facts and again with just the cited facts. A sufficient superset is allowed. Structural validity, binding, entailment, full contract and justified correctness have separate fields. A prose error alone has no semantic machine score.

## Delivery

Each [observation](evidence/observations.json) joins to the [prompt file](data/prompts.jsonl) and the [original answer](evidence/answers/) by the study slot and the prompt digest. Slots 01–21 are ordinal labels. The answer files use the extension `.json` and preserve the exact sealed bytes, including whitespace and the original Chinese or English explanations.

The public projection retains the submitted digest, recorded Desktop text, readback digest and the digest of the inner XML text. Compare the recorded text byte for byte with the frozen prompt. Independently serialize the recorded text forward, escaping `&`, `<` and `>`, and compare its digest with that of the untruncated inbound field. These prompts needed no such escapes. Keep any wrapper separate. The creation event carried the input. There was no additional standalone user message. No trimming, decoding repairs or alternate delivery class applies here.

The first preview in each session was empty. The comparison uses the complete terminal preview. The first nested entry count is null for slot 01 because only two root entries were counted initially. The later check found the client subdirectories empty. Count and uniqueness flags reflect the recorded checks. Private paths, session identifiers, account details and private logs are omitted. A reader can check the projection for internal consistency but cannot reconstruct those identifiers or independently authenticate session isolation.

## Offline calculation

- [Policy code](scripts/policy.py) regenerates the 27 rows and 21 unique prompts, including the inclusion-minimal support sets and resolving field sets. It compares the [policy baseline](data/policy-baseline.json) to the frozen register. Across all 81 partial assignments it checks the oracle, distractor invariance and support sets. There are 25 ambiguous assignments with resolution-set checks. The verifier reruns all 33 scoring cases.
- [Analysis code](scripts/analysis.py) keeps the original scoring denominators, aggregation, contrasts and delivery tests. It reconstructs the reviewed Stage 0 prompt and matrix bytes by reversing only the common prefix, ID and size changes. It checks the two digests and the stored map. This replaces access to the private draft archive. The 21 aggregation and delivery checks include malformed and missing inputs, nulls, empty denominators and the XML boundary.
- The entry point scores each original again, then uses an explicit three-bit truth table for a second check of this observed cohort. A field request resolves ambiguity if no passing and failing compatible worlds yield the same requested values. The program compares [per-prompt scores](evidence/scores.json) and [summaries](evidence/summary.json) byte for byte. It rebuilds the complete comparison output and checks its recorded digest, joins both endpoints again by task and shared world, and verifies the [pair table](evidence/pairs.tsv).
- A/B, C/D, B/C and A/D have 6, 3, 6 and 6 edges. Retain the distinct sessions on each side, then count the outcomes on complete edges separately. Each C or D endpoint in the last two comparisons is reused twice. Byte deltas are left minus right. The supplemental percentages sum UTF-8 bytes of the recorded arrays and whole prompts in A and B separately, divide each decrease by its A total and round once to one decimal place. The program checks every numerical table body in both overviews and both reports.

## Denominators

Each scheduled prompt has one disposition. `NOT_LAUNCHED`, `MISSING` and `EXCLUDED` are distinct from `RECEIVED`. Failure flags can overlap other dispositions. Retain any returned but excluded answer. A received malformed answer, refusal or empty string stays in each applicable received denominator. Missing observations receive no invented score. This cohort had 21 received and zero unlaunched, missing, failed or excluded observations.

- Justified success, source binding and parse, structure and contract failures use all received answers in the group. The failure categories overlap.
- The unsupported rate uses recognizable definitive decisions, including those with unverifiable citations. A purely contractual error leaves adequate evidence intact.
- Unnecessary abstention uses received decidable cases. Missing-evidence recognition uses received insufficient cases and checks the requested set against the complete visible evidence. The cited-facts check also applies to justified success.
- Only true contributes to positive counts. A null diagnostic cannot shrink an applicable denominator. Zero denominators retain counts 0/0 with a null rate, shown as NA.

## Evidential boundary

The maintainer reports that an external ChatGPT review on Linux with Python 3.12.16 passed four offline checks of the internal Stage 1 package with unchanged file digests. The public program has a different file layout and verification scope. The maintainer also reports a subsequent cross-check of the reviewed publication package against the sealed evidence. All 21 answer files, all 21 observation projections and 10 source digests matched. There was no independent human blind assessment. Offline agreement cannot recover the backend snapshot, actual input, complete access isolation, usage or billing. [Sources and disclosure](REFERENCES.md)
