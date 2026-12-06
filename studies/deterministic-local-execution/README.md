# Deterministic local execution and LLM collaboration in Codex

[简体中文](README.zh-CN.md)

This independent exploratory engineering study asks how people, deterministic programs and language models can share work in Codex. Known operations can leave exact, verifiable records. People choose the operation and what to share. A model can interpret selected evidence or explore a question whose next step is still unknown.

```mermaid
flowchart LR
    U["User chooses operation"] --> P["Program runs and validates"]
    P --> R["Exact local result"]
    R --> D{"User needs analysis?"}
    D -->|No| L["Finish locally"]
    D -->|Yes| M["Preview and share selected facts with model"]
```

- **Preserve exact facts.** A-02 returned the wrong commit ID in its answer even though its tool returned the correct ID. A-03 recovered from a rejected file read by switching to `Get-Content` under the same permissions. [Model evidence](evidence/model-observations.json)
- **Reuse native mechanisms and existing programs.** Use Direct Shell for a known local command, CLI `!` when a result belongs in the Codex interaction, and a Desktop Action for a recurring fixed task on a verified build. Hooks suit lifecycle events. A user may still need help finding the invocation control. [Practical guide](PRACTICAL-GUIDE.md)
- **Read token totals alongside caching.** The table compares completed turns in one synthetic task. The study observed only one completed B turn. Its complete total was 63.9–75.8% lower than the three completed A turns, and it used **4,732 more uncached input tokens than A-03**. [Model usage](data/model-usage.json)

| Completed turn | Complete tokens | Uncached input tokens |
| --- | ---: | ---: |
| A-01 | 87,141 | 43,637 |
| A-02 | 95,424 | 23,291 |
| A-03 | 129,984 | 18,055 |
| B-final-01 | 31,436 | 22,787 |

Run from this directory with Python 3 to recalculate the published token, score and timing results and check key numbers in both reports.

```text
python scripts/verify_published_data.py
```

The verifier checks the published projections. The original research archive is private. [Reproduction and verification scope](REPRODUCTION.md)

| Read next | Available material |
| --- | --- |
| Research reports | [English](RESEARCH-REPORT.md) · [简体中文](RESEARCH-REPORT.zh-CN.md) |
| Practical guides | [English](PRACTICAL-GUIDE.md) · [简体中文](PRACTICAL-GUIDE.zh-CN.md) |
| Capability matrix | [English](CAPABILITY-MATRIX.md) · [简体中文](CAPABILITY-MATRIX.zh-CN.md) |
| Reproduction | [English](REPRODUCTION.md) · [简体中文](REPRODUCTION.zh-CN.md) |
| Evidence and data | [Qualitative projections](evidence/README.md) · [Data dictionary](data/README.md) · [References](REFERENCES.md) |
| Scope and revisions | [Limitations](LIMITATIONS.md) · [Revision changelog](CHANGELOG.md) |
