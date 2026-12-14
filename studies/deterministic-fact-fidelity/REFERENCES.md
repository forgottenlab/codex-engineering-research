# References and scope · 参考资料与范围

[English overview](README.md) · [中文摘要](README.zh-CN.md) · [English report](RESEARCH-REPORT.md) · [中文报告](RESEARCH-REPORT.zh-CN.md)

## Research 001

ForgottenLab, *Deterministic Local Execution and LLM Collaboration in Codex*. The links pin the archive revision used in the study. 以下链接固定到本研究查阅的归档版本。

- [Research report](https://github.com/forgottenlab/codex-engineering-research/blob/67d1af51769ba92c3bfc68e3fe3f9bd4797d99e2/studies/deterministic-local-execution/RESEARCH-REPORT.md) · [研究报告](https://github.com/forgottenlab/codex-engineering-research/blob/67d1af51769ba92c3bfc68e3fe3f9bd4797d99e2/studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md) · [A-02 evidence / A-02 证据](https://github.com/forgottenlab/codex-engineering-research/blob/67d1af51769ba92c3bfc68e3fe3f9bd4797d99e2/studies/deterministic-local-execution/evidence/model-observations.json)
- [Research 001 references and evidence register / 参考资料和证据登记表](https://github.com/forgottenlab/codex-engineering-research/blob/67d1af51769ba92c3bfc68e3fe3f9bd4797d99e2/studies/deterministic-local-execution/REFERENCES.md) · [Capability matrix / 能力矩阵](https://github.com/forgottenlab/codex-engineering-research/blob/67d1af51769ba92c3bfc68e3fe3f9bd4797d99e2/studies/deterministic-local-execution/CAPABILITY-MATRIX.md)

The discrepancy between the tool and answer identifiers in A-02 motivated a source-bound check. Research 002 uses its own controlled fixtures. It does not pool the earlier sessions or reuse their A/B treatment definitions.

A-02 的工具结果与终答标识不同，促使本研究检验事实与来源的绑定。Research 002 使用独立的受控夹具，没有合并早期会话或沿用早期 A/B 的处理定义。

## Native

**Native capabilities · 原生能力。** This is a synthesis of the evidence reviewed on 13 December 2026. The versioned sources, historical observations and rolling documentation have different scopes. The public verifier does not fetch them. No new client test or current-version claim is implied.

以下综合沿用 2026 年 12 月 13 日的资料核查。固定版本源码、历史观测与滚动文档各有适用范围。离线验证器无需下载这些资料。本次没有追加客户端测试，也不把历史结论外推到当前版本。

| Source / 来源 | Supported interpretation | 支持的解释 |
| --- | --- | --- |
| [MCP Tools, 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#structured-content) · [Codex 0.173.0 protocol types, pinned commit](https://github.com/openai/codex/blob/fcff6f6317b59220fa4a928b10c8f75cc706960d/codex-rs/app-server-protocol/src/protocol/v2/mcp.rs#L217-L269) | Text and structured tool results can coexist. The protocol types do not establish which representation a particular model saw or that an answer preserved its source. | 工具文本和结构化结果可以并存。协议类型无法证明某次模型接收了哪种表示，也不保证终答忠实于来源。 |
| [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode) · [Hooks](https://learn.chatgpt.com/docs/hooks#posttooluse) · [App Server](https://learn.chatgpt.com/docs/app-server) | The reviewed documentation distinguished event streams, final-answer schemas, feedback and recorded history. A post-answer comparison avoids feeding corrections into the evaluated turn. The earlier live initialization check remained blocked. No live protocol capability was inferred from a schema. | 核查时的文档区分事件流、终答模式、反馈和历史记录。封存后核对避免把纠错反馈注入受测回合。历史实时初始化检查仍为受阻，不能由模式推断实时协议可用。 |
| [CLI 0.174.0 release](https://github.com/openai/codex/releases/tag/rust-v0.174.0) · [Type default](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/config/src/types.rs#L924-L926) · [Loader fallback](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/core/src/config/mod.rs#L4829) · [Rolling reference](https://learn.chatgpt.com/docs/config-file/config-reference) | The tagged CLI source selected `true` for `tui.collapse_turn_details` when omitted. The rolling reference was observed listing `false`. This version-specific discrepancy supports recording display settings. It says nothing definitive about Desktop or backend text. | 该 CLI 标签源码在省略 `tui.collapse_turn_details` 时取 `true`，当时查阅的滚动参考列出 `false`。这个版本差异提示应记录显示设置，无法据此判定 Desktop 行为或后端文本。 |

## Evidence · 证据

The original synthetic [truth table](data/fixtures/truth.tsv), [registered cases](scripts/registered_cases.py), [recorded outcomes](evidence/validation.tsv), [design](data/design.json) and [observation projection](evidence/observations.json) support this study’s numerical results. The [verification notes](REPRODUCTION.md) explain what can be checked without a model.

本研究数值结果来自合成真值表、登记用例、历史判定、研究设计及观测投影。可在[复核说明](REPRODUCTION.zh-CN.md)查看无须模型的核查范围。

## Rights

**Attribution, licensing, and citation · 署名、许可与引用**

Public research attribution is **ForgottenLab**. AI assisted with implementation, analysis and writing. This is independent research. The [archive license](../../LICENSE) applies CC BY 4.0 to original research documentation and licensable original data, and MIT to original Python code. The MIT notice is `Copyright (c) 2026 ForgottenLab`.

The 12 [saved answers](evidence/answers/) are model-generated outputs from the synthetic evaluation. The maintainer approved their disclosure as research evidence. They fall outside the archive's CC BY 4.0 and MIT grants. Any applicable model provider terms and third-party rights continue to apply. ForgottenLab makes no claim of exclusive ownership or unrestricted sublicensing rights over these answers or third-party material.

研究公开署名为 **ForgottenLab**。AI 辅助了实现、分析和写作。本研究独立开展。[归档许可](../../LICENSE)对原创研究文档与有权许可的原创数据采用 CC BY 4.0，对原创 Python 代码采用 MIT。MIT 版权声明为 `Copyright (c) 2026 ForgottenLab`。

[保存的 12 份答复](evidence/answers/)是合成评估中的模型生成输出。维护者已批准将其作为研究证据公开，归档的 CC BY 4.0 和 MIT 授权范围不包含这些答复。模型提供方的适用条款和第三方权利继续适用。ForgottenLab 不主张对这些答复或第三方材料享有排他所有权或不受限制的再许可权。

Cite this study as ForgottenLab, *Deterministic Fact Fidelity and Verifiability in Agent Workflows*. See the [Research 002 reference in CITATION.cff](../../CITATION.cff) and the [research report](RESEARCH-REPORT.md).

引用本研究时，使用 ForgottenLab 的 *Deterministic Fact Fidelity and Verifiability in Agent Workflows*。参见 [CITATION.cff 的 Research 002 条目](../../CITATION.cff)和[研究报告](RESEARCH-REPORT.zh-CN.md)。

## Publication manifest · 发布校验清单

The archive integration changed the attribution and rights link text in both study READMEs and finalized the rights and citation metadata on this page. [SHA256SUMS](SHA256SUMS) was updated only for those three documents. The other 34 manifest entries retain the hashes of the independently reviewed candidate.

整合入档时更新了两个研究入口的署名与许可链接文字，并在本页定稿许可和引文信息。[SHA256SUMS](SHA256SUMS)仅更新这三份文档的散列。其余 34 项沿用独立审阅候选包的散列。
