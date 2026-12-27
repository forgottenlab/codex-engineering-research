<h1 align="center">Codex 工程研究</h1>

<p align="center">聚焦 Codex、确定性执行、大语言模型协作与上下文工程的独立实证工程研究档案。</p>

<p align="center">🌐 <a href="README.md">English</a> · <strong>简体中文</strong></p>

## 研究目的

本档案记录人、本地程序与大语言模型如何在工程任务中分工，以及观察到各项结果时的具体条件。本研究独立开展，并非 OpenAI 官方出版物。

## 研究原则

- 以记录的观测支撑研究主张，区分观测与解释。
- 保留测量结果、软件版本、实验偏差和阻塞案例，为比较提供完整的背景。
- 公开经过审阅的证据并交代来源与方法，让读者核查现有数据能支持哪些结论。

## 系列研究综合

[超越 Token 优化：迈向可验证的智能体工作流](synthesis/README.zh-CN.md) · [English](synthesis/README.md)

综合报告串联三个相关问题：怎样取得可追溯的执行结果，怎样核验精确事实与来源，以及何时可见证据足以支持判断。报告的工程建议来自三项设计各异的研究。

## 研究索引

| 研究 | 阅读入口 |
| --- | --- |
| Codex 中的确定性本地执行与大语言模型协作 | [English](studies/deterministic-local-execution/README.md) · [简体中文](studies/deterministic-local-execution/README.zh-CN.md) |
| 智能体工作流中的确定性事实保真与可验证性 | [English](studies/deterministic-fact-fidelity/README.md) · [简体中文](studies/deterministic-fact-fidelity/README.zh-CN.md) |
| 智能体工作流中的上下文选择与证据充分性研究 | [English](studies/context-sufficiency/README.md) · [简体中文](studies/context-sufficiency/README.zh-CN.md) |

## 验证与证据边界

在仓库根目录使用 Python 3 运行三项研究的独立校验器。它们只使用标准库，在本地读取研究文件。

```text
python -I -B studies/deterministic-local-execution/scripts/verify_published_data.py
python -I -B -S studies/deterministic-fact-fidelity/scripts/verify_published_data.py
python -I -B -S -X utf8 studies/context-sufficiency/scripts/verify_published_data.py
```

首项研究的校验器核对现有用量、评分、计时与夹具数据的一致性，并复核双语报告中的部分数值。原始捕获与私有夹具不在归档范围内。校验通过无法证明原始捕获的完整性或真实性、实际上游请求或费用，以及人工评分判断的有效性。研究附录说明了这些边界，以及复做历史步骤所需的材料和授权。[复现与独立验证](studies/deterministic-local-execution/REPRODUCTION.zh-CN.md)

Research 002 的校验器复算公开答复的得分，并核对来源绑定、数值表和配对记录。复算无法认证私有原始捕获、确认实际后端输入或重现模型会话。[数值复算与独立核验](studies/deterministic-fact-fidelity/REPRODUCTION.zh-CN.md)

Research 003 的校验器根据公开证据复算冻结评分、配对及双语数值表，并核对保存的投递投影。本地复算的范围不含后端快照、实际用量与计费。[冻结协议与数值复算](studies/context-sufficiency/REPRODUCTION.zh-CN.md)

## 署名与引用

研究公开署名为 **ForgottenLab**。研究分析、实现和文稿准备的部分工作使用了 AI 辅助。研究报告区分模型输出、研究者观察和确定性检查。

引用档案时使用 [CITATION.cff](CITATION.cff) 中的档案条目。引用首项研究的发现时，使用其中的首选引文，并指向研究报告。[英文报告](studies/deterministic-local-execution/RESEARCH-REPORT.md) · [简体中文报告](studies/deterministic-local-execution/RESEARCH-REPORT.zh-CN.md)

引用 Research 002 时，使用 [CITATION.cff](CITATION.cff) 中的对应条目，并指向研究报告。[英文报告](studies/deterministic-fact-fidelity/RESEARCH-REPORT.md) · [简体中文报告](studies/deterministic-fact-fidelity/RESEARCH-REPORT.zh-CN.md)

引用 Research 003 时，使用 [CITATION.cff](CITATION.cff) 中的对应条目，并指向研究报告。[英文报告](studies/context-sufficiency/RESEARCH-REPORT.md) · [简体中文报告](studies/context-sufficiency/RESEARCH-REPORT.zh-CN.md)

## 许可

本档案对原创研究文档与可许可的研究数据采用 [CC BY 4.0](LICENSES/CC-BY-4.0.txt)，对明确列入许可范围的原创 Python 代码采用 [MIT](LICENSES/MIT.txt)。Research 002 和 003 的模型生成答复经批准作为研究证据披露，排除在两项许可的授权范围之外。第三方材料仍受原有权利和适用条款约束。[完整许可范围](LICENSE)
