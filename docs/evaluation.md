# 在自己的题集上评测 GpuPT

先按 [README](../README.md) 配置 GGUF 和 llama-server。在仓库根目录执行下列命令，用随附的练习数据检查输入、推理与计分流程。

```bash
python -m gpupt.benchmark --input examples/practice.jsonl --output runs/example --profiles original --modes review
```

CPU 用户请先完成[纯 CPU 部署](cpu.md)。评测命令加 `--cpu`，续跑时保留相同的参数。旧版、CUDA 和 CPU 的评测分别使用不同输出目录。

```bash
python -m gpupt.benchmark --cpu --input examples/practice.jsonl --output runs/cpu-example --profiles fast --modes whole
```

## 使用课程题库

[四组题库](../resources/evaluation/README.md)均提供仅含题面的 `questions.jsonl`、单独的参考答案 `answers.json` 和带标签的 `benchmark.jsonl`。下例给出 [171 题复核对照](../resources/experiments/retry/report.md)的原始讲义、槽数和上下文设置。当前评测器逐配置独立运行，历史实验复用了初答，结果和耗时可能不同。

```bash
python -m gpupt.benchmark --input resources/evaluation/exam171/benchmark.jsonl --output runs/exam171-retry --profiles original --modes grounded retry --notes resources/knowledge/slides_structured.jsonl --slots 4 --ctx 12288
```

`tune48` 从 V10R 训练题中抽取，`holdout50` 已用于历史检查。请勿把训练题、标答、讲评或预测表用作 `--notes`。

## 数据格式

输入为 UTF-8 JSONL，每行一题，允许 UTF-8 BOM。下面两题仅用于演示格式。

```jsonl
{"uid":"demo-1","kind":"single","q":"How many bytes are in 2 KiB?\nA. 256\nB. 1024\nC. 2048\nD. 4096","gold":"C"}
{"uid":"demo-2","kind":"multi","q":"Which block sizes are integer multiples of a 32-thread warp?\nA. 64\nB. 80\nC. 112\nD. 160","gold":"AD"}
```

- `uid` 是唯一的非空字符串。建议使用无个人信息的编号。
- `kind` 可用 `single`（单选）、`multi`（多选）或 `variable`（不定项）。保留原始题型，不根据答案个数推断。
- `q` 只放题干和选项。每个选项独占一行，以 A 开始连续编号，支持 3 至 5 个选项。JSON 字符串中用 `\n` 表示换行。
- `gold` 为选项字母组成的字符串，单选要求一个字母，其他类型至少一个。顺序不限，不能重复或超出选项范围。只有题面、题型和题号进入路由器，参考答案只参与数据校验和评分。

**计分要求选项集合完全一致。** 少选、多选、空答案都记错，待人工复核的记录也计入分母。模型服务中断时评测会停下，尚未完成的题目可续跑。

## 预算与模式

下表是每个请求的 token 上限。一道题可能触发多次请求。

| `--profiles` | 整题 | 受限判断 | 每次双向核验 |
| --- | ---: | ---: | ---: |
| fast | 256 | 1024 | 256 |
| balanced | 512 | 2048 | 384 |
| quality | 1024 | 4096 | 768 |
| original | 4096 | 4096 | 384 |

除 `direct` 外，路由器先尝试计算规则。规则给出有效答案时可以跳过模型。选项判断与复核的次数随题型和实际分歧变化。

| `--modes` | 未命中规则时的处理 |
| --- | --- |
| rules | 只运行计算规则，未命中则留空，标记为 `base/rules` |
| direct | 跳过规则，直接输出答案，预算固定为 12 tokens，所有档位只测一次，标记为 `base/direct` |
| whole | 整题作答，无法得到有效输出时回退到直答 |
| bounded | 单选在合法选项中打分，多选和不定项对每个选项分别判断 |
| route | 单选用受限判断，多选优先整题，不定项优先逐项判断 |
| review | 单选同分流，多选和不定项对比整题与逐项结果，只对有分歧的选项做正向和反向核查 |
| adaptive | 先做整题，截断、无效或多选结果不足两项时追加推理 |
| recheck | 在 review 后对风险选项追加两次复核，各自不超过 768 token 和整题预算中的较小值 |
| consensus | 对明确多选的选项分歧做两次短复核，每次最多 24 token |
| grounded | 增加内置卡片，必要时检索课件再复核 |
| retry | 在 grounded 后对风险题独立重答，思考上限与当前受限判断预算相同，最终答案另留 32 token |

表中最后四种模式均可选用 `--notes`。下例用自编笔记演示复核，改用自己的材料时请另选输出目录。

```bash
python -m gpupt.benchmark --input examples/practice.jsonl --output runs/retry-example --profiles original --modes grounded retry --notes examples/notes.jsonl
```

用[历史 171 题](../resources/evaluation/exam171/README.md)比较 17 组配置，执行下面的命令。四档各四种策略，加一组直答。`bounded` 和 `rules` 可以另测，未列入历史 17 组。

```bash
python -m gpupt.benchmark --input resources/evaluation/exam171/benchmark.jsonl --output runs/comparison --profiles fast balanced quality original --modes direct whole route review adaptive
```

## 断点和输出

