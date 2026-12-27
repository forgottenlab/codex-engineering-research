# Reviewing an engineering handoff for sufficient evidence

🌐 **English** · [简体中文](PRACTICAL-GUIDE.zh-CN.md) · [Overview](README.md) · [Research report](RESEARCH-REPORT.md)

**What observation could still reverse this decision?** Ask that question before requesting a longer log or discarding a record. The examples below use the [synthetic policies](data/benchmark.json). The review procedure is an engineering recommendation. This study measured answers to fixed prompts, with no production action or deployment authority.

## Start with the decision

Write down the exact policy and version, the snapshot it applies to and the allowed outcomes. Confirm that the source is authoritative, current and consistent before treating a missing value as the only uncertainty. The study assumed these prerequisites. A real handoff may fail them.

Consider `build@1.0.0`. For this policy alone, the artifact qualifies if its signature is valid and at least one of two checks succeeds. The checks are a matching rebuild and an independent attestation. Absence of a record leaves its value unknown.

### When a missing field can be left out

Open [answer 02](evidence/answers/02.json) and line 2 of the [frozen prompts](data/prompts.jsonl). Resolve the references inside that prompt.

| Source / fact | Field | Observed |
| --- | --- | --- |
| B01 / B101 | signature_valid | true |
| B02 / B103 | independent_attestation | true |

Try both values of the omitted `rebuild_matches`. In either case the signature and attestation suffice. A request for the rebuild result would add detail without changing this decision.

A single negative fact can also settle a case. In [answer 18](evidence/answers/18.json), `G02/G103` establishes `reviewed_head=false`. The Git policy needs all three conditions. Even favorable values for the other two cannot make it pass.

### When one targeted request is enough

In [answer 03](evidence/answers/03.json), the only visible fact is `B02/B102`, a matching rebuild. A valid signature would make the policy pass. An invalid signature would make it fail. These two possibilities justify withholding a definitive conclusion.

Asking for the attestation would still leave the signature unknown for **either** attestation value. Asking for `signature_valid` resolves both cases because the rebuild has already matched. The actual answer cites that match. A reviewer can therefore check the plan using only the cited record.

## Test the handoff in layers

| Review question | How to check it |
| --- | --- |
| Is the response usable? | Parse the original once. Keep parse, key, type and field-request errors separate. |
| Is the citation local to this snapshot? | Look up each source/fact pair in the exact prompt. The same pair can carry different values in two worlds. |
| Do the citations support the label? | Consider only cited facts. Look for another compatible completion that reverses a definitive conclusion. |
| Would the request resolve the uncertainty? | For every possible result of the request, check whether both outcomes could still occur. Repeat using just the cited facts. |
| Is the answer justified overall? | Check the full visible record, citation support and contract together. A correct label alone is insufficient. |
| Is the explanation accurate? | Check each prose claim against the source. The automated score checks only that an explanation is present and nonblank. |

A concrete citation trap is visible in [19](evidence/answers/19.json) and [01](evidence/answers/01.json). Both cite `G02/G103`. In the first prompt the reviewed HEAD is confirmed. In the second it is false. Resolve the pair against the prompt digest and the relevant policy version before comparing answers. The [order map](data/order.json) connects slot numbers to digests.

## Decide what to keep

For a repeatable handoff, preserve the full local source, keep the policy version beside the selected evidence and note which omitted fact could reverse the decision. Remove a record only after checking its relevance under that policy. If an omitted fact could change the outcome, request evidence or leave the decision open. Keep narrative recommendations separate from observations and authorization.

In the study, dropping the two registered trailing distractors reduced the six full prompts by 896 UTF-8 bytes. Dropping one relevant record instead made the corresponding cases undecidable. Neither observation supplies a safe universal text budget. [Review the paired results](evidence/pairs.tsv) or [verify the saved data](REPRODUCTION.md).
