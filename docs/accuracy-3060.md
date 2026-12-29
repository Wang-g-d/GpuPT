# 小显存设备上的多选复核与检索

建议先用默认的 `review` 保存一份初答，再对照 `grounded`。下例采用 4B Q4_K_M、四个槽位和每槽 6144 个上下文 token。请先按[快速开始](../README.md#快速开始)准备模型与 llama.cpp，以下示例直接使用[随库提供的讲义](../resources/knowledge/README.md)。

```bash
python -m gpupt --file examples/stream.txt --mode review --profile original
python -m gpupt --file examples/stream.txt --mode grounded --profile original --notes resources/knowledge/slides_structured.jsonl --slots 4 --ctx 6144
python -m gpupt --file examples/stream.txt --mode retry --profile original --notes resources/knowledge/slides_structured.jsonl --slots 4 --ctx 6144
```

只给 `--notes` 使用 BM25，不加载嵌入模型。没有课件也能运行 `grounded`，但不能用课件作第二来源。CPU 部署见[纯 CPU 说明](cpu.md)。

## 哪些情况下会改答案

规则计算器通过校验时直接返回。其他题先执行 `review`。四种可选的复核模式共用初答逻辑，每次只选一种。

| 模式 | 触发条件 | 允许的改动 |
|---|---|---|
| `recheck` | 单选分差较小、强制收尾，或多选存在风险等 | 两轮长复核只改动目标中判断一致的选项，详见[完整流程](rules-and-notes.md) |
| `consensus` | 明确为多选，初答和逐项打分都有结果但选项集合不同，且没有检测到位置引用 | 做两次短复核。补选要求逐项打分支持，且至少一次短复核支持。删选要求两次短复核和逐项打分给出相同的完整集合 |
| `grounded` | 匹配到参考卡片时优先核对该主题，其余题走 `consensus` | 两次带卡片复核的完整集合相同才直接采用。若意见分歧且检索到课件，再做两次课件复核。两次都支持前一轮的同一个答案才修改，并保留复查提示 |
| `retry` | `grounded` 留下待复核标记、强制收尾、空答案、候选分差小于 1 或整题与逐项结果分歧 | 不提供初答，独立重答一次。新答案合法时采用，最终答案受限、不可解析或上下文不足时保留原答案 |

短复核在两种选项顺序下各生成最多 24 个 token，映射回原顺序再比较。任一次答案为空、被强制收尾或触发上下文保护，都保留初答并标记 `needs_review`。程序检测到交叉引用时会跳过短复核。四次投票共用同一个模型，不能视为四次独立验证。

检查 JSON 中的 `rule`、`review_answer`、`bounded`、`recheck_votes`、`slide_votes`、`recheck_changes` 和 `needs_review`。`evidence_ids` 记录被送入模型的资料编号，`reference_sources` 给出内置参考卡片的出处。字段仅在相应分支出现。内置卡片随代码分发，使用时无需联网。

### 核对独立重答

在 JSON 中查看 `grounded_answer`、`retry_risk` 和 `retry`。没有触发时 `retry` 为空。触发后可检查 `retry.evidence_ids`、`retry.forced`、`retry.final_limited` 和 `retry.valid`。思考被强制结束时仍可能生成有效答案。复核有时也会改错，请结合题目检查分歧。

## 可选的向量检索

使用[预建索引](../resources/indices/README.md)时，可跳过建库命令，将最后一行的 `data/slides.npz` 改成 `resources/indices/slides.npz`。建立索引时先退出占用显存的答题服务。构建阶段默认使用 CUDA，也可加 `--cpu`。嵌入模型路径必须显式提供。

```bash
python -m pip install -e ".[vectors]"
python -m gpupt.vectors --notes resources/knowledge/slides_structured.jsonl --server runtime/llama-server.exe --model models/Qwen3-Embedding-0.6B-Q8_0.gguf --output data/slides.npz
python -m gpupt --file examples/stream.txt --mode consensus --notes resources/knowledge/slides_structured.jsonl --vectors data/slides.npz --embedding-model models/Qwen3-Embedding-0.6B-Q8_0.gguf
```

- **建库**。先过滤课件，再逐条编码。索引记录有序编号、过滤后语料摘要、嵌入模型摘要和上下文长度 2048。加载时逐项核对，材料或模型变化后需重建。请妥善保管原文和索引。
- **查询**。需要查询时才启动 CPU 嵌入服务，避免与 4B 答题模型争用显存。可用 `--embedding-server runtime/cpu/llama-server.exe` 指定 CPU 运行时。答题模型继续按原来的 GPU 或 CPU 配置运行。
- **排序**。混合模式对 BM25、余弦相似度和 CUDA 标识符精确匹配分别取前 12 名，按 `1 / (12 + 排名)` 累加。向量通道的余弦阈值为 0.45。加 `--dense-only` 只按向量排名。各通道均先排除疑似题目重叠的材料，最多向模型提供三条片段。自动过滤仍可能漏掉改写后的原题。
- **对照**。GUI 和评测命令也接受这些检索参数。比较不同检索方式时，保持复核方式、模型、上下文和题目顺序一致，为每组指定不同的输出目录。

```bash
python -m gpupt.benchmark --input examples/practice.jsonl --output runs/lexical --profiles original --modes review consensus grounded --notes resources/knowledge/slides_structured.jsonl
```

每题按完整选项集合计分，分别统计单选、多选、改对、改错和总耗时。相同题干或同一模板的改写应放在同一数据分组。参与过卡片或规则设计的题目只能用于回归测试。默认模式的选择应以独立题集的结果为准。

## 规则及参考材料来源

[CUDA Runtime 内存管理](https://docs.nvidia.com/cuda/cuda-runtime-api/group__CUDART__MEMORY.html)和 [cuBLAS 布局](https://docs.nvidia.com/cuda/cublas/index.html#data-layout)用于核对接口规则。[CUDA 最佳实践](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/index.html)、[API 同步行为](https://docs.nvidia.com/cuda/cuda-runtime-api/api-sync-behavior.html)和 [CUDA 二进制工具](https://docs.nvidia.com/cuda/cuda-binary-utilities/index.html)用于编写线程块选择、性能目标、主机内存传输和 cubin 格式的[参考卡片](../gpupt/handbook.py)。
