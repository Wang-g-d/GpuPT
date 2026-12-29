# 离线 OCR 与推理对照

下列录入方式包含在 v0.5.0，早期版本的推理结果保留作对照。CPU 和 CUDA 共用识别与手动校对流程。

## 离线图像录入

Python 3.10+，桌面程序需要 Tk。先在联网环境准备依赖与模型。OCR 和相机是可选功能，不影响纯文本命令。

```bash
python -m pip install -r requirements-ocr.txt
python -m gpupt.ocr question.jpg --question 2 --kind single --json
python -m gpupt.gui --cpu --file question.jpg
```

不需要题号时省略 `--question`。也可用 `--crop 20 50 1020 850` 指定左、上、右、下像素坐标。桌面端支持粘贴、导入、拍照、框选及手动编辑。先核对类型和题目完整性，再手动确认答题。相机索引由 `--camera` 指定。应用默认不保存拍摄内容。请只录入有权处理的材料，并遵守课程和考试要求。

桌面 GPU 入口为 `python -m gpupt.gui`，默认 `original + retry`。CPU 入口加 `--cpu`，默认 `fast + whole`。两者都允许手动切换。OCR 命令返回的 `valid` 只表示识别出了题型和完整结构。题型缺失时会输出待编辑文本并以状态码 2 退出。

识别阶段使用 RapidOCR 自带的 PP-OCRv4 ONNX 模型。优先核对 `&`、`*`、下划线、比较符、否定词、数组下标和所有数字。结构校验通过不等于题面正确。低置信度提示按行计算，不能排除高置信度误识别。图片中有示意图、公式或复杂排版时请对照原图。

## 推理对照

- 基准组采用 v0.2.0 的 `original / review`。
- 首轮规则组只更新单点卷积，检查显式步长、翻转、补零、掩码长度与下标约定。后续版本还增加[分块计算、卷积公式、控制流图、访存和共享内存规则](rules-and-notes.md)。比较时应分开记录两次代码快照。
- `recheck` 先执行规则组，再对有强制收尾、分差过小的单选及有分歧或可能漏项的多选追加两次独立作答。无位置引用时第二次循环移动选项，随后映射回原序。两次都有效且同意某个被复核选项才改动，绝不强凑选项数量。待复核标记保留。
- `recheck --notes` 为后续知识库实验的词法检索对照。只给追加请求提供最多三条本地 BM25 片段。输入是 UTF-8 JSONL，每行含 `text` 和可选的 `slide_id`。不接受带答案字段的题目作为证据；会过滤疑似练习页和匹配的原题。自动过滤不能排除所有相似内容，发布成绩前需人工复核引用来源。

- `consensus` 只处理明确多选的分歧。`grounded` 在此基础上为特定主题添加有来源的参考材料。两者可单独使用，也可搭配 BM25、向量或混合检索。[详见配置和评估方法](accuracy-3060.md)。

```bash
python -m gpupt --file examples/stream.txt --mode recheck
python -m gpupt.benchmark --input examples/practice.jsonl --output runs/new-check --modes review recheck
python -m gpupt.benchmark --input examples/practice.jsonl --output runs/with-notes --modes recheck --notes resources/knowledge/slides_structured.jsonl
```

以上为独立使用示例。分开保存不同语料、不同硬件及版本的断点。正式对照应锁定相同权重、推理引擎、硬件、并发与题集，报告改对、改错和净增。历史题参与了规则开发，评估新题泛化需要额外留出的不同模板。

## 识别评测

真实照片与合成图分开记录。合成样本使用固定种子，从去重后的题面中各抽取 12 道单选和多选，在相同题面上生成清晰版及倾斜版。题型来自输入元数据，故不衡量自动题型识别。记录解析率、选项完整率、数字及符号一致率和耗时。端到端评测分别以全部 24 道为分母，解析失败计错，并和这 24 道的纯文本结果配对。合成图片不能代替实拍测试。
