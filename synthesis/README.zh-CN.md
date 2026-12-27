# 超越 Token 优化：迈向可验证的智能体工作流

**系列研究综合 · ForgottenLab**

🌐 [English](README.md) · **简体中文**

## 摘要

ForgottenLab 的三项研究考察智能体工作流中不同的核验环节。本地程序可以返回精确值，模型仍可能在转录时出错。准确抄录的值也可能被归到错误记录。即使事实的来源归属都正确，特定判断仍可能欠定。三项研究支持在已记录的条件下，分别检查执行结果、来源绑定和判断所需的证据是否充分。这些发现可以指导用户、程序与模型之间的工程协作。端到端可靠性，以及实际 token 用量、费用和总工作流成本能否下降，仍待验证。

## 从减少 Token 到可验证协作

最初的问题是，在模型推理之前完成已知的本地操作，能否避免不必要的 token 消耗。首项研究发现，用量比较取决于采用哪一种口径，并记录了一次工具读取成功后精确值仍被抄错的案例。第二项研究聚焦从来源记录到答复的交接。第三项假定可见事实可信，追问这些事实能否确定给定决策。这一递进发生在研究问题上。各研究使用各自的实验条件和统计单位。公开讨论记录了研究动机和产品建议，所引实证仍来自同一批研究。 [Research 001，第 2 节](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md#L11-L29) · [公开讨论 #66021](https://github.com/openai/codex/discussions/66021)

## 确定性执行与用户控制

Research 001 记录了现有 Git、RTK 和离线校验工具的复用。本地参考流程按固定方式调用程序并产生执行回执，也可准备经过校验的字段或有长度上限的诊断输出，供用户决定是否分享。模型对比中，A 由模型选择只读工具，B 由用户准备结构化输入。两次计划中的 B 实际投递了 A 题面，四个完成回合的实际分配为 A/A/A/B。A-01 曾有一个中止回合，完成回合沿用了其线程。B-final-01 是唯一完成的 B，未记录到本地工具调用。B-launch-01 仍未核实。 [Research 001，第 4 节](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md#L39-L47) · [模型观测投影](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/evidence/model-observations.json)

B 的总用量为 31,436 token，比三个已完成的 A 回合少 63.9%–75.8%。但 B 的未缓存输入为 22,787 token，比 A-03 的 18,055 多 4,732。总用量包括缓存输入。执行路径、线程历史、缓存、顺序和输入形式均有差异。已记录的回合耗时未纳入人工准备和提交。这些差异将比较限定在已观测回合的描述，计费、订阅额度和完整工作流成本仍未知。 [用量记录](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/data/model-usage.json) · [Research 001，第 7 节](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md#L76-L101)

A-02 的公开投影同时记录了正确的合成提交 ID 和答复里多插入一个 `4` 的版本。A-03 的 .NET 文件读取受限，改用 `Get-Content` 后在原有权限内继续。这两项观察说明，工作流可以保留精确值的追溯路径，同时给模型留出适应环境的空间。Desktop 命令菜单的后续观察仅适用于所测 Windows 构建 `26.1123.101703`，此前 Stage 4E 的调用仍为阻塞。App Server 有 CLI `0.173.0` 的版本化 Schema 证据，本地初始化仍为 **BLOCKED**（阻塞）。Desktop 后续观察无法确定上游请求数，也未充分验证权限、取消及上下文行为。 [模型观测投影](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/evidence/model-observations.json) · [Research 001，第 8 节](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md#L103-L107)

## 事实保真与来源

Research 002 用合成的 Git、构建和测试记录区分精确值与来源归属。登记的等值对调案例中，两个测试套件总数均为 12。互换来源 ID 保留了数值，却破坏了绑定。独立校验器拒绝了全部 43 个登记注入错误。另一个边界案例通过了结构化检查，但解释声称全部套件通过，实际集成测试失败。检查覆盖结构化答复，对解释文本仅要求非空。 [Research 002，研究设计与注入错误](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-fact-fidelity/RESEARCH-REPORT.zh-CN.md#L11-L50) · [登记案例](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-fact-fidelity/scripts/registered_cases.py)

模型试验启动 12 次，纳入 11 份有效答复。第 01 槽人工投递的文本与登记题面不同，按原规则排除，Stage 2 保持 **PARTIAL**。11 份有效答复均符合合同，20 个不同事实目标在重复评测中产生 74 次正确的来源与事实绑定。V 合同的精确值与绑定联合检查通过 34/34，C 合同的仅引用检查通过 40/40。独立核验通过后，确定性呈现从来源取值，74 行均与预期一致。C 的呈现结果反映引用解析和渲染，模型抄录准确度由 V 检查。两个比较各有六对中的五对完整，完整对全部达到评分上限。现有试验无法确定格式优越性、等效性或实际模型错误拦截率。 [Research 002，模型答复与配对比较](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-fact-fidelity/RESEARCH-REPORT.zh-CN.md#L52-L87) · [字段证据](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-fact-fidelity/evidence/fields.tsv)

## 上下文与证据充分性

Research 003 提供事先固定的上下文，事实少量、可信、无冲突且来自同一合成快照。依据明确的布尔政策，若与可见事实相容的所有补全都产生同一结果，可见证据足以支持确定判断。若两种结果都仍可能成立，可请求能消除不确定性的字段。在 Build 政策中，若目前仅知重建一致，仍需核实签名是否有效。签名有效且有独立证明时，缺少重建字段也能作出确定判断。在 Git 政策中，仅凭 HEAD 未通过评审即可判定政策不满足。这些控制说明，字段缺失与证据不足可以是两回事。评分分别核对引用绑定、蕴涵和答复合同。引用充分的确定答复若仍请求字段，也可能不符合合同。整体有依据正确性还要求结论与使用全部可见证据计算的基准一致。机器评分没有验证自由文本解释的语义。 [Research 003，第 1–2、5 节](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/context-sufficiency/RESEARCH-REPORT.zh-CN.md#L9-L35) · [补充控制观察](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/context-sufficiency/RESEARCH-REPORT.zh-CN.md#L90-L102)

27 条矩阵记录对应 21 个唯一题面，其中 18 个主矩阵题面、三个补充控制。18 份主矩阵答复均给出有依据的判断，包含六个不同的证据不足题面。三个控制均通过。A 与 B 的区别仅为两个固定尾部干扰项，各得 6/6。21 条登记比较边使用同一批 18 个主矩阵会话，部分端点共享。每题只有一份答复，本轮达到评分上限。实验事先选定证据，主动检索和自主选择证据仍未测试。独立会话、目录与记录的客户端投递支持流程隔离。底层访问隔离和后端实际输入均未核实。 [Research 003，第 3–4、6 节](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/context-sufficiency/RESEARCH-REPORT.zh-CN.md#L37-L112) · [冻结协议与复算](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/context-sufficiency/REPRODUCTION.zh-CN.md)

证据封存后的补充分析对六个 A/B 配对求和。可见记录数组由 2,271 降到 1,375 个 UTF-8 字节，减少 39.5%。完整题面由 9,059 降到 8,163 字节，减少 9.9%。两者都减少 896 字节。完整题面包含相同的说明、政策文本和分隔符，因此分母更大。字节统计不含传输封装和隐藏指令。Research 001 的用量来自不同回合和工作流。本系列缺少能把这项具体上下文改动与实际 token、费用、订阅额度或端到端效率相连的比较。 [Research 003，事后补充字节统计](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/context-sufficiency/RESEARCH-REPORT.zh-CN.md#L77-L88) · [Research 001，用量记录](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/data/model-usage.json)

## 研究证据与适用边界

| 研究 | 在研究范围内得到支持 | 待验证问题 |
| --- | --- | --- |
| Research 001 | 既有程序复用、一次有记录的转录错误，以及模型在原有权限内的适应行为。 | 一般成本优势及端到端效率改善。 |
| Research 002 | 受控夹具中的登记注入错误检出、来源绑定和确定性呈现。 | 实际模型错误率能否下降，以及某种输入表示或答复合同是否更优。 |
| Research 003 | 特定合成政策下的证据充分性判断，以及识别需要请求的补充证据。 | 自主证据检索、普遍抗干扰能力及实际成本改善。 |
| 系列综合 | 分别检查执行结果、事实来源和决策证据的工程设计建议。 | 集成工作流的端到端可靠性提升。 |

## 工程实践建议

- 明确用户意图、待作出的决定和操作权限。对已知操作优先复用合适的本地程序，保存命令、作用范围、回执和精确结果，供后续追溯。
- 核对重要事实与对应快照中来源记录的关系。条件允许时，直接从已验证记录呈现精确值，将模型解释标识为需要单独审阅的主张。
- 为具体判断选择证据。区分政策不满足和可见证据不足以作出判断。对后者请求能确定判断的证据。
- 在现有权限内使用模型进行解释、探索和适应。重要操作及结果分享继续由用户或既定授权机制控制。

这些建议归纳自不同研究中的观测和形式化核验。作为一套集成流程的效果仍待测量。

## 局限与结论

程序输出正确、来源绑定忠实、证据充分，分别回答不同的问题。最直接的证据来自小规模受控任务中的具体失败方式和可核验边界。早期探索性对比、缺失的试验格、重复评测的目标和共享端点都限制外推。后两项模型试验达到评分上限。来源真实性、时效和冲突处理，解释的语义准确性，实际错误率和人工核验成本均未解决。最初的 token 问题同样开放。公开数据可以在本地复算，私人原始捕获与后端行为超出复算范围。 [Research 001，复算边界](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/REPRODUCTION.zh-CN.md) · [Research 002，局限](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-fact-fidelity/RESEARCH-REPORT.zh-CN.md#L105) · [Research 003，局限](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/context-sufficiency/RESEARCH-REPORT.zh-CN.md#L104)

本地交接可以让执行证据、精确事实和判断依据接受独立检查，同时保留模型判断的空间。三项研究为这一实践提供了有明确适用范围的依据。端到端验证仍需要在同一工作流中观察这些交接环节。

## 参考资料

本文综合 ForgottenLab 独立于 OpenAI 开展的三项相关研究。研究引文固定在已核实的同一公开修订。

- ForgottenLab。《Codex 中的确定性本地执行与大语言模型协作》。[Research 001 报告](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md)
- ForgottenLab。《智能体工作流中的确定性事实保真与可验证性》。[Research 002 报告](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/deterministic-fact-fidelity/RESEARCH-REPORT.zh-CN.md)
- ForgottenLab。《智能体工作流中的上下文选择与证据充分性研究》。[Research 003 报告](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/context-sufficiency/RESEARCH-REPORT.zh-CN.md) · [冻结协议](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/studies/context-sufficiency/PROTOCOL.md)
- ForgottenLab。《Codex 工程研究》。[引文元数据](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/CITATION.cff) · [来源档案许可范围](https://github.com/forgottenlab/codex-engineering-research/blob/48de6ea35787a695fa3cecc60264d7274f77b908/LICENSE)
