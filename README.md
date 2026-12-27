<h1 align="center">Codex Engineering Research</h1>

<p align="center">An independent archive for empirical engineering research on Codex, deterministic execution, LLM collaboration, and context engineering.</p>

<p align="center">🌐 <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

## Purpose

This archive records how people, local programs, and language models share engineering work. It documents the conditions under which their results were observed. This independent research has no official OpenAI publication status.

## Research principles

- Ground claims in recorded observations and distinguish those observations from interpretation.
- Preserve measured results, software versions, deviations, and blocked cases so comparisons retain their context.
- Publish reviewed evidence with enough provenance and methodology for readers to check what the available data supports.

## Research series synthesis

[Beyond Token Reduction: Toward Verifiable Agent Workflows](synthesis/README.md) · [简体中文](synthesis/README.zh-CN.md)

The synthesis examines how to obtain a traceable execution result, how to verify exact facts and their sources, and when the available evidence justifies a decision. Its engineering recommendations draw on three studies with different designs.

## Studies

| Study | Entry points |
| --- | --- |
| Deterministic local execution and LLM collaboration in Codex | [English](studies/deterministic-local-execution/README.md) · [简体中文](studies/deterministic-local-execution/README.zh-CN.md) |
| Deterministic Fact Fidelity and Verifiability in Agent Workflows | [English](studies/deterministic-fact-fidelity/README.md) · [简体中文](studies/deterministic-fact-fidelity/README.zh-CN.md) |
| Context Selection and Evidence Sufficiency in Agent Workflows | [English](studies/context-sufficiency/README.md) · [简体中文](studies/context-sufficiency/README.zh-CN.md) |

## Verification and evidence boundaries

From the repository root, run each study’s standalone verifier with Python 3. All three use only the standard library and read the study files locally.

```text
python -I -B studies/deterministic-local-execution/scripts/verify_published_data.py
python -I -B -S studies/deterministic-fact-fidelity/scripts/verify_published_data.py
python -I -B -S -X utf8 studies/context-sufficiency/scripts/verify_published_data.py
```

The first study’s verifier checks the consistency of the available usage, scoring, timing, and fixture data and selected numbers in both reports. The original captures and private fixtures are outside the archive. A pass cannot establish the completeness or authenticity of those captures, the actual upstream requests or costs, or the validity of human scoring judgments. The study documents these limits and the permissions and materials required to replay the historical procedures. [Reproduction and verification](studies/deterministic-local-execution/REPRODUCTION.md)

The Research 002 verifier recalculates scores from the published answers and checks source bindings, numerical tables, and pair records. This calculation cannot authenticate private captures, establish actual backend inputs, or recreate model sessions. [Numerical reproduction and verification](studies/deterministic-fact-fidelity/REPRODUCTION.md)

The Research 003 verifier recalculates the frozen scores, pairs and bilingual numerical tables from the published evidence and checks the saved delivery projections. The backend snapshot, actual usage and billing are outside the scope of local verification. [Frozen protocol and numerical verification](studies/context-sufficiency/REPRODUCTION.md)

## Attribution and citation

Public research attribution is **ForgottenLab**. AI assisted with parts of the research analysis, implementation, and manuscript preparation. The report distinguishes model outputs from researcher observations and deterministic checks.

Use [CITATION.cff](CITATION.cff) to cite the archive. For findings from the first study, use its preferred citation and cite the research report. [English report](studies/deterministic-local-execution/RESEARCH-REPORT.md) · [简体中文报告](studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md)

To cite Research 002, use its reference in [CITATION.cff](CITATION.cff) and cite the research report. [English report](studies/deterministic-fact-fidelity/RESEARCH-REPORT.md) · [简体中文报告](studies/deterministic-fact-fidelity/RESEARCH-REPORT.zh-CN.md)

To cite Research 003, use its reference in [CITATION.cff](CITATION.cff) and cite the research report. [English report](studies/context-sufficiency/RESEARCH-REPORT.md) · [简体中文报告](studies/context-sufficiency/RESEARCH-REPORT.zh-CN.md)

## Licensing

The archive uses [CC BY 4.0](LICENSES/CC-BY-4.0.txt) for original research documentation and licensable research data and [MIT](LICENSES/MIT.txt) for the original Python code identified in the licensing scope. The Research 002 and 003 model-generated answers are approved for disclosure as evidence and fall outside these license grants. Third-party material remains subject to its original rights and applicable terms. [Full licensing scope](LICENSE)
