<h1 align="center">Context Selection and Evidence Sufficiency in Agent Workflows</h1>

<p align="center">Which facts can an agent omit and still justify an engineering decision?</p>

<p align="center">🌐 <strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center"><a href="RESEARCH-REPORT.md">Report</a> · <a href="PRACTICAL-GUIDE.md">Practical guide</a> · <a href="REPRODUCTION.md">Verify the data</a> · <a href="REFERENCES.md">Sources and rights</a></p>

**Research 003 · ForgottenLab**  
Stage 1 is complete. This independent study uses three synthetic policies.

A build can meet a policy even when nobody has checked its rebuild. In [answer 02](evidence/answers/02.json), a valid signature and an independent attestation already settled the decision. In [answer 03](evidence/answers/03.json), a matching rebuild left one question open. Was the signature valid?

## Findings

The first three columns count exact client deliveries, justified main decisions and valid requests for missing evidence. A and B are subsets of the main matrix. The last three columns are separate controls.

| Strict delivery | Main | Gap recognized | A | B | Blocker | Alternative | Unresolved |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 21/21 | 18/18 | 6/6 | 6/6 | 6/6 | 1/1 | 1/1 | 1/1 |

Removing two registered distractors per complete prompt reduced the six record arrays by **39.5%** in total and the six full prompts by **9.9%**. Both conditions reached the score ceiling. These are supplementary UTF-8 byte counts. Token use, billing and subscription consumption remain unknown. The small sample cannot establish equivalent performance or general robustness.

Removing a decisive fact changed each main decision to `INSUFFICIENT`. The six distinct responses to incomplete main prompts identified the field needed to resolve each case. Several comparisons reuse each response. [Evidence and limitations](RESEARCH-REPORT.md)

## Verify locally

From this study directory, run the read-only verifier with a local Python interpreter and its standard library.

```text
python -I -B -S -X utf8 scripts/verify_published_data.py
```

It checks the [manifest](SHA256SUMS), [frozen design](data/matrix.json), [saved answers](evidence/answers/), [scores](evidence/scores.json), [comparisons](evidence/pairs.tsv) and numerical tables. No Codex installation, account, network connection or model request is needed. The [verification notes](REPRODUCTION.md) distinguish file checks from evidence about client sessions.

AI assisted with implementation, analysis and writing. This study has no official OpenAI publication status. All 21 original model answers are disclosed as research evidence and are outside the CC BY 4.0 and MIT grants. [Attribution and disclosure](REFERENCES.md#rights)
