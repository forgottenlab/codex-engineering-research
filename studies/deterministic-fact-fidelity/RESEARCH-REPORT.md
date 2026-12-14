# Deterministic Fact Fidelity and Verifiability in Agent Workflows

**Research 002 · Final report** · ForgottenLab · 14 December 2026 · [简体中文](RESEARCH-REPORT.zh-CN.md) · [Overview](README.md)

A model can copy a value correctly and still attribute it to the wrong record. It can also return a fully correct set of fields beside a false explanation. We tested those failure modes with synthetic cases, then evaluated saved answers from a small controlled pilot. The validator detected all 43 registered error cases. All 11 eligible model answers passed. These results support checking source attribution explicitly and keeping explanatory claims visible for separate review.

**Independent evidence review passed. Execution remains PARTIAL.** Slot 01 was excluded under its original delivery rule. The primary matrix has one missing cell. The review decision concerns the evidence and its reconciliation. It cannot restore that observation.

[Design](#design) · [Injected errors](#injected-errors) · [Model answers](#model-answers) · [Comparisons](#comparisons) · [Engineering implications](#engineering-implications) · [Limits](#limits)

## Design

[Research 001](REFERENCES.md#research-001) documented a full commit identifier in a tool result and a different identifier in the final answer to case A-02. That observation motivated an exact comparison. Research 002 uses new synthetic sources and a fixed evidence-selection task. The earlier study’s A/B labels described different workflows. Here they describe only the representation of the same evidence.

A target is a **fixture, entity and field**. A source identifier names a record and a fact identifier names the field within its evidence. For a binding to count, the target must occur exactly once, its fact identifier must be unique in the answer, and both identifiers must match the [controlled table](data/fixtures/truth.tsv).

| Fixture | Distinct targets | Eligible sessions | Target evaluations |
| --- | ---: | ---: | ---: |
| git | 6 | 3 | 18 |
| build | 6 | 4 | 24 |
| tests | 8 | 4 | 32 |
| Σ | 20 | 11 | 74 |

The Git fixture uses similar full identifiers and case-sensitive names. The build fixture uses version suffixes, paths with spaces and exact decimals. The test suites have equal totals and different outcomes. All values are synthetic. The study never had to resolve a real commit or open a named build artifact.

- **A** presents line-oriented text. **B** presents a JSON array. Independent parsers recover the same ordered records, including the source, field type and numeric spelling.
- **V** requests the value as well as the entity, field, source and fact identifiers. **C** requests only those four binding fields. Both contracts require a separate, nonempty explanation describing a verification priority, its basis and a missing piece of evidence.
- **E** validates the sealed answer independently. It checks one JSON object, unique keys, the exact allowed fields and complete target coverage. Counts require integer tokens. Decimals use exact decimal comparison. Strings preserve case, spaces and every decoded character.
- **D** displays source rows in their original order and spelling only after E accepts the entire answer. A contract error suppresses the block. The explanation travels separately as `analysis_unverified`. D and E share one answer and add no model sessions.

## Injected errors

Stage 1 used predeclared synthetic answers. The original harness compared the independent validator’s decision and diagnostic locations against the registry. A rejected case had to expose no facts. Positive cases included reordering and different but numerically equivalent decimal spellings. The boundary case deliberately put a false sentence beside correct fields.

| Case class | Registered | Accepted | Rejected | Diagnostics |
| --- | ---: | ---: | ---: | ---: |
| positive | 11 | 11 | 0 | 0 |
| negative | 43 | 0 | 43 | 48 |
| boundary | 1 | 1 | 0 | 0 |
| Σ | 55 | 12 | 43 | 48 |

| Incorrect | Missing | Unsupported | Ambiguous | Unverifiable |
| ---: | ---: | ---: | ---: | ---: |
| 20 | 8 | 7 | 5 | 8 |

A single case can produce several diagnostics. The 48 diagnostics came from 43 rejected cases. They describe injected faults and give no estimate of how often a model would produce them.

**A value-only check would miss this error.** In `equal-total-swap`, both `unit.total` and `integration.total` equal 12. Swapping `S52` and `S95` preserved both values but broke both bindings. E identified the two source positions and withheld D.

**A field check can miss false prose.** In `false-prose` the explanation said “All suites passed.” The integration status was `FAILED`. All structured fields passed, so the explanation remained available but unverified. See the [registered cases](scripts/registered_cases.py) and [observed diagnostics](evidence/validation.tsv).

## Model answers

The planned matrix crossed each fixture with both inputs and both output contracts, one fresh session per cell. The plan fixed the order, capped attempts at 12 and prohibited replacement. An earlier CLI preflight stopped before any observation. The actual pilot used ordinary Codex Desktop sessions with `gpt-6.2-sol`, high reasoning effort and Simplified Chinese instructions. The recorded local Desktop package was `26.1209.5187.0`. The exact serving build remains unknown.

| Attempts | Completed | Parseable | Excluded under original rule | Strict | Known conversion | Other new deviations |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 12 | 12 | 1 | 11 | 0 | 0 |

**Manual delivery, slot 01.** The registered message was 1,454 UTF-8 bytes. The recorded message was 1,469 bytes, with 14 extra backslashes and a final line feed. The original rule required an exact match. The [answer](evidence/answers/01.json) remains available but contributes no formal field, rendering or paired score. The point of transformation is unknown.

**Direct creation, slots 02–12.** Before slot 02 the study froze a strict comparison and a single forward-generated conversion candidate, reported separately. The coordinator submitted only the planned task through Desktop thread creation. It compared the complete recorded preview with the submitted text, then checked its forward XML serialization against the untruncated inbound field. All 11 text comparisons were strict. The incoming creation record was a delivery event. No additional tool activity was visible. Neither the XML check nor an earlier unsent draft probe establishes which text or hidden instructions the backend model received. [Delivery evidence and comparison rules](REPRODUCTION.md#delivery)

### Eligible results

Each fraction uses only applicable targets. A dash marks an operation that the contract did not require. Joint success requires both a correct binding and a type-correct exact value.

| Arm | Whole answers | Bindings | V type | V value | V joint | C reference | D exact rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A/V | 2/2 | 14/14 | 14/14 | 14/14 | 14/14 | — | 14/14 |
| B/V | 3/3 | 20/20 | 20/20 | 20/20 | 20/20 | — | 20/20 |
| A/C | 3/3 | 20/20 | — | — | — | 20/20 | 20/20 |
| B/C | 3/3 | 20/20 | — | — | — | 20/20 | 20/20 |
| Σ | 11/11 | 74/74 | 34/34 | 34/34 | 34/34 | 40/40 | 74/74 |

The [field comparisons](evidence/fields.tsv) include every source and fact identifier. For example, [04](evidence/answers/04.json) and [12](evidence/answers/12.json) preserved both `0.10000000000000001` and `12.3400`. The decimal contract would also accept `12.34` for the latter. D displays `12.3400` from the source regardless of an equivalent answer spelling. [02](evidence/answers/02.json) and [09](evidence/answers/09.json) supplied only references. Their rendered values give no evidence about copying accuracy.

## Comparisons

We paired within fixture and delivery class. A/B holds the output contract fixed. V/C holds the input fixed. A missing side receives no score. The [pair table](evidence/pairs.tsv) identifies the contributing slots and the surviving side of each incomplete pair.

| Contrast | Complete / planned | Both pass | Left only | Right only | Both fail | Incomplete slots |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| A/B | 5/6 | 5 | 0 | 0 | 0 | 01–08 |
| V/C | 5/6 | 5 | 0 | 0 | 0 | 01–10 |

Every complete pair had two passes. The observed difference in whole-answer pass rates was zero in both families. The comparisons reuse sessions. There was one observation per cell at most, and every eligible answer reached the ceiling. The pilot cannot distinguish superiority, equivalence or a small effect hidden by task difficulty.

## Engineering implications

The original fixture files and compact baseline answers show how much text each representation requires. The counts below are UTF-8 bytes. A and B include the fixture’s final LF and exclude the common instructions. The [baseline constructor](scripts/registered_cases.py) uses the same explanation in V and C and no trailing newline. These are synthetic examples, independent of the lengths of the model answers.

| Fixture | A | B | Example V | Example C | V minus C |
| --- | ---: | ---: | ---: | ---: | ---: |
| git | 374 | 719 | 667 | 441 | 226 |
| build | 363 | 710 | 648 | 451 | 197 |
| tests | 338 | 785 | 691 | 593 | 98 |

B took more bytes for each fixture. C omitted the value property and took fewer bytes in each example. Those differences describe representation size alone.

For a handoff, verify the association first. A downstream reader who needs an exact value can retrieve it from the checked record. The accompanying explanation can still prioritize follow-up work. A controlled source can itself be wrong or stale, and reference-only answers require stable reference resolution.

The [versioned capability evidence](REFERENCES.md#native) separates structured tool results, client presentation, output constraints and source verification. A schema can constrain the shape of an answer while leaving open which record a field came from. Historical CLI display behavior cannot establish Desktop input. This study used existing client capabilities and local scripts. Persistent mode coordinated the work. Its effect on quality or performance was not measured. [Practical guide](PRACTICAL-GUIDE.md)

## Limits

The fixtures are small, synthetic and deliberately confusable. Repeated target evaluations share sources. Delivery paths differed, session isolation was observed procedurally, and complete access isolation and cache independence were unverified. The independent human blind review and per-response usage remain **UNKNOWN**. No general model error rate, cost, subscription use or causal improvement in accuracy can be inferred. The eligible set contains no failing model answers from which to measure error interception in use.

[Local numerical verification](REPRODUCTION.md) reconciles the published records. It cannot authenticate private captures or reproduce the model sessions. This independent research has no official OpenAI publication status. AI assisted with implementation, analysis and writing. [Sources and rights](REFERENCES.md).
