# V9_EN 前十套 · V10 实验 E 组

本组收录 V9_EN 的第 1 至 10 套英文选择题，题号从 `EN-001-01` 到 `EN-010-50`。每套 45 道单选和 5 道多选，共 500 道。它们用于 [V10 实验](../V10-500/README.md) 的 E 组对照，属于训练数据。V9_EN 其余 190 套未参与这组实验。

| 文件 | 用途 |
|---|---|
| [E_train.jsonl](E_train.jsonl) | 用 `id` 标识样本，`messages` 依次为系统提示、题面和答案字母 |
| [benchmark.jsonl](benchmark.jsonl) | 以 `uid`、`kind`、`q` 和 `gold` 记录同一批题目，可由 GpuPT 评测入口读取 |
| [provenance.jsonl](provenance.jsonl) | 保留原库前 500 条来源记录，用 `id` 关联题号。含组别、主题、题型、来源和正确选项文本，供复核使用 |

## 还原和核对

题面和答案按原实验的 `prepare.py` 规则从 V9_EN 源文件还原。逐行核对训练记录的 `source` 与来源记录的 `id`，删除题首的 `[Select one.]` 或 `[Select all that apply.]` 及其后的空白，保留原题、选项顺序和答案。依照实验中 B、E 组共用的提示设置，导出时使用 [B 组](../V10-500/B_train.jsonl) 的系统提示。这里提供的是还原的训练样本，未取得当时训练服务器上的 E 组文件快照。

500 条答案均与来源记录的 `correct` 选项文本一致。逐套主题配额、答案分布、整数选项排序及连续性、不同题干数都与 [历史审计](../V10-500/E.audit.json) 一致。去除题型前缀、选项和空白并转为小写后，500 个题干与 [412 道开发题](../../evaluation/dev412/README.md) 和 [171 道往年题](../../evaluation/exam171/README.md) 无完全重复。题目仍可能使用相近模板，不能据此认定语义独立。

下表给出与原库 `manifest.json` 核对过的完整输入文件 SHA-256。本目录只收录各文件的前 500 条及其转换结果，校验值见[训练资料清单](../SHA256SUMS)。

| V9_EN 原始文件 | SHA-256 |
|---|---|
| `train.jsonl` | `afbfe34341cf0e7eb9ece61435abefa80527855c5ef8a9d42c1cf4ecb29b3b29` |
| `provenance.jsonl` | `1308601f84fb5c20f591069bc355d799494dfcbad4ae48a853a3cfdeb89c7871` |

## 来源与使用

V9_EN 源自 [STEAVETM/GPU-Course-Lab](https://github.com/STEAVETM/GPU-Course-Lab)。请保留来源。按原项目说明，整理者有权授权的原创题目、解析和编排仅供非商用学习和研究。第三方题目与课程内容的权利归各自权利人。软件许可不涵盖这些数据。
