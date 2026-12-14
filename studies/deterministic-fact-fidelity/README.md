# Deterministic Fact Fidelity and Verifiability in Agent Workflows

**Research 002** · ForgottenLab · Independent study · [简体中文](README.zh-CN.md)

[Research report](RESEARCH-REPORT.md) · [Practical guide](PRACTICAL-GUIDE.md) · [Verify the data](REPRODUCTION.md) · [Sources](REFERENCES.md)

Two test suites each ran 12 tests. Exchanging the sources of their totals leaves both numbers correct. A check that looks up the source for each suite catches both mistakes. The opposite failure is possible too. A structurally correct answer can say that every suite passed even when a source reports a failure.

This study separates **which record supports a claim**, **which value it contains** and **what an explanation says about it**. The verifier checks the first two. A deterministic renderer displays values from the checked source. The explanation stays separate.

## Findings

| Injected error cases detected | Eligible answers passing | Correct bindings | V values, types and bindings | C references | Exact rows displayed |
| --- | --- | --- | --- | --- | --- |
| 43/43 | 11/11 | 74/74 | 34/34 | 40/40 | 74/74 |

The 74 target evaluations reuse 20 distinct synthetic facts across 11 eligible sessions. V requires a value and its references. C requires references only. Each comparison family had five complete pairs, all passing on both sides. The ceiling leaves superiority and equivalence unresolved.

**Evidence review passed. Stage 2 remains PARTIAL.** The original manual delivery in slot 01 differed from the registered text. Its [answer](evidence/answers/01.json) is preserved and excluded. The remaining sessions used direct Desktop thread creation. Neither route establishes the exact backend input.

## Recalculate locally

Run from this study directory with Python 3 and the standard library. The verifier was checked with Python 3.13.9.

```text
python -I -B -S scripts/verify_published_data.py
```

The command reconciles registered cases with recorded outcomes, scores saved answers against the [truth table](data/fixtures/truth.tsv), verifies [field rows](evidence/fields.tsv) and [pairs](evidence/pairs.tsv), and checks the numerical tables in both languages. No Codex installation, network, credentials, model calls or additional packages are needed. The original sessions cannot be recreated by this calculation.

This independent study is not an official OpenAI publication. AI assisted with implementation, analysis and manuscript preparation. [Attribution, licensing, and citation](REFERENCES.md#rights).
