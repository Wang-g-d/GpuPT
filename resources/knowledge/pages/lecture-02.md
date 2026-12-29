# 第二课 · GPU架构简介

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0033

PDF 第 17 页上半页 · `resources/lecture/slides/slide_0033.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第二课：GPU架构简介
赵地
中科院计算所
2026年秋季学期
````

## slide_0034

PDF 第 17 页下半页 · `resources/lecture/slides/slide_0034.png`

````text
讲授内容
>GPU架构综述
>编程模型
>SMIT核
>存储系统
》最新研究
````

## slide_0035

PDF 第 18 页上半页 · `resources/lecture/slides/slide_0035.png`

````text
参考书：GPU架构
mthesisLectures
Tor M.Aamodt-Wilson Wai LunFung
Timothy G. Rogers
General-Purpose
Graphics Processor
Architectures
Springer
Vhttps:/link.springer.c0m/book/10.1007/978-3-031-01759-9
````

## slide_0036

PDF 第 18 页下半页 · `resources/lecture/slides/slide_0036.png`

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

## slide_0037

PDF 第 19 页上半页 · `resources/lecture/slides/slide_0037.png`

````text
GPU的发展史（英伟达GPU为例）
HighestAlComputeinaSingleGPU
BuildeachGPUtoreticlelimitasintra-GPUcommunicationprovides:
Highestcommunicationdensity
Lowest latency
Rubin GPU
Optimalenergyefficiency
Volta
Ampere
Hopper
Blackwell
815mm^2
>54billion transistors
826mm^2
814mm^2
>208billion transistors
1600mm^2
TSMC12nmFFN
TSMCN7
TSMC4N
TSMC4NP
slides from Nvidia
````

## slide_0038

PDF 第 19 页下半页 · `resources/lecture/slides/slide_0038.png`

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
Uniting Processorsof Extreme Performances
slides from Nvidia
````

## slide_0039

PDF 第 20 页上半页 · `resources/lecture/slides/slide_0039.png`

````text
GPU的发展史：英伟达Rubin
NVIDIAExtremeCo-DesignDeliveringX-FactorsEveryYear
FromChipstoRackstoAlFactories
Feynman
Rubin
口
2028
````

## slide_0040

PDF 第 20 页下半页 · `resources/lecture/slides/slide_0040.png`

````text
总体构架：从CUDA到GPU
Hardware:Tesla
Software:CUDA
Multiprocessor n
Multiprocessor2
Grid
Kernel
Block1
Block2
Blockn
Multiprocessor1
Instruction Unit
Block
Vectorregister file
GPU
VROVR1
VRi
memory
Scheduler
Inst.
Inst.
inst.
(global
SPS
SP
SP
SP
SFU
RO
R16
Warp1Warp2
Warpk
memory)
Shared
Vector registerfile
R1
R17
Memory
0
32
SP
SP
SP
SP
SFU
R15R31
Threads
````

## slide_0041

PDF 第 21 页上半页 · `resources/lecture/slides/slide_0041.png`

````text
总体构架：GPU架构（GPGPU-Sim）
单指令多线程（SIMT）
√SIMT核
GPU
√SIMT流水线
SIMT簇
SIMT簇
SIMT簇
(SIMT
SIMT核
SIMT核
SIMT核
SIMT核
SIMT核
SIMT核
Frontend)
√缓存
/片上网络
互联网络（InterconnectionNetwork）
↑
(Interconnection
Network)
访存
访存
访存
√时钟
√缓存与访存
GDDR3/GDDR5GDDR3/GDDR5
片外DRAM
GDDR3/GDDR5
````

## slide_0042

PDF 第 21 页下半页 · `resources/lecture/slides/slide_0042.png`

````text
Performance between Multicore and Multithreaded
Architectures
MC
MT
Region
Valley
Region
ormance
NumberofThreads
Figure1.3:An analyticalmodel-basedanalysisoftheperformancetradeoffbetweenmulticore
(MC) CPUarchitecturesandmultithreaded(MT)architecturessuch asGPUsshowsa“perfor
mancevalleymay occurif thenumberof threadsisinsufficient tocoveroff-chipmemory access
latency(based onFigure1fromGuzet al.[2009]).
````

## slide_0043

PDF 第 22 页上半页 · `resources/lecture/slides/slide_0043.png`

````text
Energy Consumption
Operation
Energy [pJ]
Relative Cost
32bitintADD
0.1
1
32bitfoatADD
0.9
9
32bit intMULT
3.1
31
32 bitfoatMULT
3.7
37
32bit32KBSRAM
5
50
32bitDRAM
640
6400
````

## slide_0044

PDF 第 22 页下半页 · `resources/lecture/slides/slide_0044.png`

````text
讲授内容
>GPU架构综述
>编程模型
>SMIT核
>存储系统
》最新研究
````

## slide_0045

PDF 第 23 页上半页 · `resources/lecture/slides/slide_0045.png`

````text
CUDACompiling
cicc
ptxas
CUDAC
NVVM
PTX
SASS
IR
CUDAC：NVIDIA推出的一种并行计算平台和编程模型，允许开发者使用
类C语言来编写程序，以利用GPU的大规模并行处理能力进行通用计算。
NVVMIR：NVIDIA基于LLVMIR设计的一种中间表示，专门用于表示
GPU计算内核，便于NVIDIA的GPU编译器进行优化和代码生成。
PTX：一种并行线程执行的虚拟指令集（也称为NVPTX），它作为编译过
程中的一个中间步骤，最终由驱动程序转换为特定GPU架构的机器代码
(SASS)。
SASS：NVIDIAGPU的实际硬件指令集，是PTX代码经过汇编后生成的二
进制机器码，直接在GPU流处理器上执行。
````

## slide_0046

PDF 第 23 页下半页 · `resources/lecture/slides/slide_0046.png`

````text
NVCC: Nvidia CUDA Compiler
·核心角色：NVCC是NVIDIACUDA的编译器驱动程序，其主要
作用是处理混合了主机（CPU）代码和设备（GPU）代码的
CUDA源文件（如.cu文件）。
·工作原理：通过分离代码，将设备代码编译成PTX中间代码或二
进制机器码（如CUBIN），同时调用系统的主机编译器（如gcc
或cl.exe）来编译主机代码。
·输出选项：NVCC可以根据编译选项生成不同类型的输出，包括
可直接运行的可执行文件、PTX汇编代码、对象文件或胖二进制
文件（FatBinary），后者可包含多种架构的代码以提升兼容性。
·运行依赖：编译生成的CUDA可执行文件需要依赖CUDA核心库
（如cuda）和CUDA运行时库（cudart）才能正常运行。
````

## slide_0047

PDF 第 24 页上半页 · `resources/lecture/slides/slide_0047.png`

````text
NVCC: Nvidia CUDA Compiler
·关键技术特性：采用分层编译模式，将设备代码编译成与GPU架
构无关的PTX中间代码，然后再转换为特定架构的二进制代码，
以平衡兼容性与性能。
·基于LLVM构建：从CUDA4.1版本开始，NVCC的底层优化器和
PTX代码生成器基于LLVM框架构建，以利用其模块化架构实现
更好的优化。
·编译流程特点：NVCC本身不直接完成所有编译工作，其主要角
色是分离代码，并调用主机编译器（如gcc）处理主机代码，调用
专用工具链（如cicc,ptxas）处理设备代码，最后协调链接。
·兼容性与灵活性：通过生成PTX代码和打包多架构二进制文件的
“fatbinary"机制，NVCC确保了编译出的程序能够在不同代际的
NVIDIAGPU上运行，实现了向前兼容。
````

## slide_0048

PDF 第 24 页下半页 · `resources/lecture/slides/slide_0048.png`

````text
PTX：并行线程执行
V并行线程执行（ParallelThreadeXecution，
PTX）是英伟达公司使用的指令集；
VPTX是伪汇编指令集：不在硬件上直接执行：
ptxas是NVIDIA发布的汇编器，将PTX汇编
成在硬件运行的指令（SASS）；
/每一代硬件都支持不同版本的SASS，PTX在
编译时被编译成多个版本的SASS，对应不同
版本的硬件。
````

## slide_0049

PDF 第 25 页上半页 · `resources/lecture/slides/slide_0049.png` · [查看配图](../../study/figures/slide_0049.png)

````text
PTX：并行线程执行
CUDA应用程序启动
VPTX代码仍然嵌入到二进制文
运行时系统检测当前GPU
件中，以支持未来的硬件；
/在运行时，运行时系统根据可
当前GPU是否有
预编译的SASS?
用硬件选择合适版本的SASS运
行；
/如果没有，运行时系统（the
调用JIT编译器
将嵌入的PTX编译为
直接加载并执行
适用于当前GPU的SASS
高度优化的SASS代码
runtime system）会调用嵌入式
PTX上的即时 (just-in-time，JIT)
执行新编译的SASS代码
程序正常运行
编译器，将PTX代码编译为与
可用硬件相对应的SASS。
将新编译的SASS缓存
以备下次使用
````

## slide_0050

PDF 第 25 页下半页 · `resources/lecture/slides/slide_0050.png`

````text
SASS
√底层机器码：SASS是NVIDIAGPU直接执行的底层机器码指令集，与
具体的流式多处理器（SM）硬件架构紧密对应。
√官方有限的工具与文档：NVIDIA提供了闭源编译器nvcc和反汇编工具
cuobjdump，可将二进制代码转换为SASS汇编，但并未提供官方的
SASS汇编器将汇编代码翻译回二进制。同时，官方对SASS的文档支持
也较为有限。
√非官方汇编器尝试：由于缺乏官方汇编器，研究人员和开发者创建了如
TuringAs（支持Volta、Turing、Ampere架构）等第三方开源SASS汇编
器，以支持底层代码生成和研究，但它们属于非官方工具。
√理解SASS对于进行极限性能优化（如手写内核库）、从事编译器后端
研究或进行GPU架构微基准测试等领域仍然至关重要。
````

## slide_0051

PDF 第 26 页上半页 · `resources/lecture/slides/slide_0051.png`

````text
Example: SAXPY computation
Z= ax+y
x,y,z:vector
a:scalar
````

## slide_0052

PDF 第 26 页下半页 · `resources/lecture/slides/slide_0052.png`

````text
CPUversion ofSAXPY
void saxpy_serial(int n, float a, float *x, float *y)
for(int i= O;i<n;++i)
Y[i] = a*x[i] + y[i];
main(） {
float *x， *y;
int n;
// omitted: allocate CPU memory for x and y and
initialize contents
saxpy_serial(n, 2.0, x, y); // Invoke serial SAxPY
kernel
// omitted: use y on CPU, free memory pointed to by x
and y
}
````

## slide_0053

PDF 第 27 页上半页 · `resources/lecture/slides/slide_0053.png`

````text
CUBLASversion of SAXPY
int N = 1<<20;
cublasInit() ;
cublasSetVector(N, sizeof(x[0])， x， l， d_x， l);
cublasSetVector(N, sizeof(y[0])， Y, l， d_y, l);
// Perform SAXPY on 1M elements
cublasSaxpy(N, 2.0， d_x, 1， d_y， 1);
cublasGetVector(N, sizeof(y[0])， d_Y， l， Y， l);
cublasShutdown () ;
````

## slide_0054

PDF 第 27 页下半页 · `resources/lecture/slides/slide_0054.png`

````text
OpenACCversion of SAXPY
void saxpy(int n, float a, float *
restrict x, float * restrict Y)
#pragma acc kernels
for(int i = O; i < n; ++i)
Y[i] = a*x[i] + y[i];
// Perform SAxPY on 1M elements
saxpy(1<<20， 2.0, x, y);
````

## slide_0055

PDF 第 28 页上半页 · `resources/lecture/slides/slide_0055.png`

````text
Thrust version of SAXPY
using thrust::placeholders;
int N = 1<<20;
thrust::host_vector x(N), Y(N);
thrust::device vector d_x = x;
// alloc and copy host to device
thrust::device_vector d_y = y;
// Perform SAxPY on lM elements
thrust::transform(d _x.begin(), d x.end(),
d_y.begin()， d_y.begin()， 2.0f * _1 + _2);
Y = d_y; // copy results to the host vector
````

## slide_0056

PDF 第 28 页下半页 · `resources/lecture/slides/slide_0056.png`

````text
CUDAversion of SAXPY
global_ void saxpy(int n，float a，float *x，float *y)
inti=blockIdx.x*blockDim.x +threadIdx.x;
if(i<n)
y[i]= a*x[i] +y[i];
int main(){
float *h_x，*h_y;
int n;
// omitted: allocate CPU memory for h_x and h_y and initialize contents
float *d_x,
*d_y;
int nblocks =(n + 255）/ 256;
cudaMalloc( &d_x, n * sizeof(float) );
cudaMalloc（ &d_y, n * sizeof(float) ）;
cudaMemcpy（ d_x，h_x，n * sizeof(float)， cudaMemcpyHostToDevice ）;
saxpy<<<nblocks，256>>>(n，2.0，d_x，d_y);
cudaMemcpy( h_x， d_x， n * sizeof(float)， cudaMemcpyDeviceToHost ）;
// omitted: use h_y on CPu, free memory pointed to by h_x, h_y, d_x, and d_y
````

## slide_0057

PDF 第 29 页上半页 · `resources/lecture/slides/slide_0057.png`

````text
PTX version of SAXPY
.visible .entry _z5saxpyifPfS_(
mov.u32 %r3, %ctaid.x;
.param .u32 _z5saxpyifPfs_param_0,
mov.u32 %r4， %ntid.x;
.param.f32
_Z5saxpyifPfS
param_1,
mov.u32 %r5，%tid.x;
.param .u64
_Z5saxpyifPfS
param_2,
mad.1o.s32%r1，r4，r3，%r5;
.param .u64
_Z5saxpyifpfs_param_3
setp.ge.s32 %p1，%r1，&r2;
）
@%p1 bra BB0_2;
.reg .pred %p<2>;
cvta.to.global.u64 8rd3，8rd2;
.reg.f32 %f<5>;
cvta.to.global.u64 8rd4， rd1;
.reg .b32 %r<6>;
mul.wide.s32 %rd5， %rl，4;
.reg .b64 %rd<8>;
add.s64rd6，rd4，rd5;
ld.global.f32 %f2，[&rd6];
ld.param.u32 %r2,
add.s64 %rd7， %rd3, rd5;
[_z5saxpyifPfs__param_0];
ld.global.f32 %f3，[%rd7];
ld.param.f32 %f1,
fma.rn.f32 %f4，%f2，%f1，%f3;
[_z5saxpyifPfs_param_1];
st.global.f32 [%rd7]， %f4;
ld.param.u64 %rd1,
[_z5saxpyifPfS_param_2];
BB0_2:
ld.param.u64 %rd2,
ret;
[_z5saxpyifpfs_param_3];
````

## slide_0058

PDF 第 29 页下半页 · `resources/lecture/slides/slide_0058.png`

````text
SASS version of SAXPY (NVIDIA Fermi Architecture)
Address
Dissassembly
Encoded Instruction
/*0000*/
MOVR1,c[0x1][0x100];
/*0x2800440400005de4*/
/*0008*/
S2R RO,SR_CTAID.X;
/*0x2c00000094001c04*/
/*0010*/
S2RR2,SR_TID.X;
*/
0x2c00000084009c04*/
/*0018*/
IMADR0,R0,c[0x0][0x8],R2;
*/
0x2004400020001ca3*/
/*0020*/
ISETP.GE.ANDP0,PT,R0，C[0x0][0X20],PT;
/*0x1b0e40008001dc23
3*/
/*0028*/
@POBRA.U0x78;
/*0x40000001200081e7
7*/
/*0030*/
@!P0M0V32IR5，0x4;
/*0x18000000100161e2
*/
/*0038*/
@!P0 IMAD R2.CC，R0,R5,c[0x0][0x28];
/*0x200b8000a000a0a3
3*/
/*0040*/
@!P0 IMAD.HI.XR3,R0,R5,c[0x0][0X2C];
/*0x208a8000b000e0e3*/
/*0048*/
@!P0 IMAD R4.CC，R0,R5，C[0x0][0x30];
/*0x200b8000c00120a3*/
/*0050*/
@!PO LD.E R2,[R2];
/*0x840000000020a085*/
/*0058*/
@!P0IMAD.HI.XR5，R0，R5，C[0x0][0x34];
/*0x208a8000d00160e3*/
/*0060*/
@!PO LD.E R0,[R4];
/*0x8400000000402085*/
/*0068*/
@!P0 FFMA R0,R2,C[0x0][0×24],R0;
/*0x3000400090202000*/
/*0070*/
@!PO ST.E [R4],RO;
/*0x9400000000402085*/
/*0078*/
EXIT;
0x8000000000001de7*/
````

## slide_0059

PDF 第 30 页上半页 · `resources/lecture/slides/slide_0059.png`

````text
SASS version of SAXPY (NVIDIA Pascal Architecture
Address
Dissassembly
EncodedInstruction
/*0x001c7c00e22007f6*/
/8000+/
MOV R1,c[θx0][0x20];
/*0x4c98078000870001*/
/*0010*/
S2R RO，SR_CTAID.X;
/*0xf0c8000002570000 */
/*0018*/
S2R R2，SR_TID.X;
/*0xf0c8000002170002*/
/*θxθθ1fd840fec20ff1*/
/*0028*/
XMAD.MRG R3,R0.reuSe,c[0x0] [0x8].H1,RZ;
/*0x4f107f8000270003 */
/+000+/
XMAD R2,R0.reuse,c[0xθ][0x8],R2;
/*0x4e00010000270002*/
/*0038*/
XMAD.PSL.CBCCR0,R0.H1,R3.H1，R2;
/*0x5b30011800370000*/
/*0x081fc400ffa007ed*/
/*0048*/
ISETP.GE.AND P0,PT,R0,C[0xθ][0x140],PT;
/*0x4b6d038005070007*/
/*0050*/
@P0EXIT;
*0xe30000000000000f*/
/*0058*/
SHL R2，Rθ.reuse,0x2;
/*0x3848000000270002*/
/*0x081fc440fec007f5*/
/*0068*/
SHR R0,R0,0x1e;
/*0x3829000001e70000*/
/*0070*/
IADD R4.CC,R2.reuse,c[0xθ][0x148];
/*0x4c10800005270204*/
/*0078*/
IADD.XR5,R0.reuse,c[0x0][0x14c];
/*0x4c10080005370005 */
/*0x0001c800fe0007f6*/
/+8800*/
IADD R2.CC，R2,c[0x0][θx150];
/*0x4c10800005470202*/
/*0600*/
IADD.XR3,R0,c[0x0][0x154];
/*0x4c10080005570003 */
/+8600+/
LDG.E Rθ,[R4];
{
/*0xeed4200000078400*/
/*0x0007c408fc400172*/
/*8e00*/
LDG.E R6,[R2];
/*0xeed4200000070206*/
/*00b0*/
FFMAR0,R0,c[0x0][0x144],R6;
/*0x4980030005170000*/
/*00b8*/
STG.E [R2】,R0;
/*0xeedc200000070200*/
/*0x001f8000ffe007ff*/
/*00c8*/
EXIT;
/*0xe30000000007000f*/
/*0p00*/
BRA 0xd0;
/*0xe2400fffff87000f*/
/+8pee/
NOP;
/*0x50b0000000070f00*/
/*0x001f8000fc0007e0 */
/+800/
NOP;
/*0x50b0000000070f00*/
/*00f0*/
NOP;
/*0x50b0000000070f00*/
/*00f8*/
NOP;
/*0x50b0000000070f00*/
````

## slide_0060

PDF 第 30 页下半页 · `resources/lecture/slides/slide_0060.png`

````text
OpenCLversion of SAXPY
int i;
// Get platform and device information
// Allocate space for vectors A, B and C
cl _platform_id * platforms = NULL;
float alpha = 2.0;
cl_uint
num_platforms;
float *A =
//Set up the Platform
(float*)malloc(sizeof(float)*vECTOR_SIzE);
cl_int clStatus = clGetPlatformIDs(0,
float *B=
NULL，&num_platforms）;
(float*)malloc(sizeof(float)*VECTOR_SIzE）;
platforms = (cl_platform_id *)
float *c=
(float*)malloc(sizeof(float)*VECTOR_SIzE);
malloc(sizeof(cl_platform_id) *num_platf
for(i = O;i<VECTOR_SIZE;i++)
orms);
clstatus =
A[i]= i;
clGetPlatformIDs(num_platforms,
B[i]=VECTOR_SIZE-i;
platforms，NULL);
C[i]=0;
````

## slide_0061

PDF 第 31 页上半页 · `resources/lecture/slides/slide_0061.png`

````text
OpenCLversion of SAXPY
//Get the devices list and choose the
context = clCreateContext( NULL,
device you want to run on
num_deviceS，device_list，NULL，NULL,
&clStatus);
cl_device_id
*device_list = NULL;
cl_uint
num_devices;
//Createacommandqueue
clStatus =
cl_command_queue command_queue =
clCreateCommandQueue(context,
clGetDeviceIDs( platforms[0],
device_list[o]，0， &clStatus);
CL_DEVICE_TYPE_GPU，O,NULL,
&num_devices);
device_list = (cl_device_id *)
//Create memory bufferson the devicefor
each vector
malloc(sizeof(cl_device_id)*num_device
!(s
cl_mem A_clmem = clCreateBuffer(context,
clStatus =
CL_MEM_READ_ONLY,VECTOR SIZE *
sizeof(float)，NULL，&clStatus）;
clGetDeviceIDs
（platforms[O],CL_DEVICE_TYPE_GPU,
cl_mem B_clmem = clCreateBuffer(context,
CL_MEM_READ_ONLY,VECTOR _SIZE *
num_devices，device_list，NULL）;
sizeof(float)，NULL，&clStatus）;
//Create one OpenCL context for each
cl_mem C_clmem = clCreateBuffer(context,
deviceinthe platform
CL_MEM_WRITE_ONLY,VECTOR SIZE *
cl_context context;
sizeof(float)，NULL，&clStatus）;
````

## slide_0062

PDF 第 31 页下半页 · `resources/lecture/slides/slide_0062.png`

````text
OpenCL version of SAXPY
//Copy the Buffer A and B to the device
//Set the argumentsof the kernel
clstatus =
clStatus = clSetKernelArg(kernel， 0,
clEnqueueWriteBuffer(command_queue，A_clmem，
sizeof(float)，(void *)&alpha);
CL_TRUE，O，VECTOR_SIZE * sizeof(float)，A,
clStatus = clSetKernelArg(kernel，1,
0，NULL，NULL）;
sizeof(cl_mem)，(void *)&A_clmem);
clStatus =
clStatus = clSetKernelArg(kernel， 2,
clEnqueueWriteBuffer(command_queue,B_clmem,
sizeof(cl_mem)，(void *)&B_clmem);
CL_TRUE，O，VECTOR_SIZE * sizeof(float)，B,
clStatus = clSetKernelArg(kernel, 3,
0，NULL，NULL）;
sizeof(cl_mem)，(void *)&C_clmem);
// Create a program from the kernel source
//Execute the OpenCL kernelon the
cl_program program =
list
clCreateProgramWithsource(context, 1,(const
size_t global_size = VECTOR_SIzE; //
char **)&saxpy_kernel，NULL， &clStatus）;
Process the entire lists
// Build the program
size_t local_size = 64;
//
clStatus = clBuildProgram(program, 1,
Processoneitemat atime
deviCe_list，NULL，NULL，NULL);
clstatus=
//Create the OpenCL kernel
clEnqueueNDRangeKernel(command_queue,
cl_kernel kernel = clCreateKernel(program,
kernel，l，NULL，&global_size,
"saxpy_kernel", &clStatus);
&local_Size，O，NULL，NULL);
````

## slide_0063

PDF 第 32 页上半页 · `resources/lecture/slides/slide_0063.png`

````text
OpenCL version of SAXPY
// Read the cl memory C_clmem on device
// Finally release all OpenCL allocated
tothe host variableC
objects and host buffers.
clStatus =
clStatus = clReleaseKernel(kernel);
clEnqueueReadBuffer(command_queue,
clStatus = clReleaseProgram(program);
C_clmem，CL_TRUE，O，VECTOR_SIZE *
clStatus = clReleaseMemObject(A_clmem) ;
sizeOf(float)，C，O，NULL，NULL);
clStatus = clReleaseMemObject(B_clmem);
clStatus = clReleaseMemObject(C_clmem) ;
//Clean up and wait for all the comands
clstatus =
to complete.
clReleaseCommandQueue(command_queue);
clStatus = clFlush(command_queue);
clStatus = clReleaseContext(context);
clStatus = clFinish(command_queue);
free(A) ;
free(B) ;
// Display the result to the screen
free(C) ;
for(i=O；i<VECTOR_SIZE;i++)
free(platforms);
printf("%f * %f + %f = %f\n"， alpha,
free(device_list);
A[i]，B[i]，C[i]);
return 0;
````

## slide_0064

PDF 第 32 页下半页 · `resources/lecture/slides/slide_0064.png`

````text
讲授内容
>GPU架构综述
>编程模型
>SMIT核
>存储系统
》最新研究
````

## slide_0065

PDF 第 33 页上半页 · `resources/lecture/slides/slide_0065.png`

````text
SMIIT核
1.
总体架构
2. 前端
3.操作数收集器
4.ALU、FPU、SPU、Tensor Core
5. LSU
6．CTA调度器
````

## slide_0066

PDF 第 33 页下半页 · `resources/lecture/slides/slide_0066.png`

````text
SIMT核
Done (Warp ID)
SIMT前端
(Front End)
Fetch
寄存器
SIMID数据通路
Decode
Schedule
缓存子系统
Branch
SMem
L1 D$
Tex $
Const$
片上网络(Interconnection
Network)
通过细粒度的多线程（fine-grainedmultithreading）设计，通过
交错执行warp，SIMT掩藏warp执行的延迟。
````

## slide_0067

PDF 第 34 页上半页 · `resources/lecture/slides/slide_0067.png`

````text
SIMT核
调度、
译码
寄存器
执行
访存
写回
取址
读取
整体思路?在“五级流水顺序核”的基础上，增加多线程并行
的功能：
√SIMT流水线
VSIMT堆栈（SIMT Stack)
````

## slide_0068

PDF 第 34 页下半页 · `resources/lecture/slides/slide_0068.png`

````text
SIMT核架构
SIMT前端
（Front End)
SIMD数据通路
取址
Branch Target PC
SIMT堆栈
调度器
Valid[1:N]
I-Buffer
ActivelMask
Pred
调度器三
ALU
I-Cache
译码
发射
操作数
积分板
调度器二
收集器
访存
Done (WID)
VSIMT流水线：warp调度器
（一、二、三）、
记分板、操作数收集器（OperandCollector）
SIMD功能单元（ALU、访存、缓存、等)
/SIMT堆栈（SIMTStack)
````

## slide_0069

PDF 第 35 页上半页 · `resources/lecture/slides/slide_0069.png` · [查看配图](../../study/figures/slide_0069.png)

````text
SIMT核架构
调度、
译码
寄存器
执行
访存
写回
取址
读取
SIMT前端
(Front End)
SIMD数据通路
取址
Branch Target PC
SIMT堆栈
调度器
Valid[1:N]
I-Buffer
ActivelMask
Pred!
调度器三
ALU
I-Cache
译码
发射
操作数
收集器
记分板
调度器二
访存
Done (WID)
````

## slide_0070

PDF 第 35 页下半页 · `resources/lecture/slides/slide_0070.png`

````text
SMIIT核
1．总体架构
2. 前端
3．操作数收集器
4.ALU、FPU、SPU、Tensor Core
5. LSU
6．CTA调度器
````

## slide_0071

PDF 第 36 页上半页 · `resources/lecture/slides/slide_0071.png`

````text
讲授内容：前端
I。
取址、译码
II.发射
III.SIMT堆栈
IV.记分板（scoreboard)
````

## slide_0072

PDF 第 36 页下半页 · `resources/lecture/slides/slide_0072.png`

````text
SIIMT核架构：取址
PC,
PC2
√仲裁（arbitrate,ARB）：warp通
仲裁
PC3
过仲裁的方式访问I-Cache；
√如果warp访问I-Cache，发生
选择
Cache miss，warp将再次访问I-
I-Cache valid[1:M]
Cache;
取址
Valid[1:M]
I-Buffer
I-Cache
译码
````

## slide_0073

PDF 第 37 页上半页 · `resources/lecture/slides/slide_0073.png`

````text
SIMT核架构：译码、I-Buffer
V指令译码以后，存储在I-Buffer之
译码记分板
中；
Inst. W1
VI-Buffer:
Inst. W2
√由多个表项（entry）构成;
Inst. W3
√每个表项由三部分构成：vacant、
译码后指令、记分板项；
取址
√每个warp占据一个或以上的表项
发射仲裁
（entry）。
取址
Valid[1:M]
I-Buffer
I-Cache译码
````

## slide_0074

PDF 第 37 页下半页 · `resources/lecture/slides/slide_0074.png`

````text
讲授内容：前端
I.
取址、译码
ⅡI.发射
III.SIMT堆栈
IV.记分板（scoreboard)
````

## slide_0075

PDF 第 38 页上半页 · `resources/lecture/slides/slide_0075.png`

````text
SIMT核架构：发射
√选择一个warp，并从这个warp对
译码记分板
应的I-Buffer表项中，取出一条指
Inst. W1
令，并发射执行；
Inst. W2
Inst. W3
V选择算法：轮询（Round-Robin
Priority)
取址
√双发射
发射
取址
Valid[1:M]
I-Buffer
I-Cache译码
````

## slide_0076

PDF 第 38 页下半页 · `resources/lecture/slides/slide_0076.png`

````text
SIMT核架构：发射
/发射后操作：
译码记分板
√在功能部件中执行（functional
Inst. W1
execution），并返回执行结果；
Inst. W2
V合并内存操作；
Inst. W3
V在记分板（scoreboard）中保留
0
输出寄存器（output register）；
取址
发射
√更新SIMT堆栈（SIMTstack）
取址
Valid[1:M]
I-Buffer
I-Cache
译码
````

## slide_0077

PDF 第 39 页上半页 · `resources/lecture/slides/slide_0077.png`

````text
讲授内容：前端
I. 耳
取址、译码
ⅡI.发射
III.SIMT堆栈
IV.记分板（scoreboard)
````

## slide_0078

PDF 第 39 页下半页 · `resources/lecture/slides/slide_0078.png`

````text
SIMT堆栈
√SIMT堆栈：Per-Warp
Reconvergence Stack，用 于
Per-WarpReconv.Stacks
解决同一个warp内分支发散
PCRPCActiveMask[1:W]
（Branch Divergence）问题,
PC|RPC|ActiveMask[1:W]
通过mask在分支执行过程中，
PC|RPC|ActiveMask[1:W]
TOS
To
···
将不需要执行的线程通过
Fetch
Issue
mask去掉；
√每一个warp拥有一个独立的
SIMT堆栈。
````

## slide_0079

PDF 第 40 页上半页 · `resources/lecture/slides/slide_0079.png` · [查看配图](../../study/figures/slide_0079.png)

````text
SIMT堆栈
foo[] = {4,8,12,16};
A
T1T2T3T4
SIMT堆栈
B
T2T3T4
PC RPC Active Mask
A: v = foo[tid.x];
C
T1
时
E
1111
间
D
E
0011
B: if (v < 10)
D
T3T4
C
E
1100
E
T1T2T3T4
C:
v=0;
else
√SIMT堆栈：用于解决同一个warp内分支发
D:
v = 10;
散（Branch Divergence）问题，通过mask
在分支执行过程中，将不需要执行的线程
E: w = bar[tid.x]+v;
通过mask去掉；
√每一个warp拥有一个独立的SIMT堆栈。
````

## slide_0080

PDF 第 40 页下半页 · `resources/lecture/slides/slide_0080.png`

````text
讲授内容：前端
I.
取址、译码
II.发射
III.SIMT堆栈
IV.记分板（scoreboard）
````

## slide_0081

PDF 第 41 页上半页 · `resources/lecture/slides/slide_0081.png`

````text
记分板（scoreboard)
√记分板是一集中控制部件，其功能是控制数据寄存器与处
理部件之间的数据传送；
V在记分牌中保存有与各个处理部件相联系的寄存器中的数
据装载情况；
√当一个处理部件所要求的数据都已就绪（装载完毕），记
分牌允许处理部件开始执行；当执行完成后，处理部件通
知记分牌释放相关资源；
V解决操作数的冲突问题，防止RAW（读后写）、WAR
（写后读）和WAW（写后写）：对于存在RAW和WAW冒
险的指令，在记分板做相应的标记。
````

## slide_0082

PDF 第 41 页下半页 · `resources/lecture/slides/slide_0082.png`

````text
记分板（scoreboard）
√记分板是一集中控制部件，其功能是控制数据寄存器与处理部件之
间的数据传送；记分牌中保存有与各个处理部件相联系的寄存器中
的数据装载情况；当一个处理部件所要求的数据都已就绪（装载完
毕），记分牌允许处理部件开始执行；当执行完成后，处理部件通
知记分牌释放相关资源；
V解决操作数的冲突问题，防止RAW（读后写）、WAR（写后读）和
WAW（写后写）：对于存在RAW和WAW冒险的指令，在记分板做
相应的标记。
VV100的记分板模块位于指令流水线的发射阶段。V100的记分板与
Warp调度器和SIMT堆栈协同工作，在支持更灵活线程调度的同时，
依然能精准地管理由这些线程发出的指令之间的数据依赖，确保计
算的正确性。
````

## slide_0083

PDF 第 42 页上半页 · `resources/lecture/slides/slide_0083.png`

````text
写回
VGPU流水线包含多个级：取址
（fetch）、译码（decode）、发射
（issue）、操作数收集（operand
collection）、写回（write-back）
/CUDA核的四个主要组成部分共享同
一个写回级（writeback）。
````

## slide_0084

PDF 第 42 页下半页 · `resources/lecture/slides/slide_0084.png`

````text
SMIIT核
1．总体架构
2.前端
3.操作数收集器
4.ALU、FPU、SPU、Tensor Core
5. LSU
6．CTA调度器
````

## slide_0085

PDF 第 43 页上半页 · `resources/lecture/slides/slide_0085.png`

````text
操作数收集器（Operand Collector）
√设置一个缓冲区，去乱序读取指令所需要的寄存器操作数，缓冲区保
证了最终指令执行的顺序；
V解决操作数的冲突问题，防止寄存器的bankconflict：对于存在RAW
和WAW冒险的指令，在积分板做相应的标记。
√组成操作数收集器（OperandCollector）的是一组缓冲器、和一个调
度器。
√每当一条指令被译码后，操作数收集器（OperandCollector）便为该
指令分配空间，用于取数。
√操作数收集器（OperandCollector）并没有通过寄存器换名技术来消
除寄存器名字依赖，而是通过另一种方式：确保每个周期内，对一个
Bank的访问，不得超过一次。
√包含四个CollectorUnits，每个Unit包含三个操作数条目和一个标志符，
用于指示当前该Unit属于哪个Warp的哪条指令。
````

## slide_0086

PDF 第 43 页下半页 · `resources/lecture/slides/slide_0086.png`

````text
操作数收集器（Operand Collector）
√作用：从不同的线程中读取（fetch）操作数，从而达到最大利用
效率。
Banko
Bank 1
Bank 2
Bank3
RO
R1
R2
R3
R4
R5
R6
R7
R8
R9
R10
R11
**
add.s32 R3, R R2;
无冲突（NoConflict)
mul.s32 R3,R0,R4;
bank0冲突
````

## slide_0087

PDF 第 44 页上半页 · `resources/lecture/slides/slide_0087.png`

````text
操作数收集器（Operand Collector）
(frominstructiondecodestage)
issue
W0
mad
BankO
Ppe
Bank1
Arbitrator
Bank2
Bank3
Single-Ported
SIMD
RegisterFileBanks
CrossbarCollectorUnits
ExecutionUnit
````

## slide_0088

PDF 第 44 页下半页 · `resources/lecture/slides/slide_0088.png`

````text
SMIIT核
1.总
总体架构
2. 前端
3.操作数收集器
4.ALU、FPU、SFU、Tensor Core
5. LSU
6．CTA调度器
````

## slide_0089

PDF 第 45 页上半页 · `resources/lecture/slides/slide_0089.png`

````text
ALUPipelines
VALU是CUDA核的四个主要组成部分之一；
VALU包含功能单元：SP、SFU
VSP：SP执行除trancedental之外的所有ALU指令，
trancedental指令包括：EX2、LN2、RCP、RSQ、SIN、
COS、等；
VSFU：SFU执行trancedental指令。
√根据待执行指令的要求，ALU可以灵活配置带宽
（bandwidth）和延迟（latency）。
````

## slide_0090

PDF 第 45 页下半页 · `resources/lecture/slides/slide_0090.png`

````text
FPU
VFPU: Floating-Point Unit.
````

## slide_0091

PDF 第 46 页上半页 · `resources/lecture/slides/slide_0091.png`

````text
NVIDIA H100 Specifications
Form Factor
H10O SXM
H100 PCle
H100NVL'
FP64
34teraFLOPS
26teraFLOPS
68teraFLOPs
FP64TensorCore
67teraFLOPS
51teraFLOPS
134teraFLOPs
FP32
67teraFLOPS
51teraFLOPS
134teraFLOPs
TF32TensorCore
989teraFLOPS2
756teraFLOPS2
1,979 teraFLOPs2
BFLOAT16TensorCore
1,979 teraFLOPS2
1,513teraFLOPS2
3,958teraFLOPs2
FP16TensorCore
1,979 teraFLOPS2
1,513teraFLOPS2
3,958teraFLOPs2
FP8TensorCore
3,958teraFLOPS2
3,026teraFLOPS2
7,916teraFLOPs2
INT8TensorCore
3,958TOPS2
3,026TOPS2
7,916TOPS2
````

## slide_0092

PDF 第 46 页下半页 · `resources/lecture/slides/slide_0092.png`

````text
Tensor Core: Warp Matrix Functions
核心目的：利用GPU上的专用硬件单元TensorCore，显著加速D=A*B+C形
式的矩阵运算。
硬件要求：此功能需要计算能力为7.0或更高的NVIDIAGPU（如Volta、Turing
架构及以上）。
精度支持：支持混合精度计算，例如输入矩阵A和B可使用FP16、BF16或INT8，
而累加器C和D可使用FP32或FP64，兼顾性能与数值精度。
执行单元：操作以Warp（32个线程）为基本单位进行，需要Warp内所有线程协
同工作。
编程接口：主要通过nvcuda::wmmanamespace中的API（如load_matrix_sync,
mma_sync,store_matrix_sync)来操作不透明的fragment对象。
关键限制：在条件代码中使用这些操作时，必须确保条件在整个Warp内的评估
结果一致，否则会导致执行挂起。
性能要点：为确保最佳性能，对全局内存的访问必须满足256位对齐等特定要求。
````

## slide_0093

PDF 第 47 页上半页 · `resources/lecture/slides/slide_0093.png`

````text
Warp Matrix Functions: namespace
核心namespace：所有相关的函数和类型都定
义在 nvcuda::wmma namespace中。
预览功能状态：子字节操作被视为预览功能，
其数据结构和API未来可能会发生变化，且可
能与未来版本不兼容。
实验性功能位置：这些额外的子字节操作功
能被定义在
nvcuda::wmma::experimental
namespace内。
````

## slide_0094

PDF 第 47 页下半页 · `resources/lecture/slides/slide_0094.png`

````text
Warp Matrix Functions: fragment类
template<typename Use, int m, int n, int k, typename
T, typename Layout=void> class fragment;
void load_matrix_sync(fragment<...> &a, const T*
mptr, unsigned ldm);
void load_matrix_sync(fragment<...> &a, const T*
mptr, unsigned ldm, layout_t layout);
void store_matrix_sync(T* mptr, const fragment<...>
&a, unsigned ldm, layout_t layout);
void fill_fragment(fragment<...> &a, const T& v);
void mma_sync(fragment<...> &d, const fragment<...>
&a， const fragment<...> &b, const fragment<...> &c,
bool satf=false) ;
````

## slide_0095

PDF 第 48 页上半页 · `resources/lecture/slides/slide_0095.png`

````text
Warp Matrix Functions: fragment类
定义与分布：fragment是一个重载类，包含矩阵的一个tile，该tile分布在
一个warp的所有线程中。
模板参数：fragment类通过模板参数指定其用途（如matrix_a，matrix_b,
accumulator）、矩阵块形状（m，n，k）、数据类型（T）以及对于输入矩
阵的布局（Layout）。
内存布局要求：必须为matrix_a和matrix_b类型的fragment指定行主序
（row_major）或列主序（col_major）布局，而累加器（accumulator）通
常保留默认布局void。
协同操作：fragment通过load_matrix_sync从内存加载数据，通过
store_matrix_sync将结果存回内存，并通过mma_sync函数与其他fragment
协同执行矩阵乘加运算（D=A*B+C）。
内部存储不透明：矩阵元素到fragment内部存储的映射是未指定的、不透
明的，并且可能随未来架构而变化，因此开发者不应直接操作其内部存储。
````

## slide_0096

PDF 第 48 页下半页 · `resources/lecture/slides/slide_0096.png`

````text
Warp Matrix Functions: Use参数
核心约束机制：该模板通过第一个名为Use的模板参数来明确指定
代码fragment在矩阵运算中所扮演的特定角色，从而限制了模板参
数的有效组合。
参数Use的取值：Use参数的可接受值被预定义为一系列有意义的
选项（例如，可能包括UpperTriangle、LowerTriangle、Diagonal
等），这些值对应于矩阵运算中的不同部分或特定操作模式。
设计意图与优势：这种设计旨在通过编译期的类型安全约束，确
保只有逻辑上有效的参数组合才能被实例化，提升了代码的健壮
性和可读性，避免了运行时错误。
使用注意事项：在使用此模板时，必须从预定义的Use值列表中进
行选择，任意或不受支持的参数组合将导致编译失败，这是其保
证操作语义正确的关键。
````

## slide_0097

PDF 第 49 页上半页 · `resources/lecture/slides/slide_0097.png`

````text
Warp Matrix Functions:use 参数定义
matrix_a：当fragment作为第一个被乘数
矩阵A时使用，其tile维度为m×k。
matrixb：当fragment作为第二个被乘数
矩阵B时使用，其tile维度为k×n。
accumulator：当fragment用作源或目标
累加器矩阵（即C或D）时使用，其tile维
度为m × n。
````

## slide_0098

PDF 第 49 页下半页 · `resources/lecture/slides/slide_0098.png`

````text
Warp Matrix Functions: 分块尺寸 m、n、k
定义：m、n、k这三个尺寸共同定义了参与乘累加
运算的整个warp级别矩阵分块的形状。
矩阵A：对于matrix_a，其分块的维度为m× k。
矩阵B：对于matrix_b，其分块的维度为k × n。
累加器：累加器（accumulator）矩阵分块的维度
为m X n。
精度支持：这些分块操作支持多种精度，例如
half、float、int等，具体组合取决于计算能力。
````

## slide_0099

PDF 第 50 页上半页 · `resources/lecture/slides/slide_0099.png`

````text
Warp Matrix Functions: Description
数据类型（T)：乘数（multiplicand）支持double,float,
half,__nv_bfloatl6,char,unsigned char;累加器
（accumulator）支持 double,float,int，__half，但二者
可用的类型组合有限。
布局参数（Layout)：必须为输入矩阵matrixa 和
matrixb指定rowmajor（行主序）或colmajor（列
主序），这决定了矩阵行或列元素在内存中的连续方式
累加器布局：累加器矩阵的布局参数应保留默认值
void，仅在其被加载或存储时才需指定行或列布局。
````

## slide_0100

PDF 第 50 页下半页 · `resources/lecture/slides/slide_0100.png`

````text
Warp Matrix Functions: load_matrix_sync函数
同步加载：load_matrix_sync函数会等待Warp（线程束）中的所有32个线程都到
达调用点后，才从内存中加载矩阵数据fragment。
内存对齐要求：指向矩阵首元素的内存指针mptr必须是256位（32字节）对齐的。
步长参数ldm：参数ldm定义了矩阵在内存中连续行（对于行主序）或列（对于列
主序）之间的跨度（步长），对于__half数据类型必须是8的倍数，对于float类型
必须是4的倍数。
布局规则：如果加载的是累加器fragment（accumulatorfragment），必须明确
指定其内存布局为mem_row_major或mem_col_major；而对于matrix_a和
matrix_b类型的fragment，布局由fragment自身的模板参数决定。
线程一致性：Warp内的所有线程调用load_matrix_sync函数时，所使用的mptr、
ldm、layout以及所有模板参数的值必须完全相同，否则结果未定义。
load_matrix_sync函数是NVIDIACUDA编程中利用TensorCore进行高性能矩阵
运算（Warp Matrix Multiply-Accumulate，WMMA）的关键步骤之一。
````

## slide_0101

PDF 第 51 页上半页 · `resources/lecture/slides/slide_0101.png`

````text
Warp Matrix Functions: store_matrix_sync函数
核心功能：store_matrix_sync函数用于在执行矩阵乘加运算后，将Warp级别计
算得到的矩阵片段同步地存储到全局内存中。
同步要求：store_matrix_sync函数会阻塞当前线程，直到Warp中的所有线程都执
行到store_matrix_sync调用点，确保数据一致性后再进行存储操作。
内存对齐与指针：目标内存指针mptr必须指向矩阵的首元素，并且是256位对齐
的，这有助于实现高效的内存访问。
步长与数据类型：参数ldm定义了矩阵在内存中的步长，其值必须根据数据类型
满足特定倍数要求：对于half类型，1dm需是8的倍数；对于float类型，则需
是4的倍数，以确保符合16字节的内存边界对齐。
布局：必须明确指定输出矩阵的内存布局是行优先还是列优先，通过
mem_row_major或mem_col_major参数来定义。
线程一致性：Warp内的所有线程在调用此函数时，必须提供完全一致的参数值，
包括mptr、ldm、layout以及矩阵片段的模板参数，这是函数正确执行的必要条
件。
````

## slide_0102

PDF 第 51 页下半页 · `resources/lecture/slides/slide_0102.png`

````text
Warp Matrix Functions: fill_fragment函数
功能定义：fillfragment 是CUDA的Warp Matrix 函数之一
用于使用常量值v填充一个矩阵fragment。
核心要求：fillfragment操作需要同一个warp内的所有线程
协同调用，并且为参数v传递一个相同的值（commonvalue）
底层原因：由于矩阵元素到每个线程所持有的fragment部分的
映射关系是未指定且不透明的，因此必须通过warp级的同步
调用来确保填充的正确性。
主要应用：fill_fragment函数通常用于在执行矩阵乘累加
（MMA）操作之前，初始化累加器片段（例如，将其设置为
零）。
````

## slide_0103

PDF 第 52 页上半页 · `resources/lecture/slides/slide_0103.png`

````text
Warp Matrix Functions: mma_sync函数
核心功能：mmasync是一个同步操作，它会等待同一个
warp中的所有线程都执行到该函数后，才执行矩阵乘加
运算D=A＊B+C，并支持原地计算C=A＊B+C。
硬件加速：mma_sync函数利用GPU的TensorCore来高
效执行矩阵运算，支持多种精度和矩阵尺寸组合。
参数一致性要求：warp内所有线程为矩阵片段（A，B，C,
D）指定的模板参数（m，n，k）必须完全相同，satf参数
的值也必须一致。
执行条件：warp中的所有线程都必须调用mma_sync函数，
否则会导致未定义的结果。
````

## slide_0104

PDF 第 52 页下半页 · `resources/lecture/slides/slide_0104.png`

````text
Warp Matrix Functions: Description
关于TensorCore中satf（saturate tofinitevalue）模式在异
常数值处理时的关键规则：
+Infinity的处理：若元素结果为正无穷大，则对应的累加
器将饱和为正的最大规范数（+MAX_NORM）
-Infinity的处理：若元素结果为负无穷大，则对应的累加
器将饱和为负的最大规范数（一MAX_NORM）
NaN的处理：若元素结果为NaN，则对应的累加器内容将
被设置为正零（十0）
当satf模式启用时，所有非有限的异常计算结果（±Infinity
和NaN）都会被强制约束到一个有限的规范数值范围内。
````

## slide_0105

PDF 第 53 页上半页 · `resources/lecture/slides/slide_0105.png`

````text
Warp Matrix Functions: Description
常规访问方式：由于矩阵元素到每个线程fragment内部的映
射是未指定且不透明的，在调用store_matrix_sync将数据写
回共享内存或全局内存后，必须从内存中访问单个矩阵元素。
直接访问的例外情况：当Warp内的所有线程需要统一地对
fragment中的所有元素施加相同的逐元素操作（例如，将累
加器矩阵缩放一半）时，可以直接操作fragment。
实现方法：直接访问通过fragment类的num_elements成员
（指示该线程片段包含的元素数量）和数组成员x（存储元
素值）来实现。
````

## slide_0106

PDF 第 53 页下半页 · `resources/lecture/slides/slide_0106.png`

````text
Warp Matrix Functions: Description
enum fragment<Use, m, n, k, T, Layout>::num_elements;
T fragment<Use, m, n, k, T, Layout>::x[num_elements];
“缩放累加器矩阵为原到尺寸的一半”代码示例
核心目标：该代码示例演示了如何将累加器矩阵的尺寸缩小为原来的一半
关键方法：实现缩放通常涉及图像重采样，可使用如Lanczos3等算法来平衡处理速度与输
出质量
底层操作：此类缩放操作的本质是应用矩阵变换并对变换后的像素进行重采样，以确保图
像缩放后的视觉效果
wmma::fragment<wmma::accumulator, 16, 16, 16, float> frag;
float alpha = 0.5f; // Same value for all threads in warp
/*...*/
for(int t=0; t<frag.num_elements; t++)
frag.x[t] *= alpha;
````

## slide_0107

PDF 第 54 页上半页 · `resources/lecture/slides/slide_0107.png`

````text
Warp Matrix Functions: bfloat16 (BF16)
定义与结构：bfloat16（BF16）是一种16位浮点数格式，包含1位
符号位、8位指数位和7位尾数位，其设计借鉴自FP32，可视为
FP32的直接截断。
动态范围：BF16的最大优势在于其8位指数位与FP32相同，因此具
有和FP32一样的宽广数值范围，能有效避免大模型训练中因数值过
大或过小而导致的梯度溢出或下溢问题，相比FP16更为稳定。
精度：BF16的尾数位仅有7位，其数值精度低于FP16（10位尾数）
和FP32，但在神经网络训练中，这种精度损失通常可以被接受。
性能与内存：BF16的存储空间仅为FP32的一半，有助于降低内存
占用、提高计算吞吐量，并支持更大的批次大小（Batch Size），
从而加速训练和推理过程。
````

## slide_0108

PDF 第 54 页下半页 · `resources/lecture/slides/slide_0108.png`

````text
Warp Matrix Functions: bfloat16 (BF16)
硬件支持：BF16得到了现代AI加速硬件（如Go0gleTPU、
NVIDIA的Ampere及以上架构GPU）的原生支持，能够利用
TensorCore等专用单元实现硬件加速。
主要应用场景：BF16尤其适合大规模深度学习模型的训练和
推理，特别是在使用Transformer架构的大语言模型（LLM）
中，BF16已成为平衡数值稳定性与计算效率的主流选择。
编程实践：在CUDA编程中，可通过<cuda_bf16.h>头文件
使用__nv_bfloat16数据类型，并利用Warp级矩阵操作
（WMMA）API来执行高效的矩阵乘加运算。
````

## slide_0109

PDF 第 55 页上半页 · `resources/lecture/slides/slide_0109.png`

````text
Warp Matrix Functions: Alternate Floating Point tf32
定义与定位：TF32是NVIDIA专为TensorCores设计的一种特殊浮点
格式，旨在加速深度学习计算。
精度与范围：TF32保持了与FP32相同的8位指数（动态范围），但将
尾数精度降至10位（与FP16相同），在精度和性能间取得平衡。
核心用途：TF32格式主要用于TensorCores执行矩阵运算（如
WMMA操作），以提升计算效率，通常不适用于其他通用浮点运算。
使用方式：使用TF32时需要手动将FP32输入数据通过
float_to_tf32等内置函数进行转换，输出数值为TF32格式。
重要注意：TF32应仅限于TensorCores运算，若与其他浮点类型操作
混合，结果的精度和范围将无法保证。
````

## slide_0110

PDF 第 55 页下半页 · `resources/lecture/slides/slide_0110.png`

````text
Warp Matrix Functions: Alternate Floating Point tf32
核心用途：TF32（TensorFloat32）是一种由NVIDIA推出的数学格式，旨在使
张量核心（TensorCores）能够高效执行FP32矩阵计算，在保持与FP32相同数
值范围的同时，通过降低精度（尾数位从23位缩减至10位）来提升计算速度。
必要转换：要在WMMA（WarpMatrixMultiplyandAccumulate）操作中使
用TF32，必须先将输入的matrix_a或matrix_b手动从FP32转换为TF32精度，
例如使用__float_to_tf32这样的内联函数。
fragment与累加器要求：在load_matrix_sync操作中，需要使用指定了
precision::tf32精度的fragment，并且该fragment的数据类型（elementtype）
需设置为float。同时，参与计算的所有累加器fragment也必须具有float数据类
型。
支持的矩阵尺寸：当使用TF32精度时，唯一支持的矩阵乘法累加运算的尺寸
（m-n-k）为16x16x8。
存储映射：尽管在计算中使用了TF32精度，但片段的元素在存储时表示为标准
的float类型，即存在从precision::tf32到float的直接映射。
````

## slide_0111

PDF 第 56 页上半页 · `resources/lecture/slides/slide_0111.png`

````text
WarpMatrixFunctions:双精度浮点
支持条件：该功能仅在计算能力（compute
capability）为8.0或更高的NVIDIAGPU设备上
可用。
使用方法：在使用时，必须将fragment的数据
类型指定为double，并通过mma_sync操作执行
计算。
运算特性：mmasync运算会使用.rn（四舍五入
到最接近的偶数）舍入修饰符，以确保数值精度。
````

## slide_0112

PDF 第 56 页下半页 · `resources/lecture/slides/slide_0112.png`

````text
Warp Matrix Functions: Sub-byte WMMA 操作
功能定位：Sub-byteWMMA操作提供了访问TensorCore低
精度计算能力的途径，主要用于处理4位或1位等低于字节宽
度的数据。
预览特性：WMMA操作功能被视为预览特性（preview
feature），其数据结构和API可能会发生变化，并且可能与
未来版本不兼容。
namespace:_此功能通过nvcuda::wmma::experimental
namespace提供，以区别于稳定的WMMAAPI。
支持的数据类型：实验性精度类型包括4位无符号整数
（precision::u4）、4位有符号整数（precision::s4）以及1
位数据（precision::b1）。
````

## slide_0113

PDF 第 57 页上半页 · `resources/lecture/slides/slide_0113.png`

````text
Warp Matrix Functions: Sub-byte WMMA 操作
支持的矩阵尺寸：例如，对于4位精度，支持的矩阵乘法累加
尺寸 （m-n-k） 为8×8×32。
数据打包存储：由于子字节数据尺寸小，多个元素会打包在
一个存储单元中，例如8个4位元素打包在一个32位整数中。
专用API：使用bmma_sync函数执行同步的位矩阵乘法累加
运算，支持如XOR或AND等位操作。
布局限制：对于子字节操作，矩阵A的布局必须为行主序
（row_major），矩阵B必须为列主序（col_major）。
内存对齐要求：在加载矩阵时，源指针必须256位对齐，并且
跨度参数ldm需满足特定对齐要求（如对于4位类型是32的倍
数）。
````

## slide_0114

PDF 第 57 页下半页 · `resources/lecture/slides/slide_0114.png`

````text
Warp Matrix Functions: Sub-byte WMMA 操作
namespace experimental {
namespace precision {
struct u4; // 4-bit unsigned
struct s4; // 4-bit signed
struct bl; // 1-bit
enum bmmaBitOp {
bmmaBitOpXOR = 1, // compute_75 minimum
bmmaBitOpAND = 2  // compute_80 minimum
1;
enum bmmaAccumulateOp { bmmaAccumulateOpPOPC = 1 };
````

## slide_0115

PDF 第 58 页上半页 · `resources/lecture/slides/slide_0115.png`

````text
Warp Matrix Functions: Sub-byte WMMA 操作
指定数据类型：使用4位精度时，API保持不变，但必须将
fragment数据类型指定为experimental::precision::u4（无符
号）或experimental::precision::s4（有符号）。
元素打包存储：由于fragment中的元素是打包存储的，其存
储元素数量（num_storage_elements）将少于实际元素数量
(num_elements) 。
子字节元素计数：对于子字节（如4位）fragment，
num_elements返回的是element_type<T>类型元素的数量。
单比特精度映射：此规则同样适用于单比特精度，其
element_type<T>到storage_element_type<T>的映射遵循类
似机制。
````

## slide_0116

PDF 第 58 页下半页 · `resources/lecture/slides/slide_0116.png`

````text
Warp Matrix Functions: Sub-byte WMMA 操作
experimental::precision::u4 -> unsigned (8 elements in 1 storage element)
experimental::precision::s4 -> int (8 elements in 1 storage element)
experimental::precision::bl -> unsigned (32 elements in 1 storage element)
T -> T//all other types
内存布局：在进行Sub-byte（低于8位）精度的WarpMatrix
Multiply-Accumulate（WMMA）操作时，矩阵A的片段必须始终使
用行优先布局（row_major），而矩阵B的片段必须始终使用列优先
布局（col_major）。
内存对齐：在调用load_matrix_sync函数加载Sub-byte矩阵时，参数
ldm（引l导维度）的值必须满足特定的对齐要求。对于元素类型为
experimental::precision::u4或experimental::precision::s4 （4位精
度）的情况，1dm必须是32的倍数；对于元素类型为
experimental::precision::b1（1位精度）的情况，ldm必须是128的
倍数。这两种情况均是为了保证16字节的内存对齐。
````

## slide_0117

PDF 第 59 页上半页 · `resources/lecture/slides/slide_0117.png`

````text
Warp Matrix Functions: bmma_sync操作
√基本功能：bmma_sync是一个warp级别的同步指
令，用于执行位矩阵乘累加运算D=（AopB）+C。
√逻辑操作选项：操作op支持两种位逻辑运算：
bmmaBitOpXOR（异或）和bmmaBitOpAND
（与），后者要求设备计算能力≥8.0。
V累加操作：累加步骤固定为
bmmaAccumulateOpPOPC (Population Count)
对逻辑运算结果中置位（为1）的比特进行计数。
````

## slide_0118

PDF 第 59 页下半页 · `resources/lecture/slides/slide_0118.png`

````text
Warp MatrixFunctions:限制条件
√架构差异性：TensorCore所需的特殊数据格式（special
format）会因GPU主次设备架构（major andminor device
architecture）的不同而存在差异。
√不透明片段：线程（threads）并不持有完整的矩阵，而是持
有整个矩阵的一个不透明的、与特定架构相关的ABI数据结构
片段（opaque architecture-specific ABI data structure
fragment)。
禁止映射假设：开发者（developer）不被允许对单个参数如
何映射到参与矩阵乘累加（matrixmultiply-accumulate,
MMA）操作的寄存器做出任何假设（notallowedtomake
assumptions），这增加了编程的复杂性。
````

## slide_0119

PDF 第 60 页上半页 · `resources/lecture/slides/slide_0119.png`

````text
Warp MatrixFunctions:fragment跨架构传递风险
核心风险：在不同链接兼容架构（如sm70和sm75）的编译
单元间直接传递fragment是不安全的。
根本原因：fragment的大小和内存布局是特定于架构的，不同
架构间的ABI不兼容。
潜在后果：在非原生架构上使用fragment会导致计算结果错误
或数据损坏。
安全替代方案：应通过store_matrix_sync将数据存入内存，再
以指针方式传递，而非直接传递Fragment对象本身。
简短总结：为确保计算正确性，应避免在不同架构编译的代
码间直接传递fragment对象，而应通过全局内存进行数据交换。
````

## slide_0120

PDF 第 60 页下半页 · `resources/lecture/slides/slide_0120.png`

````text
Warp Matrix Functions: Element Types and Matrix Sizes
TensorCores支持的数据类型与矩阵尺寸：
MatrixA
MatrixB
Accumulator
MatrixSize(m-n-k)
_half
_half
float
16x16x16
_half
_half
float
32x8x16
_half
_half
float
8x32x16
_half
_half
_half
16x16x16
_half
_half
_half
32x8x16
_half
_half
__half
8x32x16
unsigned char
unsignedchar
int
16x16x16
unsigned char
unsigned char
int
32x8x16
unsignedchar
unsignedchar
int
8x32x16
signed char
signed char
int
16x16x16
signed char
signed char
int
32x8x16
signedchar
signed char
int
8x32x16
````

## slide_0121

PDF 第 61 页上半页 · `resources/lecture/slides/slide_0121.png`

````text
Warp Matrix Functions: Element Types and Matrix Sizes
Floating Point support:
MatrixA
MatrixB
Accumulator
MatrixSize(m-n-k)
_nv_bfloat16
_nv_bfloat16
float
16×16x16
_nv_bfloat16
_nv_bfloat16
float
32x8x16
_nv_bfloat16
_nv_bfloat16
float
8x32x16
precision::tf32
precision::tf32
float
16x16x8
````

## slide_0122

PDF 第 61 页下半页 · `resources/lecture/slides/slide_0122.png`

````text
Warp Matrix Functions: Element Types and Matrix Sizes
 Double Precision Support:
MatrixA
MatrixB
Accumulator
MatrixSize(m-n-k)
double
double
double
8x8x4
````

## slide_0123

PDF 第 62 页上半页 · `resources/lecture/slides/slide_0123.png`

````text
Warp Matrix Functions: Example
//The following code implements a 16xl6x16 matrix
multiplication in a single warp
#include <mma.h>
using namespace nvcuda;
global
void wmma_ker(half *a， half *b， float *c） {
// Declare the fragments
wmma::fragment<wmma::matrix_a, 16, 16, 16, half,
wmma::col_major> a_frag;
wmma::fragment<wmma::matrix_b, 16, 16, 16, half,
wmma::row_ major> b_frag;
wmma::fragment<wmma::accumulator, 16, 16, 16, float> c_frag;
````

## slide_0124

PDF 第 62 页下半页 · `resources/lecture/slides/slide_0124.png`

````text
Warp Matrix Functions: Example
//The following code implements a 16xl6xl6 matrix multiplication
in a single warp
// Initialize the output to zero
wmma::fill_fragment(c_frag, 0.0f);
// Load the inputs
wmma::load_matrix_sync(a_frag, a, 16) ;
wmma::load_matrix_sync(b_frag, b, 16) ;
// Perform the matrix multiplication
wmma::mma_sync(c_frag, a_frag, b_frag, c_frag) ;
//Store the output
wmma::store_matrix_sync(c, c_frag, l6, wmma::mem_row_major);
````

## slide_0125

PDF 第 63 页上半页 · `resources/lecture/slides/slide_0125.png`

````text
SMIIT核
1．总体架构
2.前端
3．操作数收集器
4.ALU、FPU、SPU、Tensor Core
5. LSU
6．CTA调度器
````

## slide_0126

PDF 第 63 页下半页 · `resources/lecture/slides/slide_0126.png`

````text
存储单元
内存类型
读写权限
PTX权限
共享内存
读写
CUDA shared memory
L1 Cache
accesses only
常量Cache
只读
Constant memory and
parameter memory
纹理Cache
只读
Texture accesses only
数据Cache
读写（全局内存：evict-on-write；本地内存：写回)
Global and Local memory
accesses
Bank
Shared
MSHR
Conflict
Mem
Access
Data
A
Coalesc.
Cache
G
Const.
Memory Port
Cache
Texturel
Cache
````

## slide_0127

PDF 第 64 页上半页 · `resources/lecture/slides/slide_0127.png`

````text
寄存器文件（Register File)
LocaltoeachSM
Registerfile(64kx4B)
Shared memory
L1cache
Constant caches
Unified data cache(128kB)
(~64kB)
L2 cache (6MB)
PCle
NVLink
个
Read-only
texture&constantmemory
Global memory (32GB)
````

## slide_0128

PDF 第 64 页下半页 · `resources/lecture/slides/slide_0128.png`

````text
共享内存（Shared Memory）
V共享内存（SharedMemory）
是显式管理的便签内
存（scratchpad memory）;
/同一个block的thread可以通过共享内存（Shared
Memory）相互通信；
V每个SIMT核具有独立的共享内存（Shared
Memory），可以动态分配给线程块（thread
block) ;
V因为共享内存（SharedMemory）需要服务的
thread数量很大，所以共享内存（Shared Memory）
包含的bank数量也很大；
````

## slide_0129

PDF 第 65 页上半页 · `resources/lecture/slides/slide_0129.png`

````text
共享内存（Shared Memory）
V在同一个时钟周期内，每个thread
只能读写一个bank中的一个内存地
址；
Local to each SM
Register file (64k x 4B)
V在同一个时钟周期内，多个thread
读写一个bank中的同一个内存地址，
Constant caches
(~64kB)
造成bankconflict，多个thread的读
L2 cache (6MB)
PCle
NVLink
写请求将被顺序执行；
Read-only
Global memory (32GB)
VNVIDIA公司GPU，共享内存
（Shared Memory）的bank数量可以
配置成16或者32；
````

## slide_0130

PDF 第 65 页下半页 · `resources/lecture/slides/slide_0130.png`

````text
共享内存（Shared Memory）
Bank 1
Thread 1
Bank 1
Bank2
Thread2
Thread
Thread
Bank 5
Thread
anke
Thread
Bank7
Bank8
Bank 9
Bank 10
Bank 11
Bank11
Bank 12
Bank12
Bank 13
Bank13
Bank14
Bank 14
Bank15
Bank15
无bank conflict
二路bankconflict
````

## slide_0131

PDF 第 66 页上半页 · `resources/lecture/slides/slide_0131.png`

````text
L1 Cache
√服务对象：localmemory和global
Local to each SM
memory ;
Register file (64k x 4B)
√非一致性，无缓存一致性机制；
memon
Constant caches
Unified data cache (128kB)
(~64kB)
√单端口，128位宽；
√对于非合并的内存读写，需要多个周
PCle
L2 cache (6MB)
NVLink
Read-only
期完成。
Global memory (32GB)
√替换策略：
Local Memory
Global Memory
Write Hit
Write-back
Write-evict
Write Miss
Write no-allocate
Write no-allocate
````

## slide_0132

PDF 第 66 页下半页 · `resources/lecture/slides/slide_0132.png`

````text
常量Cache （Constant Cache)
√只读（Read Only）属性；
√具有多个读端口，GPGPU-Sim模
Local to each SM
拟一个常量Cache（Constant
Register file (64k x 4B)
Cache）的读端口。
Unified
cache (128kB)
64kB)
L2 cache (6MB)
PCle
NVLink
Reed-only
ture & cons
Global memory (32GB)
````

## slide_0133

PDF 第 67 页上半页 · `resources/lecture/slides/slide_0133.png`

````text
SMIIT核
1．总体架构
2.前端
3．操作数收集器
4.ALU、FPU、SPU、Tensor Core
5. LSU
6．CTA调度器
````

## slide_0134

PDF 第 67 页下半页 · `resources/lecture/slides/slide_0134.png`

````text
协作线程阵列（CTA）调度
High-LevelViewofaGPu
V协作线程阵
SIMT Cores
Threads
CTA
CTA
CTA
CTA
列（CTA)
Scheduler
Warps
L1Caches
ALUs
是
GPU作业
Cooperative
Interconnect
Thread
分配的基本
Arrays
(CTAs)
L2cache
单元。
DRAM
OWL: Cooperative Thread Array (CTA) Aware Scheduling Techniques for Improving GPGPU Performance Adwait Jog, Onur Kayiran, Nachiappan CN,Asit Mishra,Mahmut.
````

## slide_0135

PDF 第 68 页上半页 · `resources/lecture/slides/slide_0135.png`

````text
协作线程阵列（CTA）调度
V协作线程阵列（CTA）一个一个的发射到SIMT核执行；
V在SIMT核的每个时钟周期，协作线程阵列（CTA）以轮询
方式（roundrobin）选择和通过SIMT核集群；
V对于每个选定的SIMT核，如果该SIMT核上有足够的可用
资源，将向这个SIMT核发送一个协作线程阵列（CTA）。
VGPU具有同时执行多个kernel的能力；
√每一个kernel可以在不同的SIMT核上切换执行；
V对于每一个SIMT核来说，如果分配有多个kernel等待执行，
那么SIMT核以轮询方式（roundrobin）选择一个kernel来执
行。
````

## slide_0136

PDF 第 68 页下半页 · `resources/lecture/slides/slide_0136.png`

````text
DOANDS
````
