# Sources and disclosure · 来源与披露

🌐 [English overview](README.md) · [中文入口](README.zh-CN.md) · [English report](RESEARCH-REPORT.md) · [中文报告](RESEARCH-REPORT.zh-CN.md)

## Foundations

The following citations identify the exact documents consulted in the ForgottenLab archive `forgottenlab/codex-engineering-research`. The cited files are pinned to Git revisions. Local numerical verification uses only the files in this study.

下列引文按 Git 提交和路径标识本次查阅的 ForgottenLab 归档文献。本地复算只使用本研究目录中的文件。

1. **ForgottenLab. *Deterministic Local Execution and LLM Collaboration in Codex*.** Revision `67d1af51769ba92c3bfc68e3fe3f9bd4797d99e2`, [`studies/deterministic-local-execution/RESEARCH-REPORT.md`](https://github.com/forgottenlab/codex-engineering-research/blob/67d1af51769ba92c3bfc68e3fe3f9bd4797d99e2/studies/deterministic-local-execution/RESEARCH-REPORT.md), sections 2 and 7. Case A-02 records a correct tool result and a different identifier in the answer. Its A/B labels describe who prepared the evidence.  
   **Research 001《Codex 中的确定性本地执行与大语言模型协作》**，同一修订的 [`studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md`](https://github.com/forgottenlab/codex-engineering-research/blob/67d1af51769ba92c3bfc68e3fe3f9bd4797d99e2/studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md) 第 2、7 节。A-02 记录了正确的工具结果和不同的终答标识。其 A/B 区分谁准备证据。
2. **ForgottenLab. *Deterministic Fact Fidelity and Verifiability in Agent Workflows*.** Revision `c6766cd17850137362d2d6096fc1e548f3d344a8`, [`studies/deterministic-fact-fidelity/RESEARCH-REPORT.md`](https://github.com/forgottenlab/codex-engineering-research/blob/c6766cd17850137362d2d6096fc1e548f3d344a8/studies/deterministic-fact-fidelity/RESEARCH-REPORT.md), “Injected errors” and “Model answers”, and [`studies/deterministic-fact-fidelity/REPRODUCTION.md`](https://github.com/forgottenlab/codex-engineering-research/blob/c6766cd17850137362d2d6096fc1e548f3d344a8/studies/deterministic-fact-fidelity/REPRODUCTION.md), “Delivery”. These establish the source-binding precedent, the unverified-prose example and the later direct-delivery procedure. Stage 2 remained PARTIAL. A/B distinguishes text and JSON.  
   **Research 002《智能体工作流中的确定性事实保真与可验证性》**，同一修订的 [`studies/deterministic-fact-fidelity/RESEARCH-REPORT.zh-CN.md`](https://github.com/forgottenlab/codex-engineering-research/blob/c6766cd17850137362d2d6096fc1e548f3d344a8/studies/deterministic-fact-fidelity/RESEARCH-REPORT.zh-CN.md) 与 [`studies/deterministic-fact-fidelity/REPRODUCTION.zh-CN.md`](https://github.com/forgottenlab/codex-engineering-research/blob/c6766cd17850137362d2d6096fc1e548f3d344a8/studies/deterministic-fact-fidelity/REPRODUCTION.zh-CN.md)。沿用的依据是来源绑定、未校验解释的边界例和后期直接投递核验方式。Stage 2 仍为 PARTIAL。其 A/B 区分文本与 JSON 表示。

The cited Research 002 files are byte-identical to the versions consulted at `87ebd619e63782a3c805eaf07afd7164a91b18bf`.

Research 003 compares complete evidence with and without registered distractors in A/B. Each study has its own cases, units and outcomes. No historical observations enter this study's denominators.

上述 Research 002 文件与当时查阅的 `87ebd619e63782a3c805eaf07afd7164a91b18bf` 版本逐字节一致。

Research 003 的 A/B 比较完整证据中有无登记干扰项。三项研究的案例、统计单位和结果各自独立核算。前两项的观测不进入本研究分母。

## Evidence

| Claim / 主张 | Primary material / 直接依据 |
| --- | --- |
| Frozen rules and truth / 冻结规则与真值 | [Protocol projection](PROTOCOL.md) · [Policies](data/benchmark.json) · [Matrix](data/matrix.json) · [Registration](evidence/registration.json) |
| Prompt selection and delivery / 题面选择与投递 | [Order](data/order.json) · [Prompts](data/prompts.jsonl) · [Observation projection](evidence/observations.json) |
| Decisions and dependencies / 判断与依赖 | [Original answers](evidence/answers/) · [Scores](evidence/scores.json) · [Summary](evidence/summary.json) · [Pairs](evidence/pairs.tsv) |
| Calculation and tests / 计算与测试 | [Policy and cases](scripts/policy.py) · [Aggregation](scripts/analysis.py) · [Read-only verifier](scripts/verify_published_data.py) · [SHA-256 manifest](SHA256SUMS) |

The supplemental byte totals were calculated after sealing. They change no score, eligibility decision or treatment. The maintainer reported the external offline cross-check against the sealed evidence. The archive publishes the original model answers and the reviewed evidence projections. [Verification scope](REPRODUCTION.md)

字节合计为封存后补充统计，未改变任何评分、纳入决定或处理条件。维护者提供了对照封存证据的外部离线复核结论。本目录公开模型原答和经审阅的证据投影。[核验范围](REPRODUCTION.zh-CN.md)

## Rights

ForgottenLab is the public research attribution. [CC BY 4.0](../../LICENSES/CC-BY-4.0.txt) covers original research prose and the licensable original data in this study's `data/` and `evidence/` directories. [MIT](../../LICENSES/MIT.txt) covers the three original Python programs in `scripts/`. The maintainer approved public disclosure of all 21 model-generated answers in [`evidence/answers/`](evidence/answers/) as research evidence. These answers fall outside both grants. Third-party rights and applicable model provider terms continue to apply. [Archive licensing scope](../../LICENSE)

公开研究署名采用 ForgottenLab。原创研究文稿和本研究 `data/` 与 `evidence/` 目录中有权许可的原创数据采用 [CC BY 4.0](../../LICENSES/CC-BY-4.0.txt)。`scripts/` 里的三个原创 Python 程序采用 [MIT](../../LICENSES/MIT.txt)。维护者已批准将 [`evidence/answers/`](evidence/answers/) 中的全部 21 份模型生成答复作为研究证据公开披露。这些答复排除在两项授权之外。第三方权利和模型提供方的适用条款仍然有效。[归档许可范围](../../LICENSE)

Suggested citation · 建议引文

ForgottenLab. *Context Selection and Evidence Sufficiency in Agent Workflows*. Research 003, Stage 1, `research003-stage1-v1`, 26 December 2026. [English report](RESEARCH-REPORT.md) · [中文报告](RESEARCH-REPORT.zh-CN.md)

AI assisted with programming, analysis and writing. The independent research has no official OpenAI publication status. AI 辅助了程序实现、分析和写作。本研究独立开展，并非 OpenAI 官方出版物。
