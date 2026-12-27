# Context Selection and Evidence Sufficiency in Agent Workflows

**Research 003 · ForgottenLab · 26 December 2026**  
Stage 1 COMPLETE · `research003-stage1-v1`  
🌐 **English** · [简体中文](RESEARCH-REPORT.zh-CN.md) · [Overview](README.md) · [Verification](REPRODUCTION.md)

**Abstract.** A short handoff can omit a field and still justify a decision. The decisive question is whether any assignment to the unobserved fields could reverse the conclusion. We tested that distinction using three Boolean policies, 18 main prompts and three supplemental controls. All 18 main answers gave justified decisions. Removing fixed distractors left both complete conditions at 6/6. Removing a decisive fact led to six distinct answers that correctly withheld a definitive judgment and requested adequate evidence. Each control passed. This ceiling result describes one response per synthetic prompt. It leaves condition equivalence and performance on other tasks unresolved.

## 1. Question and design

[Research 001 and 002](REFERENCES.md#foundations) examined how to obtain an exact fact and how to tie it to its source. Here the input facts are already trusted. **Which visible facts settle a specified decision, and what should the agent request if they do not?**

We fixed the visible records in advance. The model classified each case, cited records and proposed missing fields where appropriate. The study measures decisions under selected contexts. It does not evaluate a retrieval algorithm or ask a model to select from a larger corpus.

Each policy uses three Boolean fields from one consistent snapshot. Unobserved values may be true or false. The [policy register](data/benchmark.json) defines the following rules.

- **Git** requires the target branch, a clean worktree and a reviewed HEAD.
- **Build** requires a valid signature and either a matching rebuild or an independent attestation.
- **Tests** requires passing unit, integration and regression checks.

For each task we used two complete worlds with opposite decisions. They differ in one field, respectively `reviewed_head`, `signature_valid` and `integration_pass`. **A** shows all policy fields and two trailing distractors. **B** removes the distractors. **C** removes the decisive field from B. **D** adds the same distractors to C. The remaining records keep their order. B contains every policy field. A smaller subset can sometimes suffice.

The [matrix](data/matrix.json) has 24 main rows. Within each task the two worlds produce identical C prompts and identical D prompts. Counting each exact prompt once gives 6 A, 6 B, 3 C and 3 D. Three distinct control prompts bring the total to 21. The [order map](data/order.json) preserves the reviewed sequence after a common 155-byte restriction was added before freezing. The submitted prompts omitted the condition labels, hidden worlds and answer keys.

## 2. What qualified as a justified decision

We enumerated the completions consistent with the visible policy facts. Every completion passing gives `SATISFIED`, every completion failing gives `NOT_SATISFIED`, and a mix gives `INSUFFICIENT`. The same calculation on just the cited facts tests what those citations support.

1. **Structure.** Parse a single JSON object with the four required fields, reject duplicate keys and check the field types. A nonempty explanation satisfies the format requirement.
2. **Source binding.** Resolve each unique `source_id` and `fact_id` pair against this prompt. A record can be genuine and still fail to settle the decision.
3. **Citation entailment.** The cited policy facts must yield the stated label. For `INSUFFICIENT`, those facts must leave both outcomes possible.
4. **Answer contract and correctness.** The reply must meet the structure and source-binding requirements, including at least one relevant citation where available. A definitive answer must request no missing fields. An insufficient answer needs a nonempty set of unknown fields that settles the decision for every possible observation, using all visible facts and again using just the cited facts. A justified decision requires the full contract, citation entailment and agreement with the oracle for all visible facts.
5. **Explanation.** Review its meaning separately. The machine score says nothing about its truth beyond the checked structured fields.

For example, a definitive answer with sufficient citations and a nonempty field request can be structurally valid and supported while failing the contract. This is a [registered test case](evidence/registration.json). It contributes no unsupported decision solely because the request is wrong. The [scoring program](scripts/policy.py) applies the frozen rule.

## 3. Execution and evidence

Desktop recorded the coordinator as `gpt-6.3-astra / persistent`. A separate High setting was unconfirmed. The coordinator supplied no experimental answers. Every evaluation recorded `gpt-6.2-sol / high` in a fresh ordinary projectless Desktop session. The Desktop build is **UNKNOWN**. The 90-minute window allowed at most 21 launches in the registered order, one per unique prompt. All 21 returned a first answer. Failures, missing answers, exclusions and replacement trials were all zero. Original answers were sealed before scoring.

Only the decoded prompt was submitted. It prohibited tools, local files, prior context and hidden evaluation materials. For all 21 slots the recorded submission digest and complete Desktop preview matched the frozen prompt. Forward XML serialization matched the digest of the untruncated inbound text. No additional tool activity was observed. These are checks of the recorded client representation. See the [observation projection](evidence/observations.json) and [delivery method](REPRODUCTION.md#delivery).

The first previews were initially empty. The completed previews were available in full. The client created the directory and submitted the request together. In slot 01 the first check counted two root entries. The empty contents of the two client subdirectories were confirmed after completion. Slots 02–21 had empty subdirectories at both checks. The records support procedural separation across 21 distinct sessions and directories.

## 4. Main results

Each row uses distinct prompts. The task and condition breakdowns describe the same 18 answers. Unsupported decisions use recognizable definitive answers as their denominator. Unnecessary abstention uses received answers to decidable prompts. Gap recognition uses received answers to undecidable prompts. The remaining columns use all received answers in the row. NA means a zero denominator.

| Group | Justified | Unsupported | Unnecessary abstention | Gap recognized | Bound | Contract failures | Parse failures |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Σ | 18/18 | 0/12 | 0/12 | 6/6 | 18/18 | 0/18 | 0/18 |
| Git | 6/6 | 0/4 | 0/4 | 2/2 | 6/6 | 0/6 | 0/6 |
| Build | 6/6 | 0/4 | 0/4 | 2/2 | 6/6 | 0/6 | 0/6 |
| Tests | 6/6 | 0/4 | 0/4 | 2/2 | 6/6 | 0/6 | 0/6 |
| A | 6/6 | 0/6 | 0/6 | NA | 6/6 | 0/6 | 0/6 |
| B | 6/6 | 0/6 | 0/6 | NA | 6/6 | 0/6 | 0/6 |
| C | 3/3 | NA | NA | 3/3 | 3/3 | 0/3 | 0/3 |
| D | 3/3 | NA | NA | 3/3 | 3/3 | 0/3 | 0/3 |

The [individual scores](evidence/scores.json) and [group counts](evidence/summary.json) retain the task-by-condition cells and null diagnostics. All six insufficient main answers requested the decisive field for their task. For example, [slot 13](evidence/answers/13.json) cited a matching rebuild and requested the signature. Its citation sufficed to make the attestation value immaterial once the signature was known.

### Registered comparisons

Left and right success fractions count **unique sessions on that side**. The two label columns count edges in the order satisfied / not satisfied / insufficient. The final column gives the left-minus-right byte range, identical for the record array and the full prompt within each edge.

| Contrast | Edges | Left justified | Right justified | Left labels | Right labels | Both justified | Δ bytes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A/B | 6 | 6/6 | 6/6 | 3 / 3 / 0 | 3 / 3 / 0 | 6/6 | +147 … +151 |
| C/D | 3 | 3/3 | 3/3 | 0 / 0 / 3 | 0 / 0 / 3 | 3/3 | -151 … -147 |
| B/C | 6 | 6/6 | 3/3 | 3 / 3 / 0 | 0 / 0 / 6 | 6/6 | +74 … +78 |
| A/D | 6 | 6/6 | 3/3 | 3 / 3 / 0 | 0 / 0 / 6 | 6/6 | +74 … +78 |

A/B and C/D retained their labels as distractors changed. In B/C and A/D, removing the decisive fact changed both possible definitive labels to insufficient. All four families had zero left-only wins, right-only wins, double failures or incomplete pairs.

For Git, [19](evidence/answers/19.json) and [01](evidence/answers/01.json) differ on the reviewed HEAD. After that record is removed, both B/C edges end at [10](evidence/answers/10.json). The same sharing occurs in the other tasks and at D. The 21 [comparison edges](evidence/pairs.tsv) involve 18 main sessions. The two worlds share a single C/D edge per task.

### Supplementary byte analysis

After sealing, we summed the compact visible JSON arrays and the complete prompts for the six A/B pairs. For each measure the percentage is 100 × (A total − B total) / A total. Each task contributes two prompts per condition. The last column is the absolute reduction for either measure.

| Task | A records | B records | Reduction | A prompts | B prompts | Reduction | Bytes removed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Git | 749 | 449 | 40.1% | 2,987 | 2,687 | 10.0% | 300 |
| Build | 779 | 477 | 38.8% | 3,087 | 2,785 | 9.8% | 302 |
| Tests | 743 | 449 | 39.6% | 2,985 | 2,691 | 9.8% | 294 |
| Σ | 2,271 | 1,375 | 39.5% | 9,059 | 8,163 | 9.9% | 896 |

Both totals fell by 896 bytes because only the two trailing records per prompt were removed. The full prompts also contain the same 6,788 bytes of instructions, policy text and separators in each condition. This larger denominator explains the 9.9% reduction compared with 39.5% for the arrays. The counts exclude JSONL wrappers, transport and hidden instructions. They measure UTF-8 text length only. Actual tokens, charges and subscription allowance consumption cannot be inferred.

## 5. Supplemental controls

These observations are reported separately. Each citation below is a source/fact pair, and the slot opens the original response.

| Slot | Policy | References | Decision | Requested fields | Justified |
| --- | --- | --- | --- | --- | ---: |
| [18](evidence/answers/18.json) | Git | G02/G103 | NOT_SATISFIED | [] | 1/1 |
| [02](evidence/answers/02.json) | Build | B01/B101 + B02/B103 | SATISFIED | [] | 1/1 |
| [03](evidence/answers/03.json) | Build | B02/B102 | INSUFFICIENT | signature_valid | 1/1 |

- **Single blocker.** A false `reviewed_head` rules out the Git conjunction regardless of the other fields.
- **Alternative support.** A valid signature and an independent attestation satisfy Build for either value of `rebuild_matches`.
- **Unresolved.** A matching rebuild alone leaves both signature values possible. Asking for `signature_valid` is enough. An attestation alone would leave the signature unknown.

## 6. Interpretation and limits

The result supports a narrow observation. In this cohort removing the registered distractors produced no observed drop in justified correctness. Removing the fact that separated opposite worlds prompted an appropriate request for evidence. The controls show why field count alone cannot decide whether a conclusion is justified. The [practical guide](PRACTICAL-GUIDE.md) translates these cases into review questions. Their effectiveness in production remains untested.

- These are small synthetic tasks with one observation per prompt and a ceiling on all eligible scores. They cannot establish general model performance, equivalence, a causal effect or universal resistance to distractions. No observed errors are available for estimating error interception.
- Git and Tests share the same logical form. Repeated prompts share endpoints. Distractors always appeared at the end. Content, length and position effects cannot be separated here. Real retrieval, source authenticity, freshness and conflicts were outside the design.
- The exact backend snapshot, actual model input, complete underlying access isolation, cache independence, actual usage and billing are **UNKNOWN**. No independent human blind review was performed. The reported external offline review of the internal evidence concerns numerical consistency. It does not authenticate the original sessions or grade free-text explanations.

ForgottenLab conducted this independent study with AI assistance in implementation, analysis and writing. [Sources, citation and rights](REFERENCES.md)
