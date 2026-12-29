# 课程大纲 — 《GPU架构与编程》（26秋）

共 1422 张幻灯片，10 个课件区块（覆盖 14 周）。括号内为幻灯片范围与页数。

## 第一课：课程介绍、GPU简介（slide_0001–slide_0032，32 页）

- 课程介绍
- AI Coding 介绍
- GPU简介：定义、发展史、总体构架
- 功能（一）：图形图像处理
- 功能（二）：通用计算、编程语言
- 模拟器、生产商

## 第二课：GPU架构简介（slide_0033–slide_0136，104 页）

- GPU架构综述
- 编程模型
- SIMT核
- 存储系统
- 最新研究
- SIMT核细节：取址/译码、发射、SIMT堆栈、记分板(scoreboard)

## 第三课：CUDA编程（一）（slide_0137–slide_0270，134 页）

- Introduction to CUDA C（CUDA C vs Thrust vs 库；内存分配与数据搬运；线程与Kernel；线程组织；同步与错误处理）
- Kernel-Based SPMD Parallel Programming（多维Kernel配置；彩色转灰度实例；图像模糊实例；Thread Scheduling）
- CUDA Memories 与分块并行算法（Tiled Matrix Multiplication；边界处理；性能分析）

## 第四课：CUDA编程（二）（slide_0271–slide_0359，89 页）

- Thread Execution Efficiency（Warps与SIMD硬件；控制发散的性能影响）
- Memory Access Performance（DRAM Bandwidth；Memory Coalescing）
- Parallel Computation Patterns — Stencil（卷积；分块卷积；边界条件；数据重用分析）

## 第五课：CUDA编程（三）（slide_0360–slide_0513，154 页）

- Floating-Point Considerations（精度与准确度；数值稳定性）
- GPU as Part of the PC Architecture
- Efficient Host-Device Data Transfer（Pinned Host Memory；任务并行；传输与计算重叠；Unified Memory）
- Compute Throughput / CUDA库（cuBLAS、cuSOLVER、cuFFT、Thrust）

## 第六课：CUDA编程（四）（slide_0514–slide_0668，155 页）

- OpenCL（数据并行模型；设备架构；Host代码）
- OpenACC（介绍与细节）
- Multi-GPU：OpenMP（Multi GPU Introduction I/II；patterns with OpenMP & Cooperative Groups）
- MPI（多GPU编程；与计算重叠的通信）

## 第七课：大模型的GPU编程（slide_0669–slide_0785，117 页）

- Triton编程（一）：简介（Vector Addition、Fused Softmax、Matrix Multiplication、Dropout、LayerNorm、Fused Attention等）
- Triton编程（二）：高级编程（Python API；Triton MLIR Dialects and Ops；Going Further）
- TileLang编程
- cuTile编程

## 第八、九课：GPU架构简介（二）（slide_0786–slide_0976，191 页）

- One-Loop Approximation
- Two-Loop Approximation
- Three-Loop Approximation
- 引入与基础：Scoreboard、SIMT Stack / SIMT Execution Mask

## 第十、十一课：GPU架构简介（三）（slide_0977–slide_1323，347 页）

- Research Directions on Branch Divergence（Warp Compaction；Intra-Warp Divergent Path Management；Adding MIMD Capability 等）
- GPU编程补充知识（五）

## 第十三、十四课：GPU架构简介（四）（slide_1324–slide_1422，99 页）

- First-Level Memory Structures（Scratchpad Memory 与 L1 Data Cache；L1 Texture Cache；Unified Texture and Data Cache；Memory Access Scheduler 等）
