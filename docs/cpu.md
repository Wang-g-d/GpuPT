# GpuPT 纯 CPU 部署

没有独立显卡的电脑可以直接运行 GpuPT。CPU 版使用同一份 Qwen3.5-4B Q4_K_M 权重，保留规则求解、题型分流、双向复核和批量评测。无需 CUDA、PyTorch 或在线 API。首次准备文件需要联网，之后可以离线使用。

[Windows 快速安装](#windows-快速安装) · [Linux 编译安装](#linux-编译安装) · [速度与内存](#速度与内存) · [离线迁移](#离线迁移) · [排查问题](#排查问题)

## 运行条件

| 项目 | 建议 |
| --- | --- |
| 操作系统 | Windows x64 可直接下载运行库，Linux 可自行编译 |
| Python | 3.10 或更高，文本核心只用标准库，桌面版另需 Tk 和 OCR 依赖 |
| 内存 | 建议整机 16 GB，8 GB 设备请先关闭其他高内存应用并尝试单槽 |
| 磁盘 | Windows 版建议至少预留 5 GB，包含约 2.74 GB 的 GGUF、运行库和下载缓存 |
| 处理器 | 先从 4 至 6 个线程试起，低功耗机器可降低线程数 |

以上是部署建议。模型文件大小不能代表整个程序运行时的内存占用。上下文长度、并发槽位、其他应用和操作系统都会影响可用内存。

## Windows 快速安装

在 PowerShell 中执行。已有仓库时直接进入仓库根目录。也可以下载 [v0.5.2 源码压缩包](https://github.com/Wang-g-d/GpuPT/archive/refs/tags/v0.5.2.zip) 并进入解压后的目录。

```powershell
git clone https://github.com/Wang-g-d/GpuPT.git
cd GpuPT
python --version
python -m gpupt.fetch --windows-cpu
python -m gpupt.fetch --verify
```

下载器按 SHA-256 校验权重及 [llama.cpp b13409 的 Windows x64 CPU 运行包](https://github.com/ggml-org/llama.cpp/releases/download/b13409/llama-b13409-bin-win-cpu-x64.zip)。安装后应能找到以下文件。

```text
GpuPT/
├── models/Qwen3.5-4B-Q4_K_M.gguf
├── runtime/cpu/llama-server.exe
├── runtime/cpu/llama-server-impl.dll
├── runtime/cpu/…  其他 DLL 和许可文件
├── gpupt/
└── examples/
```

`runtime/cpu/` 与 CUDA 版的 `runtime/llama-server.exe` 分开存放。两者可以共用 `models/`。安装时只需选择所用平台的运行包，不能在一次下载命令中同时传入 `--windows-cpu` 和 `--windows-cuda`。

### 在 CPU 上使用 OCR 和桌面窗口

完成上面的模型准备后，在同一目录执行以下命令。使用系统 Python 时需包含 Tk。OCR 使用本地 CPU，不依赖独立显卡。

```powershell
python -m pip install -r requirements-ocr.txt
python -m gpupt.gui --cpu
```

桌面端 `--cpu` 默认选中 `fast + whole`。需要带资料的独立复核时，可执行 `python -m gpupt.gui --cpu --profile fast --mode retry --notes resources/knowledge/clean.jsonl`。该策略可能显著增加作答耗时。只看识别结果可直接执行 `python -m gpupt.ocr question.jpg --kind single --json`，无需模型或 llama-server。

### 验证规则与真实推理

```powershell
python -m gpupt --cpu --mode rules --file examples/occupancy.txt --letters
python -m gpupt --cpu --profile fast --mode whole --file examples/stream.txt
```

第一条应输出 `C`，只检查规则。第二条才会加载模型。请查看 JSON 中的 `calls` 是否大于 0，以及 `generated` 和 `seconds` 是否有值。参考答案为 `B`。模型偶尔答错时，结合调用信息判断部署是否成功。

只显示答案可在第二条命令末尾加 `--letters`。默认 `--cpu` 会使用 1 个槽、6 个线程、每槽 6144 tokens，向服务传递 `--device none` 和 `-ngl 0`，并关闭 KV 缓存和运算卸载。只有子进程的 CUDA 可见性会被改变。项目不需要用户另开服务。

### 复用已有模型

如果 GGUF 已保存在别处，可以在当前 PowerShell 窗口设置路径。请先把示例路径改成实际文件名。

```powershell
$env:GPUPT_MODEL = "D:\Models\Qwen3.5-4B-Q4_K_M.gguf"
python -m gpupt.fetch --windows-cpu --model "$env:GPUPT_MODEL"
python -m gpupt --cpu --profile fast --mode whole --file examples/stream.txt
```

下载器使用显式的 `--model` 参数或默认的 `models/` 路径。答题和评测命令还会读取 `GPUPT_MODEL`。已安装 CPU 运行库时，可通过 `--server` 指向可执行文件，或设置 `GPUPT_CPU_SERVER`。路径含空格时请加引号。

## Linux 编译安装

准备好 Git、CMake、C++ 编译工具链和 Python 3.10+。以下命令在仓库根目录运行，构建与 Windows 示例相同版本的 CPU 后端。构建依赖可参考 [llama.cpp 编译说明](https://github.com/ggml-org/llama.cpp/blob/b13409/docs/build.md)。

```bash
python3 -m gpupt.fetch
git clone --depth 1 --branch b13409 https://github.com/ggml-org/llama.cpp.git runtime/llama.cpp
cmake -S runtime/llama.cpp -B runtime/llama.cpp/build -DGGML_CUDA=OFF -DCMAKE_BUILD_TYPE=Release
cmake --build runtime/llama.cpp/build --config Release --target llama-server -j 4
export GPUPT_CPU_SERVER="$PWD/runtime/llama.cpp/build/bin/llama-server"
python3 -m gpupt --cpu --profile fast --mode whole --file examples/stream.txt
```

`export` 只对当前终端会话生效。切换终端后重新设置变量或直接传入 `--server`。保留构建产物旁边的共享库。Linux 步骤提供构建参考，本次实机验收在 Windows x64 上完成。

## 速度与内存

建议先运行 `fast + whole`，确认响应速度后再按需要增加推理量。文本命令行 `python -m gpupt --cpu` 保留原有默认值 `original + review`。该配置在 CPU 上可能很慢。

| 用途 | 选项 | 取舍 |
| --- | --- | --- |
| 无模型检查 | `--mode rules` | 仅使用规则，无法求解时输出空答案或 `?` |
| 快速试用 | `--profile fast --mode whole` | 整题最多 256 tokens，输出无效时回退直答 |
| 按题型判断 | `--profile balanced --mode route` | 单选采用受限打分，多选优先整题 |
| 完整复核 | `--profile original --mode review` | 整题和受限推理各最多 4096 tokens，分歧选项另做双向检查 |
| 独立复核 | `--profile original --mode retry` | 在 grounded 基础上对风险题追加最多 4096 个思考 token 和 32 个答案 token |

单槽会顺序处理各选项。一次批量提交能复用已经加载的模型。内存紧张时可以尝试 `--threads 4 --slots 1 --ctx 3072 --profile fast --mode whole`，若出现上下文不足请提高 `--ctx`。使用 `original` 时建议保留默认 6144。`--threads` 主要影响 CPU 并行度，减少它不一定能显著降低内存。

### 批量答题与复现计时

```powershell
python -m gpupt --cpu --profile fast --mode whole --jsonl --file examples/practice.jsonl --letters
python -m gpupt.benchmark --cpu --input examples/practice.jsonl --output runs/cpu-example --profiles fast --modes whole
```

在 `runs/cpu-example/summary.csv` 查看正确数、平均耗时和中位数，`predictions.csv` 保留逐题结果。恢复中断的评测时，在原命令末尾加 `--resume`。更换 CPU/CUDA、线程数、预算、版本或题集后使用新的输出目录。更多指标见 [评测说明](evaluation.md)。

**一次实测**使用 Windows x64、Python 3.12、Ryzen 7 5800H、6 线程、单槽和 b13409 纯 CPU 运行库。随附 6 道自编题在 `fast + whole` 下答对 5 道，累计 80.28 秒，平均每题 13.38 秒，中位数 11.31 秒。计时包含首次模型加载以及 1 道规则直接命中的题目。另一次同机单题检查中，服务进程的峰值工作集约 4.25 GiB，不包括操作系统和其他应用。样例数量很少，不能由此推算完整题库准确率或其他设备的响应时间。

## 离线迁移

1. 在联网的 Windows x64 电脑上完成安装，执行一次 `--verify` 和真实推理验证。
2. 向相同平台的目标机复制仓库源码、`models/` 和完整的 `runtime/cpu/`。如果使用外部模型路径，请一并带上 GGUF 并重新设置路径。下载缓存 `runtime/.downloads/`、`.git/` 和 `runs/` 可以省略。
3. 确认目标机有 Python 3.10+，在项目根目录断网执行 `python -m gpupt.fetch --verify`，再执行上面的真实推理命令。模型和运行库未纳入 Git，单独克隆仓库不会携带它们。

离线使用 OCR 时，在相同系统、架构和 Python 版本的联网电脑执行 `python -m pip download --only-binary=:all: -r requirements-ocr.txt -d wheels`。将 `wheels/` 一起复制到目标机，再运行 `python -m pip install --no-index --find-links wheels -r requirements-ocr.txt`。Tk 随 Python 或系统软件包安装。

## 排查问题

| 现象 | 处理 |
| --- | --- |
| `No module named gpupt` | 进入包含 `gpupt/` 的仓库根目录，确认已更新到 v0.2.0 或更高版本 |
| `llama-server missing` 或缺少 DLL | 执行 `python -m gpupt.fetch --windows-cpu`，确认 CPU 目录完整。删除或修正指向其他构建的环境变量 |
| 文件校验失败 | 根据报错检查现有文件和预期摘要。先把不匹配的文件另存，再重试，下载器不会覆盖同名的不同文件 |
| 服务异常退出或系统频繁换页 | 关闭高内存程序，使用 1 个槽，缩短上下文并改用 `fast` |
| 启动很慢 | 检查是否使用了默认的 `original + review`，先试 `fast + whole`，多题用 JSONL 批量提交 |
| 只有 `?` 或 `calls=0` | 检查是否使用 `rules` 或命中内置规则。使用 `examples/stream.txt` 且去掉 `--letters` 查看完整 JSON |
