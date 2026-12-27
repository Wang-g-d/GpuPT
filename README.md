# GpuPT

用 **Qwen3.5-4B Q4_K_M** 在本地解答 GPU 架构与 CUDA 编程选择题。P0 先用可校验的计算规则处理一部分题，再按题型选择整题推理、受限打分或双向复核。支持单选、多选和不定项，接受 UTF-8 文本和 JSONL。

这里发布的是**推理与评测代码**。模型使用公开的 GGUF，无需训练、LoRA、在线 API 或课程检索库。输入从已转写的题面开始，图片和 PDF 请先转成文字。

[快速开始](#快速开始) · [纯 CPU 部署](docs/cpu.md) · [推理逻辑](#推理逻辑) · [历史结果](#历史结果) · [详细评测说明](docs/evaluation.md) · [第三方声明](THIRD_PARTY_NOTICES.md)

## 快速开始

### 1. 不下载模型也能检查安装

需要 Git 和 Python 3.10 或更高版本。Python 运行时只用标准库。下面命令都在仓库根目录执行，在 Linux 上可将 `python` 换成 `python3`。

```bash
git clone https://github.com/Wang-g-d/GpuPT.git
cd GpuPT
python -m unittest discover
python -m gpupt --file examples/occupancy.txt --mode rules --letters
python -m gpupt.audit
```

示例应输出 `C`。线程块上限为 6，每块 128 个线程，在最多 1024 个线程的 SM 上，理论占用率为 6 × 128 / 1024 = 75%。去掉 `--letters` 可查看计算字段、选项轮换次数和模型调用次数。最后一条命令从匿名记录复算历史汇总。

也可以通过 `python -m pip install .` 安装命令行工具 `gpupt`、`gpupt-fetch` 和 `gpupt-benchmark`。示例和历史数据保留在仓库内。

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
python -m gpupt --file examples/stream.txt --profile original --mode review
python -m gpupt --file examples/practice.jsonl --jsonl --letters
python -m gpupt.benchmark --input examples/practice.jsonl --output runs/example --profiles original --modes review
```

第一条处理单题，第二条批量输出字母，第三条写入逐题预测、统计表和可续跑的检查点。每次启动命令都在首次需要模型时加载一次，批量输入可复用同一个服务。推理服务只监听 `127.0.0.1` 的临时端口，随命令退出。准备好权重和运行库后可断网使用。

- 默认 `--profile original --mode review`。希望减少调用可试 `--mode route`，优先快速试跑可选 `--profile fast`。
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

预算、路由和调用统计见 [router.py](gpupt/router.py)，模型接口见 [backend.py](gpupt/backend.py)，复核逻辑见 [decisions.py](gpupt/decisions.py)。默认贪心生成、种子 42。在受限读出步骤，所有合法候选获得相同偏置，通过候选分数排序作答。

## 历史结果

在 171 条历史记录上按选项集合完全匹配计分，其中单选 135 条，多选 36 条。两个编号的题面相同，共 170 个不同题面。部分题目参与过规则开发，以下结果适合比较配置，评估新题请另设独立测试集。

| 配置 | RTX 3060 Laptop | 单选 | 多选 | RTX A6000 |
| --- | ---: | ---: | ---: | ---: |
| direct | 82/171 (47.95%) | 70/135 | 12/36 | 82/171 |
| original / route | 151/171 (88.30%) | 126/135 | 25/36 | 149/171 |
| **original / review** | **152/171 (88.89%)** | **126/135** | **26/36** | **150/171** |

**复现范围**。仓库包含完整推理代码、公开样例、[匿名逐条指标](results/observations.csv)、[历史汇总](results/summary.csv)和 [A6000 对照](results/replication.csv)。`python -m gpupt.audit` 可以在无 GPU 环境下核对 2,907 条记录聚合出的 34 行统计。原始试卷和答案未随仓库发布，匿名指标只支持核算统计量。要重新推理这 171 题并独立验证答案，需要自行提供获准使用的相同题面和标签。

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
