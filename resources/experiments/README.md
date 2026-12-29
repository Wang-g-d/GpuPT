# 检索与复核实验

按 `uid` 将 CSV 行与[评测题库](../evaluation/README.md)中的题面、参考答案关联。下表中的实验各自使用同轮初答。相同题号多次出现时，请按实验分开计分。

| 历史实验 | 逐题结果 | 对照范围 |
| --- | --- | --- |
| [RTX 3060 验证](rtx3060/report.md) | [paired.csv](rtx3060/paired.csv) | 171 题，四槽，每槽 6,144 token，三组策略共用初答 |
| [独立复核与投票](retry/report.md) | [paired.csv](retry/paired.csv) | 171 题，四槽，每槽 12,288 token，使用原始讲义。grounded 答对 160 题，retry 答对 162 题 |
| [提示词对照](knowledge/P0.md) | [P0.csv](knowledge/P0.csv) | 仅更换复核提示，在 48 道调参题上选出[候选组合](knowledge/p0_choice.json) |
| [知识库对照](knowledge/P1.md) | [P1.csv](knowledge/P1.csv) | 固定候选提示，逐步变更资料和排序，记录[调参结果](knowledge/p1_choice.json) |
| [交叉验证与复跑](knowledge/summary.md) | [往年题](knowledge/CV-exam.csv) · [开发题](knowledge/CV-dev.csv) · [模拟题](knowledge/CV-holdout.csv) | A 沿用原提示和原讲义，B 换提示，C 换清洗讲义，D 两项都换。见[分组约定](knowledge/cv_locked.json) |
| [多选复核](multi/M-exam.md) | [M-exam.csv](multi/M-exam.csv) | 只重新复核 24 道风险多选，其余沿用 A 组结果。这里发布往年题阶段的记录 |

## 读表与复现范围

- `gold` 是参考答案。按完整选项集合一致计分，空答案计错。`risk` 是初答风险标记，`*_ids` 是检索命中的资料编号。按 `slide_*`、`astra_*` 和 `book_*` 可查阅[讲义、概念卡和教材](../knowledge/README.md)。部分文字标识来自[内置参考卡](../../gpupt/handbook.py)。
- P1-0 使用原始讲义，P1-1 换成清洗讲义，P1-2 再加双语卡，P1-3 加易混概念卡，P1-4 加教材和 CUDA 文档卡，P1-5 调整排序。历史 P1-3 至 P1-5 使用的 139 条 [易混概念卡](../knowledge/confusions.jsonl) 已与[原实验 SHA-256](knowledge/teacher_stats.json) 核对。`--combine` 使用 P1-4 的五份资料，默认检索器仍使用 BM25。
- [双语卡回放](knowledge/mixed_astra_replay.csv)按已有预测重算组合效果。跨组复用结果、并发与执行顺序均会影响耗时。部分实验策略仅保留历史输出，当前命令行的可选模式见[评测说明](../../docs/evaluation.md)。
- 往年题参与过规则开发。模拟卷已用于历史检查，调参题属于训练集子集。各表用于回归检查和同轮对比，不能据此估计新题准确率。
