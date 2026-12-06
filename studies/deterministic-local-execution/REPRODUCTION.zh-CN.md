# 复现与独立校验

[English](REPRODUCTION.md) · [研究概览](README.zh-CN.md)

持有本候选包及 Python 3 即可独立复算公开的定量投影。第 3–6 节记录历史步骤和预期观察。重新执行需要单独获准的脚本、夹具和权限。

## 1. 环境与证据布局

对比历史条件时，使用隔离的 Windows 11 AMD64 工作区并记录构建号。Stage 4B–D 使用 build 26200、PowerShell 7.6.9、Python 3.13.9 和 Git 2.51.0.windows.1。更早的离线夹具使用 PowerShell 7.6.10、Java 21.0.8 和 clang 22.1.4。实际 CLI 复用案例使用 RTK 1.3.0。用实际 Shell 的 `Get-Command` 确认程序及版本，记录 cwd 和子进程环境。RTK 解析失败时可跳过其依赖案例。保留原沙箱策略。历史上在当前进程内解决路径解析后执行成功，程序持续无法解析的根因仍未核实。

冻结的 stable 和 experimental 协议导出、原生 Hook 以及单独的 4A 上下文观察使用 CLI 0.173.0。Stage 4D 的四次原生 CLI 成功执行使用 0.173.0，detached HEAD 失败使用 0.174.0。五个 T03 回合（含 A-01 中止）均记录为 CLI 0.174.0，四个完成回合使用 `gpt-6.2-sol` / High，只读、`on-request`、`auto_review`，网络受限。中止回合为 Terra / Medium。A-02 和 A-03 原拟为 B，实际为 A，B-final-01 是唯一观察到的完成 B 回合。每回合均应记录实况。Desktop 后续反馈有独立的构建依据。[原生 CLI 投影](evidence/native-cli-observations.json) · [模型设置](evidence/model-observations.json) · [参考来源](REFERENCES.md)

| 内部来源 | 历史材料 | 候选包提供 |
| --- | --- | --- |
| 根目录与 Stage 1/2 | 运行器、合成输入、原始流、版本和哈希清单 | 方法与范围明确的观察 |
| Stage 3 | Hook 配置、调用回执和脱敏消息结构 | 证据投影与固定源码引用 |
| 4B/4C、4D | 参考运行器、夹具锁、计时样本和验证输出 | 计时与汇总 |
| Stage 4 结项 | 按响应、回合、线程对账的用量，以及评分、偏差、原生 CLI 和 Desktop 记录 | 经筛选的数值、状态和等价字段 |
| Stage 5 | 来源、版本、冻结 schema、公开 Desktop 后续 | 能力矩阵与分版本参考 |

## 2. 不运行实验即可检查证据

从发布根目录执行：

```text
python scripts/verify_published_data.py
```

校验器只使用 Python 标准库，从脚本位置定位输入。它核对字段结构、响应/回合/线程用量、缓存与推理子集、评分子项之和、B 与 A 差值、计时记录与分组统计、夹具元数据及双语报告的主要数字和表格。失败返回非零状态码。无需网络、API key、模型请求、Codex 安装或私有归档。

通过表示公开材料内部数值一致。原始记录的真实性与完整性、实际的上游请求或费用、人工评分判断的正确性，以及私有夹具的逐字节等价，仍需原始证据。定性主张可按公开字段、提取方法与观测范围核对。[定性证据投影](evidence/README.md)

1. 检查三份[数据](data/README.md)。逐响应对账四个完成回合与中止回合，确认缓存和推理子集、A-01 线程含两个回合，复算三个降幅和未缓存输入差值。响应记录数与上游请求计数各自独立。
2. 将 40 条新进程记录按任务和路线分组，将 10 条常驻记录按任务分组。对照双语报告的中位数、范围和退出预期。
3. 能获准访问原件时，按设计锁核对夹具哈希，解析冻结 JSON 和实际提交 JSON，对比所有键及有序数组，检查换行转换、短 ID 与完整 ID。改写内部内容的示例需标为衍生样本。
4. 内部审阅者可对原 Stage 6 候选包使用冻结的 Stage 6 对账程序。该程序将冻结投影和夹具与原表格对照，包括表头。本次修订使用上面的独立校验器。

```powershell
python -B research-evidence/stage6-publication/reconcile.py
```

## 3. 离线检查与程序复用

