<h1 align="center">智能体工作流中的上下文选择与证据充分性研究</h1>

<p align="center">智能体可以省略哪些事实，仍然有依据地作出工程判断？</p>

<p align="center">🌐 <a href="README.md">English</a> · <strong>简体中文</strong></p>

<p align="center"><a href="RESEARCH-REPORT.zh-CN.md">研究报告</a> · <a href="PRACTICAL-GUIDE.zh-CN.md">工程实践指南</a> · <a href="REPRODUCTION.zh-CN.md">复算数据</a> · <a href="REFERENCES.md">来源与许可</a></p>

**Research 003 · ForgottenLab**  
Stage 1 已完成。这项独立研究使用三项合成政策。

不知道重建结果，能判定构建满足政策吗？[第 02 份答复](evidence/answers/02.json)凭有效签名和独立证明就能肯定。[第 03 份答复](evidence/answers/03.json)已知重建一致，却仍需确认一件事。签名是否有效？

## 研究结果

前三列依次统计客户端严格一致投递、主矩阵有依据判断正确、缺失证据识别。A 和 B 是主矩阵的子集。最后三列为单独统计的控制。

| 严格投递 | 主矩阵 | 缺失识别 | A | B | 单一阻断 | 替代支持 | 仍需补证 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 21/21 | 18/18 | 6/6 | 6/6 | 6/6 | 1/1 | 1/1 | 1/1 |

每个完整题面移除两条登记干扰记录后，六组记录数组的总长度减少 **39.5%**，六道完整题面的总长度减少 **9.9%**。两组得分均达到上限。这是事后补充的 UTF-8 字节统计。实际 token 用量、计费和订阅额度消耗均未知。小样本不能证明条件等效或模型普遍抗干扰。

删除决定性事实后，主矩阵中的确定判断都转为 `INSUFFICIENT`。去重后的六份欠定答复均指出了需要补充的字段。多条比较边会复用同一答复。[证据与限制](RESEARCH-REPORT.zh-CN.md)

## 本地复算

在本研究目录下运行只读验证器，只需本地 Python 和标准库。

```text
python -I -B -S -X utf8 scripts/verify_published_data.py
```

程序核对[完整性清单](SHA256SUMS)、[冻结设计](data/matrix.json)、[保存的原答](evidence/answers/)、[逐题分数](evidence/scores.json)、[配对](evidence/pairs.tsv)和双语数值表。无需安装 Codex、登录账户、联网或调用模型。[复算说明](REPRODUCTION.zh-CN.md)区分文件校验与会话证据。

AI 辅助了实现、分析和写作。本研究独立开展，并非 OpenAI 官方出版物。全部 21 份模型原答作为研究证据公开披露，排除在 CC BY 4.0 和 MIT 的授权范围之外。[署名与披露](REFERENCES.md#rights)
