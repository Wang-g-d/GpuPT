# GpuPT

用 **Qwen3.5-4B Q4_K_M** 在本地练习 GPU 架构与 CUDA 编程选择题。可导入图片、粘贴截图、使用摄像头或输入文字。桌面端先显示可编辑的 OCR 草稿，由你核对后提交。支持单选、多选、不定项和 JSONL 批量评测。

**v0.5.2** 随源码提供[课程知识库、历年试题、训练数据和实验记录](resources/README.md)。[讲义 PDF 和全套切图](https://github.com/Wang-g-d/GpuPT/releases/tag/v0.5.1) 可单独下载。纯 CPU 和 CUDA 均可用，模型、运行库和可选 OCR 依赖准备好后可断网运行。

[课程资料](#课程资料) · [桌面版](#桌面版) · [纯 CPU 部署](docs/cpu.md) · [命令行](#快速开始) · [OCR 录入](docs/experiments-034.md) · [检索与复核](docs/accuracy-3060.md) · [评测](docs/evaluation.md) · [第三方声明](THIRD_PARTY_NOTICES.md)

## 课程资料

| 想做什么 | 从哪里开始 |
| --- | --- |
| 复习课程 | [期末复习路线](resources/study/review.md)含 34 张配图，可跳转到[十个讲义区块](resources/knowledge/README.md#章节索引)查阅 1,422 张幻灯片的转写 |
| 检索知识点 | [知识库](resources/knowledge/README.md)含清洗讲义、双语概念卡、易混概念卡、CUDA 文档卡和两本教材的 4,546 段正文，另附[预建向量索引](resources/indices/README.md) |
| 做题与核对 | [2023–2025 年四套真题与讲评](resources/evaluation/exams/README.md)、[171 题回归集及另三组评测题](resources/evaluation/README.md)、[分卷练习和训练样本](resources/training/README.md) |
| 复查实验 | [逐题结果与对照报告](resources/experiments/README.md)可按题号关联参考答案，含各组检索到的资料编号和复现范围 |

直接阅读资料无需模型。克隆仓库或下载[该版本源码](https://github.com/Wang-g-d/GpuPT/archive/refs/tags/v0.5.2.zip)后，可在根目录执行以下命令。第一条在本地合并 6,215 条检索材料，第二条按需下载并校验 711 页讲义与 1,422 张切图。两条命令相互独立。

```bash
python -m gpupt.materials --combine data/course.jsonl
python -m gpupt.materials --lecture
```

## 桌面版

Windows x64 用户可先安装带 Tk 的 Python 3.10+（推荐 3.12）和 Git，在 PowerShell 里运行以下命令。已下载源码的用户从仓库根目录开始安装依赖即可。

```powershell
git clone https://github.com/Wang-g-d/GpuPT.git
cd GpuPT
python -m pip install -r requirements-ocr.txt
```

**没有独显或只想用 CPU**，执行以下两条命令。默认使用单槽、`fast + whole`，无需 CUDA。也可在界面中手动切换策略。

```powershell
python -m gpupt.fetch --windows-cpu
python -m gpupt.gui --cpu
```

**使用 NVIDIA GPU**，执行以下两条命令。默认使用 `original + retry`。该策略先用规则和知识核验得到初答，仅在出现风险信号时独立重答。显存紧张时可在第二条命令末尾加 `--slots 1`。

```powershell
python -m gpupt.fetch --windows-cuda
python -m gpupt.gui
```

1. 点击「打开图片」「粘贴图片」或「拍照」，也可以直接在右侧编辑题面。文件选择器支持 JPEG、PNG、WebP 和 BMP。
2. 在左侧框住一道完整题目及全部选项，点击「识别文字」。检查题型、数字、否定词、指针符号和下标。
3. 选择预算与策略，点击「确认并作答」。界面显示答案、处理时间、模型调用次数和需要复核的提示。

只想识字时可直接运行 `python -m gpupt.ocr question.jpg --kind single --json`，不需要下载 4B 模型。没有 Tk 的环境可使用这个命令。请仅录入有权处理的材料。

### 使用课程知识库或自己的笔记

第一条命令直接使用随库的清洗讲义。第二条使用上面合并的讲义、教材和卡片。也可换成[自编笔记](examples/notes.jsonl)或自己的 UTF-8 JSONL 文件，每行包含 `slide_id` 和 `text`。只有触发相应复核时才会检索。评测时请将题面、答案与讲评分开存放，避免把它们传给 `--notes`。详见[资料过滤和规则计算](docs/rules-and-notes.md)。

```powershell
python -m gpupt.gui --mode retry --notes resources/knowledge/clean.jsonl
python -m gpupt.gui --cpu --mode retry --profile fast --notes data/course.jsonl
```

## 快速开始

### 1. 不下载模型也能检查安装

纯文本核心只用 Python 3.10+ 标准库。下面命令从克隆仓库开始，已有源码时跳过前两行。在 Linux 上可将 `python` 换成 `python3`。

```bash
git clone https://github.com/Wang-g-d/GpuPT.git
cd GpuPT
python -m unittest discover
python -m gpupt --file examples/occupancy.txt --mode rules --letters
python -m gpupt.audit
```

示例应输出 `C`。线程块上限为 6，每块 128 个线程，在最多 1024 个线程的 SM 上，理论占用率为 6 × 128 / 1024 = 75%。去掉 `--letters` 可查看计算字段、选项轮换次数和模型调用次数。最后一条命令从匿名记录复算历史汇总。

也可以通过 `python -m pip install .` 安装命令行工具，或用 `python -m pip install ".[ocr]"` 安装识别依赖。桌面端和 OCR 入口分别是 `gpupt-gui` 和 `gpupt-ocr`。示例和历史数据保留在仓库内。

### 2. 准备模型和运行库

**Windows x64 纯 CPU**。无需独立显卡或 CUDA。下列命令会校验模型和 CPU 运行包，然后用一题验证模型推理。CPU 运行库独立放在 `runtime/cpu/`，和 CUDA 版共用一份权重。详见[纯 CPU 部署方案](docs/cpu.md)，包括 Linux、离线迁移、内存占用和常见问题。

```powershell
python -m gpupt.fetch --windows-cpu
python -m gpupt --cpu --profile fast --mode whole --file examples/stream.txt
```

**Windows x64 + NVIDIA GPU**，使用支持 CUDA 12.4 的驱动。下载器将约 2.74 GB 的模型放入 `models/`，校验并解压两个 Windows 运行包到 `runtime/`，保留压缩包供重试。

```powershell
python -m gpupt.fetch --windows-cuda
python -m gpupt.fetch --verify
```

**Linux 或自行编译**，先用 `python -m gpupt.fetch` 获取相同模型，配合 [llama.cpp b13409](https://github.com/ggml-org/llama.cpp/releases/tag/b13409) 的 `llama-server`。下面的示例假设已安装 Git、CMake、C++ 工具链和 CUDA Toolkit。

```bash
python -m gpupt.fetch
git clone --depth 1 --branch b13409 https://github.com/ggml-org/llama.cpp.git runtime/llama.cpp
cd runtime/llama.cpp
git rev-parse HEAD
cmake -S . -B build -DGGML_CUDA=ON -DLLAMA_CURL=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release --target llama-server -j 4
export GPUPT_SERVER="$PWD/build/bin/llama-server"
cd ../..
```

实机验证环境为 Windows、Python 3.12、AMD Ryzen 7 5800H 纯 CPU 模式和 RTX 3060 Laptop 6 GB 的 CUDA 模式。

| 依赖 | 固定版本 |
| --- | --- |
| [GGUF 权重](https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/e87f176479d0855a907a41277aca2f8ee7a09523/Qwen3.5-4B-Q4_K_M.gguf) | `Qwen3.5-4B-Q4_K_M.gguf`，2,740,937,888 字节 |
| 模型 SHA-256 | `00fe7986ff5f6b463e62455821146049db6f9313603938a70800d1fb69ef11a4` |
| [llama.cpp](https://github.com/ggml-org/llama.cpp/commit/e2dd959dea2a65f86019e6e99ad0c593d58eded1) | `b13409` · `e2dd959dea2a65f86019e6e99ad0c593d58eded1` |
| [Windows CPU 和 CUDA 12.4 运行包校验值](gpupt/fetch.py) | 下载器在解压前验证 SHA-256 |

已有文件可用 `--model PATH` 与 `--server PATH` 指定，或设置 `GPUPT_MODEL` 和 `GPUPT_SERVER`。`--server` 需要可执行文件路径。运行库还可以放入 `runtime/` 或系统 PATH。自备权重可用 `python -m gpupt.fetch --verify --model PATH` 校验。默认目录相对于当前工作目录。

### 3. 运行真实推理

以下命令默认使用 GPU 配置。纯 CPU 用户在答题和评测命令中都加 `--cpu`，例如 `python -m gpupt --cpu --file examples/stream.txt --mode whole --profile fast`。

```bash
python -m gpupt --file examples/stream.txt --profile original --mode retry --notes examples/notes.jsonl
python -m gpupt --file examples/practice.jsonl --jsonl --letters
python -m gpupt.benchmark --input examples/practice.jsonl --output runs/example --profiles original --modes review
```

第一条处理单题，第二条批量输出字母，第三条写入逐题预测、统计表和可续跑的检查点。每次启动命令都在首次需要模型时加载一次，批量输入可复用同一个服务。推理服务只监听 `127.0.0.1` 的临时端口，随命令退出。准备好权重和运行库后可断网使用。

- 文本命令行沿用 `--profile original --mode review`，和桌面端的默认设置不同。希望减少调用可试 `--mode route`，优先快速试跑可选 `--profile fast`。
- GPU 默认 4 个槽，CPU 默认 1 个槽，每槽 6144 tokens，6 个 CPU 线程。GPU 默认 `--gpu-layers 99`，`--cpu` 禁用 GPU 卸载。显存紧张时先加 `--slots 1`，必要时减少 GPU 层数。长题报上下文不足时提高 `--ctx` 或降低预算。
- `--letters` 每题一行，空答案显示 `?`。默认 JSON 中的 `needs_review` 表示决策仍存在分歧或无答案，`forced` 记录强制收尾次数。即使没有标记也可能答错。
- 自编样例在一次 Windows 3060 实测中，默认配置依次返回 `C / D / AC / D / B / AB`，答对 5/6。第二题同一 CUDA 流按提交次序执行，参考答案为 `B`。这组样例用于检查流程，数量太少，不能估计泛化准确率。

### 4. 添加自己的题目

把题型标记、题干和每行一个的选项保存为 UTF-8 文本，例如 `question.txt`。

```text
【单选】一个 warp 有 32 个活跃线程，每线程读取一个不同的 4 字节整数。忽略事务开销，有效数据共多少字节？
A. 32
B. 128
C. 256
D. 512
```

```bash
python -m gpupt --file question.txt --letters
```

也可以从标准输入读取。题型可写为 `【单选】`、`【多选】`、`【不定项】`，或用 `--kind single|multi|variable` 指定。选项必须从 A 连续编号，支持 3 至 5 项。批量格式见 [6 道原创练习](examples/practice.jsonl)。答题命令忽略 `gold`，评测命令只在校验和计分时使用参考答案。

## 推理逻辑

1. **规则求解**。尝试线程映射、占用率、SIMT 和课程计算规则。循环移动全部选项并映射回答案原位置。规则在轮换后不一致就放弃，多个有效规则互相冲突就交给模型。
2. **按题型分流**。单选在合法字母中比较分数，多选优先整题结论，不定项优先逐项 YES/NO。`direct` 基线跳过规则，直接生成最多 12 tokens。
3. **双向复核**。`review` 对多选和不定项同时检查整题结论与逐项判断。仅在有分歧的选项上分别询问“应包含”和“应排除”。统一正负方向后，两次对数概率差同号且绝对值均至少为 1.0 才允许改动。若改动会清空答案，保留原选择并标记待复核。
4. **参考资料与独立复核**。`grounded` 使用内置参考卡片和可选的课件检索。`retry` 在此基础上检查分差、输出截断、答案分歧和待复核标记。触发时模型重新阅读题面，不接收前一次选择。最终输出无效或独立复核上下文不足时保留初答。有效回答仍可能出错。

预算、路由和调用统计见 [router.py](gpupt/router.py)，模型接口见 [backend.py](gpupt/backend.py)，复核逻辑见 [decisions.py](gpupt/decisions.py)。默认贪心生成、种子 42。在受限读出步骤，所有合法候选获得相同偏置，通过候选分数排序作答。

## 历史结果

### 为什么桌面 GPU 版采用 retry

在[同一次 171 道文本题对照](resources/experiments/retry/report.md)中，`original + grounded` 答对 160 道，`original + retry` 答对 **162 道（94.74%）**。后者改对 4 道、改错 2 道。该实验使用 Q4_K_M、llama.cpp b13409、4 槽、每槽 12,288 token 和[原始讲义检索](resources/knowledge/slides_structured.jsonl)。默认桌面端每槽 6,144 token。以上是历史推理结果，未计入 OCR 误差，也不代表当前发布包在其他材料上的准确率。

### 早期版本对照

在 171 条历史记录上按选项集合完全匹配计分，其中单选 135 条，多选 36 条。两个编号的题面相同，共 170 个不同题面。部分题目参与过规则开发，以下结果适合比较配置，评估新题请另设独立测试集。

| 配置 | RTX 3060 Laptop | 单选 | 多选 | RTX A6000 |
| --- | ---: | ---: | ---: | ---: |
| direct | 82/171 (47.95%) | 70/135 | 12/36 | 82/171 |
| original / route | 151/171 (88.30%) | 126/135 | 25/36 | 149/171 |
| **original / review** | **152/171 (88.89%)** | **126/135** | **26/36** | **150/171** |

用[往年题面与参考答案](resources/evaluation/exam171/README.md)可以重新推理这 171 题。`python -m gpupt.audit` 可以在无 GPU 环境下从 2,907 条[匿名逐条指标](results/observations.csv)复算 34 行[历史汇总](results/summary.csv)。早期匿名记录未提供与原题号的对应表。[A6000 对照](results/replication.csv)仅含汇总。

历史扫预算时复用了长生成前缀并折算耗时。本仓库的评测入口分别运行每个配置并实际计时。硬件、并发及解码过程均可能改变预测。详见[完整 17 组对照命令、续跑和计时口径](docs/evaluation.md)。

## 从旧版升级

原仓库 `GPU-P0-Q4` 已更名为 `GpuPT`。原有克隆可以在项目根目录更新远程地址。

```bash
git remote set-url origin https://github.com/Wang-g-d/GpuPT.git
git pull --ff-only
```

新命令使用 `python -m gpupt`。旧的 `python -m p0q4`、`p0q4.fetch`、`p0q4.benchmark`、`p0q4.audit` 和 `P0Q4_MODEL`、`P0Q4_SERVER` 仍可用。安装过旧版 Python 发行包时，建议使用新虚拟环境安装 `GpuPT`。已有 GGUF 可复用。新版代码和运行设置会改变评测指纹，请为新评测另选输出目录。

## 来源

部分课程解析与计算规则改编自 [UCAS-GPU-Study-Flow](https://github.com/Wzhongkai/UCAS-GPU-Study-Flow)，保留其 [MIT 许可和出处](THIRD_PARTY_NOTICES.md)。模型和 llama.cpp 由用户从上游获取，分别遵循对应项目的许可。
