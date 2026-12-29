# 第四课 · CUDA编程（二）

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0271

PDF 第 136 页上半页 · `resources/lecture/slides/slide_0271.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第四课：CUDA编程（二）
赵地
中科院计算所
2026年秋季学期
````

## slide_0272

PDF 第 136 页下半页 · `resources/lecture/slides/slide_0272.png`

````text
讲授内容
>Thread Execution Efficiency
>Memory Access Performance
>Parallel Computation Patterns (Stencil)
````

## slide_0273

PDF 第 137 页上半页 · `resources/lecture/slides/slide_0273.png`

````text
讲授内容：ThreadExecution
Efficiency
>Warps and SIMD Hardware
>Performance Impact of Control Divergence
````

## slide_0274

PDF 第 137 页下半页 · `resources/lecture/slides/slide_0274.png`

````text
Warps as Scheduling Units
-Each block is divided into 32-thread warps
-An implementation technique, not part of the CUDA
programming model
- Warps are scheduling units in SM
-Threads in a warp execute in Single Instruction
Multiple Data (SiMD) manner
-The number of threads in a warp may vary in future
generations
````

## slide_0275

PDF 第 138 页上半页 · `resources/lecture/slides/slide_0275.png`

````text
Warps in Multi-dimensional Thread Blocks
The thread blocks are first linearized into 1D in rowmajor order
To.o
To.1
To2
To.3
T1.0
Ti.1
T1.2
T13
logical 2-D
T2.0
T2.1
T22
T23
organization
T3.0T3.1T32T33
To.0
To,1
To2
To3T1.0T1.1
T12
T1,3
T21
T23
T3.0T3.1T32T33
linear order
Figure 6.1: Placing 2D threads into linear order
````

## slide_0276

PDF 第 138 页下半页 · `resources/lecture/slides/slide_0276.png`

````text
Blocks are partitioned after linearization
- Linearized thread blocks are partitioned
-Thread indices within a warp are consecutive and increasing
- Warp 0 starts with Thread 0
- Partitioning scheme is consistent across devices
- Thus you can use this knowledge in control flow
- However, the exact size of warps may change from generation
to generation
- Do NoT rely on any ordering within or between warps
- If there are any dependencies between threads, you must
._syncthreads() to get correct results (more later).
````

## slide_0277

PDF 第 139 页上半页 · `resources/lecture/slides/slide_0277.png`

````text
SMs are SlMD Processors
- Control unit for instruction fetch, decode, and control is shared
among multiple processing units
- Control overhead is minimized (Module 1)
Memory
1/0
Processing Unit
Shared
Register
Memory
ALU
File
Control Unit
PC
IR
Processor (SM)
````

## slide_0278

PDF 第 139 页下半页 · `resources/lecture/slides/slide_0278.png`

````text
SIMD Execution Among Threads in a Warp
-All threads in a warp must execute
the same instruction at any point in
time
-This works efficiently if all threads
follow the same control flow path
-All if-then-else statements make the same
decision
-All loops iterate the same number of times
````

## slide_0279

PDF 第 140 页上半页 · `resources/lecture/slides/slide_0279.png`

````text
Control Divergence
- Control divergence occurs when threads in a warp take
different control flow paths by making different control
decisions
- Some take the then-path and others take the else-path of an if-statement
-Some threads take different number of loop iterations than others
 The execution of threads taking different paths are
serialized in current GPUs
-The controlpaths taken by the threads in awarp are traversed one at a
timeuntil thereisnomore
-During the execution of each path, all threads taking that path will be
executedinparallel
- The number of different paths can be large when considering nested
controlflowstatements
````

## slide_0280

PDF 第 140 页下半页 · `resources/lecture/slides/slide_0280.png`

````text
Control Divergence Examples
- Divergence can arise when branch or loop condition is
a function of thread indices
- Example kernel statement with divergence:
-if (threadldx.x > 2) {}
- This creates two different control paths for threads in a block
- Decision granularity. < warp size; threads 0, 1 and 2 follow
different path than the rest of the threads in the first warp
- Example without divergence:
-If(blockldx.x>2) {}
- Decision granularity is a multiple of blocks size; all threads in
any given warp follow the same path
````

## slide_0281

PDF 第 141 页上半页 · `resources/lecture/slides/slide_0281.png`

````text
Example: Vector Addition Kernel
Device Code
// Compute vector sum C = A + B
// Each thread performs one pair-wise addition
-_globa1
void vecAddKernel(float* A， float* B， float* C， int n)
int i = threadIdx.x + blockDim.x * blockIdx.x;
if(i<n）C[i] = A[i] + B[i];
````

## slide_0282

PDF 第 141 页下半页 · `resources/lecture/slides/slide_0282.png`

````text
Analysis for vector size of 1,ooo elements
-Assume that block size is 256 threads
-8warpsineachblock
- All threads in Blocks 0, 1, and 2 are within valid range
-ivaluesfrom0 to767
-There are 24 warps in these three blocks,none willhave controldivergence
Most warps in Block 3 will not control divergence
-Threads in thewarps 0-6 are allwithinvalid range,thus no controldivergence
- One warp in Block 3 will have control divergence
-Threads with i values 992-999 will all be within valid range
-Threads with i values of 1000-1023 will be outside valid range
Effect of serialization on control divergence will be small
-1outof32warpshascontroldivergence
-The impact onperformancewill likelybeless than3%
````

## slide_0283

PDF 第 142 页上半页 · `resources/lecture/slides/slide_0283.png`

````text
讲授内容：ThreadExecution
Efficiency
>Warps and SIMD Hardware
>Performance Impact of Control Divergence
````

## slide_0284

PDF 第 142 页下半页 · `resources/lecture/slides/slide_0284.png`

````text
Performance Impact of Control Divergence
Boundary condition checks arevital for complete functionality and robustness of parallel
code
-The tiled matrix multiplication kernel has many boundary condition checks
-The concernis thatthese checksmaycause significantperformancedegradation
-For example,see the tile loading codebelow:
if(Row< Width && t* TILE_WIDTH+tx<Width）{
[X + HIM I  + UPM  MO] =[X][] S
}else{
ds_M[ty][tx] = 0.0;
if （p*TILE_WIDTH+ty< Width&&Col< Width）{
ds_N[ty][tx] = N[(p*TILE_WIDTH + ty） * Width + Col];
}else{
ds_N[ty][tx] = 0.0;
````

## slide_0285

PDF 第 143 页上半页 · `resources/lecture/slides/slide_0285.png`

````text
Two types of blocks in loading M Tiles
Type 1. Blocks whose tiles are all within valid range until
the last phase.
Type 2. Blocks whose tiles are partially outside the valid
range all the way
M
Type 1
TILE_WIDTH
Type 2
````

## slide_0286

PDF 第 143 页下半页 · `resources/lecture/slides/slide_0286.png` · [查看配图](../../study/figures/slide_0286.png)

````text
Analysis of Control Divergence Impact
-Assume 16x16 tiles and thread blocks
-Each thread block has 8 warps (256/32)
-Assume square matrices of 100x100
-Each thread will go through 7 phases
(ceiling of 100/16)
-There are 49 thread blocks (7 in each
dimension)
````

## slide_0287

PDF 第 144 页上半页 · `resources/lecture/slides/slide_0287.png`

````text
Control Divergence in Loading M Tiles
- Assume 16x16 tiles and thread blocks
-Each thread block has 8 warps (256/32)
- Assume square matrices of 100x100
Each warp will go through 7 phases (ceiling of
100/16)
 There are 42 (6*7) Type 1 blocks, with a total of Type 1
336 (8*42) warps
TILE_WIDTH
-They all have 7 phases, so there are 2,352 (336*7)
warp-phases
- The warps have control divergence only in their
last phase
- 336 warp-phases have control divergence
````

## slide_0288

PDF 第 144 页下半页 · `resources/lecture/slides/slide_0288.png` · [查看配图](../../study/figures/slide_0288.png)

````text
Control Divergence in Loading M Tiles (Type 2)
- Type 2: the 7 block assigned to load the
bottom tiles, with a total of 56 (8*7)
warps
They all have 7 phases, so there are 392
(56*7) warp-phases
- The first 2 warps in each Type 2 block
will stay within the valid range until the
last phase
Type 2
- The 6 remaining warps stay outside the
valid range
So, only 14 (2*7) warp-phases have
control divergence
````

## slide_0289

PDF 第 145 页上半页 · `resources/lecture/slides/slide_0289.png` · [查看配图](../../study/figures/slide_0289.png)

````text
Overall lmpact of Control Divergence
-Type 1 Blocks: 336 out of
2,352 warp-phases have
M
control divergence
- Type 2 Blocks: 14 out of 392
warp-phases have control
Type 1
divergence
-- The performance impact is
TILE_WIDTH
expected to be less than
Type 2
12% (350/2,944 or
(336+14)/(2352+14))
````

## slide_0290

PDF 第 145 页下半页 · `resources/lecture/slides/slide_0290.png`

````text
AdditionalComments
- The calculation of impact of control divergence in loading N
tiles is somewhat different and is left as an exercise
- The estimated performance impact is data dependent.
-For larger matrices, the impact will be significantly smaller
- In general, the impact of control divergence for boundary
condition checking for large input data sets should be
insignificant
- One should not hesitate to use boundary checks to ensure full functionality
-The fact that a kernel is full of control flow constructs does not
- We will cover some algorithm patterns that naturally incur
control divergence (such as parallel reduction) in the Parallel
AlgorithmPatternsmodules
````

## slide_0291

PDF 第 146 页上半页 · `resources/lecture/slides/slide_0291.png`

````text
讲授内容
>Thread Execution Efficiency
>Memory Access Performance
>Parallel Computation Patterns (Stencil)
````

## slide_0292

PDF 第 146 页下半页 · `resources/lecture/slides/slide_0292.png`

````text
讲授内容：MemoryAccess
Performance
>DRAM Bandwidth
>Memory Coalescing in CUDA
````

## slide_0293

PDF 第 147 页上半页 · `resources/lecture/slides/slide_0293.png`

````text
DRAM Core Array Organization
- Each DRAM core array has about 16M bits
- Each bit is stored in a tiny capacitor made of one
transistor
Row
Row
Memory Cell
Addr
Decoder
Core Array
SenseAmps
ColumnLatches
Wide
Column
Mux
Addr
Narrow
Pin Interface
Off-chipData
````

## slide_0294

PDF 第 147 页下半页 · `resources/lecture/slides/slide_0294.png`

````text
A very small (8x2-bit) DRAM Core Array
0
1
1
decode
Sense amps
Mux
````

## slide_0295

PDF 第 148 页上半页 · `resources/lecture/slides/slide_0295.png`

````text
DRAM Core Arrays are Slow
- Reading from a cell in the core array is a very
slow process
- DDR: Core speed = %2 interface speed
- DDR2/GDDR3: Core speed = % interface speed
- DDR3/GDDR4: Core speed = 1%interface speed
... likely to be worse in the future
About 1000 cells connected to each vertical line
decode
A very small capacitance that stores a data bit
Tosenseamps
````

## slide_0296

PDF 第 148 页下半页 · `resources/lecture/slides/slide_0296.png`

````text
DRAM Bursting
-For DDR{2,3} SDRAM cores clocked at 1/N
speed of the interface:
-Load (N x interface width) of DRAM bits from the
same row at once to an internal buffer, then transfer
in N steps at interface speed
-DDR3/GDDR4: buffer width = 8X interface width
````

## slide_0297

PDF 第 149 页上半页 · `resources/lecture/slides/slide_0297.png`

````text
DRAM Bursting Timing Example
Addressbits
to decoder
Core Array
bits
accessdelay
on interface
time
Non-bursttiming
Burst timing
Modern DRAM systems are designed to always be accessed in
burst mode. Burst bytes are transferred to the processor but
discarded when accesses are not to sequential locations.
````

## slide_0298

PDF 第 149 页下半页 · `resources/lecture/slides/slide_0298.png`

````text
Multiple DRAM Banks
decode
decode
Sense amps
Sense amps
Mux
Mux
Bank 0
Bank 1
````

## slide_0299

PDF 第 150 页上半页 · `resources/lecture/slides/slide_0299.png`

````text
DRAM Bursting with Banking
Single-Bank burst timing, dead time on interface
Multi-Bankburst timing,reduced dead time
````

## slide_0300

PDF 第 150 页下半页 · `resources/lecture/slides/slide_0300.png`

````text
GPU off-chip memory subsystem
-NVIDIA RTX6000 GPU:
-Peak global memory bandwidth = 672GB/s
-Global memory (GDDR6) interface
7GHz
-14 Gbps pin speed
-For GDDR6_32-bit interface, we can sustain only
about 56 GB/s
-We need a lot more bandwidth (672 GB/s) -
thus 12 memory channels
````

## slide_0301

PDF 第 151 页上半页 · `resources/lecture/slides/slide_0301.png`

````text
讲授内容：MemoryAccess
Performance
>DRAM Bandwidth
>Memory Coalescing in CUDA
````

## slide_0302

PDF 第 151 页下半页 · `resources/lecture/slides/slide_0302.png`

````text
DRAM Burst - A System View
Burst section
Burst section
Burstsection
Burstsection
13
14
15
- Each address space is partitioned into burst sections
-Whenever a location is accessed, all other locations
in the same section are also delivered to the
processor
- Basic example: a 16-byte address space, 4-byte burst
sections
-In practice, we have at least 4GB address space,
burst section sizes of 128-bytes or more
````

## slide_0303

PDF 第 152 页上半页 · `resources/lecture/slides/slide_0303.png`

````text
Memory Coalescing
CoalescedLoads
CoalescedLoads
T，T2T3
T1
T2
2
3
5
6
10
12131415
Burst section
Burst section
Burst section
Burst section
- When all threads of a warp execute a load
instruction, if all accessed locations fall into the
same burst section, only one DRAM request will
be made and the access is fully coalesced.
````

## slide_0304

PDF 第 152 页下半页 · `resources/lecture/slides/slide_0304.png` · [查看配图](../../study/figures/slide_0304.png)

````text
Un-coalesced Accesses
Un-coalesced Loads
Un-coalesced Loads
T。
T
T2
T3
ToTT2T3
个
=
2
3
4
5
6
8
10
11
131415
Burst section
Burst section
Burst section
Burst section
- When the accessed locations spread across burst section
boundaries:
-Coalescing fails
MultipleDRAMrequestsaremade
-The access is not fully coalesced.
Some of the bytes accessed and transferred are not used by
the threads
````

## slide_0305

PDF 第 153 页上半页 · `resources/lecture/slides/slide_0305.png` · [查看配图](../../study/figures/slide_0305.png)

````text
How to judge if an access is coalesced?
-Accesses in a warp are to
consecutive locations if the index
in an array access is in the form
of
A[(expression with terms
independent of threadIdx.x)
threadIdx.x]
````

## slide_0306

PDF 第 153 页下半页 · `resources/lecture/slides/slide_0306.png`

````text
A 2D C Array in Linear Memory Space
Mo.0Mo.1Mo.2Mo,3
M1,0 M1,1 M1,2 M1,3
M3,n M3,1 M3,2 M3,3
M
Mo.0Mo.1Mo,2Mo.3 M,0 M,1 M1,2 M1,3
M3.0 M3,1 M3.2 M3,3
linearized order in increasing address
````

## slide_0307

PDF 第 154 页上半页 · `resources/lecture/slides/slide_0307.png`

````text
Two Access Patterns of Basic Matrix Multiplication
Thread 1
HEIGHT
Thread 2
WIDTH
A[Row*n+i]
B[i*k+Col]
i is the loop counter in the inner product loop of the kernel code
Ais m x n, B is n x k
Col = blockIdx.x*blockDim.x + threadIdx.x
````

## slide_0308

PDF 第 154 页下半页 · `resources/lecture/slides/slide_0308.png`

````text
B accesses are coalesced
Load iteration 0
Load iteration 1
T。TT2
T
To
T
T2T
B0.0B0,1B0.2B0,3
B2.0B2,1B2,2B2.3
B3.0B3,1B3,2
B0,2
Access direction in
B1.0
B
B
kernel code
B2,0
B2,1
B2,2
B3,0
B3,1
````

## slide_0309

PDF 第 155 页上半页 · `resources/lecture/slides/slide_0309.png`

````text
A Accesses are Not Coalesced
Load iteration O
Load iteration 1
T。
T
Ao.2
A1,0A1,1 A1.2
A3,0 A3,1 A3,2 A3,3
Ao.0Ao,1Ao,2A0,3
Access
A1,0 A1,1 A1,2 A1,3
direction in
A2.0
kernel code
A3,0 A3,1 A3,2 A3,3
````

## slide_0310

PDF 第 155 页下半页 · `resources/lecture/slides/slide_0310.png`

````text
Loading an Input Tile
Have each thread load an A element
B
and a B element at the same relative
Col
position as its C element.
int tx = threadIdx.x
A
int ty = threadIdx.y
Row
m
m
Accessing tile 0 2D indexing:
WIDTH
A[Row][tx]
B[ty][Col]
````

## slide_0311

PDF 第 156 页上半页 · `resources/lecture/slides/slide_0311.png`

````text
Corner Turning
d_M
d_N
Original
Access
Pattern
WIDTH
Copy into
shared
memory
d_M
d_N
Tiled
Access
Pattern
Perform
multiplication
with shared memory
values
````

## slide_0312

PDF 第 156 页下半页 · `resources/lecture/slides/slide_0312.png`

````text
讲授内容
>Thread Execution Efficiency
>Memory Access Performance
>Parallel Computation Patterns (Stencil)
````

## slide_0313

PDF 第 157 页上半页 · `resources/lecture/slides/slide_0313.png`

````text
讲授内容：ParallelComputation
Patterns (Stencil)
>Convolution
>Tiled Convolution
>Tile Boundary Conditions
>Analyzing Data Reuse in Tiled Convolution
````

## slide_0314

PDF 第 157 页下半页 · `resources/lecture/slides/slide_0314.png`

````text
Convolution as a Filter
-Often performed as a filter that
transforms signal or pixel values
into more desirable values.
-Some filters smooth out the signal values so
that one can see the big-picture trend
-Others like Gaussian filters can be used to
sharpen boundaries and edges of objects in
images.
````

## slide_0315

PDF 第 158 页上半页 · `resources/lecture/slides/slide_0315.png`

````text
Convolution - a computational definition
-An array operation where each output data
element is a weighted sum of a collection of
neighboring input elements
- The weights used in the weighted sum
calculation are defined by an input mask array,
commonly referred to as the convolution kernel
- We will refer to these mask arrays as convolution masks to avoid
confusion.
- The value pattern of the mask array elements defines the type of filtering
done
- Our image blur example in Module 3 is a special case where all mask
elements are of the same value and hard coded into the source code.
````

## slide_0316

PDF 第 158 页下半页 · `resources/lecture/slides/slide_0316.png` · [查看配图](../../study/figures/slide_0316.png)

````text
1D Convolution Example
N[0]
N[1]
N[2]
N[3]
N[4]
N|5]
N[6]
P[0]
P[1]
P[2]
P[3]
P[4]
P[5]
P[6]
5
57
16
15
MM[01M[11 M[2] M[3] M[4]
34543
8
15
16
15
- Commonly used for audio processing
- Mask size is usually an odd number of elements for symmetry (5 in this
example)
-The figure shows calculation of P[2]
+ [ε]N*[]N + [][]N + [][]N + [o][o]N = []
N[ 4] *M [ 4 ]
````

## slide_0317

PDF 第 159 页上半页 · `resources/lecture/slides/slide_0317.png` · [查看配图](../../study/figures/slide_0317.png)

````text
Calculation of P[3]
N[o]
N[1]N[2]N[3]N[4]N[5]
P[o]
P[1]
1P[2]
P[3]
P[4]
P[5]
P[6]
8
57
76
15
MM[0|M[1|M[2|M[3]M[4]
34543
12
20
20
18
-The figure shows calculation of P[3]
+ [e][]N + [][]N + [][]N + [o][]N = []
N[6] *M[4]
````

## slide_0318

PDF 第 159 页下半页 · `resources/lecture/slides/slide_0318.png`

````text
Convolution Boundary Condition
N[o]
I9lN IsIN I+lN IelN IzlN [lN
P[0] P[1] P[2] P[3]P[4]
1P[5]P[6]
5
6
3
38
57
16
15
Filled in
M M[0]M[1M[2|M[3]M[4]
34543
10
12
12
- Calculation of output elements near the boundaries
(beginning and end) of the array need to deal with
'ghost" elements
- Different policies (0, replicates of boundary values, etc.)
````

## slide_0319

PDF 第 160 页上半页 · `resources/lecture/slides/slide_0319.png`

````text
A 1D Convolution Kernel with Boundary Condition Handling
- This kernel forces all elements outside the valid input range to 0
_global
void convolution_1D_basic_kernel(float *N, float *M,
float *P，int Mask_Width，int Width)
int i = blockIdx.x*blockDim.x + threadIdx.x;
float Pvalue = 0;
int N_start_point = i - (Mask_Width/2);
for（int j=O;j< Mask_Width;j++）{
if (N_start_point + j >= 0 && N_start_point + j < Width)
:[<]nx[ + autod es N]n =+ anteAd
P[i] = Pvalue;
````

## slide_0320

PDF 第 160 页下半页 · `resources/lecture/slides/slide_0320.png`

````text
A 1D Convolution Kernel with Boundary
Condition Handling
- This kernel forces all elements outside the valid input range to 0
global
 void convolution_1D_basic_kernel(float *N， float *M,
float *P，int Mask_Width，int Width)
int i = blockIdx.x*blockDim.x + threadIdx.x;
float Pvalue = 0;
int N_start_point = i - (Mask_Width/2);
if（i<Width）{
for（int j= O;j< Mask_Width;j++）{
if (N_start_point + j >= 0 && N_start_point + j < Width)
Pvalue += N[N_start_point + j]*M[j];
}
P[i] = Pvalue;
````

## slide_0321

PDF 第 161 页上半页 · `resources/lecture/slides/slide_0321.png`

````text
2D Convolution
3
5
3
321
6
5
6
8
8
5
4
3
2
````

## slide_0322

PDF 第 161 页下半页 · `resources/lecture/slides/slide_0322.png`

````text
2D Convolution - Ghost Cells
18
4
GHOSTCELLS
(aproncells,halocells)
````

## slide_0323

PDF 第 162 页上半页 · `resources/lecture/slides/slide_0323.png`

````text
_global
unsigned char * out，int maskwidth，int w，int h）{
int Col
=
blockIdx.x *blockDim.x +threadIdx.x;
int Row
=blockIdx.y * blockDim.y + threadIdx.y;
if（Col<w&&Row<h）{
Col
int pixVal= 0;
N_start_col
=Col-
(maskwidth/2) ;
N_start_row = Row -(
(maskwidth/2);
//Get the of the surrounding box
for(intj=0;j<maskwidth;++j）{
Row
for(int k=0;k<maskwidth;++k)
int curRow = N_Start_row + j;
int curCol=
N_start_col+ k;
// Verify we have a valid image pixel
if（curRow>-1&&curRow<h&&curCol>-1&&curCol
pixVal += in[curRow * w + curCol] *
mask[j*maskwidth+k];
}
//Writeour newpixelvalueout
out[Row*w+Col]=（unsignedchar）(pixVal）;
````

## slide_0324

PDF 第 162 页下半页 · `resources/lecture/slides/slide_0324.png`

````text
_global
void convolution_2D_basic_kernel(unsigned char * in，unsigned char * mask,
unsigned char * out,
int maskwidth，int w，int h）{
int Col
=
blockIdx.x*blockDim.x+threadIdx.x;
int Row
= blockIdx.y * blockDim.y + threadIdx.y;
if(Col<w&&Row<h）{
N_start_col
int pixVal = 0;
N
N_start_col= Col -
(maskwidth/2);
N_start_row
N_start_row = Row -(maskwidth/2);
// Get the of the surrounding box
for(intj=0;j<maskwidth;++j）{
for（int k=0;k<maskwidth;++k）{
int curRow = N_Start_row + j;
int curCol=
N_start_col+k;
//Verify we havea valid image pixel
pixVal += in[curRow * w+ curCol]*
2
mask[j*maskwidth+k];
2
// Write our new pixel value out
out[Row*w+Col]=(unsigned char）(pixVal）;
````

## slide_0325

PDF 第 163 页上半页 · `resources/lecture/slides/slide_0325.png`

````text
讲授内容：ParallelComputation
Patterns (Stencil)
>Convolution
>Tiled Convolution
>Tile Boundary Conditions
>Analyzing Data Reuse in Tiled Convolution
````

## slide_0326

PDF 第 163 页下半页 · `resources/lecture/slides/slide_0326.png`

````text
Tiling Opportunity Convolution
- Calculation of adjacent output elements involve shared input elements
l e buwnsse [sld pue []d eld [z]d It]d old yo uoenie u! pasn s! Izln e3 -
convolution Mask_Width of width 5
We canload all the input elements required by all threads in a block
into the shared memory to reduce global memory accesses
[o]N
N[1]
N[2]
N[3]N[4]
N[5]
N[6]
1
2
3
5
6
7
P[0]
[0]N
N[1]
N[2]
N[3]
N[4]
N[5]
N[6]
1
2
3
4
5
6
7
P[1]
N[O]
[T]N
N[2]
N[3]
N[4]
N[5]
[9]N
1
2
3
4
5
6
7
P[2]
[o]N
N[1]
N[2]
N[3]
N[4]
N[5]
[9]N
2
3
4
5
6
7
P[3]
[o]N
N[1]
N[2]
N[3]
N[4]
N[5]
N[6]
2
3
4
5
6
P[4]
````

## slide_0327

PDF 第 164 页上半页 · `resources/lecture/slides/slide_0327.png`

````text
Input Data Needs
- Assume that we want to have each block to calculate
T output elements
- T + Mask_Width -1 input elements are needed to calculate T output elements
- T + Mask_Width -1 is usually not a multiple of T, except for small T values
-T is usually significantly larger than Mask_Width
N
0
7
3
4
5
6
7
8
9
10
11
12
13
14
15
P
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
````

## slide_0328

PDF 第 164 页下半页 · `resources/lecture/slides/slide_0328.png`

````text
Definition - output tile
0
2
3
6
7
8
9
10
11
12
13
14
15
O_TILE_WIDTH
Each thread block calculates an output tile
Each output tile width is O_TILE_WIDTH
For each thread,
O_TILE_WIDTH is 4 in this example
````

## slide_0329

PDF 第 165 页上半页 · `resources/lecture/slides/slide_0329.png` · [查看配图](../../study/figures/slide_0329.png)

````text
Definition - Input Tiles
0
1
2
3
4
5
6
8
10
11
12
13
14
15
N
0
2
3
5
6
8
9
10
11
12
13
14
15
Ns
3
4
5
8
Each input tile has all values needed to
calculate the corresponding output tile.
````

## slide_0330

PDF 第 165 页下半页 · `resources/lecture/slides/slide_0330.png`

````text
Two Design Options
- Design 1: The size of each thread block matches
the size of an output tile
-All threads participate in calculating output elements
- blockDim.x would be 4 in our example
- Some threads need to load more than one input element into the shared
memory
- Design 2: The size of each thread block matches
the size of an input tile
-Some threads will not participate in calculating output elements
- blockDim.x would be 8 in our example
-Each thread loads one inputelementinto the shared memory
````

## slide_0331

PDF 第 166 页上半页 · `resources/lecture/slides/slide_0331.png`

````text
Thread to Input and Output Data Mapping
P
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
N
0
2
3
5
6
7
8
9
10
11
12
13
14
15
Thread 0 reads this
Thread O writes this
For each thread,
Index_i = index_o - n
were n is Mask_Width /2
n is 2 in this example
````

## slide_0332

PDF 第 166 页下半页 · `resources/lecture/slides/slide_0332.png`

````text
All Threads Participate in Loading Input Tiles
float output = 0.0f;
if（(index_i >= O）&&（index_i < Width)）{
Ns[tx] = N[index_i];
elset
Ns[tx] = 0.0f;
````

## slide_0333

PDF 第 167 页上半页 · `resources/lecture/slides/slide_0333.png`

````text
Some threads do not participate in calculating output
if (threadIdx.x < O TILE_WIDTH){
output = 0.0f;
for(j = O; j < Mask_Width; j++) {
[] =+ ndno
Ns [j+threadIdx.x];
}
P[index o] = output;
- Only Threads 0 through O_TILE_WIDTH-1
participate in calculation of output.
````

## slide_0334

PDF 第 167 页下半页 · `resources/lecture/slides/slide_0334.png`

````text
Setting Block Size
#defineO_TILE_WIDTH 1020
#define BLOCK_WIDTH (O_TILE_WIDTH + 4)
dim3 dimBlock(BLOCK_WIDTH，1，1）;
dim3 dimGrid((Width-1)/O_TILE_WIDTH+1，1，1)
The Mask_Width is 5 in this example.
In general, block width should be
output tile width + (mask width-l)
````

## slide_0335

PDF 第 168 页上半页 · `resources/lecture/slides/slide_0335.png`

````text
Shared Memory Data Reuse
N_ds
Mask_Widthis5
3
4
5
6
7
8
Element2isusedbythread 4(1x)
Element3isusedbythreads4,5(2X)
Element 4 is used by threads 4,5,6 (3X)
Element5isusedby threads 4,5,6,7(4X)
Element 6isused by threads 4,5,6,7(4X)
Element7isused bythreads5,6,7(3x)
Element8isusedbythreads6,7(2X)
Element9isusedbythread7(1x)
````

## slide_0336

PDF 第 168 页下半页 · `resources/lecture/slides/slide_0336.png`

````text
Ghost Cells
0
0
N[0]N[1]|N[2]N[3]N[4]N[5]N[6]
0
0
P[0]
P[1]
P[2]
P[3]
P[4]
P[5]
P[6]
````

## slide_0337

PDF 第 169 页上半页 · `resources/lecture/slides/slide_0337.png`

````text
讲授内容：ParallelComputation
Patterns (Stencil)
>Convolution
>Tiled Convolution
>Tile Boundary Conditions
>Analyzing Data Reuse in Tiled Convolution
````

## slide_0338

PDF 第 169 页下半页 · `resources/lecture/slides/slide_0338.png`

````text
2D Image Matrix with Automated Padding
· It is sometimes desirable to pad each row of a 2D matrix to
multiples of DRAM bursts
· So each row starts at the DRAM burst boundary
Effectively adding columns
·This is usually done automatically by matrix allocation function
· Pitch can be different for different hardware
· Example: a 3X3 matrix padded into a 3X4 matrix
←width
Height is 3
Mo,0
Mo,1
Mo,2
Width is 3
height
M1,0
M,1
M,2
Padded
elements
Channels is 1 (See MP Description)
M2,0
M2,1
M2,2
Pitch is 4
pitch
````

## slide_0339

PDF 第 170 页上半页 · `resources/lecture/slides/slide_0339.png`

````text
Row-Major Layout with Pitch
M
Row*Pitch+Col=2*4+1=9
Mo
M1
M2
M3
M4
M5
M6
M,
Mg
Mg
M10M11
M
Mo,0
Mo,1
Mo,2
M,0M1,1
M1,2
M2,0M2,1M2,2
Padded
elements
Mo,0
Mo,1
Mo,2
M1,0
M,1
M1,2
M2,0
M2,1
M2,2
````

## slide_0340

PDF 第 170 页下半页 · `resources/lecture/slides/slide_0340.png`

````text
Image Matrix Type in this Course
// Image Matrix Structure declaration
/ /
typedef struct {
int width;
int height;
int pitch;
int channels;
float* data;
 * wbImage_t;
````

## slide_0341

PDF 第 171 页上半页 · `resources/lecture/slides/slide_0341.png`

````text
wblmage t APl Function for Your Lab
wbImage_t
wbImage_new(int height, int width, int channels)
wbImage_t
wbImport(char * File);
void wbImage_delete(wbImage_t img)
int wbImage_getWidth(wbImage_t img)
int wbImage_getHeight(wbImage_t img)
int wbImage_getChannels(wbImage_t img)
int wbImage_getPitch(wbImage_t img)
float *wbImage_getData(wbImage_t img)
For simplicity, the pitch of all matrices are set to be
width * channels (no padding) for our labs.
The use of all APl functions has been done in the provided host code.
````

## slide_0342

PDF 第 171 页下半页 · `resources/lecture/slides/slide_0342.png`

````text
Setting Block Size
#define O TILE WIDTH 12
#define BLOCK WIDTH (O TILE WIDTH + 4)
dim3 dimBlock(BLOCK WIDTH,BLOCK WIDTH) ;
dim3 dimGrid((wbImage_getWidth(N) -
1)/O_TILE WIDTH+1,
(wbImage_getHeight(N) -
1)/O_TILE_WIDTH+1， 1)
In general, BLOCK_WIDTH should be O_TILE_WIDTH + (MASK _WIDTH-1)
````

## slide_0343

PDF 第 172 页上半页 · `resources/lecture/slides/slide_0343.png`

````text
Using constant memory and caching for Mask
-Mask is used by all threads but not modified in the
convolution kernel
--All threads in a warp access the same locations at each point in time
-CuDA devices provide constant memory whose
contents are aggressively cached
- Cached values are broadcast to all threads in a warp
-Effectively magnifies memory bandwidth without consuming shared memory
-Use of const
_restrict__ qualifiers for the mask
parameter informs the compiler that it is eligible for
constant caching, for example:
global
void convolution 2D kernel(float *P,
float *N, height, width, channels,
const float
__restrict
*M）（
````

## slide_0344

PDF 第 172 页下半页 · `resources/lecture/slides/slide_0344.png`

````text
Shifting from output coordinates to input
coordinate
int tx = threadIdx.x;
int ty = threadIdx.y;
row_o for
int row_o =
Thread (0,0)
blockIdx.y*O _TILE_WIDTH + ty;
intcol_o=
blockIdx.x*O_TILE_WIDTH + tx;
row_i for
Thread (0,0)
int row_i = row_o - 2;
int col_i = col_o - 2;
````

## slide_0345

PDF 第 173 页上半页 · `resources/lecture/slides/slide_0345.png`

````text
Taking Care of Boundaries (1 channel example)
if((row_i >= O） && (row_i < height) &&
(co1_i >= 0)
&& (col i < width)）{
Ns[ty][tx] = data[row i * width +
col_i] ;
} else{
Ns[ty][tx] = 0.0f;
Use of width here is OK since pitch is set to width for this MP.
````

## slide_0346

PDF 第 173 页下半页 · `resources/lecture/slides/slide_0346.png`

````text
Some threads do not participate in
calculating output. (1 channel example)
float output = 0.0f;
if(tY < O_TILE_WIDTH && tX <
}(HLIM TI O
for(i = O; i < MASK WIDTH; i++）{
for(j = O; j < MASK_WIDTH; j++）{
output += M[i][j]
*
Ns[i+ty][j+tx];
````

## slide_0347

PDF 第 174 页上半页 · `resources/lecture/slides/slide_0347.png`

````text
Some threads do not write
output (1 channel example)
if(row_o< height && col_o <
width)
data[row o*width + col o] =
output;
You need to write the kernel for a 3-channel (RGB)
image.
See more details in the Lab MP Description.
````

## slide_0348

PDF 第 174 页下半页 · `resources/lecture/slides/slide_0348.png`

````text
讲授内容：ParallelComputation
Patterns (Stencil)
>Convolution
>Tiled Convolution
>Tile Boundary Conditions
>Analyzing Data Reuse in Tiled Convolution
````

## slide_0349

PDF 第 175 页上半页 · `resources/lecture/slides/slide_0349.png`

````text
An 8-element Convolution Tile
N_ds
6
B-
7
8
6
10
11
12
13
14
15
16
17
Mask_Widthis5
8
6
10
11
12
13
14
15
For Mask Width=5, we load 8+5-1=12
elements
(12 memory loads)
````

## slide_0350

PDF 第 175 页下半页 · `resources/lecture/slides/slide_0350.png` · [查看配图](../../study/figures/slide_0350.png)

````text
Each output P element uses 5 N elements
N_ds
6
7
8
9
10
11
12
13
14
15
16
17
Mask_Widthis5
8
6
10
11
12
13
14
15
P[8] uses N[6], N[7], N[8], N[9], N[10]
P[9] uSeS N[7],N[8],N[9],N[10],N[11]
P[10] uSeN[8],N[9],N[10],N[11],N[12]
````

## slide_0351

PDF 第 176 页上半页 · `resources/lecture/slides/slide_0351.png`

````text
A simple way to calculate tiling benefit
-(8+5-1)=12 elements loaded
-8*5 global memory accesses replaced by
shared memory accesses
-This gives a bandwidth reduction of
40/12=3.3
````

## slide_0352

PDF 第 176 页下半页 · `resources/lecture/slides/slide_0352.png`

````text
In General, for 1D TILED CONVOLUTION
-O TILE WIDTH+MASK WIDTH -l elements loaded
for each input tile
O
TILE WIDTH*MASK WIDTH global memory
accesses replaced by shared memory accesses
This gives a reduction factor
Of(O_TILE_WIDTH*MASK_WIDTH)/(O_TILE_WIDTH+MASK_WID
TH-1)
This ignores ghost elements in edge tiles.
````

## slide_0353

PDF 第 177 页上半页 · `resources/lecture/slides/slide_0353.png`

````text
Another Way to Look at Reuse
N_ds
6
7
8
9
10
11
12
13
14
15
16
17
Mask_Widthis5
8
6
10
11
12
13
14
15
N[6] is used by P[8] (1x)
N[7] is used by P[8], P[9] (2X)
N[8] is used by P[8], P[9], P[10] (3X)
N[9] is used by P[8], P[9], P[10], P[11] (4X)
N10 is used by P[8], P[9], P[10], P[11], P[12] (5X)
... (5X)
N[14] is used by P[12], P[13], P[14], P[15] (4X)
(x) [s]d [t]d e]d Aq asn s! [s]n
````

## slide_0354

PDF 第 177 页下半页 · `resources/lecture/slides/slide_0354.png`

````text
Another Way to Look at Reuse
Thetotalnumberofglobalmemoryaccesses
(to the (8+5-1)=12 N elements) replaced by shared
memoryaccessesis:
1+2+3+4+5*(8-5+1)+4+3+2+1
=10+ 20+10
=40
Sothereductionis:
40/12= 3.3
````

## slide_0355

PDF 第 178 页上半页 · `resources/lecture/slides/slide_0355.png`

````text
In General, for 1D
- The total number of global memory accesses
to the input tile can be calculated as
1 + 2+...+ MASK WIDTH-1 + MASK WIDTH*(O TILE WIDTH-
I_+  +"+ I-HLIM XSW +(T+HOIM XSW
MASK WIDTH*
(MASK WIDTH-1）+MASK WIDTH
(O_TILE_WIDTH-MASK_WIDTH+1)
MASK_WIDTH *O_TILE_WIDTH
- For a total of O_TILE_WIDTH + MASK_WIDTH -1
input tile elements
````

## slide_0356

PDF 第 178 页下半页 · `resources/lecture/slides/slide_0356.png`

````text
Examples of Bandwidth Reduction for 1D
The reduction ratio is:
MASK_WIDTH *
(O_TILE_WIDTH)/(O_TILE_WIDTH+MASK_WIDTH-1)
O_TILE_WIDTH
16
32
64
128
256
MASK_ WIDTH= 5
4.0
4.4
4.7
4.9
4.9
MASK WIDTH = 9
6.0
7.2
8.0
8.5
8.7
````

## slide_0357

PDF 第 179 页上半页 · `resources/lecture/slides/slide_0357.png`

````text
For 2D Convolution Tiles
-(O_TILE_WIDTH+MASK_WIDTH-1)2 input elements
need to be loaded into shared memory
-- The calculation of each output element needs to
access MASK_WIDTH2 input elements
- O_TILE_WIDTH2 * MASK_WIDTH2 global memory
accesses are converted into shared memory
accesses
-- The reduction ratio is
O_TILE_WIDTH2 * MASK_WIDTH2 / (O_TILE_WIDTH+MASK_WIDTH-1)2
````

## slide_0358

PDF 第 179 页下半页 · `resources/lecture/slides/slide_0358.png`

````text
Bandwidth Reduction for 2D
The reduction ratio is:
O TILE WIDTH2 ＊ MASK WIDTH2/(O TILE WIDTH+MASK WIDTH-1)2
_TILE_WIDTH
8
16
32
64
MASK WIDTH = 5
11.1
16
19.7
22.1
MASK_WIDTH = 9
20.3
36
51.8
64
Tile size has significant effect on of the memory
bandwidth reduction ratio.
This often argues for larger shared memory size.
````

## slide_0359

PDF 第 180 页上半页 · `resources/lecture/slides/slide_0359.png`

````text
DOAODS
````
