# Codex 中的确定性本地执行与大语言模型协作

[English](README.md)

这项独立的探索性工程研究考察用户、确定性程序和大语言模型如何在 Codex 中分工。已知操作可以留下准确、可核验的记录。用户决定执行什么、分享什么。模型可以解读选定的证据，也可以在下一步尚不明确时协助探索。

```mermaid
flowchart LR
    U["用户选择操作"] --> P["程序执行并校验"]
    P --> R["保留准确的本地结果"]
    R --> D{"用户需要语义分析？"}
    D -->|否| L["在本地结束"]
    D -->|是| M["预览选定事实并提交给模型"]
```

- **忠实保留确定性事实。** A-02 的工具返回了正确的提交 ID，最终答复却写错。A-03 一次文件读取被拒后，在原权限内改用 `Get-Content` 成功读取。[模型证据](evidence/model-observations.json)
- **复用原生机制和已有程序。** 已知本地命令可用 Direct Shell，需要把结果保留在 Codex 交互中时可用 CLI `!`，在已核验的构建上可用 Desktop Action 运行重复的固定任务。Hooks 适合生命周期事件。用户仍可能需要指引才能找到调用入口。[实用指南](PRACTICAL-GUIDE.zh-CN.md)
- **结合缓存解读 token 总量。** 下表对照同一合成任务的完成回合。研究只观察到一个完成的 B 回合。它比三个完成的 A 回合少用 63.9–75.8% 的完整 token 总量，同时比 A-03 **多用 4,732 个未缓存输入 token**。[模型用量](data/model-usage.json)

| 完成回合 | 完整 token 总量 | 未缓存输入 token |
| --- | ---: | ---: |
| A-01 | 87,141 | 43,637 |
| A-02 | 95,424 | 23,291 |
| A-03 | 129,984 | 18,055 |
| B-final-01 | 31,436 | 22,787 |

在本目录用 Python 3 运行以下命令，即可复算公开的 token、评分和计时结果，并核对双语报告中的主要数字。

```text
python scripts/verify_published_data.py
```

校验器核对公开投影。原始研究归档是私有材料。[复现与校验范围](REPRODUCTION.zh-CN.md)

| 阅读入口 | 材料 |
| --- | --- |
| 研究报告 | [English](RESEARCH-REPORT.md) · [简体中文](RESEARCH-REPORT.zh-CN.md) |
| 实用指南 | [English](PRACTICAL-GUIDE.md) · [简体中文](PRACTICAL-GUIDE.zh-CN.md) |
| 能力矩阵 | [English](CAPABILITY-MATRIX.md) · [简体中文](CAPABILITY-MATRIX.zh-CN.md) |
| 复现 | [English](REPRODUCTION.md) · [简体中文](REPRODUCTION.zh-CN.md) |
| 证据与数据 | [定性证据投影](evidence/README.md) · [数据字典](data/README.md) · [参考来源](REFERENCES.md) |
| 范围与修订 | [局限](LIMITATIONS.md) · [修订记录](CHANGELOG.md) |
