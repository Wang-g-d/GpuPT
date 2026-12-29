# 第三课 · CUDA编程（一）

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0137

PDF 第 69 页上半页 · `resources/lecture/slides/slide_0137.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第三课：CUDA编程（一）
赵地
中科院计算所
2026年秋季学期
````

## slide_0138

PDF 第 69 页下半页 · `resources/lecture/slides/slide_0138.png`

````text
参考书：CUDA编程
大规模并行处理器程序设计
Programming Massively
ParallelProcessors
allel
大规模并行处理器
编程实战
MK
2010
2012
2017
2022
VThird Edition:
https://www.sciencedirect.com/book/9780128119860/programming-
massively-parallel-processors
David B. Kirk, Wen-mei W. Hwu, Programming Massively Parallel Processors: A Hands
````

## slide_0139

PDF 第 70 页上半页 · `resources/lecture/slides/slide_0139.png`

````text
vii
Contents
Contents
CHAPTER4 Memory and Data Locality.
.71
4.1 Importance of Memory Access Effciency
.72
Preface...
.xV
4.2 Matrix Multiplication..
.73
Acknowledgements.
xxi
4.3 CUDA Memory Types..
.77
CHAPTER 1Introduction..
.1
4.4 Tiling for Reduced Memory Traffc..
4.5 A Tiled Matrix Multiplication Kernel.
.84
.90
1.1HeterogeneusParalle Computing
.2
4.6 Boundary Checks...
94
1.2 Architecture of a Modem GPU..
.6
4.7 Memory as a Limiting Factor to Parallim.
.97
1.3 Why More Speed or Parallelism?
.8
4.8 Summary..
.99
1.4 Speeding Up Real Applications...
.10
4.9 Exercises...
.100
1.5 Challenges in Parall Programming
1.6 Parall Programming Languages and Models,
12
.12
CHAPTER 5 Performance Considerations.
103
1.7 Overarching Goals
.14
5.1 Global Memory Bandwidth.
104
1.8 Organization of the Book..
.15
5.2 More on Memory Parallelism.
.112
References.
.18
5.3 Warps and SIMD Hardwar...
.117
CHAPTER 2 Data Parallel Computing
19
5.4 Dynamic Partitioning of Resources.
5.5 Thread Granularity.
.125
127
2.1 Data Parallelism...
.20
5.6 Summar..
128
2.2 CUDA C Program Structure
.22
5.7 Exercises..
.128
2.3 A Vector Addition Kemel...
25
References.
130
24 DeviceGlobalMemory andDataTransfe
2.5 Kemel Functions and’Threading
.27
32
CHAPTER6 Numerical Considerations
131
2.6 Kemel Launch....
.37
6.1Floating-Point Data Representation.
132
2.7 Summary..
38
Normalized Representation of M...
.132
Function Declarations.
.38
Exoess Encoding of E.
133
Kernel Launch..
38
6.2 Representable Numbers.
134
Built-in Predefined) Variables .
.39
6.3 Special Bit Pattems and Precision in IEEE Format.
6.4 Arithmetic Accuracy and Rounding -
.138
139
2.8 Exercises
Run-time API.
.39
39
6.5 Algorithm Considerations.
140
References.
41
6.6 Linear Solvers and Numerical Stability.
142
CHAPTER3Scalable Parallel Execution..
43
6.7 Summary.
6.8 Exercises.
146
147
3.1 CUDA Thread Organization..
.43
References..
147
3.2 Mapping Threads to Multidimensional Data.
3.3 Image Blur: A More Complex Kernel.
.54
47
CHAPTER 7 Parallel Patterns: Convolution.
.149
3.4 Synchronization and Transparent Scalability
58
7.1 Background....
7.2 1D Parallel Convolution—A Basic Algorithm
150
153
3.6Querying DeviceProperti.
3.5 Resource Assignmen...
60
61
7.3 ConstantMemory and Caching..
.156
3.7Thread Scheduling and Lateney Tolerance.
.64
7.4 Tiled ID Convolution with Halo Cells.
.160
3.8 Summary
67
7.5 A Simpler Tiled 1D CorvolutionGeneral Caching
.165
3.9 Exercises
67
7.6 Tiled 2D Convolution with Halo Cells.
166
vi
David B. Kirk, Wen-mei W. Hwu, Progn
````

## slide_0140

PDF 第 70 页下半页 · `resources/lecture/slides/slide_0140.png`

````text
Contents
ix
Contents
7.7 Summary.
172
11.5  A Basic Parallel Merge Kernel
.241
7.8 Exercises
.173
11.6ATiled Merge Kemel.
.242
CHAPTER 8 Parallel Patterns: Prefix Sum.
175
11.7 A Circular-Buffer Merge Kemel.
249
8.1 Background....
.176
11.8 Summary...
.256
8.2 A Simple Parallel Scan.
177
11.9 Exercises..
Reference...
.256
256
8.3 Speed and Work Eficiency...
181
8.4 A More Work-Efficient Parallel Scan.
183
CHAPTER 12 Parallel Patterns: Graph Search.
257
8.5 An Even More Work-Efficient Parallel Scan.
187
12.1 Background...
.258
8.6 Hierarchical Parallel Scan for Arbitrary-Length Inputs.
.189
12.2 Breadth-First Search...
.260
8.7Single-Pass Scan for Memory Acess Effciency.
192
12.3A Sequential BFS Function
262
8.8 Summary.
195
12.4 A Parallel BFS Function..
.265
8.9 Exercises.
195
12.5 Optimizations..
270
References
196
Memory Bandwidth.
270
CHAPTER 9Parallel Pattems—Parallel Histogram Computation.199
Hierarchical Queues
.271
9.1 Background..
.200
Load Balance.
Kermel Launch Overhead..
.273
272
9.3 Block versus Interleaved Partitioning.
9.2 Use of Atomic Operations .
206
202
12.6Summary..
.273
9.4 Latency versus Throughput of Atomic Operations.
.207
12.7 Exercises.
References.
.273
.274
9.5 Atomic Operation in Cache Memory.
210
9.6 Privatization,
210
CHAPTER 13 CUDA Dynamic Parallelism.
275
9.7 Aggregation..
211
13.1 Background...
.276
9.8 Summary
213
13.2 Dymamic Parallism Overview
278
9.9 Exercises
213
13.3 A Simple Example.
.279
Reference.
214
13.4 Memory Data Visibility
281
CHAPTER 10 Parallel Patterns: Sparse Matrix Computation.
215
Global Memory..
.281
10.1 Background.
216
Constant Memory
Zero-Copy Memory.
282
282
10.3Padding and Transposition.
10.2 Parallel SpMV Using CSR.
219
221
Local Memory .
.282
10.4 Using a Hybrid Aproach to Regulate Pading.
224
Shared Memory .
Texture Memory
.283
283
10.6 Summary.
10.5 Sorting and Partitioning for Regularization
227
229
13.5 Configurations and Memory Management.
.283
10.7 Exercises
229
Memory Allocation and Lifetime.
Launch Environment Configuration...
.283
283
References
230
Nesting Depth...
.284
CHAPTER 11 Parallel Patterns: Merge Sort.
.231
Pending Launch Pool Configuration.
284
11.1 Background..
231
Errors and Launch Failures.
.284
11.2 A Sequential Merge Algorithm.
233
13.6 Synchronization, Streams, and Events.
285
11.3 A Parallization Approach..
234
Synchronization..
.285
11.4 Co-Rank Function Implementation.
236
Synchronization Depth
.285
Streams.
.286
Events .
.287
David B. Kirk, Wen
mei W, Hwu, Prc
````

## slide_0141

PDF 第 71 页上半页 · `resources/lecture/slides/slide_0141.png`

````text
Contents
xi
xii
Contents
13.7A More Complex Example
287
16.4Recluction of Convolutional Layer to Matrix
Linear Bezier Curves.
288
Multiplication....
359
Quadratic Bezier Curves....
288
16.5 cuDNN Library.
364
Bezier Curve Calculation Without Dynamic Parallelism)...288
16.6 Exercises....
366
Bezier Curve Calculation (With Dynamic Paralism)
290
References....
367
Launch Pool Size.
.292
CHAPTER 17 Parallel Programming and Computational
13.8  A Recursive Example.
Streams...
292
293
Thinking...
369
13.9Summary
297
17.1 Goals of Parallel Computing.
17.2 Problem Decomposition...
370
371
13.10 Exercises.
References
.301
299
17.3Algorithm Selection.
374
A13.1 Code Appendix.
301
17.4 ComputationalThinking
17.5SingleProgram,Multiple Data Shred Memry
379
CHAPTER 14 Application Case Study—non-Cartesian Magnetic
and Locality ,
.380
Resonance Imaging
305
17.6 Strategies for Computational Thinking.
382
14.1 Background.
306
17.7 A Hypothetical Example: Sodium Map of the Brain..
383
14.2 Iterative Reconstruetion.
.308
17.8Summary.
.386
14.3  Computing FD
.310
17.9 Exercises..
.386
Step 1: Determine the Kemel Parallelism Structure.
312
References.
386
Step 3: Using Hardware Trigonometry Funetions.
.323
CHAPTER 18 Programming a Heterogeneous Computing
Cluster.
387
14.4 Final Evaluation.
Step 4: Experimental Performance Tuning
326
327
18.1 Background...
888
14.5 Exercises.
328
18.3Mesage Pasing Interface Basi
18.2  A Running Example..
391
.388
References
.329
18.4Mesae Passn InterfacePoint-to-Point Commication..393
CHAPTER 15 Application Case Study—Molecular Visualization
18.5Overlapping Computationand Communication.
.400
and Analysis.
331
18.6 Message Passing Interface Collective Communication..
80#
15.1 Background
332
18.7 CUDA-Aware Message Passing Interface
.409
15.2 A Simple Kemel Implementation.
333
18.8 Summary...
410
15.3 Thread Granularity Adjustment.
337
18.9  Exercises...
.410
15.4 Memory Coalescing.
338
Reference...
.411
15.5 Summary
342
CHAPTER 19 Parallel Programming with OpenACC..
.413
15.6 Exercises.
References
.343
344
19.1 The OpenACC Execution Model.
414
19.2 OpenACC Directive Format.
.416
CHAPTER 16 Application Case Study—Machine Learning
345
19.3  OpenACC by Exampl...
.418
16.1 Background.
.346
The OpenACC Kernels Directive.
419
16.2 Convolutional Neural Networks,
347
The OpenACC Parallel Directive.
422
ConvNets: Basic Layers...
348
Comparison of Kemels and Parallel Directive
.424
ConvNets: Backpropagation.
351
OpenACC Data Directives.
.425
16.3 Convolutional Layer: A Basic CUDA Implementation of
OpenACC Loop Optirmizations
.430
Forward Propagation.
.355
OpenACC Routine Directive.
432
Asynchronous Computation and Data.
.434
David B. Kirk, Wen-mei W. Hwu, Progn
````

## slide_0142

PDF 第 71 页下半页 · `resources/lecture/slides/slide_0142.png`

````text
Contents
xii
19.4 Comparing OpenACC and CUDA.
435
Portability..
435
Performance.
436
Simplicity ..
436
19.5 Interoperabity with CUDA and Libraries
437
Calling CUDA or Libraries with OpenACC Arrays.
437
Using CUDA Pointers in OpenACC
Calling CUDA Device Kenels from OpenACC.
439
19.6 The Future of OpenACC.
440
19.7 Exercises...
441
CHAPTER 20 More on CUDA and Graphics Processing Unit
Computing..
20.1 Model of Host/Device Interactio..
444
20.2Kernel Execution Control..
449
20.3 Memory Bandwidth and Compute Throughput.
451
20.4 Programming Environment..
453
20.5 Future Outlook..
455
References..
456
CHAPTER 21 Conclusion and Outlook..
457
21.1  Goals Revisited..
457
21.2 Future Outlook..
.458
Appendix A: An Introduction to OpenCL..
461
Appendix B: THRUST: a Productivity-oriented Library for CUDA..
475
Appendix C: CUDA Forran..
493
Appendix D: An introduction to C++ AMP.
.515
Index
.535
David B. Kirk, Wen
mei W, Hw
````

## slide_0143

PDF 第 72 页上半页 · `resources/lecture/slides/slide_0143.png`

````text
讲授内容
>Introduction to CUDA C
>CUDA Parallelism Model
Memory and Data Locality
````

## slide_0144

PDF 第 72 页下半页 · `resources/lecture/slides/slide_0144.png`

````text
讲授内容：Introduction toCUDAC
CUDA C vs. Thrust vs. CUDA Libraries
Memory Allocation and Data Movement API Functions
Threads and Kernel Functions
Introduction to the CUDA Toolkit
 Nsight Compute and Nsight Systems
Unified Memory
````

## slide_0145

PDF 第 73 页上半页 · `resources/lecture/slides/slide_0145.png`

````text
Libraries: Easy, High-Quality Acceleration
//VectorAdditioninThrust
#include<thrust/device_vector.h>
#include <thrust/copy.h>
int main(void){
size_t inputLength = 500;
thrust::host_vector<float> hostInput1(inputLength);
thrust::host_vector<float>hostInput2(inputLength);
thrust::device_vector<float>deviceInputl(inputLength);
thrust::device_vector<float> deviceInput2(inputLength);
thrust::device_vector<float> deviceOutput(inputLength);
thrust::copy(hostInput1.begin(), hostInput1.end(),
deviceInput1.begin());
thrust::copy(hostInput2.begin()， hostInput2.end(),
deviceInput2.begin()）;
thrust::transform(deviceInputl.begin()， deviceInputl.end(),
deviceInput2.begin()，deviceOutput.begin(),
thrust::plus<float>());
````

## slide_0146

PDF 第 73 页下半页 · `resources/lecture/slides/slide_0146.png`

````text
Compiler Directives: Easy,
Portable Acceleration
- OpenACC Compiler directives for C, C++, and
FORTRAN
#pragma acc parallel loop
copyin(inputi[0:inputLength],input2
[O:inputLength]),
copyout(output[o:inputLength])
for(i = O; i < inputLength; ++i)
output[i] = inputl[i] +
input2[i];
````

## slide_0147

PDF 第 74 页上半页 · `resources/lecture/slides/slide_0147.png`

````text
Programming Languages: Most
Performance and Flexible Acceleration
Numerical analytics
MATLAB,, Mathematica, LabVIEW
Python
PyCUDA, Numba
Fortran
CUDA Fortran, OpenACC
△
CUDA C, OpenACC
<++
CUDA C++, Thrust
C#
Hybridizer
````

## slide_0148

PDF 第 74 页下半页 · `resources/lecture/slides/slide_0148.png`

````text
讲授内容：IntroductiontoCUDAC
① CUDA C vs. Thrust vs. CUDA Libraries
Memory Allocation and Data Movement API Functions
Threads and Kernel Functions
Introduction to the CUDA Toolkit
 Nsight Compute and Nsight Systems
Unified Memory
````

## slide_0149

PDF 第 75 页上半页 · `resources/lecture/slides/slide_0149.png`

````text
Data Parallelism - Vector Addition Example
vectorA
A[0]
A[1]
A[2]
A[N-1]
vectorB
B[0]
B[1]
B[2]
B[N-1]
vectorC
C[0]
C[1]
C[2]
C[N-1]
````

## slide_0150

PDF 第 75 页下半页 · `resources/lecture/slides/slide_0150.png`

````text
Vector Addition - Traditional C Code
//Computevector sum C=A+B
void vecAdd(float *h_A，float *h_B，float *h_C，int n)
int i;
for（i=O;i<n;i++）h_C[i]=h_A[i] +h_B[i];
int main()
// Memory allocation for h_A，h_B, and h_C
// I/o to read h_A and h_B,N elements
vecAdd(h_A，h_B，h_C，N);
````

## slide_0151

PDF 第 76 页上半页 · `resources/lecture/slides/slide_0151.png`

````text
Heterogeneous Computing vecAdd CUDA Host Code
#include <cuda.h>
void vecAdd(float *h_A，float *h_B，float *h_C，int n){
int size = n* sizeof(float);
Part 1
float*d_A，*d_B，*d_C;
Part 2
//Part1
Host Memory
DeviceMemory
// Allocate device memory for A，B，and C
CPU
GPU
//copy A and B todevice memory
//Part2
// Kernel launch code - the device performs the actual
Part 3
vector addition
//Part3
//copyCfrom thedevicememory
````

## slide_0152

PDF 第 76 页下半页 · `resources/lecture/slides/slide_0152.png`

````text
Partial Overview of CUDA Memories
- Device code can:
(Device) Grid
- R/w per-thread registers
Block (0, 0)
Block (0, 1)
Registers
Registers
Registers
Registers
- R/W all-shared global
Thread (0, 0)
Thread (0, 1)
Thread (0, 0)
Thread (0, 1)
memory
Host
Global
Memory
- Host code can
-- Transfer data to/from per
grid global memory
We will cover more memory typesand
moresophisticatedmemorymodelslater.
````

## slide_0153

PDF 第 77 页上半页 · `resources/lecture/slides/slide_0153.png`

````text
CUDA Device Memory Management APl functions
-cudaMalloc()
-Allocatesanobjectinthedeviceglobal
memory
(Device) Grid
Twoparameters
Block (0, 0)
Block (0, 1)
-Address of apointer to the allocated
Registers
Registers
Registers
Registers
object
Thread (0, 0)
Thread (0, 1)
Thread (0,0)
Thread (0, 1)
- Size of allocated object in terms of
Host
bytes
Global
Memory
- cudaFree()
-Frees object from device global memory
-Oneparameter
-Pointer to freed object
````

## slide_0154

PDF 第 77 页下半页 · `resources/lecture/slides/slide_0154.png` · [查看配图](../../study/figures/slide_0154.png)

````text
Host-Device Data Transfer APl functions
-cudaMemcpy(
-memory data transfer
(Device)Grid
- Requires four parameters
Block (0, 0)
Block (0, 1)
Registers
Registers
Registers
Registers
-Pointer to destination
Thread (0, 0)
Thread (0. 1)
Thread (0, 0)
Thread (0,1)
-Pointer to source
Host
Global
Memory
-Number of bytes copied
-Type/Direction of transfer
-Transfer to device is synchronous
with respect to the host
````

## slide_0155

PDF 第 78 页上半页 · `resources/lecture/slides/slide_0155.png`

````text
Vector Addition, Explicit Memory Management
Allocate h_A，h_B，h_C ….
_A
void vecAdd（float *h_A，float *h_B，float *h_C，int n)
h_B
int size = n * sizeof(float); float *d_A，*d_B，*d_C;
h_C
Host Memory
Device Memory
cudaMalloc（(void **）&d_A，size）;
cudaMalloc（(void **）&d_B，size);
A
cudaMalloc((void **）&d_C，size）;
h_B
d_B
cudaMemcpy(d_A，h_A， size,
cudaMemcpyHostToDevice);
h_C
d_C
cudaMemcpy(d_B，h_B， size,
CudaMemcpyHostToDevice);
Host Memory
Device Memory
//Kernelinvocationcode-tobeshownlater
d_A
h_B
d_B
cudaMemcpy(h_C，d_C，size，cudaMemcpyDeviceToHost);
h_C
d_C
cudaFree(d_A);cudaFree(d_B);cudaFree(d_C);
Free h_A，h_B,h_C ..
Host Memory
Device Memory
````

## slide_0156

PDF 第 78 页下半页 · `resources/lecture/slides/slide_0156.png`

````text
Unified Memory
cudaMallocManaged(
(Device)Grid
void** ptr, size_t size)
Block (0, 0)
Block (0, 1)
- Single memory space for all
Registers
Registers
Registers
Registers
CPUs/GPUs
Thread (0, 0)
Thread (0, 1)
Thread (0, 0)
Thread (0,1)
-Maintain single copy of data
-CUDA-managed data
Host
Global
Memory
- On-demand page migration
Compatible with cudaMalloc(),
UnifiedMemory
cudaFree()
-Canbe optimized
-cudaMemAdvise(),
cudaMemPrefetchAsync(),
-cudaMemcpyAsync()
````

## slide_0157

PDF 第 79 页上半页 · `resources/lecture/slides/slide_0157.png`

````text
Vector Addition, Unified Memory
float*A，*B，*C
cudaMallocManaged(&A， n * sizeof(float));
cudaMallocManaged(&B, n * sizeof(float)）;
cudaMallocManaged(&C，n * sizeof(float)）;
//InitializeA，B
void vecAdd(float *A， float *B， float *C， int n)
{
Kernel invocation code - to be shown later
Unified Memory
cudaFree（A);
cudaFree(B);
cudaFree(C);
````

## slide_0158

PDF 第 79 页下半页 · `resources/lecture/slides/slide_0158.png`

````text
In Practice, Check for APl Errors in Host Code
cudaError t
err = cudaMalloc((void **) &d_A,
size);
if (err != cudaSuccess)
printf("%s in %s at line %d\n"
cudaGetErrorString(err) ,
FILE
LINE
exit(EXIT FAILURE）;
````

## slide_0159

PDF 第 80 页上半页 · `resources/lecture/slides/slide_0159.png`

````text
讲授内容：Introduction toCUDAC
D
) CUDA C vs. Thrust vs. CUDA Libraries
Memory Allocation and Data Movement API Functions
Threads and Kernel Functions
Introduction to the CUDA Toolkit
5 Nsight Compute and Nsight Systems
Unified Memory
````

## slide_0160

PDF 第 80 页下半页 · `resources/lecture/slides/slide_0160.png`

````text
Data Parallelism - Vector Addition Example
vectorA
A[0]
A[1]
A[2]
A[N-1]
vectorB
B[0]
B[1]
B[2]
B[N-1]
vectorC
C[0]
C[1]
C[2]
C[N-1]
````

## slide_0161

PDF 第 81 页上半页 · `resources/lecture/slides/slide_0161.png`

````text
CUDA Execution Model
-Heterogeneous host (CPU) + device (GPU)
application C program
- Serial parts in host C code
- Parallel parts in device SPMD kernel code
Serial Code (host)
Parallel Kernel(device)
KernelA<<< nBIk, nTid >>>(args);
Serial Code (host)
ParallelKernel(device)
KernelB<<<nBlk,nTid >>>(args);
````

## slide_0162

PDF 第 81 页下半页 · `resources/lecture/slides/slide_0162.png`

````text
Arrays of Parallel Threads
· A cuDA kernel is executed by a grid
(array) of threads
-All threads in a grid run the same kernel code
(Single Program Multiple Data)
-Each thread has indexes that it uses to compute
memory addresses and make control decisions
254255
i = blockIdx.x *
blockDim.x + threadIdx.x;
C[i]=A[i] +B[i];
````

## slide_0163

PDF 第 82 页上半页 · `resources/lecture/slides/slide_0163.png`

````text
Thread Blocks: Scalable Cooperation
Thread Block 0
Thread Block 1
Thread Block N-1
254255
254
255
254
255
：blockIdx.x
=blockIdx.x
=blockIdx.x
blockDim.x +
blockDim.x +
blockDim.x +
threadIdx.x;
threadIdx.x;
threadIdx.x;
C[i]=A[i]+B[i];
C[i]=A[i]+B[i];
C[i]=A[i]+B[i];
-Divide thread array into multiple blocks
- Threads within a block cooperate via shared memory,
atomic operations and barrier synchronization
- Threads in different blocks do not interact
````

## slide_0164

PDF 第 82 页下半页 · `resources/lecture/slides/slide_0164.png`

````text
blockldx and threadldx
Each thread uses indices to decide what data to
work on
-blockldx: 1D, 2D, or 3D (CUDA 4.0)
device
- threadldx: 1D, 2D, or 3D
Grid
Block (0, 0)
Block (0, 1)
Simplifies memory
addressing when processing
Block (1, 0)
Block (1, 1)
multidimensional data
- Image processing
Block (1,1)
(1,0,1)
(1,0,2)
(1,0,3)
- Solving PDEs on volumes
(0,0,2)
````

## slide_0165

PDF 第 83 页上半页 · `resources/lecture/slides/slide_0165.png`

````text
讲授内容：Introduction toCUDAC
D
) CUDA C vs. Thrust vs. CUDA Libraries
Memory Allocation and Data Movement API Functions
Threads and Kernel Functions
Introduction to the CUDA Toolkit
5 Nsight Compute and Nsight Systems
Unified Memory
````

## slide_0166

PDF 第 83 页下半页 · `resources/lecture/slides/slide_0166.png`

````text
NVcC Compiler
-NVIDIA provides a CUDA-C compiler
-nvcc
-NVcC compiles device code then
forwards code on to the host compiler
(e.g. g++)
Can be used to compile & link host only
applications
````

## slide_0167

PDF 第 84 页上半页 · `resources/lecture/slides/slide_0167.png`

````text
Developer Tools - Debuggers
Nsight
CUDA
Nsight
Systems
CUDA-GDB
MEMCHECK
NVIDIA Provided
arm
TotalView
FORGE
3rd Party
https://developer.nvidia.com/debugging-solutions
````

## slide_0168

PDF 第 84 页下半页 · `resources/lecture/slides/slide_0168.png`

````text
Developer Tools - Profilers
NSIGHT
NVVP
NVPROF
NVIDIA Provided
TAU
VampirTrace
3rd Party
https://developer.nvidia.com/performance-analysis-tools
````

## slide_0169

PDF 第 85 页上半页 · `resources/lecture/slides/slide_0169.png`

````text
讲授内容：Introduction toCUDAC
D
) CUDA C vs. Thrust vs. CUDA Libraries
Memory Allocation and Data Movement API Functions
Threads and Kernel Functions
Introduction to the CUDA Toolkit
 Nsight Compute and Nsight Systems
Unified Memory
````

## slide_0170

PDF 第 85 页下半页 · `resources/lecture/slides/slide_0170.png`

````text
Profiling Tools
nvprof
NVVP
Phasing out
Nsight
Nsight
Compute
Systems
Current
````

## slide_0171

PDF 第 86 页上半页 · `resources/lecture/slides/slide_0171.png`

````text
讲授内容：Introduction toCUDAC
① CUDA C vs. Thrust vs. CUDA Libraries
Memory Allocation and Data Movement API Functions
Threads and Kernel Functions
Introduction to the CUDA Toolkit
 Nsight Compute and Nsight Systems
Unified Memory
````

## slide_0172

PDF 第 86 页下半页 · `resources/lecture/slides/slide_0172.png`

````text
Partial Overview of CUDA Memories
Device code can:
R/W per-thread registers
(Device) Grid
Block (0,0)
Block (0, 1)
R/W all-shared global memory
Registers
Registers
Registers
Registers
Host
R/w managed memory
Thread (0, 0)
Thread (0, 1)
Thread (0, 0)
Thread (0,1)
(Unified Memory)
Host
Global
Memory
Memory
Unified Memory
Host code can
Transfer data to/from per grid
global memory
R/w managed memory
````

## slide_0173

PDF 第 87 页上半页 · `resources/lecture/slides/slide_0173.png`

````text
Partial Overview of CUDA Memories
cudaMallocManaged()
Allocates anobjectintheUnifiedMemory
address space.
Twoparameters,with an optional third
(Device) Grid
Block (0, 0)
Block (0, 1)
parameter.
Registers
Registers
Registers
Registers
Addressofapointertotheallocated
Host
Thread (0, 0)
Thread (0,1)
Thread (0, 0)
Thread (0,1)
object
Sizeoftheallocatedobjectintermsof
Host
Global
bytes
Memory
Memory
Unified Memory
[Optional]Flagindicatingifmemorycan
be accessed from any device or stream
cudaFree()
Frees object from unified memory.
One parameter
Pointer tofreedobject
````

## slide_0174

PDF 第 87 页下半页 · `resources/lecture/slides/slide_0174.png`

````text
Partial Overview of CUDA Memories
cudaMemcpy()
· Memory data transfer
(Device) Grid
Block(0,0)
Block (0, 1)
· Requires four parameters
·Pointer to destination
Registers
Registers
Registers
Registers
Host
·Pointer to source
Thread (0, 0)
Thread (0, 1)
Thread (0, 0)
Thread (0, 1)
· Number of bytes copied
Host
Global
·Type/Directionoftransfer
Memory
Memory
Unified Memory
· Depending on the transfer type, the driver
may decide to use the memory on the host
or the device.
·In Unified Memory this function is utilized
to copy data between different arrays,
regardless of position.
````

## slide_0175

PDF 第 88 页上半页 · `resources/lecture/slides/slide_0175.png` · [查看配图](../../study/figures/slide_0175.png)

````text
Putting it all together, vecAdd CuDA host code
using Unified Memory
int main(） {
float *m A，float *m_B，float *m_C，int n;
int size = n * sizeof(float);
cudaMallocManaged((void**) &m_A, size) ;
cudaMallocManaged((void**)
&m_B, size);
cudaMallocManaged((void**） &m_C， size);
Allocation of Managed Memory
//Memoryinitialization on the Host
// Kernel invocation code - to be shown
m_A, m_B gets initialized on the host
later
The deviceperforms the actual vector
cudaFree(m_A) ; cudaFree(m_B) ;
addition
cudaFree(m_C) ;
了
````

## slide_0176

PDF 第 88 页下半页 · `resources/lecture/slides/slide_0176.png`

````text
CUDA Unified Memory for different
architectures
Prior to compute
Compute capability 6.x
capability 6.x
onwards
·There are specialized
·There is no specialized
hardware units managing
hardware units to improve UM
page faulting.
efficiency.
· Data is migrated on demand,
·For data migration the full
meaning that data gets
memory block needs to be
copied only on page fault.
copied synchronically by the
driver.
·Possibility to oversubscribe
memory, enabling
·No memory oversubscription.
larger arrays than the device
memory size.
````

## slide_0177

PDF 第 89 页上半页 · `resources/lecture/slides/slide_0177.png`

````text
讲授内容
>Introduction to CUDA C
>CUDA Parallelism Model
Memory and Data Locality
````

## slide_0178

PDF 第 89 页下半页 · `resources/lecture/slides/slide_0178.png` · [查看配图](../../study/figures/slide_0178.png)

````text
讲授内容：CUDAParallelismModel
① Kernel-Based SPMD Parallel Programming
Multidimensional Kernel Configuration
Color-to-Grayscale Image Processing Example
Image Blur Example
Thread Scheduling
````

## slide_0179

PDF 第 90 页上半页 · `resources/lecture/slides/slide_0179.png`

````text
Example: Vector Addition Kernel
Compute vector sum C = A + B
// Each thread performs one pair-wise addition
global
void vecAddKernel(float* A， float* B， float* C， int
n)
int i = threadIdx.x+blockDim.x*blockIdx.x;
if(i<n） C[i]= A[i] + B[i];
````

## slide_0180

PDF 第 90 页下半页 · `resources/lecture/slides/slide_0180.png`

````text
Example: Vector Addition Kernel Launch
(Host Code)
void vecAdd(float* h_A, float* h_B， float* h_C， int
n)
d_A, d_B, d_C allocations and copies omitted
// Run ceil(n/256.0) blocks of 256 threads each
vecAddKernel<<<ceil(n/256.0),256>>>(d_A, d_B, d_C
n) ;
The ceiling function makes sure that there
are enough threads to cover all elements.
````

## slide_0181

PDF 第 91 页上半页 · `resources/lecture/slides/slide_0181.png`

````text
More on Kernel Launch (Host Code)
void vecAdd(float* h A， float* h B， float* h C， int
n)
This is an equivalent way to express the
ceiling function.
dim3 DimGrid（(n-1)/256 + 1， 1， 1）;
dim3 DimBlock(256， 1， 1）;
vecAddKernel<<<DimGrid,DimBlock>>>(d_A, d_B, d_C,
n);
````

## slide_0182

PDF 第 91 页下半页 · `resources/lecture/slides/slide_0182.png`

````text
More on CUDA Function Declarations
Executed on
Only callable
the:
fromthe:
device_
float DeviceFunc()
device
device
global
voidKernelFunc()
device
host
host_
float HostFunc()
host
host
global
defines a kernel function
Each "__" consists of two underscore characters
A kernel function must return void
device
and
host
can be used together
host
is optional if used alone
````

## slide_0183

PDF 第 92 页上半页 · `resources/lecture/slides/slide_0183.png`

````text
讲授内容：CUDAParallelismModel
① Kernel-Based SPMD Parallel Programming
Multidimensional Kernel Configuration
Color-to-Grayscale Image Processing Example
Image Blur Example
Thread Scheduling
````

## slide_0184

PDF 第 92 页下半页 · `resources/lecture/slides/slide_0184.png`

````text
A Multi-Dimensional Grid Example
host
device
Grid 1
Block(0,
Block(0,
0)
1)
Kernel 1
Block(1,
Block(1,
0)
1)
Block(1,0)
(1,0,0)
(1,0,1)
(1,0,2)
(1,0,3)
````

## slide_0185

PDF 第 93 页上半页 · `resources/lecture/slides/slide_0185.png`

````text
Processing a Picture with a 2D Grid
62x76picture
````

## slide_0186

PDF 第 93 页下半页 · `resources/lecture/slides/slide_0186.png`

````text
Row-Major Layout in C/C++
M
Row*Width+Col=2*4+1=9
M。|M1
M2M M4 M M M,
MsM,M10M11
M12M13M14 M15
M
Mo0Mo,1Mo,2Mo,3 M1,0 M1, M1,2 M1,3
M2.
M3,0 M3,1 M3,2 M3,3
Mo0Mo,Mo,2Mo3
M1,0 M1,1 M1,2 M1,3
M2,0M2,1M2,2M2,3
M3,0 M3,1 M3,2 M3,3
````

## slide_0187

PDF 第 94 页上半页 · `resources/lecture/slides/slide_0187.png`

````text
Source Code of a PictureKernel
global
void PictureKernel(float* d_Pin， float* d_Pout,
int height, int width)
// Calculate the row # of the d Pin and d Pout element
int Row = blockIdx.y*blockDim.y + threadIdx.y;
// Calculate the column # of the d Pin and d Pout element
int Col = blockIdx.x*blockDim.x + threadIdx.x;
// each thread computes one element of d_Pout if in range
if（(Row < height）&&(Col< width)）{
d Pout[Row*width+Col] = 2.0*d_Pin[Row*width+Col];
Scaleeverypixelvalueby2.0
````

## slide_0188

PDF 第 94 页下半页 · `resources/lecture/slides/slide_0188.png`

````text
Host Code for Launching PictureKernel
assume that the picture is m X n,
// m pixels in Y dimension and n pixels in x dimension
// input d_Pin has been allocated on and copied to device
// output d_Pout has been allocated on device
dim3 DimGrid((n-1)/16 + 1， (m-1)/16+1， 1);
dim3 DimBlock(16， 16， 1) ;
PictureKernel<<<DimGrid,DimBlock>>>(d_Pin, d_Pout, m, n);
````

## slide_0189

PDF 第 95 页上半页 · `resources/lecture/slides/slide_0189.png` · [查看配图](../../study/figures/slide_0189.png)

````text
Covering a 62x76 Picture with 16x16 Blocks
16x16block
Not all threads inaBlockwill followthesamecontrolflowpath.
````

## slide_0190

PDF 第 95 页下半页 · `resources/lecture/slides/slide_0190.png`

````text
讲授内容：CUDAParallelismModel
① Kernel-Based SPMD Parallel Programming
Multidimensional Kernel Configuration
Color-to-Grayscale Image Processing Example
Image Blur Example
Thread Scheduling
````

## slide_0191

PDF 第 96 页上半页 · `resources/lecture/slides/slide_0191.png`

````text
RGB Color lmage Representation
·Each pixel in an image is an RGB value
·The format of an image's row is
(r g b) (r g b) ... (r g b)
·RGB ranges are not distributed uniformly
· Many different color spaces, here we show the
constants to convert to AdobeRGB color space
·The vertical axis (y value) and horizontal axis (x
value)showthefractionofthepixelintensitythat
should be allocated to G and B.The remaining
fraction (1-y-x) of the pixel intensity that should be
assigned to R
·The triangle contains all the representable colors in
thiscolorspace
````

## slide_0192

PDF 第 96 页下半页 · `resources/lecture/slides/slide_0192.png`

````text
RGB to Grayscale Conversion
A grayscale digital image is an image in which the value
of each pixel carries only intensity information.
````

## slide_0193

PDF 第 97 页上半页 · `resources/lecture/slides/slide_0193.png`

````text
Color Calculating Formula
•For each pixel (r g b) at (l, J) do:
grayPixel[l,J] = 0.21*r + 0.71*g + 0.07*b
●This is just a dot product <[r,g,b],[0.21,0.71,0.07]>
with the constants being specific to input RGB space
0.71
0.21
0.07
````

## slide_0194

PDF 第 97 页下半页 · `resources/lecture/slides/slide_0194.png` · [查看配图](../../study/figures/slide_0194.png)

````text
RGB to Grayscale Conversion Code
#define CHANNELS 3//wehave3 channels
if(x<width&&y<height）{
corresponding to RGB
//get 1D coordinate for the grayscaleimage
// The input image is encoded as unsigned
characters [0,255]
int grayoffset =y*width + x;
_global_void colorConvert(unsigned char *
//one can think of the RGB image having
grayImage,
// CHANNEL times columns than the gray scale
unsigned char * rgbImage,
image
int width, int
int rgbOffset = grayOffset*CHANNELS;
height）（
unsigned char r = rgbImage[rgboffset
]；//
int x = threadIdx.x + blockidx.x * blockDim.x;
red value for pixel
int y = threadIdx.y + blockIdx.y * blockDim.y;
unsigned char g = rgbImage[rgboffset + 1];//
green value for pixel
unsigned char b = rgbImage[rgboffset + 2];//
if(x<width&&y<height）{
blue value for pixel
//perform the rescaling and store it
//We multiply by floating point constants
grayImage[grayoffset] = 0.21f*r + 0.71f*g +
0.07f*b;
````

## slide_0195

PDF 第 98 页上半页 · `resources/lecture/slides/slide_0195.png`

````text
RGB to Grayscale Conversion Code
if(x< width && y< height）{
#define CHANNELS 3 // we have 3 channels corresponding
//get 1D coordinate for the grayscale
to RGB
image
// The input image is encoded as unsigned characters
[0，255]
int grayoffset = y*width + x;
_global
void colorConvert(unsigned char *
// one can think of the RGB image having
grayImage,
// CHANNEL times columns than the gray
unsigned char * rgbImage,
scale image
int width，int height）{
int rgbOffset = grayOffset*CHANNELS;
int x=threadIdx.x+ blockIdx.x *blockDim.x;
unsigned char r =rgbImage[rgboffset
];//red value for pixel
int y = threadIdx.y + blockIdx.y *blockDim.y;
unsigned char g = rgbImage[rgboffset + 1];
//green value for pixel
if(x<width&&y<height）{
unsigned char b=rgbImage[rgboffset+ 2];
// blue value for pixel
//perform the rescaling and store it
// We multiply by floating point constants
grayImage[grayOffset]=0.21f*r + 0.71f*g+
0.07f*b;
````

## slide_0196

PDF 第 98 页下半页 · `resources/lecture/slides/slide_0196.png`

````text
RGB to Grayscale Conversion Code
if(x<width&&y<height）{
// we have 3 channels corresponding to RGB
// get 1D coordinate for the grayscale image
// The input image is encoded as unsigned
int grayoffset =y*width + x;
characters [0，255]
_global_ void colorConvert(unsigned char *
// one can think of the RGB image having
grayImage,
// CHANNEL times columns than the gray Scale
unsigned char * rgbImage,
image
int width，int
int rgbOffset = grayOffset*CHANNELS;
height）{
unsigned char r =rgbImage[rgboffset
1;//
int x = threadIdx.x + blockIdx.x * blockDim.x;
red value for pixel
int y= threadIdx.y + blockIdx.y *blockDim.y;
unsigned char g= rgbImage[rgboffset+ 1];//
greenvaluefor pixel
unsigned char b=rgbImage[rgboffset+ 2];//
if(x<width&&y<height）{
blue value for pixel
//perform the rescaling and store it
//We multiply by floating point constants
grayImage[grayoffset]= 0.21f*r + 0.71f*g +
0.07f*b;
````

## slide_0197

PDF 第 99 页上半页 · `resources/lecture/slides/slide_0197.png`

````text
讲授内容：CUDAParallelismModel
① Kernel-Based SPMD Parallel Programming
Multidimensional Kernel Configuration
Color-to-Grayscale Image Processing Example
Image Blur Example
Thread Scheduling
````

## slide_0198

PDF 第 99 页下半页 · `resources/lecture/slides/slide_0198.png`

````text
Image Blurring
````

## slide_0199

PDF 第 100 页上半页 · `resources/lecture/slides/slide_0199.png`

````text
Blurring Box
````

## slide_0200

PDF 第 100 页下半页 · `resources/lecture/slides/slide_0200.png`

````text
Image Blur as a 2D Kernel
global
void blurKernel(unsigned char * in, unsigned char * out, int w,
int h)
int Col  = blockIdx.x * blockDim.x + threadIdx.x;
int Row = blockIdx.y * blockDim.y + threadIdx.y;
if (Col < w && Row < h）{
. // Rest of our kernel
````

## slide_0201

PDF 第 101 页上半页 · `resources/lecture/slides/slide_0201.png` · [查看配图](../../study/figures/slide_0201.png)

````text
//Gettheaverageofthesurrounding
2xBLUR_SIZE x 2xBLUR_SIZE box
_global
for(int blurRow = -BLUR_SIZE;blurRow
void blurKernel(unsigned char * in，unsigned
< BLUR_SIZE+1；++blurRow）{
char * out， int w，int h） {
for(int blurCol = -BLUR_SIZE;
int Col=blockIdx.x *blockDim.x +
blurCol< BLUR_SIZE+l;++blurCol）{
threadIdx.x;
int Row=blockIdx.y* blockDim.y+
threadIdx.y;
int curRow = Row + blurRow;
int curCol = Col + blurCol;
if(Col<w&&Row<h）{
// Verify we have a valid
image pixel
int pixVal =0;
if(curRow >-1&&curRow<h
int pixels = 0;
&&curCol>-1&&curCol<w）{
pixVal += in[curRow *w +
// Write our new pixel value out
curCol];
out[Row * w + Col] = (unsigned
pixels++;//Keep trackof
char)(pixVal / pixels);
number of pixels in the accumulated total
````

## slide_0202

PDF 第 101 页下半页 · `resources/lecture/slides/slide_0202.png`

````text
讲授内容：CUDAParallelismModel
① Kernel-Based SPMD Parallel Programming
Multidimensional Kernel Configuration
Color-to-Grayscale Image Processing Example
Image Blur Example
Thread Scheduling
````

## slide_0203

PDF 第 102 页上半页 · `resources/lecture/slides/slide_0203.png`

````text
Transparent Scalability
Device
Device
Block0Block1
Block 0
Block1
Block2Block3
Block0
Block1
Block2
Block3
Block4Block5
Block2
Block3
Block6Block7
Block4
Block5
Block6
Block7
Block4
Block5
Block6
Block7
Each block can execute in any order relative to others.
Hardware is free to assign blocks to any processor at any time
· A kernel scales to any number of parallel processors
````

## slide_0204

PDF 第 102 页下半页 · `resources/lecture/slides/slide_0204.png`

````text
Example: Executing Thread Blocks
- Threads are assigned to Streaming
Multiprocessors (SM) in block
granularity
-Up to 32 blocks to each SM as resource allows
SM
-Volta SM can take up to 2048 threads
-Could be 256 (threads/block) * 8 blocks
Blocks
-Or 512 (threads/block) * 4 blocks, etc.
Shared
- SM maintains thread/block idx #s
- SM manages/schedules thread
execution
````

## slide_0205

PDF 第 103 页上半页 · `resources/lecture/slides/slide_0205.png`

````text
Warps as Scheduling Units
Each Block is executed as 32-thread Warps
-An implementation decision, not part of the
CUDA programming model
-Warps are scheduling units in SM
-Threads in a warp execute in SiMD
-Future GPUs may have different number of
threads in each warp
````

## slide_0206

PDF 第 103 页下半页 · `resources/lecture/slides/slide_0206.png`

````text
Warp Example
· If 3 blocks are assigned to an SM and each
block has 256 threads, how many Warps are
there in an SM?
- Each Block is divided into 256/32 = 8 Warps
-There are 8 * 3 = 24 Warps
Block 0 Warps
Block 1 Warps
Block 2 Warps
Register File
L1
Shared Memory
````

## slide_0207

PDF 第 104 页上半页 · `resources/lecture/slides/slide_0207.png`

````text
Example: Thread Scheduling (Cont.)
SM implements zero-overhead warp
scheduling
-Warps whose next instruction has its operands
ready for consumption are eligible for
execution
-Eligible Warps are selected for execution based
on a prioritized scheduling policy
-All threads in a warp execute the same
instruction when selected
````

## slide_0208

PDF 第 104 页下半页 · `resources/lecture/slides/slide_0208.png`

````text
Block Granularity Considerations
- For Matrix Multiplication using multiple blocks, should
each block have 4X4, 8X8 or 30X30 threads for Volta?
-For 4X4, we have 16 threads per Block. Each SM can take
up to 2048 threads, which translates to 128 Blocks. However,
each SM can only take up to 32 Blocks, so only 512 threads
will go into each SM!
-For 8X8, we have 64 threads per Block. Since each SM can
take up to 2048 threads, it can take up to 32 Blocks and
achieve full capacity unless other resource considerations
overrule.
-For 30x30, we would have 900 threads per Block. Only two
blocks could fit into an SM for Volta, so only 1800/2048 of
the SM thread capacity would be utilized.
````

## slide_0209

PDF 第 105 页上半页 · `resources/lecture/slides/slide_0209.png`

````text
讲授内容
>Introduction to CUDA C
>CUDA Parallelism Model
Memory and Data Locality
````

## slide_0210

PDF 第 105 页下半页 · `resources/lecture/slides/slide_0210.png`

````text
讲授内容：Memory andDataLocality
OCUDAMemories
Tiled Parallel Algorithms
Tiled Matrix Multiplication
Tiled Matrix Multiplication Kernel
Handling Arbitrary Matrix Sizes in Tiled Algorithms
````

## slide_0211

PDF 第 106 页上半页 · `resources/lecture/slides/slide_0211.png`

````text
Review: Image Blur Kernel.
//Get the average of the surrounding 2xBLUR_SIZE x 2xBLUR_SIZE box
for(int blurRow=-BLUR SIZE;blurRow< BLUR SIZE+l;++blurRow）{
for(int blurCol=-BLUR SIZE;blurCol< BLUR SIZE+l;++blurCol)
int curRow = Row + blurRow;
int curCol = Col + blurCol;
// Verify we have a valid image pixel
if(curRow>-1&&curRow< h&&curCol>-1&&curCol<w）{
pixVal += in[curRow * w + curCol];
pixels++;// Keep track of number of pixels in the
accumulated total
// Write ournew pixel valueout
(saxtd / exd)(euo aubsun) = [oo + m ￥ mot]no
````

## slide_0212

PDF 第 106 页下半页 · `resources/lecture/slides/slide_0212.png`

````text
How about performance on a GPu
- All threads access global memory for their input matrix
elements
- One memory accesses (4 bytes) per floating-point addition
-4B/sofmemorybandwidth/FLOPS
-Assume a GPU with
-Peak floating-point rate 1,600 GFLOPS with 600 GB/s DRAM bandwidth
- 4*1,600 = 6,400 GB/s required to achieve peak FLOPS rating
-The600 GB/smemorybandwidth limits theexecution at150 GFLOPS
- This limits the execution rate to 9.3% (150/1600) of the peak
floating-point execution rate of the device!
-Need to drastically cut down memory accesses to get close
to the1,600 GFLOPS
````

## slide_0213

PDF 第 107 页上半页 · `resources/lecture/slides/slide_0213.png`

````text
Example - Matrix Multiplication
N
WIDTH
M
WIDTHE
WIDTH
Row
BL
BLOCK_WIDTH
WIDTH
WIDTH
个
Col
````

## slide_0214

PDF 第 107 页下半页 · `resources/lecture/slides/slide_0214.png`

````text
A Basic Matrix Multiplication
global
void MatrixMulKernel(float* M, float* N, float* P， int
Width）{
// Calculate the row index of the P element and M
int Row = blockIdx.y*blockDim.y+threadIdx.Y;
// Calculate the column index of P and N
int Col = blockIdx.x*blockDim.x+threadIdx.x;
if（(Row< Width）&&(Col< Width)）{
float Pvalue = 0;
// each thread computes one element of the block sub-matrix
for （int k = O;k < Width; ++k）{
}
P[Row*Width+Col] = Pvalue;
````

## slide_0215

PDF 第 108 页上半页 · `resources/lecture/slides/slide_0215.png`

````text
Example - Matrix Multiplication
global
void MatrixMulKernel(float* M, float* N, float* P， int
Width）{
// Calculate the row index of the P element and M
int Row = blockIdx.y*blockDim.y+threadIdx.Y;
// Calculate the column index of P and N
int Col = blockIdx.x*blockDim.x+threadIdx.x;
if（(Row<Width）&&(Col<Width)）{
float Pvalue = 0;
// each thread computes one element of the block sub-matrix
for（int k =O;k < Width;++k）{
}
P[Row*Width+Col] = Pvalue;
````

## slide_0216

PDF 第 108 页下半页 · `resources/lecture/slides/slide_0216.png`

````text
A Toy Example: Thread to P Data Mapping
Block(0,0)
Block(0,1)
Thread(0,1)
Thread(0,0)
strip
P0.0
Po,1
Po,2
P0,3
BLOCK_WIDTH= 2
Thread(1,0)
Thread(1,1)
P1,1
P1,2
P1,3
P2,0
P2,1
P22
P2,3
P3,0
P3.1
P3,2
P33
Block(1,0)
Block(1,1)
````

## slide_0217

PDF 第 109 页上半页 · `resources/lecture/slides/slide_0217.png`

````text
Calculation of Po,o and Po,1
Nb,0
No,1
'N"'N
N2,0
N2,
N3,0
N3,
AM
0,0
0,3
M1,0|M1,1 M1,2|M1,3
P
````

## slide_0218

PDF 第 109 页下半页 · `resources/lecture/slides/slide_0218.png`

````text
Programmer View of CUDA Memories
Grid
Block (0, 0)
Block (1, 0)
Shared Memory
Shared Memory
Registers
Registers
Registers
Registers
Thread (0,0)Thread (1,0)
Thread (0,0)Thread (1,0)
Host
Global Memory
Constant Memory
````

## slide_0219

PDF 第 110 页上半页 · `resources/lecture/slides/slide_0219.png`

````text
Declaring CUDA Variables
Variable declaration
Memory
Scope
Lifetime
int LocalVar;
register
thread
thread
device_
_shared__ int SharedVar;
shared
block
block
_device_
int GlobalVar;
global
grid
application
_device__constant_ int ConstantVar;
constant
grid
application
device
is optional when used with
shared
or
constant
-Automatic variables reside in a register
-Except per-thread arrays that reside in global
memory
````

## slide_0220

PDF 第 110 页下半页 · `resources/lecture/slides/slide_0220.png`

````text
Example:
Shared Memory Variable Declaration
void blurKernel(unsigned
l char * in,
unsigned char
out, int w， int h)
shared
float
ds in[TILE WIDTH][TILE
 WIDTH];
````

## slide_0221

PDF 第 111 页上半页 · `resources/lecture/slides/slide_0221.png`

````text
Where to Declare Variables?
lobal
Can host access it?
register
constant
shared
Outside of
In the kernel
any Function
````

## slide_0222

PDF 第 111 页下半页 · `resources/lecture/slides/slide_0222.png`

````text
Shared Memory in CUDA
-A special type of memory whose contents are
explicitly defined and used in the kernel source
code
-One in each SM
-Accessed at much higher speed (in both latency and
throughput) than global memory
-Scope of access and sharing - thread blocks
- Lifetime - thread block, contents will disappear after the
corresponding thread finishes terminates execution
-Accessed by memory load/store instructions
-A form of scratchpad memory in computer architecture
````

## slide_0223

PDF 第 112 页上半页 · `resources/lecture/slides/slide_0223.png`

````text
讲授内容：MemoryandDataLocality
O CUDA Memories
Tiled Parallel Algorithms
Tiled Matrix Multiplication
Tiled Matrix Multiplication Kernel
Handling Arbitrary Matrix Sizes in Tiled Algorithms
````

## slide_0224

PDF 第 112 页下半页 · `resources/lecture/slides/slide_0224.png`

````text
Global Memory Access Pattern
of the Basic Matrix Multiplication Kernel
GlobalMemory
Thread 1
Thread 2
````

## slide_0225

PDF 第 113 页上半页 · `resources/lecture/slides/slide_0225.png`

````text
Basic Concept of Tiling
-In a congested traffic system, significant reduction of vehicles can
greatly improve the delay seen by all vehicles
-Carpooling for commuters
 Tiling for global memory accesses
- drivers = threads accessing their memory data operands
-cars=memoryaccessrequests
````

## slide_0226

PDF 第 113 页下半页 · `resources/lecture/slides/slide_0226.png`

````text
Some Computations are More Challenging to Tile
- Some carpools may be easier than others
- Car pool participants need to have similar work schedule
-Somevehicles may be more suitablefor carpooling
- Similar challenges exist in tiling
RIDERS
PLEASE
````

## slide_0227

PDF 第 114 页上半页 · `resources/lecture/slides/slide_0227.png`

````text
Carpools need synchronization.
- Good: when people have similar schedule
WorkerA
sleep
work
dinner
Time
WorkerB
sleep
work
dinner
````

## slide_0228

PDF 第 114 页下半页 · `resources/lecture/slides/slide_0228.png`

````text
Carpools need synchronization.
- Bad: when people have very different schedule
WorkerA
party
sleep
work
time
WorkerB
sleep
work
dinner
````

## slide_0229

PDF 第 115 页上半页 · `resources/lecture/slides/slide_0229.png`

````text
Same with Tiling
- Good: when threads have similar access timing
Thread 1
Time
Thread 2
Thread 1
Time
Thread 2
- Bad: when threads have very different timing
````

## slide_0230

PDF 第 115 页下半页 · `resources/lecture/slides/slide_0230.png`

````text
Outline of Tiling Technique
- Identify a tile of g!obal memory contents that are
accessed by muitiple threads
- Load the tile from global memory into on-chip
memory
- Use barrier synchronization to make sure that all
threads are ready to start the phase
-- Have the multiple threads to access their data from
the on-chip memory
- Use barrier synchronization to make sure that all
threads have'completed the current phase
- Move on to the next tile
````

## slide_0231

PDF 第 116 页上半页 · `resources/lecture/slides/slide_0231.png`

````text
讲授内容：MemoryandDataLocality
O CUDAMemories
Tiled Parallel Algorithms
Tiled Matrix Multiplication
Tiled Matrix Multiplication Kernel
Handling Arbitrary Matrix Sizes in Tiled Algorithms
````

## slide_0232

PDF 第 116 页下半页 · `resources/lecture/slides/slide_0232.png`

````text
Matrix Multiplication
-Data access pattern
N
-Each thread - a row of M
and a column of N
-Each thread block - a strip
of M and a strip of N
M
Row
BLOCK_WIDTH
WIDTH
WIDTH
个
Col
````

## slide_0233

PDF 第 117 页上半页 · `resources/lecture/slides/slide_0233.png`

````text
Tiled Matrix Multiplication
- Break up the execution
N
of each thread into
phases
WIDTH
-- so that the data
accesses by the thread
block in each phase
are focused on one tile
M
of M and one tile of N
- The tile is of
WIDTHE
BLOCK SIZE elements
in each dimension
BLOCK_WIDTH
WIDTH
WIDTH
````

## slide_0234

PDF 第 117 页下半页 · `resources/lecture/slides/slide_0234.png`

````text
Loading a Tile
-All threads in a block
participate
-Each thread loads one M element
and one N element in tiled code
````

## slide_0235

PDF 第 118 页上半页 · `resources/lecture/slides/slide_0235.png`

````text
Phase 0 Load for Block (0,0)
NooNo,1
Noo No.1
SharedMemory
N.0N.1
N2,0N2,1N2,2N2,3
N3,0N3,1N3.2N3,3
SharedMemory
Mio.0
MooMo.1
P0,0P0,1
Ma,0M1.1
P1.0
P
M2.0
M2,1
M2,2
M2,3
P
M3,0M3,1
M3,2M3.3
````

## slide_0236

PDF 第 118 页下半页 · `resources/lecture/slides/slide_0236.png`

````text
Phase 0 Use for Block (0,0)
(iteration o)
No.0No.1No.,2 No.3
No.0 No.1
Shared Memory
N1.0N1.1
N1.2N1,3
N2,0
N2,1
N2.2N2.3
N3,0
N3,1
N3,2N3,3
SharedMemory
Mo.0Mo.1
Mo,2Mo.3
M1.0
M1,1
M1,2M1,3
M1.0M..1
P
M2,0
M2,1
M2,2M2,3
M3,0M3.1
M3,2M3,3
````

## slide_0237

PDF 第 119 页上半页 · `resources/lecture/slides/slide_0237.png`

````text
Phase 0 Use for Block (o,0)
(iteration 1)
No.0No,1No.2No.3
No.0No.1
SharedMemory
N1.0N1,1N1.2N1,3
LNON
N2,0
N2,1
N2,2N2,3
N3,0
N3,1
N3.2N3,3
Shared Memory
Mo,2
Mo,3
Mo.oMo.
P
M1.0
M1,1
M1.2
M1,3
M1.0M1
M2,0M2,1
M2,2M2.3
M3,0M3,1
M3,2M3,3
````

## slide_0238

PDF 第 119 页下半页 · `resources/lecture/slides/slide_0238.png`

````text
Phase 1 Load for Block (0,0)
No.0No,1No,2 No.3
N1,0N1.1
N1.2N1,3
N2,0N2.1
N22 N2 3
N>o N2.1
Shared Memory
N3,0 N3.1
N32N3 3
N≥0 N2.1
SharedMemory
Mo.0Mo.1
Mo.2/Mo.3
P0,0
P
0,2
P
M1,0M1,1
M1,2M4.3
M4,2M1.3
P1,0
M2.0M2,1
M2,2M2,3
2.0
R
2,1
P
2,2
M3,0M3,1 M3,2M3.3
3,1
3.2
````

## slide_0239

PDF 第 120 页上半页 · `resources/lecture/slides/slide_0239.png`

````text
Phase 1 Use for Block (0,0) (iteration 0)
No.0No.1No,2No.3
N1.0N1.1N,2N1,3
N2.0N2,1N2,2N2,3
'NORN
SharedMemory
N3.0N3.,1N3.2N3,3
N3oN.
SharedMemory
Mo.0Mo.1Mo.2Mo.3
Mo,2Mo.s
M1,0M1,1
M1,2M1.3
M2,0M2,1
M2,2M2.3
M3,0M3,1M3,2M3.3
````

## slide_0240

PDF 第 120 页下半页 · `resources/lecture/slides/slide_0240.png`

````text
Phase 1 Use for Block (0,0) (iteration 1)
No.0No.1No.2No.3
N1.0N1.1
N1.2N1,3
N2,0N2,1
N2,2N2,3
N2,0N2,1
SharedMemory
N3,0N3.1
N3,2N3,3
NsoN4.1
SharedMemory
Mo.0Mo.1
Mo.2Mo.3
Mo.,2Mo.3
PloP
P
M1,0M1,1
M1,2M1,3
M1.2M1.s
Pio
M2,0M2,1
M2,2M2.3
P2,0
P2,1
P2,2
M3,0M3,1 M3,2M3.3
3,1
````

## slide_0241

PDF 第 121 页上半页 · `resources/lecture/slides/slide_0241.png` · [查看配图](../../study/figures/slide_0241.png)

````text
Execution Phases of Toy Example
Phase 0
Phase 1
threado.o
Mo,0
No.0
PValueo.o +=
Mo,2
N2.0
PValueo.o +=
Mdso.o*Ndso.0 +
Mdso.o*Ndso.0 +
Mdso.0
Ndso.0
Mdso.1 *Nds1,0
Mdso.0
Ndso.0
Mdso.1 *Nds1,.0
threado.1
Mo,1
No,1
PValueo.1 +=
M0,3
N2,1
PValueo.1 +=
Mdso.o*Ndso,1 +
↑
Mdso.o*Ndso.,1 +
Mdso.1
Nds1,.0
Mdso,1*Nds1,1
Mdso.1
Ndso.1
Mdso.1 *Nds1,1
thread1,0
M,0
N1,0
PValue1,.0 +=
M1,2
N3,0
PValue1,0 +=
Mds1,0*Ndso.0 +
↑
Mds1,0*Ndso.0 +
Mds1,0
Nds1,0
Mds1,1*Nds1,0
Mds1,0
Nds1.0
Mds1,1 *Nds1,0
thread,1
M,1
N,1
PValue,1 +=
M1,3
N3,1
PValue1,1 +=
↑
↑
Mds1,.0*Ndso,1 +
↑
Mds1.0*Ndso.1 +
Mds1,1
Nds1,1
Mds1,1 *Nds1,1
Mds1,1
Nds1,1
Mds1,1*NdS1,1
time
````

## slide_0242

PDF 第 121 页下半页 · `resources/lecture/slides/slide_0242.png`

````text
Execution Phases of Toy Example (cont.)
Phase 0
Phase 1
threado.o
Mo,0
No,0
PValueo,.0 +=
Mo,2
N2.0
PValueo.0 +=
↑
Mdso.0*Ndso.0 +
↑
Mdso.o*Ndso.0 +
Mdso.0
Ndso.0
Mdso, *Nds1,0
Mdso.0
Ndso.0
Mdso,1*Nds1,0
threado.1
Mo,1
No,1
RValue6,1 +=
Mo,3
N2,1
PValueo,1 +=
↑
Mdso.0*Ndso.,1 +
Mdso.o*Ndso.1 +
Mdso.1
Nds1,0
Mdso, *Nds1,1
Mdso,1
Ndso.1
Mdso.,1*Nds1,1
thread1,0
M1,0
N1,0
PValue1,0 +=
M1,2
N3,0
PValue1,0 +=
↑
Mds1,*Ndso.0 +
↑
Mds1,0*Ndso.0 +
Mds1,0
Nds1,0
Mds1, *Nds1,.0
Mds1,0
Nds1.0
Mds1, *Nds1,0
thread1,1
Mi,1
Ni,1
PValue1,1 +=
M1,3
N3,1
PValue1,1 +=
↑
Mds1,0*Ndso.,1 +
↑
Mds1,.o*Ndso,1 +
Mds,1
Nds1,1
Mds1,1*Nds1,1
Mds1,1
Nds1.1
Mds1, *Nds1,1
time
````

## slide_0243

PDF 第 122 页上半页 · `resources/lecture/slides/slide_0243.png`

````text
Barrier Synchronization
-Synchronize all threads in a block
 -_syncthreads()
-All threads in the same block must reach the
syncthreads() before any of the them can
move on
- Best used to coordinate the phased execution
tiled algorithms
- To ensure that all elements of a tile are loaded at the beginning of
a phase
- To ensure that all elements of a tile are consumed at the end of a
phase
````

## slide_0244

PDF 第 122 页下半页 · `resources/lecture/slides/slide_0244.png`

````text
讲授内容：Memory and Data Locality
OCUDA Memories
Tiled Parallel Algorithms
Tiled Matrix Multiplication
Tiled Matrix Multiplication Kernel
Handling Arbitrary Matrix Sizes in Tiled Algorithms
````

## slide_0245

PDF 第 123 页上半页 · `resources/lecture/slides/slide_0245.png`

````text
Loading lnput Tile O of M (Phase O)
- Have each thread load an M
N
element and an N element at
the same relative position
as its P element.
WIDTH
int Row = by * blockDim.y + ty;
int Col = bx* blockDim.x+ tx;
2D indexing for accessing Tile O:
[M[Row][tx]
N[ty][Col]
M
WIDTHE
Row
TILE_WIDTH
WIDTH
WIDTH
Col
````

## slide_0246

PDF 第 123 页下半页 · `resources/lecture/slides/slide_0246.png`

````text
Loading Input Tile O of N (Phase O)
-Have each thread load an M
N
element and an N element at
the same relative position as
its P element.
int Row = by * blockDim.y + ty;
int Col =bx*blockDim.x+tx;
2Dindexingfor accessingTileO:
M[Row][tx]
N[ty][Col]
M
WIDTHE
Row
BLOCK_WIDTH
WIDTH
WIDTH
Col
````

## slide_0247

PDF 第 124 页上半页 · `resources/lecture/slides/slide_0247.png`

````text
Loading lnput Tile 1 of M (Phase 1)
N
2D indexing for accessing Tile 1:
M[Row][1*TILE_WIDTH + tx]
 +HIMlN
M
WIDTHE
Row
BLOCK_WIDTH
WIDTH
WIDTH
Col
````

## slide_0248

PDF 第 124 页下半页 · `resources/lecture/slides/slide_0248.png`

````text
Loading Input Tile 1 of N (Phase 1)
N
2D indexing for accessing Tile 1:
M[Row][1*TILE WIDTH + tx]
WIDTH
N[1*TILE*WIDTH + ty][Col]
M
WIDTHE
Row
BLOCK_WIDTH
WIDTH
WIDTH
Col
````

## slide_0249

PDF 第 125 页上半页 · `resources/lecture/slides/slide_0249.png`

````text
M and N are dynamically allocated - use 1D indexing
M[Row][p*TILE WIDTH+tx]
M[Row*Width + p*TILE WIDTH + tx]
N[p*TILE_WIDTH+ty][Col]
N[(p*TILE_WIDTH+ty) *Width + Col]
where p is the sequence number of the current phase
````

## slide_0250

PDF 第 125 页下半页 · `resources/lecture/slides/slide_0250.png`

````text
Tiled Matrix Multiplication Kernel
global
void MatrixMulKernel(float*M,float*N,
// Loop over the M and N tiles
floatP,IntWidth)
required to compute the P
element
shared
float
dS_M[TILE_WIDTH][TILE_WIDTH];
for（int p=O;p<
shared
float
n/TILE_WIDTH;++p)
HIM TIL]HIM II]N S
//Collaborativeloading
of
M and N tiles into shared
int bx = blockIdx.x;
int by = blockIdx.y;
memory
int tx = threadIdx.x;int ty = threadIdx.y;
ds_M[ty][tx] = M[Row*Width +
p*TILE_WIDTH+tx];
int Row = by * blockDim.y+ ty;
int Col = bx *blockDim.x +tx;
ds_N[ty][tx] =
float Pvalue = 0;
N[(p*TILE_WIDTH+ty)*Width + Col];
syncthreads();
//Loop over the M and N tiles required to
compute the P element
for（inti=0;i<
for（int p=O;p< n/TILE_WIDTH;++p）{
TILE WIDTH;++i)Pvalue +=
ds_M[ty][i]
* ds_N[i][tx];
{
_synchthreads();
P[Row*Width+Col]= Pvalue;
````

## slide_0251

PDF 第 126 页上半页 · `resources/lecture/slides/slide_0251.png`

````text
Tiled Matrix Multiplication Kernel
global--void MatrixMulKernel(float*M,float*N,
//Loop over the M and N tiles required
float*P,IntWidth)
tocomputethe P element
for（int p=O;P<n/TILE_WIDTH;
shared
float
}(d++
dS_M[TILE_WIDTH][TILE_WIDTH];
shared
float
//Collaborative loading of M and N
dS_N[TILE_WIDTH][TILE_WIDTH];
tiles into shared memory
int bx = blockIdx.x;int by = blockIdx.y;
ds_M[ty][tx] = M[Row*Width +
p*TILE_WIDTH+tx];
int tx = threadIdx.x; int ty = threadIdx.y;
ds_N[ty][tx] =
int Row = by * blockDim.y + ty;
N[(p*TILE_WIDTH+ty)*Width + Col];
int Col = bx * blockDim.x + tx;
syncthreads();
floatPvalue=0;
for（int i= O;i< TILE_WIDTH;
//Loop over the M and N tiles required to
=
computethePelement
++i)Pvalue
ds_M[ty][i]
*
for（int p = O;p< n/TILE_WIDTH;++p）
ds_N[i][tx];
P[Row*Width+Col] = Pvalue;
_synchthreads();
````

## slide_0252

PDF 第 126 页下半页 · `resources/lecture/slides/slide_0252.png`

````text
Tiled Matrix Multiplication Kernel
-global--yoid MatrixMulKernel(float*M,float*N, float* P,
IntWidth)
//Loopover the Mand N tiles
required to compute the P element
{
._shared__
float dS_M[TILE_WIDTH][TILE_WIDTH];
for（int p = O; p< n/TILE_WIDTH;
}（d++
shared__
float dS_N[TILE_WIDTH][TILE_WIDTH];
//Collaborative loading of Mand
N tiles into shared memory
int bx = blockIdx.x;int by=blockIdx.y;
int tx = threadIdx.x; int ty = threadIdx.y;
ds_M[ty][tx] = M[Row*Width +
p*TILE_WIDTH+tX];
int Row = by * blockDim.y + ty;
ds_N[ty][tx]=
+M*(+HIM*)N
int Col =bx * blockDim.x+ tx;
-_syncthreads () ;
floatPvalue=0;
for（int i=O;i<
//Loop over the M and Ntiles required to
computethe P element
TILE_WIDTH;++i)Pvalue
for（intp=O;p<n/TILE_WIDTH;++p）{
ds_M[ty][i] * ds_N[i][tx];
_synchthreads();
P[Row*Width+Col]= Pvalue;
````

## slide_0253

PDF 第 127 页上半页 · `resources/lecture/slides/slide_0253.png`

````text
Tile (Thread Block) Size Considerations
- Each thread block should have many threads
-TILE_WIDTH of 16 gives 16*16 = 256 threads
-TILE_WIDTHof 32 gives32*32=1024threads
- For 16, in each phase, each block performs 2*256 = 512
float loads from global memory for 256 * (2*16) = 8,192
mul/add operations. (16 floating-point operations for
each memory load)
-For 32, in each phase, each block performs 2*1024 =
2048 float loads from global memory for 1024 * (2*32) =
65,536 mul/add operations. (32 floating-point operation
for each memory load)
````

## slide_0254

PDF 第 127 页下半页 · `resources/lecture/slides/slide_0254.png`

````text
Shared Memory and Threading
- For an SM with 16KB shared memory
-Shared memory size is implementation dependent!
-For TILE_WIDTH = 16,each thread block uses 2*256*4B = 2KB of shared
memory.
- For 16KB shared memory, one can potentially have up to 8 thread blocks
executing
- This allows up to 8*512 = 4,096 pending loads. (2 per thread, 256 threads per block)
-The next TILE_WIDTH 32 would lead to 2*32*32*4 Byte= 8K Byte shared memory
usage perthreadblock,allowing 2threadblocks active atthesame time
-However, in a GPU where the thread count is limited to 1536 threads per SM,
thenumberofblocksperSMisreducedtoone!
Each __syncthread() can reduce the number of active
threads for a block
- More thread blocks can be advantageous
````

## slide_0255

PDF 第 128 页上半页 · `resources/lecture/slides/slide_0255.png`

````text
讲授内容：MemoryandDataLocality
O CUDA Memories
Tiled Parallel Algorithms
Tiled Matrix Multiplication
Tiled Matrix Multiplication Kernel
Handling Arbitrary Matrix Sizes in Tiled Algorithms
````

## slide_0256

PDF 第 128 页下半页 · `resources/lecture/slides/slide_0256.png`

````text
Handling Matrix of Arbitrary Size
 The tiled matrix multiplication kernel we presented so
far can handle only square matrices whose
dimensions (Width) are multiples of the tile width
(TILE_WIDTH)
· However, real applications need to handle arbitrary sized
matrices.
· One could pad (add elements to) the rows and columns
into multiples of the tile size, but would have significant
space and data transfer time overhead.
 We will take a different approach.
````

## slide_0257

PDF 第 129 页上半页 · `resources/lecture/slides/slide_0257.png`

````text
Phase 1 Loads for Block (0,0) for a 3x3 Example
Threads (1,0) and (1,1) need special
No.0 No.1No.2
treatmentinloadingN tile
N1.0N.1N1.2
N2,0N2,4 N22
LNN
Shared Memory
Shared Memory
Mo.0Mo.,1Mo.2
Po,0Po,1Po,2
M1.0M1,1M1.2
M.2
P1.0
P1.1
P1,2
M2,0M2,1M2,2
P2,0
P2,1
P2,2
Threads (0,1) and (1,1) need special
treatmentinloadingMtile
````

## slide_0258

PDF 第 129 页下半页 · `resources/lecture/slides/slide_0258.png`

````text
Phase 1 Use for Block (0,0) (iteration 0)
No.0No.1 No.2
N1.0N1.1N1.2
N2.0N2,1N2,2
N2.bN21
SharedMemory
SharedMemory
Mo.0Mo.1Mo.2
Mo,2
P0.2
M1.0M1,1M1.2
M1.2
PoPi., P1.2
M2,0M2,1M2.2
P2,0P2,1P2,2
````

## slide_0259

PDF 第 130 页上半页 · `resources/lecture/slides/slide_0259.png`

````text
Phase 1 Use for Block (0,0) (iteration 1)
No.0 No.,1No.2
N1.0N1.1N1.2
N2,0N2,1N2,2
N2.0N2,1
SharedMemory
SharedMemory
Mo.0Mo.,1Mo.2
Mo.2
PanPl
P0,2
M1.0M1.1M1.2
M1.2
P1,2
M2,0M2,1M2,2
P2,0
P2,1
P2,2
AllThreadsneedspecial treatment.Noneof
them should introduce invalidate
contributionsto theirPelements.
````

## slide_0260

PDF 第 130 页下半页 · `resources/lecture/slides/slide_0260.png`

````text
Phase 0 Loads for Block (1,1) for a 3x3 Example
No.0 No.,1No.2
Na.2
N1.0N1.1N1.2
N72
SharedMemory
N2.0N2,1N2,2
Mo.0Mo.1Mo.2
Po.0
P0.1
P0.2
M1.0M1,1M1.2
SharedMemory
P1.0
P1,1
P1,2
M2,0M2,1M2,2
M2,0M2,1
P2,0
P2,1
P2,2
Threads (1,0) and (1,1) need special
treatmentinloadingMtile
````

## slide_0261

PDF 第 131 页上半页 · `resources/lecture/slides/slide_0261.png`

````text
Major Cases in Toy Example
- Threads that do not calculate valid P elements but
still need to participate in loading the input tiles
- Phase 0 of Block(1,1), Thread(1,0), assigned to calculate non-
existent P[3,2] but need to participate in loading tile element
N[1,2]
- Threads that calculate valid P elements may
attempt to load non-existing input elements when
loading input tiles
- Phase 0 of Block(0,0), Thread(1,0), assigned to calculate valid
P[1,0] but attempts to load non-existing N[3,0]
````

## slide_0262

PDF 第 131 页下半页 · `resources/lecture/slides/slide_0262.png`

````text
A “Simple" Solution
- When a thread is to load any input element, test if it is
in the valid index range
- If valid, proceed to load
- Else, do not load, just write a 0
- Rationale: a O value will ensure that that the multiply-
add step does not affect the final value of the output
element
- The condition tested for loading input elements is
different from the test for calculating output P element
- A thread that does not calculate valid P element can still participate in
loading input tile elements
````

## slide_0263

PDF 第 132 页上半页 · `resources/lecture/slides/slide_0263.png`

````text
Phase 1 Use for Block (0,0) (iteration 1)
No.0 No.1No.2
N1.0N1.1N1.,2
N2,0N2,1N2,2
N2,0N2,1
Shared Memory
P?
Shared Memory
Mo.0Mo.,1Mo.2
Mo,2
0
Po。Pl, Po.2
M1.0M1.1M1,2
M1,2
0
P1oPt.P1.2
M2,0M2,1M2,2
P2,0P2,1
P2.2
````

## slide_0264

PDF 第 132 页下半页 · `resources/lecture/slides/slide_0264.png`

````text
Boundary Condition for Input M Tile
-Each thread loads
-M[Row][p*TILE_WIDTH+tx]
-M[Row*Width +
p*TILE_WIDTH+tx]
-Need to test
-(Row < Width) &&
(p*TILE_WIDTH+tx < Width)
-If true, load M element
-Else ,load 0
````

## slide_0265

PDF 第 133 页上半页 · `resources/lecture/slides/slide_0265.png`

````text
Boundary Condition for Input N Tile
-Each thread loads
-N[p*TILE_WIDTH+ty][Col]
-N[(p*TILE_WIDTH+ty)*Width+
Col]
ILE_WIDTHILE_WIDTI
-Need to test
-(p*TILE_WIDTH+ty < Width)
&& (Col< Width)
-If true, load N element
-Else , load 0
````

## slide_0266

PDF 第 133 页下半页 · `resources/lecture/slides/slide_0266.png`

````text
Loading Elements - with boundary check
8
for（int p =O;p < （Width-1）／ TILE_WIDTH + 1;++p）{
++
9
[X + HaIM I ￥ d + UPM ￥ MO] = [X][A] SP
++
}else{
++
ds_M[ty][tx] = 0.0;
++
++
if （p*TILE_WIDTH+ty < Width && Col < Width）{
10
[O + UPM ￥ ( + HIM I*d)]N = [X][]N S
++
}else{
++
ds_N[ty][tx] = 0.0;
++
11
_syncthreads () ;
````

## slide_0267

PDF 第 134 页上半页 · `resources/lecture/slides/slide_0267.png`

````text
Inner Product - Before and After
一++
if(Row < Width && Col < Width） {
12
for（int i=O;i< TILE_WIDTH;++i）{
-13
Pvalue += ds_M[ty][i] *
ds N[i][tx];
}
14
syncthreads() ;
15
/* end of outer for loop */
++
if (Row < Width && Col < Width)
-16
P[Row*Width + Col] = Pvalue;
}/* end of kernel */
````

## slide_0268

PDF 第 134 页下半页 · `resources/lecture/slides/slide_0268.png`

````text
Some Important Points
-For each thread the conditions are
different for
-Loading M element
-Loading N element
-Calculating and storing output elements
-The effect of control divergence
should be small for large matrices
````

## slide_0269

PDF 第 135 页上半页 · `resources/lecture/slides/slide_0269.png`

````text
Handling General Rectangular Matrices
- In general, the matrix multiplication is defined in
terms of rectangular matrices
- Aj x k M matrix multiplied with a k x I N matrix results in a j x I P matrix
- We have presented square matrix multiplication, a
special case
-- The kernel function needs to be generalized to
handle general rectangular matrices
- The Width argument is replaced by three arguments: j, k, I
-When Width is used to refer to the height of M or height of P, replace it with j
- When Width is used to refer to the width of M or height of N, replace it with k
- When Width is used to refer to the width of N or width of P, replace it with I
````

## slide_0270

PDF 第 135 页下半页 · `resources/lecture/slides/slide_0270.png`

````text
DOAONS
````
