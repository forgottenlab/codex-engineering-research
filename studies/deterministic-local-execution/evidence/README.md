# Qualitative evidence projections / 定性证据投影

These JSON files contain allowlisted derivatives of audited local evidence. Case names, turn labels and invocation aliases are local research labels. Array order is preserved where it describes recorded execution order. `null` denotes an unknown or unmeasured quantity, except `matcher: null`, which denotes the observed configuration without a matcher.

这些 JSON 文件按字段白名单从已审计的本地证据中提取。案例、回合与调用别名仅用于本研究。数组顺序保留已记录的执行顺序。`null` 表示未知或未测量，`matcher: null` 则特指实测配置中未设置 matcher。

| Projection | Provenance and extraction | Interpretation |
| --- | --- | --- |
| [Model](model-observations.json) | E07–E08. Select turn and settings fields from the final model comparison and count local tool-call and command entries. Extract the exact synthetic ID from the A-02 command result and the corresponding generated text, corroborated by the scoring audit. Select A-03 exit codes and normalize the read operations and diagnostic labels. | The ID pair is an exact synthetic excerpt. Method labels and the B absence statement summarize audited signals. Exact command lines, note text and prompts are withheld. A-02 and A-03 were planned as B and actually received A. B-final-01 is the only completed B. B-launch-01 remains NOT VERIFIED. |
| [Native CLI](native-cli-observations.json) | E06, with E05 for direct Git. Project version, command status, wrapper and User-item exit codes and recorded diagnostic counts. Keep short branch, status and fatal lines, and reduce log rows to commit prefixes. Map audited message flags from the separate 4A follow-up. | Short business lines are excerpts from the prior projection. Git arguments, event counts and commit prefixes are normalized. Direct Git exit 128 is a separate measurement. The 4A flags show markers in a later reply, with private values withheld. Upstream requests, approvals, cancellation and the diagnostic cause remain unknown. |
| [Hooks](hook-observations.json) | E03. Read the recorded matcher value from each N07 configuration and join each recorded `entry` to its `input` by process and invocation identity. Release prompt classes, counts and new aliases. | The matcher is a configuration field. Counts and aliases summarize matching recorded entries. Four conditions each have one observation with distinct recorded process and invocation identities. Scope is Windows, CLI 0.173.0 and a PowerShell command handler. Isolated startup latency is unmeasured. |

| 投影 | 来源与提取方法 | 解读边界 |
| --- | --- | --- |
| [模型](model-observations.json) | E07–E08。选取结项模型对照的回合与设置字段，统计本地工具调用和命令记录。提取 A-02 命令结果和生成文本中的合成提交 ID，并与评分审计核对。选取 A-03 的退出码，规范化读取方法与诊断标签。 | ID 对是合成值的精确摘录。方法标签和 B 的缺失说明归纳自审计信号。省略完整命令、笔记和提示。A-02、A-03 原拟为 B，实际收到 A。B-final-01 是唯一完成的 B。B-launch-01 仍为 NOT VERIFIED。 |
| [原生 CLI](native-cli-observations.json) | E06，直接 Git 对照来自 E05。投影版本、命令状态、包装层和 User 结果退出码及诊断计数。保留简短分支、状态和 fatal 行，并将日志行缩减为提交前缀。另映射 4A 后续答复的已审计标志。 | 简短业务行摘自既有投影。Git 参数、事件计数和提交前缀经过规范化。直接 Git 退出 128 来自单独对照。4A 标志显示标记出现在后续答复，省略私有值。上游请求、审批、取消和诊断成因仍未知。 |
| [Hooks](hook-observations.json) | E03。读取 N07 各组记录的 matcher，按进程及调用标识将 `entry` 与 `input` 配对。公开提示类别、计数和新别名。 | matcher 为配置字段，计数和别名归纳自匹配的条目。四个条件各观测一次，进程和调用标识均不同。范围为 Windows、CLI 0.173.0 及 PowerShell 命令 Handler。原生启动时延未单独测量。 |

These projections support comparison of the released fields and their links to claims. Independent verification of the original capture, completeness of local records or upstream traffic would require further authorized evidence.

读者可以对照投影中的公开字段和文稿主张。独立核实原始采集、记录完整性及上游流量需要额外授权的证据。

[Evidence IDs / 证据编号](../REFERENCES.md#internal-evidence-register) · [Limitations / 局限](../LIMITATIONS.md) · [English](../README.md) · [简体中文](../README.zh-CN.md)
