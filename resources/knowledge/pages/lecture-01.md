# 第一课 · 课程介绍、GPU简介

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0001

PDF 第 1 页上半页 · `resources/lecture/slides/slide_0001.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第一课：课程介绍、GPU简介
赵地
中科院计算所
2026年秋季学期
````

## slide_0002

PDF 第 1 页下半页 · `resources/lecture/slides/slide_0002.png`

````text
讲授内容
>课程介绍
>AI Coding介绍
>GPU简介
>定义、发展史、总体构架
>功能（一）：图形图像处理
>功能（二）：通用计算、编程语言
>模拟器、生产商
````

## slide_0003

PDF 第 2 页上半页 · `resources/lecture/slides/slide_0003.png`

````text
GPU和GPGPU
VGPU的全称是Graphics
ProcessingUnit，是一种用
于图形图像处理的处理器；
/因为图形和图像处理方面
的特点，对于并行处理大
块数据的算法，GPU的并
行结构比通用CPU更高效。
将GPU用于通用计算，形
成了GPGPU。
````

## slide_0004

PDF 第 2 页下半页 · `resources/lecture/slides/slide_0004.png`

````text
GPU和GPGPU
CGPGPU
GPGPU利用图形处理器进行
非图形渲染的高性能计算
AMD s 2016-2017 Datacenter Roadmap: x86, ARM, and GPGPU, htps:/www.anandtech.om/show/9234/amd-20162017atacenter-roadmap86-a
````

## slide_0005

PDF 第 3 页上半页 · `resources/lecture/slides/slide_0005.png`

````text
英伟达NV1
√英伟达成立于1993年初，英
伟达的第一代媒体加速器将
使PC平台能够提供高性能的
2D和3D图形、视频、数字操
纵杆界面和高级音频功能，
以加速快速增长的多媒体应
用程序安装基础。
V英伟达销售NV1VRAM版本，
而SGS提供DRAM 版 本
STG2000。
Ion Peddie, Nvidia*
's Quadratic Proc
````

## slide_0006

PDF 第 3 页下半页 · `resources/lecture/slides/slide_0006.png`

````text
英伟达NV1
√250万个晶体管，单芯片多
媒体加速器；
√支持行业标准：Windows
NV1
NVDAC64
GAandDO
Palette-
DAC
3.11下所有DirectXAPI的加
FIFO
速、全动态视频加速（Indeo,
NVBUS
SUR
hiesand
MPEG，Cinepak）、等;
OMA
CODEC
orDAC
V实时纹理映射3D图形；
/加速所有3D标准：三角形、
四边形和曲线。
Jon Peddie, Nvidia’ s Quadratic Processor, the NV1
````

## slide_0007

PDF 第 4 页上半页 · `resources/lecture/slides/slide_0007.png`

````text
GPU的发展史（英伟达GPU为例）
Volta
60
Pascal
MixedPrecision
3DMemory
NVLink
Maxwell
Kepler
Tesla
Fermi
2008
2010
2012
2014
2016
2018
 slides from Nvidia
````

## slide_0008

PDF 第 4 页下半页 · `resources/lecture/slides/slide_0008.png`

````text
GPU的发展史（英伟达GPU为例）
HighestAIComputeinaSingleGPU
BuildeachGPUtoreticlelimitasintra-GPUcommunicationprovides:
Highestcommunicationdensity
Lowest latency
-Optimalenergyefficiency
Volta
Ampere
Blackwell
>21bllion transistors
>54billion transistors
>208billiontransistors
TSMC12nmFFN
TSMCN7
TSMC4N
slides from Nvidia
````

## slide_0009

PDF 第 5 页上半页 · `resources/lecture/slides/slide_0009.png`

````text
GPU的发展史：英伟达Rubin
Rubin GPU
Groq 3 LPU
288 GB HBM4
500 MB SRAM
22 TB/s
150 TB/s SRAM Bandwidth
50 PFLOPs (NVFP4)
1.2 PFLOPs (FP8)
336B Transistors
98B Transistors
+ 2.5T (HBM4)
UnitingProcessorsofExtremePerformances
 slides from Nvidia
````

## slide_0010

PDF 第 5 页下半页 · `resources/lecture/slides/slide_0010.png`

````text
GPU的发展史：英伟达Rubin
NVIDIAExtremeCo-DesignDeliveringX-FactorsEveryYear
FromChipstoRackstoAlFactories
Feynman
Rubin
口
2028
````

## slide_0011

PDF 第 6 页上半页 · `resources/lecture/slides/slide_0011.png` · [查看配图](../../study/figures/slide_0011.png)

````text
GPU架构（英伟达GPU为例）
SMX
Instruction Cache
Warp Scheduler
Warp Scheduler
Dispatch Unit
Dispatch Unit
Dispatch Unit
Device
RegisterFile
SMX
SMX
SMX
Core
Core
DPU
SFU
LD/ST
Core
Core
Core
DPU
SFU
LD/ST
L2Cache
Core
Core
Core
DPU
SFU
LD/ST
Memory
Memory
Core
Core
Core
DPU
SFU
LD/ST
controller
Core
Core
Core
DPU
SFU
LD/ST
Global Memory
HOST
ConstantMemory
SharedMemory/L1Cache
Read-Only Cache
TextureMemory
e)
Tex
Tex
Yehia Arafa, Abdel-Hamo
for NVIDIA GPGPUs, httg
abhs/1905.08778
````

## slide_0012

PDF 第 6 页下半页 · `resources/lecture/slides/slide_0012.png`

````text
讲授内容
>课程介绍
>AI Coding简介
>GPU简介
>定义、发展史、总体构架
>功能（一）：图形图像处理
>功能（二）：通用计算、编程语言
>模拟器、生产商
````

## slide_0013

PDF 第 7 页上半页 · `resources/lecture/slides/slide_0013.png`

````text
GPU图形图像处理
MemoryBuffers
VertexGeneration
Vertex Data Buffers
Fixed-function
Vertices
Vertexstream
Programmable
Vertex Processing
Textures
Vertexstream
Primitive Generation
Primitive stream
Primitives
Primitive Processing
Textures
Primitive stream
Fragment Generation
Fragment stream
Fragments
Fragment Processing
Textures
Fragment stream
Pixels
Pixel Operations
Output image(pixels)
07.github.io7Graphic
````

## slide_0014

PDF 第 7 页下半页 · `resources/lecture/slides/slide_0014.png`

````text
顶点处理（VertexProcessing）
Vertices are transformed into "screen space"
V每个顶点处理（Vertex
Processing）都是独立的。
Vertices
````

## slide_0015

PDF 第 8 页上半页 · `resources/lecture/slides/slide_0015.png`

````text
图元处理
(Primitive Processing)
Then organized into primitives that are clipped and
culled...
Vertices
Primitives
(triangles)
````

## slide_0016

PDF 第 8 页下半页 · `resources/lecture/slides/slide_0016.png`

````text
光栅化（Rasterization)
Primitives are rasterized into "pixel fragments"
Fragments
````

## slide_0017

PDF 第 9 页上半页 · `resources/lecture/slides/slide_0017.png`

````text
光栅化（Rasterization）
Fragments are shaded to compute a color at each pixel
Shadedfragments
√每个图元（Primitive）的光栅化（Rasterization）都是独立的。
````

## slide_0018

PDF 第 9 页下半页 · `resources/lecture/slides/slide_0018.png`

````text
像素操作（PixelOperation）
Fragments are blended into the frame buffer at their
pixel locations (z-buffer determines visibility)
Pixels
````

## slide_0019

PDF 第 10 页上半页 · `resources/lecture/slides/slide_0019.png`

````text
流水线实体（PipelineEntities）
Vertices
Primitives
Fragments
Fragments (shaded)
Pixels
````

## slide_0020

PDF 第 10 页下半页 · `resources/lecture/slides/slide_0020.png`

````text
讲授内容
>课程介绍
>AI Coding简介
>GPU简介
>定义、发展史、总体构架
>功能（一）：图形图像处理
>功能（二）：通用计算、编程语言
>模拟器、生产商
````

## slide_0021

PDF 第 11 页上半页 · `resources/lecture/slides/slide_0021.png`

````text
GPU编程语言
GraphicsAPIs
VariousAbstractions
Dedicated C-based languages
OpenGL
OpenCL
Directx
DirectCompute
C C for Graphies
BrookGPU
ATIAMD Brook+
RAPIDMIND
PEAKSTREAM
ATI
AMDCTM/CAL
nVIDIA.
NVIDIACUDA
CUDA.
2000
2005
2010
Andre R. Brodtkorb, Trond R. Hagen, Christian Schul, Geir Hasle, GPU com
ics, 2013
````

## slide_0022

PDF 第 11 页下半页 · `resources/lecture/slides/slide_0022.png`

````text
GPU架构：编程相关（英伟达GPU为例）
wi
wi
wi
wi
wi
wi
wi
wi
warp 0
wi
wi
wi
wi
wi
wi
wi
wi
warpo
Wi
wi
wi
wi
wi
wi
wi
WI
warp
Wi
wi
wi
wi
wi
wi
wi
wi
warp
Wi
wi
wi
wi
wi
wi
wi
wi
warp 2
wi
wi
wi
wi
wi
wi
wi
wi
warp2
Wi
wi
wi
wi
wi
wi
wi
wi
warp3
wi
wi
wi
wi
wi
wi
wi
wi
warp3
GPUcore(SM) O
shared mem
GPUcore(SM) 1
shared mem
global memory
````

## slide_0023

PDF 第 12 页上半页 · `resources/lecture/slides/slide_0023.png`

````text
GPU编程语言：CUDA v.s.OpenCL
CUDA
OpenCL
Processor
ProcessingElement
CUDA Core
SIMD Unit
Streaming
Multiprocessor
ComputeUnit
GPUDevice
GPU Device
````

## slide_0024

PDF 第 12 页下半页 · `resources/lecture/slides/slide_0024.png`

````text
CUDA编程模型
Grid with Clusters
Thread Block Cluster
Thread Block Cluster
Thread Block
Thread Block
Thread Block
Thread Block
Thread Block
Thread Block
Thread Block
Thread Block
CUDA C++ Progra
ning Guide, Nvidia
````

## slide_0025

PDF 第 13 页上半页 · `resources/lecture/slides/slide_0025.png`

````text
CUDA编程模型
Application
Kernel1
Kernel2
V请描述thread是如何组
Kernel
织起来执行CUDA程
序中kernel的？
:CTAs
32
````

## slide_0026

PDF 第 13 页下半页 · `resources/lecture/slides/slide_0026.png`

````text
讲授内容
>课程介绍
>AI Coding简介
>GPU简介
>定义、发展史、总体构架
>功能（一）：图形图像处理
>功能（二）：通用计算、编程语言
>模拟器、生产商
````

## slide_0027

PDF 第 14 页上半页 · `resources/lecture/slides/slide_0027.png`

````text
GPU模拟器
t!t
E
NFS
Accelis
GPGPU-Sim
Accel-Sim
NVIDIANVAS
````

## slide_0028

PDF 第 14 页下半页 · `resources/lecture/slides/slide_0028.png`

````text
GPU模拟器
GPU
指令集
模式
图形支持能力
软件栈支持
Ventus（承影）
RISC-V
SIMT
No
N/A
HWACHA
RISC-V
Vector
No
N/A
Simty
RISC-V
SIMT
No
N/A
MIAOW
AMD
SIMT
No
OpenCL
Scratch
AMD
SIMT
No
OpenCL
GPLGPU
Custom
shaders
(kickstarter)
2D/3DTexture
Theia
Custom
SIMT
ShadersTexture
OpenCL
Units
FlexiGrip
Custom
SIMT
No
Custom
FGPU
Custom
SIMT
No
Custom
MIPSbased
来源：陈巍谈芯
ISA
NyuziRaster
Custom
SIMT
Fixed-Function
Custom
Rasterizer
Vortex
RISC-V
SIMT
ShadersTexture
OpenCL/OpenGL
249414959 Units
````

## slide_0029

PDF 第 15 页上半页 · `resources/lecture/slides/slide_0029.png`

````text
GPU模拟器
表2异构模拟器对比
Simulstor
Publisbed
Developer and Link
Citation
Target
Last
Yest
Mode
Count
Architeeture
System
Date
GPGPU-Sim(07)
2009
http//githb.compg-sm/
University of Beitish Columbia
Cyele Accurte
Functions/
1232
C++
GPGPU
X
2018-11
gPgpu-sim_simoltios
Qsiler(]
2004
The University of Vinginia
Link not found
Cycle Accurate
96
GPU
gem5-APU[9]
2015
https:/gem5.googlesou
AMD
Python
c++
APU
>
2018-11
amd/gem5
GPU Oelot []
2009
http://code.googlecom/pgpoc
Georgia Institute of Techology
lot
Functional
25
C++
GPU
X
10-102
University of Toronto
2013
htp://ites.google.com/sit/
Cyele Accu
16
++3
CPU-GPU
X
2012-06
fusionsimulatoe/
MVS14]
2011
http://sgoogcsi/5si
Cycle Accurate
11
Python
C++
SIMD/SIMT
GPU-like
X
2011-02
GpuTejasa)
2014
IndinIstite f Tehlogy
http://www.cse.itdac.in/tejs/
Cycle Accurate
5
Java
GPU
X
2019-05
gputejas/index.htm]
gems5-gpu(4]
2014
http//m-gpuswis,ewki
University of Wisconsin-Madison
Cycle Accurate
126
Python
++3
CPU-GPU
√
2017-01
HSAemg(4)
2014
National Tsing Hua University
htps://githuh.om/SSLABHSA/
Cyecle Accurate
Functional/
10
C
System
√
2013-11
HSAemu
FATSEAIM]
2010
University of Murcia (Spain)
Link not found
Cycle Accurate
C++
GPU
X
Barmg(e)
2009
https://gforge.inra.f/scm/7group,
Univ,de Perpignan
Functional
100
C++
GPGPU
2015-08
id=5827
Norwegin University of Sciene and
ATTILACm)
2006
htps///-
Technology
Cycle Accurste
112
++
GPU
X
2015-04
Multi2Sim
[0]
2012
htps:/gitbub,.com/Muli2Sim/muli2sim
Northeastern University
Cycle Accurate
351
C++
CPU-GPU
X
2018-04
MacSim 03]
2012
https//githb,com/gtparch/macsim
Georgia Tech
Cycle Acurate
39
++3
CPU-GPU
X
2018-11
MGSim(]
2013
https://githb,.com/p-devmgsi
Northeastern University
Cycle Accurate
19
英布尼宠频
Note√
ort
oping :×p49559
````

## slide_0030

PDF 第 15 页下半页 · `resources/lecture/slides/slide_0030.png`

````text
国产GPU的生产商
Ascend910C
Ascend950PR
Ascend950DT
Ascend960
Ascend970
Ascend chips:Evolving nonstop,strengthening
thefoundationofAlcomputingpower
昇腾芯片持续演进，构筑AI算力坚固根基
d910C
950PR
scend950DT
scend960
Ascend970
2025Q1
2026Q1
2026Q4
2027Q4
2028Q4
````

## slide_0031

PDF 第 16 页上半页 · `resources/lecture/slides/slide_0031.png`

````text
国产GPU的生产商（2025年统计数据）
排名
厂商
占有率
代表产品
芯片类型
备注
1
华为昇腾
49%
昇腾910B/950
AI训练/推理芯片
国产算力龙头，全栈软硬件生态，智算中心大规模部署
(海思)
(达芬奇架构)
2
阿里平头哥
16%
含光、真武M890
PPU可编程处理器
阿里云自用+对外供货，云端推理、训练场景
3
百度昆仑芯
7%
昆仑芯2代、P800
XPU
百度飞桨生态，大规模推理、智算集群
4
寒武纪
7%
思元370、思元590
MLUAI芯片
推理为主，兼顾训练，服务器算力卡
5
海光信息
5%
海光DCU系列
GPGPU (DCU)
CPU+DCU协同，国产服务器算力，HPC与AI场景
6
沐曦股份
4%
曦景S、曦索X300
通用GPUGPGPU
训推一体，主打国产供应链，兼容CUDA生态
7
天数智芯
3%
天垓系列
通用GPUGPGPU
国内较早商用云端GPU，HPC+AI双场景
8
清微智能
2%
TX系列
可重构计算芯片
低功耗推理，边缘+云端场景
6
摩尔线程
<2%
MTTS系列
全功能通用GPU
桌面+服务器GPU，游戏、信创、AI推理，上市企业，
IDC未单独拆分份额
10
壁仞科技
<2%
BR100/BR200
通用GPUGPGPU
Chiplet架构高端算力卡，智算中心项目落地，未单独统计
11
景嘉微
<2%
JM系列
桌面/嵌入式GPU
国内最早商用GPU，信创PC、军工图形渲染，不做云端
AI训练卡
12
燧原科技
<2%
燧原L、T系列
AI训练/推理芯片
云端算力卡，大模型训练推理，项目型交付
````

## slide_0032

PDF 第 16 页下半页 · `resources/lecture/slides/slide_0032.png`

````text
DOAONS
````
