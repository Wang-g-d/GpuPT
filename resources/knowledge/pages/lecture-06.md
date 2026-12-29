# 第六课 · CUDA编程（四）

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0514

PDF 第 257 页下半页 · `resources/lecture/slides/slide_0514.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第六课：CUDA编程（四）
赵地
中科院计算所
2026年秋季学期
````

## slide_0515

PDF 第 258 页上半页 · `resources/lecture/slides/slide_0515.png`

````text
讲授内容
>Related Programming Models: OpenCL
>Related Programming Models: OpenACC
>Multi-GPU: OpenMP
>Related Programming Models: MPI
》教材总结
>23年期中考试讲解
````

## slide_0516

PDF 第 258 页下半页 · `resources/lecture/slides/slide_0516.png`

````text
讲授内容：Related Programming Models:
OpenCL
① OpenCL Data Parallelism Model
OpenCL Device Architecture
OpenCL Host Code
````

## slide_0517

PDF 第 259 页上半页 · `resources/lecture/slides/slide_0517.png`

````text
Background
- OpenCL was initiated by Apple and maintained by
the Khronos Group (also home of OpenGL) as an
industry standard APl
- For cross-platform parallel programming in CPUs, GPUs,
DSPs, FPGAS,...
- OpenCL draws heavily on CUDA
- Easy to learn for CuDA programmers
- OpencL host code is much more complex and
tedious due to desire to maximize portability and
to minimize burden on vendors
````

## slide_0518

PDF 第 259 页下半页 · `resources/lecture/slides/slide_0518.png`

````text
OpenCL Programs
- An OpenCL “program" is a C program that contains one
on a target device
- An OpenCL kernel is the basic unit of parallel code that
can be executed on a target device
OpenCL Program
Misc support
functions
Kernel A
Kernel B
Kernel C
````

## slide_0519

PDF 第 260 页上半页 · `resources/lecture/slides/slide_0519.png`

````text
OpenCL Execution Model
-Integrated host+device app C program
-Serial or modestly parallel parts in host C code
-Highly parallel parts in device SPMD kernel C
code
````

## slide_0520

PDF 第 260 页下半页 · `resources/lecture/slides/slide_0520.png`

````text
Mapping between OpenCL and CUDA data
parallelism model concepts
OpenCL Parallelism Concept CUDA Equivalent
host
host
device
device
kernel
kernel
host program
host program
NDRange (index space)
grid
work item
thread
work group
block
````

## slide_0521

PDF 第 261 页上半页 · `resources/lecture/slides/slide_0521.png`

````text
OpenCL Kernels
- Code that executes on target devices
- Kernel body is instantiated once for each work item
- An OpenCL work item is equivalent to a CUDA thread
- Each OpenCL work item gets a unique index
kernel void vadd(__global const float *a,
_global const float *b,
-_global float *result)
int id = get_global_id(0);
result[id] = a[id] + b[id];
````

## slide_0522

PDF 第 261 页下半页 · `resources/lecture/slides/slide_0522.png`

````text
Array of Work Items
-An OpenCL kernel is executed by an
array of work items
-All work items run the same code (SPMD)
-Each work item can call get_global_id() to get
its index for computing memory addresses and
make control decisions
work groupo
workgroup1
workgroup7
work items
01234567
101112131415
56 57 58 59  60  61  62 63
int id = get_global_id(0) ;
int id = get_global_id(0);
int id = get_global_id(0);
result[id] = a[id] + b [id];
result[id]  = a[id] + b [id] ;
result[id] = a[id] + b [id];
````

## slide_0523

PDF 第 262 页上半页 · `resources/lecture/slides/slide_0523.png`

````text
Work Groups: Scalable Cooperation
-Divide monolithic work item array into
work groups
-Work items within a work group cooperate via
shared memory and barrier synchronization
-Work items in different work groups cannot
cooperate
-OpenCL counter part of CUDA Thread
Blocks
````

## slide_0524

PDF 第 262 页下半页 · `resources/lecture/slides/slide_0524.png`

````text
OpenCL Dimensions and Indices
OpenCL API Call
Explanation
CUDA Equivalent
get_global_id(0);
global index of the work
blockldx.x*blockDim.x+t
item in the x dimension
hreadldx.x
get_local_id(0)
local index of the work
threadldx.x
item within the work
group in the x dimension
get_global_size(0);
size of NDRange in the x
gridDim.x*blockDim.x
dimension
get_local_size(0);
Size of each work group
blockDim.x
in the x dimension
````

## slide_0525

PDF 第 263 页上半页 · `resources/lecture/slides/slide_0525.png`

````text
Multidimensional Work Indexing
WorkGroup
GlobalSize(o)
GroupID
LocalSize(o)
0,0
0,1
Local Size(1)
1,0
1,1
Global Size(1)
WorkItem
````

## slide_0526

PDF 第 263 页下半页 · `resources/lecture/slides/slide_0526.png`

````text
OpenCL Data Parallel Model Summary
- Parallel work is submitted to devices by
launching kernels
- Kernels run over global dimension index ranges
pue 'sdnoe yom, ou! dn uayoa (abueaan)
"work items"
- Work items executing within the same work
group can synchronize with each other with
barriers or memory fences
- Work items in different work groups can't sync
with each other, except by terminating the kernel
````

## slide_0527

PDF 第 264 页上半页 · `resources/lecture/slides/slide_0527.png`

````text
讲授内容：Related Programming Models:
OpenCL
① OpenCL Data Parallelism Model
OpenCL Device Architecture
OpenCL Host Code
````

## slide_0528

PDF 第 264 页下半页 · `resources/lecture/slides/slide_0528.png`

````text
OpenCL Hardware Abstraction
- OpenCL exposes CPUs, GPUs, and other Accelerators
as "devices"
- Each device contains one or more "compute units", i.e.
cores, Streaming Multicprocessors, etc...
- Each compute unit contains one or more SiMD
"processing elements", (i.e. SP in CUDA)
OpenCLDevice
Compute Unit
ComputeUnit
````

## slide_0529

PDF 第 265 页上半页 · `resources/lecture/slides/slide_0529.png`

````text
OpenCL Device Architecture
ComputeDevice
Computeunit1
ComputeunitN
Private
Private
Private
Private
memory1
memoryM
memory1
memoryM
PE1
PEM
PE 1
PEM
个
Local
Local
memory1
memoryN
Global/Constant Memory Data Cache
个
Global Memory
Constant Memory
Compute Device Memory
````

## slide_0530

PDF 第 265 页下半页 · `resources/lecture/slides/slide_0530.png`

````text
OpenCL Device Memory Types
Memory Type
Host access
Device access
CUDA Equivalent
global memory
Dynamic allocation;
No allocation;
global memory
Read/write access
Read/write access by all
work items in all work
groups, large and slow
but may be cached in
some devices.
constant memory
Dynamic allocation;
Static allocation; read-
constant memory
read/write access
only access by all work
items.
local memory
Dynamic allocation;
Static allocation; shared
shared memory
no access
read-write access by all
work items in a work
group.
private memory
No allocation; no
Static allocation;
registers and local
access
Read/write access by a
memory
single work item.
````

## slide_0531

PDF 第 266 页上半页 · `resources/lecture/slides/slide_0531.png`

````text
OpenCL Context
-- Contains one or more devices
- OpencL device memory objects are
associated with a context, not a specific
device
OpenCL Context
OpenCL Device
88
8188188188
OpenCL Device
````

## slide_0532

PDF 第 266 页下半页 · `resources/lecture/slides/slide_0532.png`

````text
讲授内容：Related Programming Models:
OpenCL
① OpenCL Data Parallelism Model
② OpenCL Device Architecture
3)
OpenCL Host Code
````

## slide_0533

PDF 第 267 页上半页 · `resources/lecture/slides/slide_0533.png`

````text
OpenCL Context
- Contains one or more devices
- OpenCL memory objects are associated with a
context, not a specific device
- clCreateBuffer() is the main data object allocation
function
- error if an allocation is too large for any device in the context
- Each device needs its own work queue(s)
- Memory copy transfers are associated with a
command queue (thus a specific device)
````

## slide_0534

PDF 第 267 页下半页 · `resources/lecture/slides/slide_0534.png`

````text
OpenCL Context Setup Code (simple)
cl_int clerr = CL_SUCCESS;
cl_context clctx = clCreateContextFromType(0,
CL_DEVICE_TYPE_ALL，NULL，NULL，&clerr）;
size_t parmsz;
clerr = clGetContextInfo(clctx， CL_CONTEXT_DEVICES， O， NULL,
&parmsz);
cl_device_id* cldevs = (cl_device_id *) malloc(parmsz);
clerr = clGetContextInfo(clctx， CL_CONTExT_DEVICES， parmsz,
cldevS，NULL）;
cl_command_queue clcmdq = clCreateCommandQueue(clctx, cldevs[0],
0，&clerr）;
````

## slide_0535

PDF 第 268 页上半页 · `resources/lecture/slides/slide_0535.png`

````text
OpenCL Kernel Compilation: vadd
const char* vaddsrc =
OpenCL kernel source code as a big string
kernel void vadd(--global rloat *d_A,
_global float *d_B,
-_global float *d_C， int N)(\n"
[..etc and so forth...]
Gives raw source code string(s) to OpenCL
cl_program clpgm;
clpgm = clCreateProgramWithSource(cictx, 1， &vaddsrc， NULL,
&clerr);
Set compiler flags, compile source, and
char clcompileflags[4096];
retrieve a handle to the "vadd" kernel
sprintf(clcompileflags, "-cl-mad-enable
clerr = clBuildProgram(clpgm， O， NULL， clcompileflags， NULL,
NULL);
cl_kernel clkern = clCreateKernel(clpgm, "vadd", &clerr);
````

## slide_0536

PDF 第 268 页下半页 · `resources/lecture/slides/slide_0536.png`

````text
OpenCL Device Memory Allocation
- clCreateBuffer();
-Allocates object in the device Global Memory
-Returns a pointer to the object
- Requires five parameters
- OpenCL context pointer
- Flags for access type by device (read/write, etc.)
-Size of allocated object
- Host memory pointer, if used in copy-from-host mode
-Error code
- clReleaseMemObject()
- Frees object
- Pointer to freed object
````

## slide_0537

PDF 第 269 页上半页 · `resources/lecture/slides/slide_0537.png`

````text
OpenCL Device Memory Allocation (cont.)
-Code example:
-Allocate a 1024 single precision float array
-Attach the allocated storage to d_a
_"d_" is often used to indicate a device data
structure
VECTOR SIZE = 1024;
cl_mem d_a;
int size = VECTOR SIZE* sizeof(float）;
d_a = clCreateBuffer(clctx, CL MEM READ_ONLY， size, NULL,
NULL);
clReleaseMemObject(d_a) ;
````

## slide_0538

PDF 第 269 页下半页 · `resources/lecture/slides/slide_0538.png`

````text
OpenCL Device Command Execution
Application
Command
CmdQueue
CmdQueue
Command
OpenCLDevice
OpenCLDevice
田田
OpenCL Context
````

## slide_0539

PDF 第 270 页上半页 · `resources/lecture/slides/slide_0539.png`

````text
OpenCL Host-to-Device Data Transfer
-clEnqueueWriteBuffer();
-Memory data transfer to device
- Requires nine parameters
-OpenCL command queue pointer
-Destination OpenCL memory buffer
- Blocking flag
 Offset in bytes
-Size (in bytes) of written data
- Source host memory pointer
- List of events to be completed before execution of this command
-Event object tied to thiscommand
````

## slide_0540

PDF 第 270 页下半页 · `resources/lecture/slides/slide_0540.png`

````text
OpenCL Device-to-Host Data Transfer
- clEnqueueReadBuffer() ;
- Memory data transfer to host
-requires nine parameters
- OpenCL command queue pointer
-Source OpenCL memory buffer
- Blocking flag
- Offset in bytes
- Size of bytes of read data
- Destination host memory pointer
-List of events to be completed before execution of this command
-Event object tied to thiscommand
````

## slide_0541

PDF 第 271 页上半页 · `resources/lecture/slides/slide_0541.png`

````text
OpenCL Host-Device Data Transfer (cont.)
-Code example:
-Transfer a 64 * 64 single precision float array
-a is in host memory and d_a is in device
memory
clEnqueueWriteBuffer(clcmdq, d_a, CL_FALSE, O,
mem_size，(const void ＊ )a， O， O， NULL);
clEnqueueReadBuffer(clcmdq, d_result, CL_FALSE, O,
mem_size，(void * ） host_result， O， O， NULL);
````

## slide_0542

PDF 第 271 页下半页 · `resources/lecture/slides/slide_0542.png`

````text
OpenCL Host-Device Data Transfer (cont.)
- clCreateBuffer and clEnqueueWriteBuffer can be
combined into a single command using special flags.
-Eg:
d A=clCreateBuffer(clctxt,
mem size， h A， NULL）;
- Combination of 2 flags here. CL_MEM_COPY_HOsT_PTR to be used
only if a valid host pointer is specified.
- This creates a memory buffer on the device, and copies data from
h_A into d_A.
- Includes an implicit clEnqueueWriteBuffer operation, for all
devices/command queues tied to the context clctxt.
````

## slide_0543

PDF 第 272 页上半页 · `resources/lecture/slides/slide_0543.png`

````text
Device Memory Allocation and Data
Transfer for vadd
float *h_A = ..
*hB= ...i
// allocate device (GPU) memory
cl mem d A， d_B， d_C;
d_A = clCreateBuffer(clctx, CL_MEM_READ_ONLY 丨
CL MEM_COPY_HOST_PTR， N *sizeof(float）， h_A,
NULL);
d_B = clCreateBuffer(clctx, CL_MEM_READ_ONLY I
CL MEM_COPY_HOST_PTR， N *sizeof(float）， h_B,
NULL);
d_C = clCreateBuffer(clctx， CL_MEM_WRITE_ONLY,
N *sizeof（float）， NULL， NULL）;
````

## slide_0544

PDF 第 272 页下半页 · `resources/lecture/slides/slide_0544.png`

````text
Device Kernel Configuration Setting for vadd
clkern=clCreateKernel(clpgm, "vadd", NULL);
clerr= clSetKernelArg(clkern, 0,
sizeof(cl_mem),(void *)&d_A);
clerr= clSetKernelArg(clkern, l,
sizeof(cl_mem),(void *)&d_B);
clerr= clSetKernelArg(clkern, 2,
sizeof(cl_mem),(void *)&d_C);
clerr= clSetKernelArg(clkern, 3, sizeof(int),
&N) ;
````

## slide_0545

PDF 第 273 页上半页 · `resources/lecture/slides/slide_0545.png`

````text
Device Kernel Launch and Remaining Code
for vadd
cl event event=NULL;
clerr= clEnqueueNDRangeKernel(clcmdq, clkern, 2, NULL,
GSz，BSz，O，NULL,
&event);
clerr= clWaitForEvents(l, &event);
clEnqueueReadBuffer(clcmdq， d_C， CL_TRUE， O,
N*sizeof（float），h_C，O，NULL，NULL）;
clReleaseMemObject(d_A) ;
clReleaseMemObject(d_B) ;
clReleaseMemobject(d_C) ;
````

## slide_0546

PDF 第 273 页下半页 · `resources/lecture/slides/slide_0546.png`

````text
讲授内容
>Related Programming Models: OpenCL
>Related Programming Models: OpenACC
>Multi-GPU: OpenMP
>Related Programming Models: MPI
>教材总结
>23年期中考试讲解
````

## slide_0547

PDF 第 274 页上半页 · `resources/lecture/slides/slide_0547.png`

````text
讲授内容：Related Programming Models:
OpenACC
① Introduction to OpenACC
② OpenACC Subtleties
````

## slide_0548

PDF 第 274 页下半页 · `resources/lecture/slides/slide_0548.png`

````text
OpenAcc
-The OpenAcC Application Programming
Interface provides a set of
-compiler directives (pragmas)
-library routines and
-environment variables
that can be used to write data parallel Fortran,
C and C++ programs that run on accelerator
devices including GPUs and CPUs
````

## slide_0549

PDF 第 275 页上半页 · `resources/lecture/slides/slide_0549.png`

````text
OpenAcc Pragmas
-In C and C++, the #pragma
directive is the method to
provide to the compiler
information that is not specified
in the standard language.
-These pragmas extend the base
language
````

## slide_0550

PDF 第 275 页下半页 · `resources/lecture/slides/slide_0550.png`

````text
Vector Addition in OpenACC
void VecAdd(float *
restrict
output, const
float * inputl， const float * input 2， int
inputLength)
#pragma acc parallel loop
copyin(inputl[0:inputLength],input2[0:inputLengt
h]），
copyout(output[o:inputLength])
for(i = O;i < inputLength;++i）{
[]ndu + []ndu = []ndno
````

## slide_0551

PDF 第 276 页上半页 · `resources/lecture/slides/slide_0551.png`

````text
Simple Matrix-Matrix Multiplication in
OpenACC
1.void computeAcc（float *P，const float *M，const float *N，int Mh，int Mw，int Nw)
2.
3.
4.
for（inti=0；i<Mh;i++）{
5.
#pragma accloop
6.
for（int j=O;j<Nw;j++）{
7.
float sum = 0;
8.
for （int k=0;k<Mw;k++）{
9.
floata=M[i*Mw+k];
10.
float b=N[k*Nw+j];
11.
sum += a*b;
12.
13.
P[i*Nw+j]=sum;
14.
15.
16.
````

## slide_0552

PDF 第 276 页下半页 · `resources/lecture/slides/slide_0552.png`

````text
Some Observations (1)
1.void computeAcc(float *P, const float *M,const float *N,int Mh,int Mw,int Nw)
2.{
3.#pragma acc parallel loop copyin(M[o:Mh*Mw]) copyin(N[o:Mw*Nw]) copyout(P[0:Mh*Nw])
4.for(int i=0;i<Mh;i++){
5.
#pragma acc loop
6.
for (int j=0;j<Nw;j++){
The code is almost
7.
float sum = 0;
8.
for(int k=0;k<Mw;k++){
identical to the
9.
float a =M[i*Mw+k];
sequential version,
10.
float b = N[k*Nw+j];
11.
sum += a*b;
except for the two
12.
{
lines with #pragma at
13.
P[i*Nw+j] = sum;
14.
line 3 and line 5.
15.}
16.}
````

## slide_0553

PDF 第 277 页上半页 · `resources/lecture/slides/slide_0553.png`

````text
Some Observations (2)
1.void computeAcc(float *P, const float *M, const float *N, int Mh,int Mw,int Nw)
2.{
3.#pragma acc parallel loop copyin(M[o:Mh*Mw]) copyin(N[o:Mw*Nw]) copyout(P[o:Mh*Nw])
4.for (int i=0;i<Mh;i++){
5.
#pragma accloop
6.
for(int j=0;j<Nw;j++){
The #pragma at line 3 tells
7.
float sum = 0;
the compiler to generate
8.
for(int k=0;k<Mw;k++){
9.
float a=M[i*Mw+k];
code for the 'i' loop at line 4
10.
float b = N[k*Nw+j];
through 15 so that the loop
11.
sum += a*b;
12.
{
iterations are executed at
13.
P[i*Nw+j] = sum;
the first level of parallelism
14.
{
15.}
on the accelerator.
16.}
````

## slide_0554

PDF 第 277 页下半页 · `resources/lecture/slides/slide_0554.png`

````text
Some Observations (3)
1.void computeAcc(float *P, const float *M,const float *N,int Mh,int Mw,int Nw)
2.{
3.#pragma acc parallel Ioop copyin(M[o:Mh*Mw]) copyin(N[o:Mw*Nw]) copyout(P[o:Mh*Nw])
4.for (int i=0;i<Mh; i++){
5.
#pragma accloop
6.
for(int j=0; j<Nw;j++){
The copyin() clause and the
7.
float sum = 0;
8.
for (int k=0;k<Mw;k++){
copyoutO clause specify
9.
floata =M[i*Mw+k];
how the compiler should
10.
floatb=N[k*Nw+j];
11.
sum += a*b;
arrange for the matrix data
12.
{
to be transferred between
13.
P[i*Nw+j] = sum;
14.
{
the host and the accelerator.
15.}
16.}
````

## slide_0555

PDF 第 278 页上半页 · `resources/lecture/slides/slide_0555.png`

````text
Some Observations (4)
1.void computeAcc(float *P,const float*M,const float *N,int Mh,int Mw,int Nw)
2.{
3.#pragma accparallel loop copyin(M[o:Mh*Mw]) copyin(N[o:Mw*Nw])
copyout(P[0:Mh*Nw])
4.for(int i=0;i<Mh;i++){
5.
#pragma acc loop
6.
for (int j=0;j<Nw; j++){
7.
float sum =0;
8.
for (int k=0;k<Mw; k++){
9.
float a = M[i*Mw+k];
10.
float b = N[k*Nw+j];
11.
sum += a*b;
12.
{
13.
P[i*Nw+j] = sum;
14.
{
15.}
16.}
````

## slide_0556

PDF 第 278 页下半页 · `resources/lecture/slides/slide_0556.png`

````text
Motivation
OpenAcC programmers can often start
with writing a sequential version and then
annotate their sequential program with
OpenAcC directives.
-leave most of the details in generating a kernel,
memory allocation, and data transfers to the
OpenAcC compiler.
-OpenAcc code can be compiled by non-
OpenAcC compilers by ignoring the
pragmas.
````

## slide_0557

PDF 第 279 页上半页 · `resources/lecture/slides/slide_0557.png`

````text
Frequently Encountered lssues
-Some OpenAcC pragmas are hints to the
OpenAcC compiler, which may or may not
be able to act accordingly
-The performance of an OpenAcC program
depends heavily on the quality of the compiler.
-It may be hard to figure out why the compiler
cannot act according to your hints
-The uncertainty is much less so for CUDA or
OpenCL programs
````

## slide_0558

PDF 第 279 页下半页 · `resources/lecture/slides/slide_0558.png`

````text
OpenACC Device Model
vector
vector
thread
thread
execution unit
execution unit
vector
vector
thread
thread
execution unit
execution unit
accelerator
````

## slide_0559

PDF 第 280 页上半页 · `resources/lecture/slides/slide_0559.png`

````text
OpenACC Execution Model
vector
8888
3888
88
launch
sync
0
30
3
380
3
Host
Accelerator
````

## slide_0560

PDF 第 280 页下半页 · `resources/lecture/slides/slide_0560.png`

````text
讲授内容：Related Programming Models:
OpenACC
① Introduction to OpenACC
② OpenACC Subtleties
````

## slide_0561

PDF 第 281 页上半页 · `resources/lecture/slides/slide_0561.png`

````text
Parallel vs. Loop Constructs
#pragma acc parallel loop copyin(M[o:Mh*Mw]) copyin(N[o:Mw*Nw])
copyout(P[0:Mh*Nw])
for(int i=0;i<Mh;i++){
{
is equivalent to:
#pragma acc parallel copyin(M[o:Mh*Mw]) copyin(N[o:Mw*Nw]) copyout(P[o:Mh*Nw])
#pragma acc loop
for (int i=0; i<Mh; i++){
(a parallel region that consists of a single loop)
````

## slide_0562

PDF 第 281 页下半页 · `resources/lecture/slides/slide_0562.png`

````text
More on Parallel Construct
#pragma acc parallel copyout(a) num_gangs(1024)
num_workers(32)
1024*32 workers will be created. a=23
a = 23;
will be executed redundantly by all
1024 gang leads
-A parallel construct is executed on an
accelerator
- One can specify the number of gangs and
number of workers in each gang
- Equivalent to CUDA blocks and threads
````

## slide_0563

PDF 第 282 页上半页 · `resources/lecture/slides/slide_0563.png`

````text
What Does Each "Gang Loop" Do?
#pragma acc parallel
#pragma acc parallel
num_gangs(1024)
num_gangs(1024)
for (int i=0; i<2048;
#pragma acc loop gang
i++){
for (int i=0; i<2048; i++) {
````

## slide_0564

PDF 第 282 页下半页 · `resources/lecture/slides/slide_0564.png`

````text
Worker Loop
#pragma acc parallel num_gangs(1024) num_workers(32)
#pragma acc loop gang
for（inti=0;i<2048;i++）{
#pragma acc loop worker
for （int j=0; j<512; j++）{
foo(i,j);
1024*32=32K workers will be created, each executing 1M/32K = 32
instance of foo()
````

## slide_0565

PDF 第 283 页上半页 · `resources/lecture/slides/slide_0565.png`

````text
A More Substantial Example
-Statements 1, 3, 5, 6 are redundantly
executed by 32 gangs
#pragma acc parallel num_gangs(32)
#pragma acc parallel num_gangs(32)
Statement 1;
Statement3;
#pragma accloop gang
#pragma acc loop gang
for (int i=0;i<n;i++){
for (int i=0; i<m; i++) {
Statement 2;
Statement 4;
Statement 5;
if (condition) Statement 6;
````

## slide_0566

PDF 第 283 页下半页 · `resources/lecture/slides/slide_0566.png`

````text
A More Substantial Example
-The iterations of the n and m for-loop
iterations are distributed to 32 gangs
-Each gang could further distribute the
iterations to its workers
-The number of workers in each gang
will be determined by the
compiler/runtime
````

## slide_0567

PDF 第 284 页上半页 · `resources/lecture/slides/slide_0567.png`

````text
A More Substantial Example
#pragma acc parallel num_gangs(32)
#pragma acc parallel
num_gangs(32)
Statement 3;
Statement 1;
#pragma acc loop gang
#pragma acc loop gang
for (int i=0; i<m;i++){
for (int i=0; i<n; i++){
Statement 4;
Statement 2;
{
Statement 5;
if (condition) Statement 6;
````

## slide_0568

PDF 第 284 页下半页 · `resources/lecture/slides/slide_0568.png`

````text
Avoiding Redundant Execution
#pragma acc parallel num_gangs(1)
num_workers(32)
{
Statement 1;
-Statements 1, 3, 5, 6
#pragma acc loop worker
for (int i=0;i<n; i++){
will be executed
Statement 2;
only once
{
-Iterations of the n
Statement 3;
and m loops will be
#pragma acc loop worker
distributed to 32
for(int i=0;i<m;i++){
Statement4;
workers
Statement5;
if(condition) Statement 6;
````

## slide_0569

PDF 第 285 页上半页 · `resources/lecture/slides/slide_0569.png`

````text
Kernel Regions
#pragma acc kernels
{
--Kernel constructs are
#pragma acc loop gang(1024)
descriptive of
for(int i=0;i<2048;i++){
programmer
a[i] = b[i];
intentions
-The compiler has a lot of
#pragma acc Ioop gang(512)
flexibility in its use of the
for(int j=0; j<2048; j++){
information
-This is in contrast
c[j] =a[j]*2;
with Parallel, which is
prescriptive of the
for (int k=0;k<2048; k++){
action for the compile
d[k] = c[k];
follow
````

## slide_0570

PDF 第 285 页下半页 · `resources/lecture/slides/slide_0570.png`

````text
Kernel Regions
#pragma acc kernels
{
-Code in a kernel
#pragma acc loop gang(1024)
region can be broken
for(int i=0; i<2048; i++){
into multiple
[!]q =[!]e
CUDA/OpenCL kernels
{
-The i, j, k loops can
#pragma acc loop gang(512)
each become a kernel
for (int j=0; j<2048; j++) {
-The k-loop may even remain
c[j] = a[j]*2;
as host code
-Each kernel can have
{
a different
for (int k=0;k<2048; k++){
gang/worker
d[k] = c[k];
configuration
````

## slide_0571

PDF 第 286 页上半页 · `resources/lecture/slides/slide_0571.png`

````text
讲授内容
>Related Programming Models: OpenCL
>Related Programming Models: OpenACC
>Multi-GPU: OpenMP
>Related Programming Models: MPI
>教材总结
>23年期中考试讲解
````

## slide_0572

PDF 第 286 页下半页 · `resources/lecture/slides/slide_0572.png`

````text
讲授内容：Multi-GPU：OpenMP
①OpenMP
Multi GPU Introduction I
Multi GPU Introduction II
④ Multi GPU patterns with OpenMP & Cooperative Groups
````

## slide_0573

PDF 第 287 页上半页 · `resources/lecture/slides/slide_0573.png`

````text
OpenMP
·A parallel programming model based on the concepts of
multithreading and shared memory
serial code, called directives
·Needs a compiler with OpenMP support, which will translate the
directives to the actual parallel code
·Highly portable across systems
·Limited to a single computer, however it can handle several
processors
````

## slide_0574

PDF 第 287 页下半页 · `resources/lecture/slides/slide_0574.png`

````text
Differences between process and threaded
parallelism
Process parallelism
Threadedparallelism
·Uses local memory forcing each
·Uses shared memory, enabling all
parallel worker to have its own
parallel workers to access the same
memory space.
memory space.
·It needs explicit data sharing
·It's controlled by a main thread, with all
routinescreatingcommunication
overhead.
threads running on a single process.
·It's controlled by a main process.
·It can't scale beyond a single computer.
·Itcan scale tomultiplecomputers.
·Example:OpenMP
·Example:MPl (see Module 18)
Node
Process
Node 0
Node 1
Thread 0
Thread 1
Proc0
Proc 1
Proc2
Proc3
Thread 2
Thread3
````

## slide_0575

PDF 第 288 页上半页 · `resources/lecture/slides/slide_0575.png`

````text
OpenMP parallel regions
· OpenMP is a directive based
-Example parallel behavior of
parallel programming model,
calling a function inside a
meaning we annotate the code to
parallel region:
introduce parallelism.
#pragma omp parallel
{
· The directive to create a parallel
region is:
foo();
{
· #pragma omp parallel
· This pragma is added right before
Thread 0
Thread 1
Thread 2
theblock ofcode toparallelize.
foo()
foo()
foo()
·This pragma runs the
Visualization of thebehavior
instructionsinsidethe code
of the parallel region
block ineachparallel thread.
````

## slide_0576

PDF 第 288 页下半页 · `resources/lecture/slides/slide_0576.png`

````text
Parallelizing a "for' loop with OpenMP
·OpenMP is aware that in many
-Serial version of the vector
cases “for" loops are a source
sum algorithm:
for
introducing
parallelism,
for(int i = 0; i < n; ++i) {
that
why
it
has special
directives for loops
c[i] = a[i] +b[i];
·To parallelize a for loop exists
the directive:
-Parallel OpenMP version of the
·#pragma omp parallel for
vector sum algorithm:
· This pragma is added right
#pragma omp parallel for
before theforloop toparallelize.
·An OpenMP compiler will
for(int i = O; i< n; ++i) {
identify the pragma and create a
c[i] = a[i] + b[i];
program where the loop is
{
executed in parallel.
````

## slide_0577

PDF 第 289 页上半页 · `resources/lecture/slides/slide_0577.png`

````text
#pragma omp parallel for
·Each variable used inside the loop has a kind determining if
it's accessible by other threads: shared, private, firstprivate,
lastprivate
·Shared variables are accessible by every thread in the region
· Private variables are local to each thread and are not
initialized
·Firstprivate behave similarly to private variables but are
initialized with the value before the parallel region
·Unless otherwise stated, every variable outside the loop will
be considered shared and every inside the loop will be
considered private
````

## slide_0578

PDF 第 289 页下半页 · `resources/lecture/slides/slide_0578.png`

````text
OpenMP Synchronization
·By default every parallel region
#pragma omp parallel for
will wait until the region is
for(int i = O; i < n; ++i) {
finished before executing other
instructions. To change this
c[i] = a[i] +b[i];
behavior use the nowait option
when declaring the parallel
region
#pragma omp barrier
· #pragma omp barrier specifies
c[i] += i >= 1 ? c[i - 1] : 0;
a synchronization point
{
equivalent to __syncthreads()
in CUDA, the pragma is not
associated to a block of code
````

## slide_0579

PDF 第 290 页上半页 · `resources/lecture/slides/slide_0579.png`

````text
OpenMP Sections
int a= 0;
int b = 0;
·Critical sections:
#pragma omp parallel num_threads(4)
·Are executed by only one thread
{
at a time
#pragma omp critical
·Are associated to a block of code
a += 1 ;
·#pragma omp critical
#pragma omp single
·Single sections:
b += 1;
· Are executed by only one thread
{
of the team
·afinalvalueis4,becauseeachthread
·Are associated to a block of code
executedthesectiononeata time
·#pragma omp single
·b finalvalueis1,because only one
threadexecutedthesection
````

## slide_0580

PDF 第 290 页下半页 · `resources/lecture/slides/slide_0580.png`

````text
OpenMP API
·OpenMP in addition to the
●omp_set_num_threads( int ):
directives have an APl, to
·Sets the desired number of threads
control or obtain certain
tobeused by theOpenMPruntime
on subsequent parallel regions.
runtime parameters.
·omp_get_num_threads():
·As is the case with CUDA,
·Returns the number of threads
OpenMP allows users to set
being used in the parallel region.
the number of threads, get
·omp_get_thread_num():
the number of threads and
·Returns a numericidentifier for the
uniquely identify each
calling thread,with different
threads having differentidentifiers.
thread.
````

## slide_0581

PDF 第 291 页上半页 · `resources/lecture/slides/slide_0581.png`

````text
Matrix Vector Multiplication OpenMP example
void tileMultiply(double* A，double* x，double Y， int rows， int cols，int tileSize){
int rid = omp_get_thread_num() * tileSize;
//Get the first row in the tile to compute
for(int r=rid;r< min(rows，rid + tileSize);++r）{
//Iteratethroughtherowsinthetile
double sum = 0;
for(int c=0;c< cols;++c)
sum +=A[r * cols +c]*x[c];
//Accumulatethedot product betweenr
row and
X
y[r]= sum;
//Store the result into the
result
#pragma omp parallel
//Create a parallel region
int tnum = omp_get_num_threads();
//Getthenumberofthreadsexecutingtheregion
int tileSize =（rows +tnum -1）/tnum;
//Calculate the number of rows in a tile
tileMultiply(A， x，t，rows，cols，tileSize）;
// Dispatch the function calculating the
muｌｔｉｐｌｉｃａｔｉｏｎ
````

## slide_0582

PDF 第 291 页下半页 · `resources/lecture/slides/slide_0582.png`

````text
Compiling an OpenMP program
·OpenMP compilers typically will ignore the OpenMP pragmas unless we
specify the OpenMP flag.
·Touse theAPlfunctionsyou need toinclude in the appropriate file:
·#include<omp.h>
·Examples:
·GCC & Clang: to compile an OpenMP annotated source file we use:
·gcc <file to compile>-fopenmp
·clang<file to compile>-fopenmp
· Additionally if there are multiple OpenMP libraries, you may specify which
version to use, for example -lgomp uses the GNu implementation.
·Nvcc:to compile an OpenMP annotated source file we use:
·nvcc <options>-Xcompiler -fopenmp
````

## slide_0583

PDF 第 292 页上半页 · `resources/lecture/slides/slide_0583.png`

````text
讲授内容：Multi-GPU：OpenMP
①OpenMP
Multi GPU Introduction I
Multi GPU Introduction II
④ Multi GPU patterns with OpenMP & Cooperative Groups
````

## slide_0584

PDF 第 292 页下半页 · `resources/lecture/slides/slide_0584.png`

````text
Schematic of a Multi GPU system
·The figure represents a system
with 2 CPU's and 4 GPU's.
CPU O
CPU 1
·GPU's are numbered from 0 to n-1,
where n is the number of GPU's.
PCIE
PCIE
·The CUDA driver always starts with
GPU 0
GPU 1
GPU2
GPU3
a default active device.
There are two broad types of Multi
GPU communication:
·Through the PClE bus
·Through NVLINK
````

## slide_0585

PDF 第 293 页上半页 · `resources/lecture/slides/slide_0585.png`

````text
CUDA host APl calls for Multi GPU's
·cudaSetDevice()
·Set GPU device to use for device
code execution on the active host
CPU O
CPU 1
thread.
·Requires one parameter:
PCIE
PCIE
·An int with the device id number
·This function doesn't affect other
GPU 0
GPU 1
GPU 2
GPU 3
host threads, meaning that setting
the device on one thread will not set
the device in other host threads. Also
doesn't affect previous async calls.
````

## slide_0586

PDF 第 293 页下半页 · `resources/lecture/slides/slide_0586.png`

````text
CUDA host APl calls for Multi GPU's
·cudaGetDevice()
·Get GPU device being currently
used by the active host thread.
CPU O
CPU 1
·Requires one parameter:
PCIE
PCIE
·An int pointer to store the device id
·cudaGetDeviceCount()
GPU0
GPU 1
GPU2
GPU3
·Get the number of CUDA-capable
devices in the system.
·Requires one parameter:
·An int pointer to store the device
count
````

## slide_0587

PDF 第 294 页上半页 · `resources/lecture/slides/slide_0587.png`

````text
CUDA host APl calls for Memory allocation
with Multiple GPU's
To allocate or associate memory with a specific device using non-
Managed CUDA-API calls, it's necessary to call cudaSetDevice()
before doing the allocation call.
 cudaMalloc()
cudaHostAlloc()
·Allocates an object in the
· Allocates pinned memory on
device global memory
the host
Twoparameters
·Three parameters
·Addressofapointer tothe
· Address of pointer to the
allocated object
allocated memory
· Size of allocated object in
·Sizeoftheallocated
terms of bytes
memory in bytes
·Host Alloc flags
````

## slide_0588

PDF 第 294 页下半页 · `resources/lecture/slides/slide_0588.png`

````text
CUDA host APl calls for Memory allocation
with Multiple GPU's Unified Memory
·lf the flag cudaDevAttrConcurrentManagedAccess is
set in all devices, then it's not necessary to call
cudaSetDevice before the cudaMallocManaged call.
·lf the flag is not set but devices can access each
others memory, then calling cudaSetDevice before
the cudaMallocManaged call will establish the
context for the managed memory on the active
device.
·With other devices accessing the data via PclE at
reduced bandwidth.
````

## slide_0589

PDF 第 295 页上半页 · `resources/lecture/slides/slide_0589.png`

````text
CUDA runtime calls affected by cudaSetDevice
·lf cudaSetDevice() was called before a kernel launching
call, the kernel will execute in the active device.
·It's crucial that every non managed memory being used in the
kernel resides in the active device, otherwise an error will
occur.
·lf cudaSetDevice() was called before a
cudaStreamCreate(), then the stream will be associated
with the active device.
·The synchronization functions: cudaDeviceSynchronize(),
cudaStreamSynchronize() are also affected by
cudaSetDevice(, synchronizing tasks only for the active
device on the active host thread
````

## slide_0590

PDF 第 295 页下半页 · `resources/lecture/slides/slide_0590.png`

````text
Putting it all together, vecAdd
float *m_A0，float *m_B0，*m_A1，float *m_B1，int n;
int size = n *sizeof（float）;
cudaSetDevice(O);
//Will set the active device to 0
cudaMalloc（(void**） &m_A0，size）;
// Will allocate memory on device 0
cudaMalloc（(void**） &m_B0,size）;
// Will allocate memory on device 0
cudaSetDevice(l);
//Will set the active device to 1
cudaMalloc（(void**）
&m_Al，size);
// Will allocate memory on device 1
cudaMalloc（(void**)&m_Bl，size）;
// Will allocate memory on device 1
// Memory initialization on the Host and memory transfers
cudaSetDevice(0);
//Set the device for kernel
execution
vecAdd<<<gridDim，blockDim>>>(m_A0,m_B0）;
cudaSetDevice(1);
//Set thedevicefor kernel
execution
vecAdd<<< gridDim，blockDim>>>(m_A1,m_B1）;
cudaFree（m_A0);cudaFree（m_B0）;
cudaFree（m_Al); cudaFree（m_B1);
````

## slide_0591

PDF 第 296 页上半页 · `resources/lecture/slides/slide_0591.png`

````text
讲授内容：Multi-GPU：OpenMP
①OpenMP
Multi GPU Introduction I
Multi GPU Introduction II
④ Multi GPU patterns with OpenMP & Cooperative Groups
````

## slide_0592

PDF 第 296 页下半页 · `resources/lecture/slides/slide_0592.png`

````text
Memory transfers in a Multi GPU setup
Involves transferring memory regions
from one device to another, e.g. GPUo to
GPU1.
There are three ways to do it:
CPU O
CPU 1
·Fully explicit memory transfers using
cudaMemcpyPeerAsync, which requires the
PCIE
PCIE
specification of the peer devices.
Partially explicit memory transfers using
cudaMemcpy, relying on the unified address
GPU 0
GPU 1
GPU 2
GPU3
system.
Implicit peer memory access performed by
the driver, without the need of explicit
transfers.
·Not all three possibilities are available in
every system.
````

## slide_0593

PDF 第 297 页上半页 · `resources/lecture/slides/slide_0593.png`

````text
Explicit peer memory transfers CUDA host APl
functions
 cudaMemcpyPeerAsync()
· Six parameters
CPU O
CPU 1
Pointer to destination region on the
destination device
PCIE
PCIE
Destinationdeviceid
·Pointer to source region on the source device
GPU0
GPU 1
GPU2
GPU3
Sourcedeviceid
Number of bytes copied
CUDAstream
Transfer between devices is asynchronous
````

## slide_0594

PDF 第 297 页下半页 · `resources/lecture/slides/slide_0594.png` · [查看配图](../../study/figures/slide_0594.png)

````text
Example: peer transfer cudaMemcpyPeerAsync
float *A0，*A1;
int size;
cudaSetDevice(o);//Set active device to0
cudaMalloc（(void**）&A0，size);// Allocate memoryon device0
cudaSetDevice(l);//Setactivedeviceto1
cudaMalloc((void**）&Al，size);// Allocate memory on device1
//Initialize region Ao on device 0
cudaMemcpyPeerAsync(Al, l， Ao, O， size, stream); // Copy the data on Ao on device 0 to the region
Al on device
cudaSetDevice(l);
//Set thedevicefor kernelexecution
kernel<<<gridDim，blockDim,0，stream>>>(Al）;//Perform computations on A1
cudaFree(AO);
// Free Ao region
cudaFree(Al);
//FreeAlregion
````

## slide_0595

PDF 第 298 页上半页 · `resources/lecture/slides/slide_0595.png`

````text
Explicit peer memory transfers CuDA host APl
functions
·If the flag
cudaDevAttrUnifiedAddressing is set
to 1, then you may copy
CPUO
CPU 1
regions between devices using
PCIE
PCIE
the traditional cudaMemcpy
APl function, setting the copy
GPU0
GPU 1
GPU2
GPU3
kind to cudaMemcpyDefault.
To check if the flag is set you
can use the APl function:
cudaDeviceGetAttribute()
````

## slide_0596

PDF 第 298 页下半页 · `resources/lecture/slides/slide_0596.png`

````text
Example: peer transfer cudaMemcpy
float*A0，*A1;
int size;
intunifiedAddr_flag0=0;
int unifiedAddr_flagl = 0;
cudaSetDevice(o);//Setactive deviceto0
cudaMalloc((void**) &A0， size);// Allocate memory on device 0
cudaSetDevice(l);// Set active deviceto 1
cudaMalloc((void**) &Al，size);// Allocate memory on device 1
// Initialize region Ao on device 0
cudaDeviceGetAttribute(unifiedAddr_flagO，cudaDevAttrUnifiedAddressing,0); // Check if unified
addressing is available on dev 0
cudaDeviceGetAttribute(unifiedAddr_flagl， cudaDevAttrUnifiedAddressing, 1); // Check if unified
addressing is available on dev 0
if( unified_addressing_flag0 ==1 && unified_addressing_flagl == 1)
cudaMemcpy(Al，A0，size，cudaMemcpyDefault);// Copy the data on A0 on device
device
else
//Throwerror
couldn't be performed
````

## slide_0597

PDF 第 299 页上半页 · `resources/lecture/slides/slide_0597.png`

````text
Implicit peer memory access
· To query if implicit peer memory
access are enabled use:
cudaDeviceCanAccessPeer:
CPU O
CPU 1
Three parameters:
PCIE
PCIE
· Int pointer to place to store the flag.
Device id of device trying to access peer
GPU0
GPU 1
GPU 2
GPU3
· Device id of peer device
·This call is not symmetric, meaning that
if the canAccess flag is set to 1 for
deviceA and deviceB, it may not be set
to 1 for deviceB and deviceA.
````

## slide_0598

PDF 第 299 页下半页 · `resources/lecture/slides/slide_0598.png`

````text
Enabling and disableing implicit peer memory
access
cudaDeviceEnablePeerAccess:
Two parameters:
· Device id to enable access to from the current
active device.
CPU O
CPU 1
· Int flag set to 0.
PCIE
PCIE
·This call is not symmetric.
·Returns error cudaErrorlnvalidDevice if not
possible.
GPU 0
GPU 1
GPU 2
GPU3
cudaDeviceDisablePeerAccess:
One parameter:
· Device id to disable access to from the current
device.
·This call is not symmetric.
````

## slide_0599

PDF 第 300 页上半页 · `resources/lecture/slides/slide_0599.png`

````text
Example: implicit peer access
float *ptrA;
//PointertomemoryregionondevicedevA
int devA;
int devB;
int BcanAccessA = O;
cudaError_t error;
cudaDeviceCanAccessPeer(&BcanAccessA, devB, devA);// Check if devB can accesS
devA memory.
cudaSetDevice(devB);
//SetthecurrentactivedevicetodevB
if(BcanAccessA == 0)
error = cudaDeviceEnablePeerAccess(devA,O);// Enable peer accesses to devA
memory
if(error == cudaSuccess){
kernel<<<gridDim,blockDim,0，stream>>>(ptrA);// Access ptrA on device devA
from device devB
cudaDeviceDisablePeerAccess(devA); // Disable peer access to devA, this call is
notneeded.
````

## slide_0600

PDF 第 300 页下半页 · `resources/lecture/slides/slide_0600.png`

````text
NVLINK
· Is a proprietary interconnect technology developed by NviDlA
· Provides higher memory bandwidth communication between
GPUs than PcIE communication
·NVLiNK on the TeslaV1o0 delivers a 300 GB/scommunication
data rate,whereas the typical PClE 3.0 link delivers only 32 GB/s
NVIDIANVLink?
````

## slide_0601

PDF 第 301 页上半页 · `resources/lecture/slides/slide_0601.png`

````text
讲授内容：Multi-GPU：OpenMP
①OpenMP
Multi GPU Introduction I
Multi GPU Introduction II
 Multi GPU patterns with OpenMP & Cooperative Groups
````

## slide_0602

PDF 第 301 页下半页 · `resources/lecture/slides/slide_0602.png`

````text
Common parallel patterns in a Multi-GPU
environment
Batch processing:
Cooperative patterns:
·Execute the same
·Tasks need to cooperate
independent task multiple
between each other to
times with different data.
collectively reach a goal.
Task
Task A
Task
Sync
Task C
Main
Barrier
Process
Task
Task B
Task D
Task
````

## slide_0603

PDF 第 302 页上半页 · `resources/lecture/slides/slide_0603.png`

````text
Batch processing
·ls an embarrassingly parallel
pattern.
·With enough data it is usual we
Task
can achieve 1oo% usage of the
Task
compute resources.
Main
Process
Task
·It's common on video and image
processing applications, where
Task
we need to apply the same
operation to lots of different data.
````

## slide_0604

PDF 第 302 页下半页 · `resources/lecture/slides/slide_0604.png`

````text
Batch processing
Typical operations to accomplish batch
processing:
1.Get number of available devices.
Task
2.Considering the number of devices and
Stream1
number of desired tasks allocate, initialize
Task
Main
Stream2
and copy the memory need it by the
Process
Task
algorithm.
Stream3
3. Create CUDA streams for each of the tasks
Task
Stream4
to be executed concurrently.
4.Launch in parallel the kernel.
* Remember to set the device at the beginning
of each group of operations.
````

## slide_0605

PDF 第 303 页上半页 · `resources/lecture/slides/slide_0605.png`

````text
Batch processing example with OpenMP
int deviceCount;
cudaGetDeviceCount(& deviceCount);
Task
std::vector<cudaStream_t> streams(deviceCount);
Stream1
#pragma omp parallel for num_threads(deviceCount)
Task
Stream2
for（intdev =O;dev<deviceCount;++dev）{
OpenMP
Task
cudaSetDevice(dev);
Stream3
cudaStreamCreate(&streams[i]);
Task
// Allocate, initialize and transfer memory
Stream4
#pragma omp parallel for num_threads(deviceCount)
GPUO
GPU1
for（intdev =O;dev<deviceCount;++dev）{
CPU
cudaSetDevice(dev);
GPU2
GPU3
kernel<<<gridDim，blockDim,
streams[i]>>>(.）;
{
````

## slide_0606

PDF 第 303 页下半页 · `resources/lecture/slides/slide_0606.png`

````text
Cooperative patterns
·Might have unavoidable syncing
points causing tasks to wait and
thus wasting compute
resources.
Task A
·ln some cases even when
Sync
Task C
Barrier
massive amounts of input data
Task B
it might not reach 1o0%
Task D
resource usage.
·It's common on applications
with steps to reach a goal like
iterative algorithms.
````

## slide_0607

PDF 第 304 页上半页 · `resources/lecture/slides/slide_0607.png`

````text
Cooperative patterns
·With cooperative patterns there
is no single fit solution like with
batch processing.
Task A
·Thus the process consists in a
Sync
Task C
Barrier
loop of:
Task B
1. Launching the code in parallel.
Task D
2. Profiling it.
3. Analyzing and removing
bottlenecks.
````

## slide_0608

PDF 第 304 页下半页 · `resources/lecture/slides/slide_0608.png`

````text
Syncing patterns on different streams with
OpenMP
std::vector<cudaStream_t> streams;
Task A
// Initialization of the streams on each
Stream 1
device.
Sync
Barrier
#pragma omp parallel
Task B
Stream2
// Launch the different kernels on the
GPUO
streams.
#pragma omp for num_threads(streams.size())
CPU
More
Work
for(auto& stream : streams)
GPU1
Sync
cudaStreamSynchornize(stream);
Barrier
#pragmaomp barrier
````

## slide_0609

PDF 第 305 页上半页 · `resources/lecture/slides/slide_0609.png`

````text
Multi-GPU Syncing patterns with Cooperative
Groups
·Cooperative Groups is a C++-CUDA
high level abstraction to perform
syncing across different parallel
granularities (Threads, Blocks, Grids,
and Devices).
Task A
Stream
CUDA
·Multi-GPU syncing with cooperatives
Driver
Task B
groups requires:
Stream2
·Devices with the exact same compute
capability.
· Compute capability of 6 or higher.
·Executing the same kernel across all devices.
````

## slide_0610

PDF 第 305 页下半页 · `resources/lecture/slides/slide_0610.png`

````text
Multi-GPU Syncing patterns with Cooperative
Groups
·To enable the use of Cooperative Groups we
need to include the file
cooperative_groups.h and use the
namespace cooperative_groups.
·The kernels needs to be compiled using
Task A
Stream 1
CUDA
separate compilation and then linked with
Driver
the -rdc=true flag.
Task B
Stream2
·You also need to ensure that MPs is
disabled and
CU_DEVICE_ATTRIBUTE_COOPERATIVE_MULTI_DEVICE_LAUNCH iS
set in the device properties using
cuDeviceGetAttribute the APl function.
````

## slide_0611

PDF 第 306 页上半页 · `resources/lecture/slides/slide_0611.png`

````text
Multi-GPU Syncing patterns with Cooperative
Groups
typedef struct CUDA_LAUNCH_PARAMS_st {
cufunction function;
//Kerneltolaunch.
Launching a kernel with Multi-
unsigned int gridDimX;
// Grid dimensions.
GPU syncing and Cooperative
unsigned int gridDimY;
Groups requires using the API
unsigned int gridDimZ;
function:
unsigned int blockDimX; // Block dimensions.
·cudaLaunchCooperativeKernelMulti
Device:
unsigned int blockDimY;
·The first parameter is an array
unsigned int blockDimZ;
OfCUDA_LAUNCH_PARAMS,
unsigned int sharedMemBytes; // Shared memory
where exceptfor kernel params
size.
and the stream, all other fields
CUstream hStream;
//Streamtoperform
needs be the same.
thework
·The number of devices to use.
void **kernelParams;
// Kernel parameters
}CUDA_LAUNCH_PARAMS;
````

## slide_0612

PDF 第 306 页下半页 · `resources/lecture/slides/slide_0612.png`

````text
Multi-GPU Syncing patterns with Cooperative
Groups
#include <cooperative_groups.h>
using namespace cooperative_groups;
void __global__ kernel(...) {
Task A
Stream 1
CUDA
I/ Work
Driver
Task B
multi_grid_group multi_grid =
Stream2
this_multi_grid();
multi_grid.sync();
GPUO
I/ Work
CUDA
More
Driver
Work
GPU1
Work
cudaLaunchCooperativeKernelMultiDevice
(...);
````

## slide_0613

PDF 第 307 页上半页 · `resources/lecture/slides/slide_0613.png`

````text
讲授内容
>Related Programming Models: OpenCL
>Related Programming Models: OpenACC
>Multi-GPU: OpenMP
>Related Programming Models: MPI
>教材总结
>23年期中考试讲解
````

## slide_0614

PDF 第 307 页下半页 · `resources/lecture/slides/slide_0614.png`

````text
讲授内容：Related Programming Models:
MPI
Warps and SIMD Hardware
 Performance Impact of Control Divergence
Overlapping Computation with Communication
````

## slide_0615

PDF 第 308 页上半页 · `resources/lecture/slides/slide_0615.png`

````text
Frontera - Installed at TAcC 9/2019
CloudVDI&
USER
Data Access
ACCESS LAYER
Login Nodes
Data Mover Nodes
Gateway & API Nodes
COMMERCIAL
CLOUDSTORAGE
ROUTER NODES
HIGHSPEED
INTERCONNECT
INFINIBAND
RANCH
ARCHIVALSYSTEM
COMPUTE SYSTEMS
Fast Scratch
NVMeFlesystem
4PB1.5TB/sec
Liquid Submerged Subsystem
4PF Single Precision
Scratch/Work
Disk Filesystem
Primary Compute
50PB300GB/sec
Other TACC
38.7PF Double Precision
8,008Xeon Nodes
Longhom Subsystem
Recources
3.5PF Double Precision
7PF Single Precision
IBMPOWER9-hosted syste
with 448 NVIDIA V100 GPUs
````

## slide_0616

PDF 第 308 页下半页 · `resources/lecture/slides/slide_0616.png`

````text
MPl - Programming and Execution Model
Node
Node
Node
Node
Many processes distributed in a cluster
Each process computes part of the output
Processes communicate with each other
Processes can synchronize
````

## slide_0617

PDF 第 309 页上半页 · `resources/lecture/slides/slide_0617.png`

````text
MPl lnitialization, lnfo and Sync
int MPI_Init(int *argc, char ***argv)
Initialize MPl
MPI_COMM_WORLD
MPl group with all allocated nodes
int MPI_Comm_rank (MPI_Comm comm, int *rank)
Rank of the calling process in group of comm
int MPI_Comm_size (MPI_Comm comm, int *size)
Number of processes in the group of comm
````

## slide_0618

PDF 第 309 页下半页 · `resources/lecture/slides/slide_0618.png`

````text
Vector Addition: Main Process
int main(int argc, char *argv[]) {
int pid=-1, np=-1;
MPI_Init(&argc, &argv);
MPI_Comm_rank(MPI_COMM_WORLD, &pid);
MPI_Comm_size(MPI_COMM_WORLD, &np);
if(np<3) {
if(O == pid) printf("Need 3 or more processes.\n");
MPI_Abort( MPI_COMM_WORLD, 1); return 1;
````

## slide_0619

PDF 第 310 页上半页 · `resources/lecture/slides/slide_0619.png`

````text
Vector Addition: Main Process
if(pid<np -1)
compute_node(vector_size / (np -1));
else
data_server(vector_size);
MPI_FinalizeO;
return O;
````

## slide_0620

PDF 第 310 页下半页 · `resources/lecture/slides/slide_0620.png`

````text
MPl Sending Data
int MPI_Send(void *buf, int count, MPI_Datatype
datatype, int dest, int tag, MPI_Comm comm)
Buf: Initial address of send buffer (choice)
Count: Number of elements in send buffer (nonnegative integer)
Datatype: Datatype of each send buffer element (handle)
Dest: Rank of destination (integer)
Tag: Message tag (integer)
Comm: Communicator (handle)
````

## slide_0621

PDF 第 311 页上半页 · `resources/lecture/slides/slide_0621.png`

````text
MPI Ser
Node
Node
Node
Node
int MPI_Send(void *buf, int count, MPI_Datatype
datatype, int dest, int tag, MPI_Comm comm)
Buf: Initial address of send buffer (choice)
Count: Number of elements in send buffer (nonnegative integer)
Datatype: Datatype of each send buffer element (handle)
Dest: Rank of destination (integer)
Tag: Message tag (integer)
Comm: Communicator (handle)
````

## slide_0622

PDF 第 311 页下半页 · `resources/lecture/slides/slide_0622.png`

````text
MPl Receiving Data
int MPI_Recv(void *buf, int count, MPI_Datatype
datatype, int source, int tag, MPI_Comm comm,
MPI_Status *status)
Buf: Initial address of receive buffer (choice)
Count: Maximum number of elements in receive buffer (integer)
Datatype:
Datatype of each receive buffer element (handle)
Source: Rank of source (integer)
Tag: Message tag (integer)
Comm: Communicator(handle)
Status: Status object (Status)
````

## slide_0623

PDF 第 312 页上半页 · `resources/lecture/slides/slide_0623.png`

````text
MPI Reo
Node
Node
Node
Node
int MPI_Recv(void *buf, int count, MPI_Datatype datatype,
int source, int tag, MPI_Comm comm, MPI_Status *status)
Buf: Initial address of receive buffer (choice)
Count: Maximum number of elements in receive buffer (integer)
Datatype: Datatype of each receive buffer element (handle)
Source: Rank of source (integer)
Tag: Message tag (integer)
Comm: Communicator (handle)
Status: Status object (Status)
````

## slide_0624

PDF 第 312 页下半页 · `resources/lecture/slides/slide_0624.png`

````text
Vector Addition: Server Process (l)
void data_server(unsigned int vector_size) {
int np, num_nodes = np - 1， first_node = 0, last_node = np - 2;
unsigned int num_bytes
s= vector_size * sizeof(float);
float *input_a = 0，*input_b = 0，*output = 0;
/* Set MPI Communication Size */
MPI_Comm_Size(MPI_COMM_WORLD, &np);
/* Allocate input data */
input_a = (float *)malloc(num_bytes);
input_b = (float *)malloc(num_bytes);
output = (float *)malloc(num_bytes);
}(TINN == ndno Il TTNN == q nduT II TINN ==  nduT)
printf("Server couldn't allocate memory\n");
MPI_Abort（ MPI_COMM_WORLD，1）;
}
/* Initialize input data */
random_data(input_a, vector_size ， 1, 10) ;
random_data(input_b, vector_size ， 1, 10);
````

## slide_0625

PDF 第 313 页上半页 · `resources/lecture/slides/slide_0625.png`

````text
Vector Addition: Server Process (ll
/* Send data to compute nodes */
float *ptr_a = input_a;
float *ptr_b = input_b;
for(int process = 1; process < last_node; process++) {
MPI_Send(ptr_a, vector_size / num_nodes, MPI_FLOAT,
prOCeSS, DATA_DISTRIBUTE, MPI_COMM_WORLD);
ptr_a += vector_size / num_nodes;
MPI_Send(ptr_b, vector_size / num_nodes, MPI_FLOAT,
prOCeSS, DATA_DISTRIBUTE, MPI_COMM _WORLD);
ptr_b += vector_size / num_nodes;
/* Wait for nodes to compute */
MPI_Barrier(MPI_COMM _WORLD);
````

## slide_0626

PDF 第 313 页下半页 · `resources/lecture/slides/slide_0626.png`

````text
Vector Addition: Server Process
()
/* Wait for previous communications */
MPI_Barrier(MPI_COMM_WORLD);
/* Collect output data */
MPI_Status status;
for(int process = 0; process < num_nodes;
process++) {
MPI_Recv(output + process * num_points /
num_nodes,
num_points / num_comp_nodes, MPI_REAL, process,
DATA_COLLECT，MPI_COMM_WORLD，&StatuS ）;
/* Storeoutput data*/
store_output(output，dimx, dimy， dimz);
/* Release resources */
free(input_a);
free(input_b);
free(output);
````

## slide_0627

PDF 第 314 页上半页 · `resources/lecture/slides/slide_0627.png`

````text
Vector Addition: Compute Process (l)
void compute_node(unsigned int vector_size）{
intnp;
unsigned int num_bytes = vector_size * sizeof(float);
float *input_a，*input_b,*output;
MPI_Status status;
MPI_Comm_size(MPI_COMM_WORLD, &np);
int server_process = np - 1;
/* Alloc host memory */
input_a = (float *)malloc(num_bytes);
input_b=
：(float *)malloc(num_bytes）;
output = (float *)malloc(num_bytes);
/* Get the input data from server process */
MPI_Recv(input_a, vector_size,MPI_FLoAT， server_process,
DATA_DISTRIBUTE，MPI_COMM_WORLD，&StatuS）;
MPI_Recv(input_b, vector_size, MPI_FLoAT, server_process,
DATA_DISTRIBUTE,MPI_COMM_WORLD， &StatuS);
````

## slide_0628

PDF 第 314 页下半页 · `resources/lecture/slides/slide_0628.png`

````text
MPl Barriers
-int MPl_Barrier (MPl_Comm comm)
-Comm: Communicator (handle)
-Blocks the caller until all group
members have called it; the call
returns at any process only after all
group members have entered the call.
````

## slide_0629

PDF 第 315 页上半页 · `resources/lecture/slides/slide_0629.png`

````text
MPl Barriers
-Wait until all other processes
Example Code
in the MPl group reach the
same barrier
Do_stuff();
- All processes are executing Do_Stuff()
MPI_Barrier();
- Some processes reach the barrier
and the wait in the barrier
Do_more_stuff();
until all reach the barrier
Node
Node
Node
Node
````

## slide_0630

PDF 第 315 页下半页 · `resources/lecture/slides/slide_0630.png`

````text
Vector Addition: Compute Process (ll)
/* Compute the partial vector addition */
for(int i = O; i < vector_size; ++i）{
output[i] = input_a[i] + input_b[i];
/* Report to barrier after computation is done*/
MPI_Barrier(MPI_COMM_WORLD) ;
/* Send the output */
MPI_Send(output, vector_size, MPI_FLOAT,
Server_proceSS, DATA_COLLECT, MPI_COMM_WORLD);
/* Release memory */
free(input_a);
free(input_b);
free(output) ;
````

## slide_0631

PDF 第 316 页上半页 · `resources/lecture/slides/slide_0631.png`

````text
讲授内容：Related Programming Models:
MPI
Warps and SIMD Hardware
Performance Impact of Control Divergence
Overlapping Computation with Communication
````

## slide_0632

PDF 第 316 页下半页 · `resources/lecture/slides/slide_0632.png`

````text
A Typical Wave Propagation Application
Do T = 0, Tmax
Insert Source
(e.g.acousticwave)
Stencil Computation to
computeLaplacian
Time Integration
Absorbing Boundary
Conditions
T == Tmax
````

## slide_0633

PDF 第 317 页上半页 · `resources/lecture/slides/slide_0633.png`

````text
Review of Stencil Computations
Example: wave propagation modeling
²U-
1 aU
=0
Boundary
v2at
Conditions
Approximate Laplacian using
finite differences
Laplacian
and Time
Integration.
````

## slide_0634

PDF 第 317 页下半页 · `resources/lecture/slides/slide_0634.png`

````text
Wave Propagation: Kernel Code
/* Coefficients used to calculate the laplacian */
constant
float coeff[5];
global
void wave_propagation(float *next, float *in,
float *prev, float *velocity, dim3 dim)
unsigned x = threadIdx.x + blockIdx.x * blockDim.x;
unsigned y = threadIdx.y + blockIdx.y * blockDim.y;
unsigned z = threadIdx.z + blockIdx.z * blockDim.z;
/* Point index in the input and output matrixes */
unsigned n = x + y * dim.z + z * dim.x * dim.y;
/* Only compute for points within the matrixes */
if(x<dim.x&&y<dim.y&&z<dim.z）{
/* Calculate the contribution of each point to the laplacian */
float laplacian = coeff[0] + in[n];
````

## slide_0635

PDF 第 318 页上半页 · `resources/lecture/slides/slide_0635.png`

````text
Wave Propagation: Kernel Code
for(inti=1；i< 5;++i）{
laplacian += coeff[i] *
(in[n-i]+/*Left*/
in[n + i]+/* Right */
in[n-i*dim.x] +/*Top */
in[n + I *dim.x]+/* Bottom
in[n - i * dim.x * dim.y] + /*
Behind */
in[n + i * dim.x * dim.y]);
/*
Front */
/* Time integration */
next[n] = velocity[n] * laplacian + 2 * in[n]
- prev[n];
}
````

## slide_0636

PDF 第 318 页下半页 · `resources/lecture/slides/slide_0636.png`

````text
Stencil Domain Decomposition
-Volumes are split into tiles (along the Z-
axis)
-3D-Stencil introduces data dependencies
D2
D4
D1
D3
````

## slide_0637

PDF 第 319 页上半页 · `resources/lecture/slides/slide_0637.png`

````text
Wave Propagation: Main Process
int main(int argc,char *argv[]）{
int pad = 0， dimx = 480+pad, dimy = 480， dimz = 400， nreps = 100;
int pid=-1， np=-1;
MPI_Init(&argc，&argv);
MPI_Comm_rank(MPI_COMM_WORLD, &pid);
MPI_Comm_Size(MPI_COMM_WORLD，&np）;
if(np< 3）{
if(0 == pid) printf("Nedded 3 or more processes.\n");
MPI_Abort（ MPI_COMM_WORLD，1）; return 1;
if(pid < np - 1)
compute_node(dimx，dimy，dimz / (np - 1)， nreps);
else
data_server（ dimx,dimy,dimz， nreps）;
MPI_Finalize();
return 0;
````

## slide_0638

PDF 第 319 页下半页 · `resources/lecture/slides/slide_0638.png`

````text
Stencil Code: Server Process (l)
void data_server(int dimx, int dimy, int dimz，int nreps)
int np， num_comp_nodes = np - 1， first_node = 0,
last_node = np- 2;
unsigned int num_points = dimx * dimy * dimz;
unsigned int num_bytes
= num_points * sizeof(float);
float *input=0，*output = NULL，*velocity = NULL;
/* Set MPI Communication Size */
MPI_Comm_Size(MPI_COMM_WORLD,&np）;
/* Allocate input data */
input = (float *)malloc(num bytes);
output = (float *)malloc(num_bytes);
velocity = (float *)malloc(num_bytes);
if(input == NULL 丨l output == NULL 丨l velocity == NULL)
printf("Server couldn't allocate memory\n");
MPI_Abort（MPI_COMM_WORLD，1）;
/* Initialize input data and velocity */
random_data(input，dimx，dimy ,dimz ，1，10);
random_data(velocity，dimx，dimy ,dimz ，1，10);
````

## slide_0639

PDF 第 320 页上半页 · `resources/lecture/slides/slide_0639.png`

````text
Stencil Code: Server Process (ll)
/* Calculate number of shared points */
int edge_num_points = dimx * dimy * (dimz / num_comp_nodes + 4);
int int_num_points = dimx * dimy *
(dimz / num_comp_nodes + 8);
float *input_send_address = input;
/*Sendinput datatothe first compute node*/
MPI_Send(send_address, edge_num_points, MPI_REAL, first_node,
DATA_DISTRIBUTE，MPI_COMM_WORLD）;
send_address += dimx * dimy * (dimz / num_comp_nodes - 4);
/* Send input data to "internal"compute nodes */
for(int process = 1; process < last_node; process++) {
MPI_Send(send_address, int_num_points, MPI_FLOAT, process,
DATA_DISTRIBUTE，MPI_COMM_WORLD）;
send_address += dimx * dimy *(dimz / num_comp_nodes);
/* Send input data to the last compute node */
MPI_Send(send_address, edge_num_points, MPI_REAL, last_node,
DATA_DISTRIBUTE，MPI_COMM_WORLD);
````

## slide_0640

PDF 第 320 页下半页 · `resources/lecture/slides/slide_0640.png`

````text
Stencil Code: Server Process (ll)
float *velocity_send_address = velocity;
/* Send velocity data to compute nodes */
for(int process = 0; process < last_node + 1; process++）{
MPI_Send(send_address, edge_num_points, MPI_FLoAT, process,
DATA_DISTRIBUTE，MPI_COMM_WORLD）;
send_address += dimx * dimy * (dimz / num_comp_nodes);
/* Wait for nodes to compute */
MPI_Barrier(MPI_COMM_WORLD);
/* Collect output data */
MPI_Status status;
for(int process = 0; process < num_comp_nodes; process++)
MPI_Recv(output + process * num_points / num_comp_nodes,
num_points / num_comp_nodes, MPI_FLOAT, process,
DATA_COLLECT，MPI_COMM_WORLD，&StatuS）;
````

## slide_0641

PDF 第 321 页上半页 · `resources/lecture/slides/slide_0641.png`

````text
Stencil Code: Server Process (lll)
/* Store output data */
store output(output, dimx,
dimy， dimz）;
/* Release resources */
free(input) ;
free(velocity) ;
free(output) ;
````

## slide_0642

PDF 第 321 页下半页 · `resources/lecture/slides/slide_0642.png`

````text
Stencil Code: Compute Process (l)
void compute_node_stencil(int dimx，int dimy，int dimz，int nreps ）{
int np， pid;
MPI_Comm_rank(MPI_COMM_WORLD，&pid);
MPI_Comm_Size(MPI_COMM_WORLD，&np）;
unsigned int num_points
= dimx * dimy *(dimz + 8);
unsigned int num_bytes
= num_points * sizeof(float);
unsigned int num_ghost_points = 4 * dimx * dimy;
int left_ghost_offset
=0;
int right_ghost_offset
=dimx*dimy*（4+dimz）;
float *input = NULL，*output = NULL，*preV = NULL，*v = NULL;
/* Allocate device memoryfor input and output data*/
gmacMalloc((void **)&input， num_bytes);
gmacMalloc((void **)&output, num_bytes);
gmacMalloc((void **)&prev, num_bytes);
gmacMalloc((void **)&v, num_bytes) ;
````

## slide_0643

PDF 第 322 页上半页 · `resources/lecture/slides/slide_0643.png`

````text
Stencil Code: Compute Process (ll)
MPI_Status status;
:( - ) ( ) =
int right_neighbor = (pid < np - 2) ?(pid + 1）:MPI_PROC_NULL;
int server_process = np - 1;
/* Get the input data from server process */
:(ptd == 0) ￥ squtod sou6unu + 4ndu = ssappe Aox eo[J
MPI_Recv(rcv_address, num_points, MPI_FLoAT, server_procesS,
DATA_DISTRIBUTE，MPI_COMM_WORLD，&StatuS）;
/* Get the velocity data from server process */
rcv_address = h_v + num_ghost_points * (o == pid);
MPI_Recv(rcv_address, num_points, MPI_FLoAT, server_procesS,
DATA_DISTRIBUTE，MPI_COMM_WORLD， &StatuS ）;
````

## slide_0644

PDF 第 322 页下半页 · `resources/lecture/slides/slide_0644.png`

````text
讲授内容：Related Programming Models:
MPI
Warps and SIMD Hardware
Performance Impact of Control Divergence
Overlapping Computation with Communication
````

## slide_0645

PDF 第 323 页上半页 · `resources/lecture/slides/slide_0645.png`

````text
Stencil Domain Decomposition
-Volumes are split into tiles (along the Z-
axis)
-3D-Stencil introduces data dependencies
D2
D4
D1
D3
````

## slide_0646

PDF 第 323 页下半页 · `resources/lecture/slides/slide_0646.png`

````text
CUDA and MPl Communication
- Source MPl process:
cudaMemcpy(tmp,src, cudaMemcpyDeviceToHost)
- MPI_Send()
- Destination MPl process:
- MPI_Recv()
cudaMemcpy(dst, src, cudaMemcpyDeviceToDevice)
MPi Process
Device
N
Memory
GPUO
MPI Process
Device
N+1
Memory
GPU 1
````

## slide_0647

PDF 第 324 页上半页 · `resources/lecture/slides/slide_0647.png`

````text
Data Server Process Code (l)
void data_server(int dimx，int dimy，int dimz，int nreps){
int np,
/* Set MPI Communication Size */
MPI_Comm_Size(MPI_COMM_WORLD，&np）;
num_comp_nodes = np -1，first_node = 0，last_node = np - 2;
unsigned int num_points = dimx * dimy * dimz;
unsigned int num_bytes= num_points * sizeof(float);
float *input=0，*output=0;
/* Allocate input data */
input = (float *)malloc(num_bytes);
output = (float *)malloc(num_bytes);
if(input == NULLIloutput == NULL）{
printf("server couldn't allocate memory\n");
MPI_Abort（MPI_COMM_WORLD，1）;
/* Initialize input data */
random_data(input，dimx，dimy ,dimz ，1，10);
/* Calculate number of shared points */
int edge_num_points = dimx * dimy * (dimz / num_comp_nodes + 4);
int int_num_points
= dimx * dimy *(dimz / num_comp_nodes + 8);
float *send_address = input;
````

## slide_0648

PDF 第 324 页下半页 · `resources/lecture/slides/slide_0648.png`

````text
Data Server Process Code (ll)
/* Send data to the first compute node */
MPI_Send(send_address, edge_num_points, MPI_FLOAT, first_node,
0，MPI_COMM_WORLD）;
( - sapou duoo unu / zutp） ￥ Xutp ￥ xutp =+ ssaippe pues
/* Send data to "internal" compute nodes */
for(int process = 1; process < last_node; process++) {
MPI_Send(send_address, int_num_points, MPI_FLOAT, process,
0，MPI_COMM_WORLD);
send_address += dimx * dimy * (dimz / num_comp_nodes);
/* Send data to the last compute node */
MPI_Send(send_address, edge_num_points, MPI_FLOAT, last_node,
O，MPI_COMM_WORLD）;
````

## slide_0649

PDF 第 325 页上半页 · `resources/lecture/slides/slide_0649.png`

````text
Compute Process Code (l).
void compute_node_stencil(int dimx，int dimy，int dimz，int nreps ）{
int np, pid;
MPI_Comm_rank(MPI_COMM_WORLD, &pid);
MPI_Comm_size(MPI_COMM_WORLD， &np）;
int server_process = np - 1;
unsigned int num_points
= dimx * dimy *(dimz + 8）;
unsigned int num_bytes
= num_points * sizeof(float);
unsigned int num_halo_points = 4 * dimx * dimy;
/* Alloc host memory */
float *h_input= (float *)malloc(num_bytes);
/* Alloca device memory for input and output data */
float *d_input = NULL;
cudaMalloc((void **)&d_input，num_bytes）;
(td == o) ￥ sutod oteu unu + ndut u = ssxppe aox eo
MPI_Recv(rcv_address, num_points, MPI_FLoAT, server_process,
MPI_ANY_TAG, MPI_COMM_WORLD， &StatuS ）;
cudaMemcpy(d_input, h_input, num_bytes, cudaMemcpyHostToDevice);
````

## slide_0650

PDF 第 325 页下半页 · `resources/lecture/slides/slide_0650.png`

````text
Stencil Code: Kernel Launch
void launch kernel(float *next，float *in， float
*prev, float *velocity,
int dimx，int dimy，int dimz)
dim3 Gd，Bd，Vd;
Vd.x = dimx; Vd.y = dimy; Vd.z = dimz;
Bd.x = BLOCK_DIM_X; Bd.y = BLOCK_DIM_Y; Bd.z =
BLOCK_DIM_Z;
Gd.x =
(dimx + Bd.x - 1）/ Bd.x;
Gd.y = (dimy + Bd.y - 1) / Bd.y;
Gd.z =(dimz + Bd.z - 1） ／ Bd.z;
wave_propagation<<<Gd, Bd>>>(next, in, prev,
velocity, vd) ;
````

## slide_0651

PDF 第 326 页上半页 · `resources/lecture/slides/slide_0651.png`

````text
MPl Sending and Receiving Data
- int MPl_Sendrecv(void *sendbuf, int sendcount, MPl_Datatype
sendtype, int dest, int sendtag, void *recvbuf, int recvcount,
MPl_Datatype recvtype, int source, int recvtag, MPl_Comm
comm, MPl_Status *status)
-Sendbuf:lnitial address of send buffer (choice)
-Sendcount:Number of elements in send buffer (integer)
-Sendtype: Type of elements in send buffer (handle)
-Dest:Rank of destination (integer)
Sendtag:Send tag (integer)
-Recvcount:Number ofelements in receive buffer (integer)
-Recvtype:Type ofelements inreceive buffer(handle)
-Source:Rank of source (integer)
Recvtag:Receive tag(integer)
-Comm:Communicator (handle)
Recvbuf:Initial address ofreceive buffer(choice)
Status:Statusobject(Status).Thisrefers to the receive operation.
````

## slide_0652

PDF 第 326 页下半页 · `resources/lecture/slides/slide_0652.png`

````text
Compute Process Code (ll)
float *h_output = NULL，*d_output = NULL，*d_vsq = NULL;
float *h_output = (float *)malloc(num_bytes);
cudaMalloc((void **)&d_output， num_bytes ）;
float *h_left_boundary = NULL，*h_right_boundary =NULL;
float *h_left_halo = NULL，*h_right_halo = NULL;
/* Alloc host memory for halo data */
cudaHostAlloc((void **)&h_left_boundary, num_halo_bytes, cudaHostAllocDefault);
cudaHostAlloc((void **)&h_right_boundary,num_halo_bytes, cudaHostAllocDefault);
cudaHostAlloc((void **)&h_left_halo,
num_halo_bytes, cudaHostAllocDefault);
cudaHostAlloc((void **)&h_right_halo,
num_halo_bytes， cudaHostAllocDefault);
/* Create streams used for stencil computation */
cudaStream_t stream0, streaml;
cudaStreamCreate(&streamo);
cudaStreamCreate(&streaml);
````

## slide_0653

PDF 第 327 页上半页 · `resources/lecture/slides/slide_0653.png`

````text
Device Memory Offsets Used for
Data Exchange with Neighbors
Left halo offset right halo offset
left stage 1 offset
right stage 1 offset
````

## slide_0654

PDF 第 327 页下半页 · `resources/lecture/slides/slide_0654.png`

````text
Compute Process Code (lll)
MPI_Status status;
int left_neighbor = (pid > 0)
？(pid-1）：MPI_PROC_NULL;
  :( + )  ( - du > ) = o
/* Upload stencil cofficients */
upload_coefficients(coeff， 5);
int left_halo_offset
=0;
int right_halo_offset
=dimx *dimy*（4 +dimz）;
int left_stagel_offset = 0;
int right_stagel_offset = dimx *dimy *(dimz- 4);
int stage2_offset
= num_halo_points;
MPI_Barrier（ MPI_COMM_WORLD ）;
for(int i=0;i< nreps;i++）{
launch_kernel(d_output + left_stagel_offset,
d_input + left_stagel_offset，dimx，dimy，12，stream0);
launch_kernel(d_output + right_stagel_offset,
d_input + right_stagel_offset，dimx,dimy，12，stream0);
/* Compute the remaining points */
launch_kernel(d_output + stage2_offset，d_input + stage2_offset,
dimx，dimy，dimz，streaml);
````

## slide_0655

PDF 第 328 页上半页 · `resources/lecture/slides/slide_0655.png`

````text
Compute Process Code (Iv)
/* Copy the data needed by other nodes to the
host */
cudaMemcpyAsync(h left boundary, d output +
num halo_points,
num_halo_bytes, cudaMemcpyDeviceToHost,
streamo );
cudaMemcpyAsync (h_right_boundary,
d_output + right_stagel_offset +
num_halo_points,
num_halo_ bytes, cudaMemcpyDeviceToHost,
stream0 );
cudaStreamSynchronize(stream0) ;
````

## slide_0656

PDF 第 328 页下半页 · `resources/lecture/slides/slide_0656.png`

````text
Syntax for MPl_Sendrecv()
- int MPl_Sendrecv(void *sendbuf, int sendcount, MPl_Datatype
sendtype, int dest, int sendtag, void *recvbuf, int recvcount,
MPl_Datatype recvtype, int source, int recvtag, MPl_Comm comm,
-Sendbuf:Initial address of send buffer(choice)
-Sendcount:Number ofelementsin send buffer(integer)
-Sendtype:Type ofelementsinsend buffer(handle)
Dest:Rankof destination (integer)
-Sendtag:Send tag (integer)
-Recvcount:Number of elements in receive buffer (integer)
Recvtype:Typeofelementsinreceivebuffer(handle)
-Source: Rank of source (integer)
Recvtag:Receive tag(integer)
-Comm: Communicator (handle)
-Recvbuf:Initial address ofreceive buffer(choice)
-Status: Status object (Status). This refers to the receive operation.
````

## slide_0657

PDF 第 329 页上半页 · `resources/lecture/slides/slide_0657.png`

````text
Compute Process Code (V)
/* Send data to left， get data from right */
MPI_Sendrecv(h_left_boundary, num_halo_points, MPI_FLoAT,
left_neighbor, i, h_right_halo,
num_halo_points, MPI_FLOAT, right_neighbor, i,
MPI_COMM_WORLD，&statuS ）;
/* Send data to right, get data from left */
MPI_Sendrecv(h_right_boundary, num_halo_points, MPI_FLOAT,
right_neighbor, i，h_left_halo,
num_halo_points, MPI_FLOAT, left_neighbor,i,
MPI_COMM_WORLD， &StatuS ）;
cudaMemcpyAsync(d_output+left_halo_offset, h_left_halo,
num_halo_bytes, cudaMemcpyHostToDevice, stream0) ;
cudaMemcpyAsync(d_output+right_ghost_offset, h_right_ghost,
num_halo_bytes, cudaMemcpyHostToDevice, stream0 ）;
cudaDeviceSynchronize() ;
float *temp = d_output;
d_output = d_input; d_input = temp;
````

## slide_0658

PDF 第 329 页下半页 · `resources/lecture/slides/slide_0658.png`

````text
Compute Process Code (Vl)
/* Wait for previous communications */
MPI_Barrier(MPI_COMM_WORLD);
float *temp = d_output;
d_output = d_input;
d_input = temp;
/* Send the output，skipping halo points */
cudaMemcpy(h_output, d_output, num_bytes,
cudaMemcpyDeviceToHost) ;
float *send_address = h_output + num_ghost_points;
MPI_Send(send_addresS，dimx * dimy * dimz，MPI_REAL,
Server_procesS, DATA_COLLECT, MPI_COMM_WORLD);
MPI_Barrier(MPI_COMM_WORLD) ;
/* Release resources */
free(h_input);free(h_output);
cudaFreeHost(h_left_ghost_own) ; cudaFreeHost(h_right_ghost_own) ;
cudaFreeHost(h_left_ghost); cudaFreeHost(h_right_ghost);
cudaFree（ d_input ）; cudaFree（ d_output ）;
````

## slide_0659

PDF 第 330 页上半页 · `resources/lecture/slides/slide_0659.png`

````text
Data Server Code (lll)
/* Wait for nodes to compute */
MPI_Barrier(MPI_COMM_WORLD);
/* Collect output data */
MPI_Status status;
for(int process = O; process < num_comp_nodes; process++)
MPI_Recv(output + process * num_points / num_comp_nodes,
num _points / num_comp_nodes, MPI_REAL, process,
DATA_COLLECT，MPI_COMM_WORLD，&StatuS ）;
/* Store output data */
store_output(output，dimx，dimy，dimz）;
/* Release resources */
free(input);
free(output) ;
````

## slide_0660

PDF 第 330 页下半页 · `resources/lecture/slides/slide_0660.png`

````text
More on MPl Message Types
-Point-to-point communication
-Send and Receive
-Collective communication
-Barrier
-Broadcast
-Reduce
-Gather and Scatter
````

## slide_0661

PDF 第 331 页上半页 · `resources/lecture/slides/slide_0661.png`

````text
讲授内容
>Related Programming Models: OpenCL
>Related Programming Models: OpenACC
>Multi-GPU: OpenMP
>Related Programming Models: MPI
>教材总结
>23年期中考试讲解
````

## slide_0662

PDF 第 331 页下半页 · `resources/lecture/slides/slide_0662.png`

````text
参考书：CUDA编程
大规模并行处理器程序设计
ProgrammingMassively
大规模并行处理器
ProgrammingMassively
Programming Massively
Parallel Processors
Parallel Processors
Parallel Processors
编程实战
Massively
D
M
M<
M
OMMLAAM
M<
2010
2012
2017
2022
VThird Edition:
https://www.sciencedirect.com/book/9780128119860/programming
-massively-parallel-processors
David B. Kirk, Wen-mei W. Hwu, Prog
````

## slide_0663

PDF 第 332 页上半页 · `resources/lecture/slides/slide_0663.png`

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

## slide_0664

PDF 第 332 页下半页 · `resources/lecture/slides/slide_0664.png`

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

## slide_0665

PDF 第 333 页上半页 · `resources/lecture/slides/slide_0665.png`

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

## slide_0666

PDF 第 333 页下半页 · `resources/lecture/slides/slide_0666.png`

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

## slide_0667

PDF 第 334 页上半页 · `resources/lecture/slides/slide_0667.png`

````text
讲授内容
>Related Programming Models: OpenCL
>Related Programming Models: OpenACC
>Multi-GPU: OpenMP
>Related Programming Models: MPI
>教材总结
>23年期中考试讲解
````

## slide_0668

PDF 第 334 页下半页 · `resources/lecture/slides/slide_0668.png`

````text
DOANDS
````
