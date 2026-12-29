# 讲义向量索引与评测查询缓存

使用 `--vectors` 时请选择 [slides.npz](slides.npz)。只做 BM25 检索时，传入 [结构化讲义](../knowledge/slides_structured.jsonl) 的 `--notes` 路径即可，无需安装 NumPy 或准备嵌入模型。

| 文件 | 矩阵形状 | 每行对应的内容 |
| --- | --- | --- |
| [slides.npz](slides.npz) | 1,305 × 1,024 | `vectors` 按 [SlideIndex](../../gpupt/evidence.py) 过滤后的顺序排列，`ids` 记录对应的幻灯片编号 |
| [exam.npz](exam.npz) | 171 × 1,024 | `query` 按 [往年题](../evaluation/exam171/questions.jsonl) 的行序排列，保留重复题面 |
| [dev.npz](dev.npz) | 18 × 1,024 | `query` 对应历史实验中初答出现分歧的 18 道[开发题](../evaluation/dev412/questions.jsonl)，行序见 [dev_ids.json](dev_ids.json) |

## 使用讲义索引

先按[部署说明](../../README.md)准备答题模型与 llama-server。查询编码使用 `Qwen3-Embedding-0.6B-Q8_0.gguf`，需要另行准备，文件 SHA-256 为 `06507c7b42688469c4e7298b0a1e16deff06caf291cf0a5b278c308249c3e439`。以下命令在仓库根目录执行。

```bash
python -m pip install -e ".[vectors]"
python -m gpupt --file examples/stream.txt --mode retry --notes resources/knowledge/slides_structured.jsonl --vectors resources/indices/slides.npz --embedding-model models/Qwen3-Embedding-0.6B-Q8_0.gguf
```

加载时程序核对过滤后的编号顺序、讲义正文摘要、嵌入模型摘要和嵌入上下文长度 2,048。复核触发检索时才编码新题。切换到清洗版讲义、教材或其他嵌入模型时，请按[向量检索说明](../../docs/accuracy-3060.md#可选的向量检索)重建索引，输出到单独的文件。

## 离线核对

两份查询缓存用于复查历史检索实验，不能传给 `--vectors`。缓存只含查询矩阵和校验键。校验键由讲义索引文件的 SHA-256、[查询指令](../../gpupt/vectors.py)和按行排列的题干与选项计算，未使用参考答案。

安装 NumPy 后可直接运行[核对测试](../../tests/test_course_vectors.py)，无需模型或显卡。

```bash
python -m unittest tests.test_course_vectors
```
