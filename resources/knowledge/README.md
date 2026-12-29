# GPU 架构与编程课程知识库

在仓库根目录运行以下命令，可在界面中使用原始讲义检索。先按[部署说明](../../README.md)准备模型、运行库和 OCR 依赖。纯 CPU 版可加 `--cpu`，桌面端如果选用 `whole` 就不会调用资料检索。

```powershell
python -m gpupt.gui --mode retry --profile original --notes resources/knowledge/slides_structured.jsonl
python -m gpupt --cpu --mode retry --profile fast --notes resources/knowledge/clean.jsonl --file examples/stream.txt
```

## 检索文件

每行是一个 UTF-8 JSON 对象，至少包含 `slide_id` 和 `text`。每次 `--notes` 选择一份文件。下表的可索引数使用本版本的 [SlideIndex](../../gpupt/evidence.py) 核验。查询时还会按题面过滤重叠内容。原始讲义与清洗版内容重叠，不建议合并用作两份证据。

| 可选文件 | 原始条数 | 可索引条数 | 来源及用途 |
|---|---:|---:|---|
| [slides_structured.jsonl](slides_structured.jsonl) | 1,422 | 1,305 | 讲义全文 OCR 与课程区块、页码、上下半页、置信度。原始检索对照使用此版 |
| [clean.jsonl](clean.jsonl) | 1,182 | 1,182 | 清理导航页、练习和少文字页面后合并重复页。`sources` 对应原始页面编号 |
| [astra_core.jsonl](astra_core.jsonl) | 324 | 324 | [双语概念卡的整理方法](astra_notes.md)，依据 522 页讲义，`sources` 可回查课件。模型整理可能出错 |
| [confusions.jsonl](confusions.jsonl) | 139 | 139 | 35B 模型基于双语概念卡与讲义整理的易混点。`parent` 对应双语卡，`sources` 对应原页。由同一模型二次筛选，仍需人工核实 |
| [official.jsonl](official.jsonl) | 24 | 24 | 参照 11 个 NVIDIA CUDA 文档页面手工摘写，`sources` 指向原网页，`section` 给出章节。在线文档会更新 |
| [book.jsonl](book.jsonl) | 4,546 | 4,546 | 两本英文教材的检索片段。按 `title`、`location`、`fragments` 和 `sources` 回查 |

## 合并检索

在仓库根目录运行 `python -m gpupt.materials --combine data/course.jsonl`。合并顺序为清洗讲义、双语概念卡、易混概念卡、教材、CUDA 文档卡。共 6,215 条，保留来源字段。程序检查编号和可索引性，并拒绝覆盖已有文件。通过 `--notes data/course.jsonl` 启用 BM25 检索。

[预建向量索引](../indices/README.md)只匹配原始讲义。合并顺序与历史 P1-4 的输入一致，各组差异见[实验记录](../experiments/README.md)。

## 讲义原件

来源为中国科学院大学《GPU 架构与编程》2026 秋季合订讲义，共 711 个 PDF 页，每页上下各一张，原作者和单位保留在各讲首页。运行 `python -m gpupt.materials --lecture` 获取 `resources/lecture/lecture.pdf` 和 `resources/lecture/slides/`。程序会校验文件并保留压缩包，也可从 [v0.5.1 附件](https://github.com/Wang-g-d/GpuPT/releases/tag/v0.5.1) 单独下载。只有查看原件时才需要此下载。检查公式、双栏代码、掩码、图例和小数点时请以原图为准。

上半页的编号为 PDF 页码乘 2 减 1，下半页则为 PDF 页码乘 2。例如第 6 页上半页对应 [slide_0011](../study/figures/slide_0011.png)。[复习路线](../study/review.md) 的 34 张图已随源码提供。

## OCR 与质量检查

- [slides_index.json](slides_index.json) 保留原始切分边界和图片尺寸，`file` 字段相对于解包后的 `resources/lecture/`。
- [slides_ocr.jsonl](slides_ocr.jsonl) 与结构化版逐页正文一致，另有每页文字框数 `n_boxes`。两者不能重复累计。
- [slide_boxes.jsonl](slide_boxes.jsonl) 顺序汇合 1,422 份逐页 JSON。第 n 行对应第 n 张图。`boxes` 和 `ordered` 分别为原始与排序后识别框，使用原图像素坐标。
- [problem_slides.json](problem_slides.json) 记录字数、低分、低置信框及图表页五类筛选结果，部分页面多次出现。详见[提取报告](extract_report.md)。
- [sha256.txt](sha256.txt) 为数据文件的 SHA-256，校验路径相对于本目录。原文件的换行符已保留。

## 教材和整理方法

讲义清理共剔除 156 张导航、书目等页面，36 张疑似练习页，32 张 OCR 噪声较大或文字不足的页面，归并 16 张重复页。保留多个来源编号，代码和数字不同的页分开处理。索引筛选与[主题导航](../study/extracted_usage.md)划分正文的标准不同，因此数字有别。

教材资料参考 [UCAS-GPU-Study-Flow 的书籍索引](https://github.com/Wzhongkai/UCAS-GPU-Study-Flow/tree/b790246f0941478d275ea3491ce6ea77ac0e525c/data)。`book:N` 表示该版本索引中从 1 起算的对象序号，`fragments` 保留条目键。片段来自以下两本书。

- *General-Purpose Graphics Processor Architecture* (2018)，`book3` 的 PDF 第 21–121 页，878 条。
- *Programming Massively Parallel Processors*（第 4 版），`book6-53` 至 `book6-1690` 中的正文，3,668 条。

整理时合并相邻窗口中的重复文本，修复部分断词，略去书目、练习、索引和残句，再按英文句子拆成检索片段。邻近段落或插图可能影响含义。引用具体观点时请标注原讲义页码、教材书名和章节或官方文档链接，保留原作者及出版者归属。

本项目提供检索与校对功能。讲义、教材、引用文档及其中的插图由各自权利人享有相应权利。仓库的代码许可不扩展到这些资料，本项目不授予下游再分发许可。

## 章节索引

| 课程区块 | 幻灯片编号 | 页数 |
|---|---|---:|
| [第一课 · 课程介绍、GPU简介](pages/lecture-01.md) | slide_0001–slide_0032 | 32 |
| [第二课 · GPU架构简介](pages/lecture-02.md) | slide_0033–slide_0136 | 104 |
| [第三课 · CUDA编程（一）](pages/lecture-03.md) | slide_0137–slide_0270 | 134 |
| [第四课 · CUDA编程（二）](pages/lecture-04.md) | slide_0271–slide_0359 | 89 |
| [第五课 · CUDA编程（三）](pages/lecture-05.md) | slide_0360–slide_0513 | 154 |
| [第六课 · CUDA编程（四）](pages/lecture-06.md) | slide_0514–slide_0668 | 155 |
| [第七课 · 大模型的GPU编程](pages/lecture-07.md) | slide_0669–slide_0785 | 117 |
| [第八、九课 · GPU架构简介（二）](pages/lecture-08.md) | slide_0786–slide_0976 | 191 |
| [第十、十一课 · GPU架构简介（三）](pages/lecture-09.md) | slide_0977–slide_1323 | 347 |
| [第十三、十四课 · GPU架构简介（四）](pages/lecture-10.md) | slide_1324–slide_1422 | 99 |
