# 规则计算器与可选的课件复核

命令在仓库根目录执行。文本入口默认的 `review` 可以独立使用，不需要准备知识库。

## 先看一道规则题

将以下内容保存为 `graph.txt`。

```text
[Select one.] CFG entry S, only exit T. Edges S->H, H->L, H->R, L->J, R->J, J->T. What is the immediate dominator of J?
A. L
B. H
C. S
D. R
```

```bash
python -m gpupt --file graph.txt --mode rules
```

两条分支从 H 分开，在 J 汇合。S 和 H 都支配 J，距离 J 最近的严格支配点是 H，故返回 B。检查 JSON 中的 `rule.solver`、`rule.reason`、`rule.fields` 和 `rule.rotations`。本题应显示 `cfg` 和 3 次轮换，模型调用次数 `calls` 为 0。只想看答案可以加 `--letters`，规则放弃时会输出 `?`。

## 怎样决定是否采用计算结果

[调度器](../gpupt/rules.py)把题干和选项交给各计算器。计算器接受受限的表达式与结构化条件，不运行输入中的 CUDA 或 Python 程序。它先计算目标，再把计算结果匹配到选项。单选需要唯一匹配。对于支持的多选，所有选项必须都能独立核算。

调度器会循环移动选项并重新计算。每次把新字母映射回原顺序后，答案都必须一致。多个通过检查的计算器若互相冲突，调度器放弃直接作答。轮换只能检查位置依赖，无法证明题意或 OCR 一定正确。`rules` 模式在此结束，`review`、`recheck`、`consensus`、`grounded` 和 `retry` 在规则放弃后继续调用模型。`direct` 跳过规则。

| 模块 | 可计算的量 | 关键条件和边界 |
|---|---|---|
| [stencil](../gpupt/stencil.py) 和 [course_checks](../gpupt/course_checks.py) | 单点卷积、移位、加权平均、中心差分、halo 数量、包含或跳过补零的乘法次数、平均读取次数 | 显式同尺寸符号题需要步长 1、中心对齐、补零、掩码不翻转，掩码长度 `m=2r+1`、`n≥r`。遇到不支持的约定或重复等价答案放弃 |
| [tiles](../gpupt/tiles.py) | 方形 tile 的输入读量、边界装载分歧、每线程多输出的共享内存、连续分段的索引与边界 | 默认矩阵边界题按课堂常规行主序和 x 连续、每线程装载一项、32 lane 的 warp 计算。非标准布局或未明确对齐的突发数题放弃 |
| [cfg](../gpupt/cfg.py) | 支配集、后支配集、直接支配点、直接后支配点、出度为 2 的节点数、目标支配源定义下的回边 | 显式边表、单入口和唯一出口。入口可达所有节点，各节点均能到达出口。不能从缺失的图片推断边 |
| [transactions](../gpupt/transactions.py) | 活跃 lane 的字节范围、跨扇区访问、去重字节数、理想带宽 | 扇区覆盖按每个字节求并集。DRAM 吞吐量另需明确的对齐、突发复用与并发条件 |
| [banks](../gpupt/banks.py) | bank 使用数、同字广播、服务轮次、padding 的行跨度与容量 | 指定 bank 映射和每轮服务能力，按每个 bank 内的不同字地址数求最大值。支持可完整核算的多选等式 |
| [extra_math](../gpupt/extra_math.py) | 有效带宽、DRAM 突发、DDR 峰值、Roofline、分块访存、二维卷积分歧、归约、MPI 负载 | 检查单位、对齐、线程映射与同步条件。不能仅凭算法名称推断归约方式 |
| [api_facts](../gpupt/api_facts.py) | 内存分配与释放配对、拷贝方向、传统 cuBLAS 矩阵布局 | 区分支持某个拷贝方向与实际并发。排除 cuBLASLt 的可配置布局等情况 |

例如，长度为 n 的一维输入在两端各补 r 个零，滑动 n 个窗口。完整计算是 `n·m` 次乘法。跳过补零时每侧会省下 `1+…+r` 次，共得到 `n·m−r(r+1)`。对方形二维输入，行列有效配对独立，乘法数是 `[n·m−r(r+1)]²`。如果题目明确要求补零也乘，就应使用 `n²·m²`。公式比较会处理等价写法。