每次评测使用单独的空目录。中断后在原命令末尾加 `--resume`，一个目录同一时间只运行一个评测进程。已经完成时续跑会重新生成 CSV，无需再启动模型。

```bash
python -m gpupt.benchmark --input examples/practice.jsonl --output runs/example --profiles original --modes review --resume
```

- `checkpoint.jsonl` 逐题写入，首行记录运行指纹。指纹覆盖规范化后的题集及顺序、评分标签、推理参数、包内 Python 源码以及实际存在的模型和服务器可执行文件内容。环境变量通过解析后的参数生效。更换数据、程序或模型时用新目录。指纹不会检测显卡、驱动或动态库变化。
- `predictions.csv` 按配置和题号记录预测、对错、耗时、生成量、调用次数、规则命中与待复核标记。输出省略题面、参考答案和推理文本，仍包含题号和预测，发布前应检查。
- `summary.csv` 每个配置一行。`hits/n` 是正确数和总题数，`accuracy_pct` 是百分比。单选、多选和不定项分别使用 `single_`、`multi_`、`variable_` 前缀，某类没有样本时对应百分比留空。`empty` 统计空答案，`flagged` 统计待复核题数，`forced` 统计强制收尾次数，`escalated` 统计按需追加的题数。`p90_seconds` 取耗时升序排列后第 ⌈0.9 × n⌉ 个值。`total_seconds` 累加各题路由耗时，命令启动和数据读写另计。首次调用模型的题目包含服务启动与载入时间，后续题目复用这个服务。

## 离线复算 3060 历史指标

在仓库根目录运行下列命令，只需 Python 标准库，无需显卡、模型或原始试卷。

```bash
python -m gpupt.audit
```

成功时输出 `Verified 2907 observations, 34 summary rows, 714 numeric metrics.`。命令从 [匿名逐条记录](../results/observations.csv) 读取 171 × 17 条记录，检查每个配置的题目是否齐全、题型和子集标签是否一致，再调用与新评测相同的统计函数，按全量和期末子集重新计算 [历史汇总](../results/summary.csv) 全部 34 行、每行 21 项数值。缺行、重复记录或指标不符时命令以非零状态退出。也可以用 `--results 目录` 检查这两个 CSV 的本地副本。

数据列的含义如下。

- `item` 是打乱顺序后重新分配的 1 至 171 的整数编号。同一题在不同配置间共用编号，可用于配对比较。仓库不含编号映射。
- `config` 为 0 时对应 `base/direct`。1–4、5–8、9–12、13–16 分别对应 `fast`、`balanced`、`quality`、`original`，每组依次为 `whole`、`route`、`review`、`adaptive`。
- `multi`、`final`、`correct`、`empty`、`rule`、`flagged`、`escalated` 均为 0 或 1，分别表示多选、属于期末子集、答对、空答案、命中规则、待复核、按需追加。`seconds` 为估算秒数，`tokens`、`calls`、`forced` 分别为生成量、请求数、强制收尾次数。

复算以已记录的 `correct` 为依据。早期匿名 CSV 省略了题面、参考答案和模型选项，因此只能核对计分标记到汇总的计算。另行收录的[复核实验](../resources/experiments/README.md)保留原题号，可与[评测库](../resources/evaluation/README.md)逐题比对。A6000 复测仅提供汇总，未纳入该命令。

## 如何解读历史记录

[3060 汇总](../results/summary.csv) 含 17 组全量指标和对应的期末子集指标。[A6000 复测](../results/replication.csv) 按同一题号配对，`different` 是两次答案不同的题数，`fixed` 和 `lost` 分别是复测改对和改错的题数。两次都答错也可能改变选项。

| 历史配置 | RTX 3060 Laptop 6 GB | RTX A6000 | 答案变化 | 改对 | 改错 |
| --- | ---: | ---: | ---: | ---: | ---: |
| original / route | 151/171 | 149/171 | 9 | 3 | 5 |
| original / review | 152/171 | 150/171 | 9 | 3 | 5 |
| quality / review | 152/171 | 149/171 | 13 | 4 | 7 |

全量 `past` 按 171 个题号计分，其中单选 135 道、多选 36 道。两个题号的题面相同，共 170 个不同题面。期末子集 `final` 的 72 道已经包含在全量中。开发规则时用过这些题目，评估泛化能力应另留未参与开发的题集，按题面和模板去重。

**历史耗时是估算值。** 两次历史运行使用同一个 Qwen3.5-4B Q4_K_M 文件、llama.cpp CUDA build 13409 和每槽 6144 的上下文，3060 使用 4 槽，A6000 使用 16 槽。同一提示只生成一次长的贪心前缀，在较短预算处截取相应部分并重新给合法候选打分。各策略还会复用相同请求的结果。3060 的短预算解码时间按生成长度比例折算，选项和复核请求每四个一组取最慢值，再按阶段相加。因此 2907 条计分记录包含大量请求复用。

本仓库的评测命令对每道题的每组配置独立调用路由器，使用实际返回的耗时。它能在自有题集上比较同样的策略和预算。由于运行硬件、并发和候选读出方式会影响预测，复跑时应记录模型校验值、程序版本、槽位数和测试环境，避免用历史耗时估算独立评测的总用时。