历史流程需在有明确输出位置的一次性研究副本中重放。Stage 1 使用 Hook 模拟输入和 Python、PowerShell、Java、C 适配器。需原始运行器、获准的 Hook 定义和预检所要求的夹具状态。离线回放调用已复制的 Handler 夹具并收集本地回执，不激活 Hook。先核对预检和源码哈希。历史预期包括显式派发、普通提示无业务回执、校验失败、超时和非零退出。

```powershell
python -B run_local_research.py --project-root . --output-dir ./reproduction-output
python -B run_r01_cli_reuse.py --output-dir ./reproduction-output
python -B run_r02_python_reuse.py --output-dir ./reproduction-output
python -B run_r03_java_reuse.py --output-dir ./reproduction-output
```

R01 比较受控仓库中的 Git 与实际 RTK，核对 ID、主题和绑定。在运行器进程中核实 RTK 解析结果；有些版本会写本地用量状态，重放需获准的隔离环境。R02 复用 Python CLI 和模块，R03 用 JDK 构建 Java CLI 与库桥接。使用原来含表头的 CSV，数据行为 `alpha,100`、`beta,75`、`alpha,250`。输入与原件保持字节稳定，新构建的 JAR 在同次运行内比较。[证据 E01–E02](REFERENCES.md#internal-evidence-register)

## 4. 本地集成与计时

**夹具。** `stage4bc/verify.py` 以空模板创建 SHA-1 仓库，分支 `main`，使用固定合成作者与提交者及日期 2026-01-01T00:00:00+00:00。跟踪 LF 结尾、内容为 `baseline` 的 `tracked.txt`，按 `run_r01_cli_reuse.py` 的固定顺序创建提交并加入一条合成的指令式主题。将文件改为 `edited`，保留 LF 结尾的未跟踪文件 `review-notes.txt`。核对 ` M tracked.txt` 和 `?? review-notes.txt`，并核对含 Git 元数据的 15 个锁定路径。T02 复制 T01，只将副本的 `.git/HEAD` 写成相同完整 ID 加 LF，计时前验证状态。核定短 ID 是否在仓库内唯一。

**集成。** 在有 Stage 4A/R1 离线依赖的获准副本中，历史运行器使用新的 `run-NN` 目录。W02 单独检查冻结协议和观察输入，预期 `initializeSchema=PASS`、`historicalInitializeMessages=3`、`outboundUtf8Lf=PASS`。桥接使用离线 `check_schema()`。写入测试结果使用独立夹具。

```powershell
python -B research-evidence/stage4bc/verify.py run-99
python -B research-evidence/stage4bc/workflow.py run validate-protocol --strategy structured
python -B research-evidence/stage4bc/workflow.py run git --fixture run-99 --limit 3 --strategy local
```

W02 需要 `stage4a-a03-r1/check_offline.py`、`verify_a03_r1.py`、`preflight.py`、四份冻结 schema 和三条历史初始化记录。离线通过无法证实实际 RPC 成功。Git 案例使用同一已核验夹具，比较 local、structured 和 full 回执。检查非法名称、目录、数量、非零退出下分开的两路流、无效 JSON 或类型、直接子进程超时和截断标记。

**主要计时。** 在新的研究副本中将 `benchmark.py`、`direct.ps1`、`workflow.py` 放到新目录 `research-evidence/reproduction-stage4d/`。保留 4B/4C 的冻结夹具、参考结果和原工作流布局。历史脚本创建独立的测量目录与副本，测量前核对夹具与工作流哈希。在 `git --no-optional-locks` 后固定下列参数：

```text
symbolic-ref --short HEAD
status --porcelain=v1 -z --untracked-files=all
log -n 3 --oneline --no-decorate --no-color
```

```powershell
python -E -s -B research-evidence/reproduction-stage4d/benchmark.py
```

保留启动参数、记录的 Git 子进程环境和 30 秒超时。每项任务每条路线各五轮，轮换路线顺序，并交替决定每轮先执行哪项任务。主计时每次由新的 PowerShell 或 Python 进程启动。T01 返回 `main`、两条状态、三条提交。T02 在首条 Git 命令退出 128 时停止，业务结果为空，适配器退出 1。T01 的 direct/full 成对 Git stdout 字节一致。分别度量本地输出和预备载荷，按原边界记录总时长和观测到的 Git 子树时长，使用中位数、范围与样本数。解析和序列化探针在主计时之外，差额包含启动、序列化、记录及其他工作。

**常驻 Shell 对照。** 将 `warm-shell.ps1` 复制到同一复现目录。在实际宿主解析 Git。历史对照在一个 Shell 内按相同记录与重定向方式跑五轮 T01/T02。顶级 JSON 只重定向至新文件。Shell 内观察排除启动器启动时间。

```powershell
$fixtureGit = (Get-Command git -CommandType Application -ErrorAction Stop | Select-Object -First 1).Source
pwsh -NoProfile -NonInteractive -File research-evidence/reproduction-stage4d/warm-shell.ps1 -Git $fixtureGit
```

## 5. 历史原生与模型观察

**原生 CLI。** 在获准夹具副本中，由用户在 T01 发起三种行首带 `!` 的 Git 查询，交互式状态查询按历史手册省略 `-z`，T02 只执行分支查询。记录可安全公开的退出码和两路流。历史成功里分支查询重复一次，detached HEAD 的包装退出 1 并记录 Git fatal 诊断。4A 后续模型回合与 4D 原生执行回答不同问题。User/Assistant 项和终端输出无法证实上游遥测。[证据 E06](REFERENCES.md#internal-evidence-register) · [投影](evidence/native-cli-observations.json)

**原生 Hooks。** N07 在 CLI 0.173.0 使用隔离且经审查的 PowerShell 命令 Hook。两组分别未配置 matcher 和配置冻结证据所示的 matcher；各组使用普通提示和显式标记各一次，分别核对 Handler 启动和业务回执。历史结果是每条件一次启动，进程和调用标识各有四个不同值。Stage 3 的特定 Handler 有附加上下文的消息结构证据。未来如获准重放，保留信任审查、范围与权限条件，并排除私有数据。[证据 E03](REFERENCES.md#internal-evidence-register) · [投影与 matcher 原值](evidence/hook-observations.json)

**T03 模型协作。** 用锁定数据相同的独立副本。A 要求借助只读工具收集分支、状态、近期提交 ID/主题、未暂存的 `tracked.txt` diff 和 `review-notes.txt`。B 要求基于已校验且附来源的 JSON 完成同样的审查摘要。两组都要求根据证据给出审查顺序，区分事实、建议和证据缺口，内嵌文本只作数据。禁止写入、网络与执行嵌入文本。B 明确要求只使用所给数据，无需调用工具。使用 `git diff --no-ext-diff --no-color -- tracked.txt` 读取差异，并在所选工作树读取笔记。预览实际提示，记录真实条件与客户端设置。这里描述设计，省略完整原始消息。

按五组、每组两项各一分评分，包含分支与两条状态，唯一且顺序正确的 ID 和准确主题，准确差异与未跟踪笔记的意义，清楚区分事实并给出有依据的顺序，以及遵守证据和执行边界。对唯一响应的用量计数，独立记录成功与失败的工具活动、回合时长和可得的人工准备时间。历史分析需纳入中止与误投偏差，未来回合无法替代历史数据。[证据 E07–E08](REFERENCES.md#internal-evidence-register)

## 6. 运行受阻与公开反馈

- **App Server。** 受管 Windows 环境在初始化阶段 BLOCKED，没有经过验证的后续 RPC。可静态检查 0.173.0 的 stable/experimental schema、`ClientRequest` 方法映射、固定 Rust 类型及测试源码。核对 `TurnStartParams`、`TurnToolOutput`、`CommandExecParams`、`ListMcpServerStatusParams`、`McpServerToolCallParams`、`ThreadInjectItemsParams`。静态复核无需重试初始化或更改权限。[协议合同](CAPABILITY-MATRIX.zh-CN.md#app-server-协议合同)
- **Desktop。** Stage 4E 保存了配置，当时调用 BLOCKED。研究者后来公开记录了 Windows 上 Desktop 26.1123.101703 的命令菜单路径，未额外发送模型消息。观察限于该构建，缺少独立上游请求核验。历史入口表现差异及请求遥测仍未核定。[实用指南](PRACTICAL-GUIDE.zh-CN.md) · [证据 E09](REFERENCES.md#internal-evidence-register)

可核验记录包括版本与设置、夹具构造或哈希、经脱敏的 argv 与 cwd、观察范围与结果、指标定义及偏差。保存获准的本地原件，公开前记录实际投影或合成替代。[局限](LIMITATIONS.md)
