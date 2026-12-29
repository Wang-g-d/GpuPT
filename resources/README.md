# GpuPT 课程资料库

从[复习路线](study/review.md)读起，或按[讲义章节](knowledge/README.md#章节索引)查找原页。所有文本、训练题、评测题、实验表和向量索引均随 Git 仓库提供。安装 Python 包不会把这个目录复制到环境中，以下命令请在克隆或解压后的仓库根目录执行。

| 目录 | 内容 | 如何使用 |
| --- | --- | --- |
| [knowledge](knowledge/README.md) | 1,422 张幻灯片的 OCR、版面框、1,182 条清洗讲义、324 张双语概念卡、4,546 段教材正文、24 张 CUDA 文档卡 | 用 `slide_id` 查原页，教材另有书名、位置和原始片段编号 |
| [study](study/README.md) | 课程大纲、复习稿、34 张配图、73 个主题段 | 直接阅读 Markdown |
| [indices](indices/README.md) | 讲义向量与两份评测查询缓存 | 仅 `slides.npz` 可传给 `--vectors`，匹配原始讲义 |
| [evaluation](evaluation/README.md) | 171 道往年题、412 道开发题、50 道模拟题、48 道调参题，另有[四套真题与讲评](evaluation/exams/README.md) | 自测用 `questions.jsonl`，计分用 `benchmark.jsonl` |
| [training](training/README.md) | V9_EN 前十套、V10、V10R 各 500 题，另有 Think100 教师短解对照 | 按题族隔离，Think100 与调参题均取自 V10R |
| [experiments](experiments/README.md) | 复核、检索、提示词与多选实验的统计和逐题预测 | 用 `uid` 关联评测题，查看不同配置的答案和引用 |

## 只读资料和校验

第一条命令使用 Python 标准库核对资料摘要、题号、答案、来源与历史计分。第二条检查向量和语料的对应关系，需要 NumPy。两项检查都不调用模型。

```bash
python -m unittest tests.test_course_data
python -m unittest tests.test_course_vectors
```

## 启用检索

合并知识库时只读清洗讲义、概念卡、教材和 CUDA 文档卡，保留原始出处。第一条命令离线运行一次即可。第二条需要按[安装说明](../README.md#快速开始)准备模型和运行库，纯 CPU 用户可追加 `--cpu`。

```bash
python -m gpupt.materials --combine data/course.jsonl
python -m gpupt --file examples/stream.txt --mode retry --notes data/course.jsonl
```

要单独检索教材，可将第二条命令的路径改为 [resources/knowledge/book.jsonl](knowledge/book.jsonl)。原始讲义与清洗版互有重复，合并时只取清洗版。评测题面、标答、讲评和训练记录均与检索语料分开。

## 下载讲义原件

在 [v0.5.1 发布页](https://github.com/Wang-g-d/GpuPT/releases/tag/v0.5.1) 可分别下载 [711 页 PDF](https://github.com/Wang-g-d/GpuPT/releases/download/v0.5.1/lecture.pdf)、[1,422 张 PNG 压缩包](https://github.com/Wang-g-d/GpuPT/releases/download/v0.5.1/lecture-slides.zip)和[校验清单](https://github.com/Wang-g-d/GpuPT/releases/download/v0.5.1/SHA256SUMS.txt)。也可执行以下命令自动下载、校验并解压。保留 PDF、ZIP 和图片共需约 387 MB。

```bash
python -m gpupt.materials --lecture
```

默认位置为 `resources/lecture/`。可用 `--directory` 指定其他目录。重复运行会校验已有文件并补齐缺失图片。若提示内容冲突，请先检查已有文件。

## 来源与使用范围

项目维护者已确认本版本获准公开分发所收录的讲义、试题及两本教材的正文片段。作者、出版者和资料提供方保留相应权利。本次公开分发不额外授予下游再分发许可。引用时请保留原作者、书名、讲义页码和原始来源。GPU-Course-Lab 的原创题目、解析和编排沿用非商用学习研究说明。详见[第三方声明](../THIRD_PARTY_NOTICES.md)。

本目录收录 GpuPT 实际使用的课程资料。外部对照系统的整库备份、其他书籍、个人记录、原始运行日志和模型权重不在其中。部分历史实验使用的易混概念卡仅留有[统计及摘要](experiments/knowledge/teacher_stats.json)，复现范围见[实验说明](experiments/README.md)。