## 什么时候检索课件

仅提供 `--notes` 时，[SlideIndex](../gpupt/evidence.py) 使用 BM25 倒排索引，无需向量模型。可在 `recheck`、`consensus`、`grounded` 和 `retry` 下使用。下文以 `recheck` 和 BM25 为例。其他复核方式和可选的向量检索见[本地复核说明](accuracy-3060.md)。

```bash
python -m gpupt --file question.txt --mode review
python -m gpupt --file question.txt --mode recheck
python -m gpupt --file question.txt --mode recheck --notes resources/knowledge/slides_structured.jsonl
```

也可换成自己的 UTF-8 JSONL，每行一个课件片段。`text` 必须是字符串，`slide_id` 可省略，默认使用行号。示例只说明格式。

```json
{"slide_id":"notes-01","text":"A shared memory bank may broadcast the same word to multiple lanes. Different word addresses mapped to the same bank may require multiple service rounds."}
```

1. **建立索引。** 启动时逐行读取，过滤过短、重复、带答案字段、像选择题或包含部分控制标记的片段。英文标识符按词提取，中文按相邻两个汉字切分，使用 Unicode NFKC 和小写化。独立数字、运算符及单字母变量不参与检索。记录词频、文档长度和倒排表，进程退出后不保留索引。自动过滤不能保证排除所有相似题。
2. **完成初答。** [Router](../gpupt/router.py) 先走 `review`。规则命中直接返回。单选以受限打分为主，失败时补整题作答。多选结合整题和逐项打分，先对分歧选项做双向核验。这个阶段不查资料。
3. **挑选复核目标。** [targets](../gpupt/recheck.py) 在单选出现强制收尾、分差绝对值小于 1 或空答案时复核整个选择。多选先纳入待核验或有分歧的选项。若强制收尾、已选少于两项，或某个未选项分差绝对值小于 1，还会纳入相应的未选项。分差是模型候选得分之差，不是校准后的正确概率。目标为空时不会检索。
4. **排序和筛选。** 查询采用原始题干和全部选项，词项去重。题干词权重 1，仅出现在选项里的词权重 0.45。BM25 使用 `k1=1.2`、`b=0.75`。稀有词得分较高，重复出现的收益逐渐变小，文档长度参与归一化。至少要匹配两个不同的有效词。跳过包含较长完整题干或至少两个较长选项的片段。取最多 3 条，每条合并空白后最多保留开头 360 个字符。
5. **把资料交给模型。** 两轮额外请求共用这批片段，插在提示语和题目之间，明确标为可忽略的参考材料。第一轮核对条件、单位和否定，第二轮尝试反驳各选项，安全时轮换一次选项。每轮生成上限取 768 和当前整题预算的较小值。检索不到资料仍可做无资料复核。
6. **合并答案。** 字母先映回原顺序。单选要求两轮答案有效且相同。多选只修改目标集合内两轮判断一致的选项，集合外保留初答。任一轮答案无效就保留初答并标记复查。模型权重保持不变。两轮使用同一模型和相同证据，不能视为独立证明。

## 怎样检查一次检索

保留 JSON 输出，不加 `--letters`。`review_answer` 是初答，`recheck_targets` 是可以修改的字母，`evidence_ids` 是实际提供的课件编号，`recheck_votes` 是映射回去的两轮答案，`recheck_changes` 是最终改动的字母。规则直接命中时可以没有这些字段。`needs_review` 为真时建议人工核对。仅凭检索到的页号无法断定资料足以支持答案。

如果只想预览某道文本题能找到哪些资料，可以用下列脚本。它直接调用索引，不加载答题模型，也不代表正式流程一定会触发检索。

```python
from pathlib import Path
from gpupt.decisions import parse_input
from gpupt.evidence import SlideIndex

question = parse_input(Path("examples/stream.txt").read_text(encoding="utf-8-sig"))
index = SlideIndex("resources/knowledge/slides_structured.jsonl")
for slide_id, excerpt in index.lookup(question):
    print(slide_id, excerpt)
```

更换检索算法时应固定同一批题、同一复核目标、提示、模型和预算。同时比较无复核、复核无资料、复核有资料三组，分别统计改对、改错、未改变和调用次数。在未参与规则开发的新题上验证后，再决定是否更改默认模式。
