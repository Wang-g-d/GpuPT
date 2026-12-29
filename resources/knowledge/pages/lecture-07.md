# 第七课 · 大模型的GPU编程

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0669

PDF 第 335 页上半页 · `resources/lecture/slides/slide_0669.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第七课：大模型的GPU编程
赵地
中科院计算所
2026年秋季学期
````

## slide_0670

PDF 第 335 页下半页 · `resources/lecture/slides/slide_0670.png`

````text
讲授内容
>Triton编程
>Triton（一）：简介
>Triton（二）：高级编程
>TileLang编程
>cuTile编程
````

## slide_0671

PDF 第 336 页上半页 · `resources/lecture/slides/slide_0671.png`

````text
参考书：Triton编程
十
←。
htps/itnr-lang-ong/main/indecthtml
Triton
Welcc
WelcometoTriton'sdocumentation!
Triton is a language
a Python-based
programming envirc
ent for productively writing cus
stom DNN
capable o
running at maximal throughput on modern GPU hardware
GettingStarted
Python API
GETTING STARTED
 triton
Installation
Tutorials
triton.testing
IdV NOHLAd
TritonMLIR Dialectsand Ops
triton
triton.lang
• Triton MLIR Dialects and Ops
TRITON MLIR DIALECTS
GoingFurther
Triton MLR Dialects and Ops
DSLs for DNNs:
Vhttps://triton-lang.org/main/index.html
````

## slide_0672

PDF 第 336 页下半页 · `resources/lecture/slides/slide_0672.png`

````text
参考书：Triton编程
IVVE
智源研究院
Vhttps://github.com/FlagOpen
````

## slide_0673

PDF 第 337 页上半页 · `resources/lecture/slides/slide_0673.png`

````text
讲授内容：Triton（一）：Tutorials
1.
Vector Addition
II.
Fused Softmax
1.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VIlI. Group GEMM
IX.
 Persistent Matmul
````

## slide_0674

PDF 第 337 页下半页 · `resources/lecture/slides/slide_0674.png`

````text
Triton:Vector Addition:Compute Kernel
def add_kernel（x_ptr,#*Pointer* to first input vector.
y_ptr,#*Pointer* to second input vector.
output_ptr,#*Pointer*to output vector.
n_elements,#Size of the vector.
BLocK_SIzE:tl.constexpr,# Number of elements each program should process.
#NoTE:constexpr`so it can be used as a shape value.
)：
#There are multiple 'programs'processing different data.We identify which program
#we arehere:
# This program will process inputs that are offset from the initial data.
#For instance,if you had a vector of length 256 and block_size of 64,the programs
#would each access the elements [0:64,64:128,128:192,192:256].
#Note that offsets is a list of pointers:
block_start =pid *BLocK_SIZE
offsets=block_start+tl.arange(0,BLocK_SIzE)
mask=offsets<n_elements
#Load x and y from DRAM,masking out any extra elements in case the input is not a
#multiple of the block size.
x=tl.load(x_ptr +offsets,mask=mask)
y=tl.load(y_ptr+offsets,mask=mask)
output=x+y
#Write x+y back to DRAM.
tl.store（output_ptr +offsets,output,mask=mask)
````

## slide_0675

PDF 第 338 页上半页 · `resources/lecture/slides/slide_0675.png`

````text
Triton:Vector Addition:helper function
def add(x:torch.Tensor,y:torch.Tensor):
#We need to preallocate the output.
output=torch.empty_like（x)
assert x.is_cuda and y.is_cuda and output.is_cuda
n_elements=output.numel()
#The SPMD launch grid denotes the number of kernel instances that run in parallel.
#It is analogous to CUDA launch grids.It can be either Tuple[int],or Callable（metaparameters)
#In this case,we use a 1D grid where the size is the number of blocks:
grid =lambda meta:（triton.cdiv(n_elements,meta['BLocK_SIZE']),)
#NOTE:
#-Don't forget to pass meta-parameters askeywords arguments.
add_kernel[grid]（x,y,output,n_elements,BLocK_SIZE=1024)
#We return a handle to z but,since torch.cuda.synchronize()hasn't been called,the kernel is st
#running asynchronously at this point.
returnoutput
/ allocate the z tensor
/enqueue the above kernel with_appropriate grid/block sizes
````

## slide_0676

PDF 第 338 页下半页 · `resources/lecture/slides/slide_0676.png`

````text
Triton:Vector Addition:Compute
torch.manual_seed(θ)
size = 98432
x= torch.rand（size,device='cuda')
y= torch.rand（size, device='cuda')
output_torch =x +y
output_triton =add（x,y)
print(output_torch)
print（output_triton)
print（f'The maximum difference between torch and triton is
f'{torch.max(torch.abs(output_torch -output_triton))}')
VWe can now use the above function to compute the element-
wise sum of two ‘torch.tensor' objects and test its correctness
https://triton-lang.org/
````

## slide_0677

PDF 第 339 页上半页 · `resources/lecture/slides/slide_0677.png`

````text
Triton:Vector Addition:Benchmark
@triton.testing.perf_report(
triton.testing.Benchmark(
x_names=['size'],#Argument names to use as an x-axis for the plot.
x_vals=[2**i fori in range（12,28,1)],#Different possible values forx_name
x_log=True,#x axis is logarithmic.
line_arg='provider',#Argument name whose value corresponds to a different line in the plot.
line_vals=['triton','torch'],#Possible values forline_arg
line_names=['Triton',
'Torch'],#Label name for the lines.
styles=[（'blue'，'-'）,（'green'，'-')],#Line styles.
ylabel='GB/s',# Label name for the y-axis.
plot_name='vector-add-performance',#Name for the plot.Used also as a file name for saving th
args={],#Values for function arguments not inx_names′andy_name
）
def benchmark（size,provider):
x=torch.rand(size,device='cuda'，dtype=torch.float32)
y= torch.rand(size,device='cuda',dtype=torch.float32)
quantiles=[0.5,0.2,0.8]
if provider =='torch':
ms,min_ms,max_ms= triton.testing.do_bench(lambda:x+y,quantiles=quantiles)
if provider =='triton':
ms,min_ms,max_ms =triton.testing.do_bench(lambda:add(x,y),quantiles=quantiles)
return gbps（ms),gbps（max_ms),gbps（min_ms)
√benchmark our custom op on vectors of increasing sizes to get a sense of how it does relative to PyTorch
√ Triton has a set of built-in utilities that allow us to concisely plot the performance of our custom ops. for
differentproblemsizes
https://triton-lang.org/
````

## slide_0678

PDF 第 339 页下半页 · `resources/lecture/slides/slide_0678.png`

````text
Triton:Vector Addition:Run!
VWe can now run the decorated function above:
benchmark.run（print_data=True, show_plots=True)
https://triton-lang.org/
````

## slide_0679

PDF 第 340 页上半页 · `resources/lecture/slides/slide_0679.png`

````text
讲授内容：Triton（一）：Tutorials
I.
Vector Addition
II.
Fused Softmax
1.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VIlI. Group GEMM
IX.
 Persistent Matmul
````

## slide_0680

PDF 第 340 页下半页 · `resources/lecture/slides/slide_0680.png`

````text
Triton:Fused Softmax:Introduction
VSoftmax
V z: vector
K
V P(z);: probability
=1
e²
VFused Softmax: only reads X once and does all the
necessary computations on-chip
````

## slide_0681

PDF 第 341 页上半页 · `resources/lecture/slides/slide_0681.png`

````text
Triton:Fused Softmax:naive softmax
def naive_softmax(x):
""Compute row-wise softmax of X using native pytorch
We subtract the maximum element in order to avoid overflows.Softmax is invariant to
this shift.
#read MN elements ; write M elements
X_max=x.max（dim=1)[e]
#read MN + M elements ; write MN elements
z=x-x_max[:,None]
#read MN elements ;write MN elements
numerator= torch.exp（z）
#read MN elements ; write M elements
denominator=numerator.sum（dim=1)
#read MN + M elements ; write MN elements
ret =numerator/denominator[:,None]
#in total:read 5MN + 2M elements ; wrote 3MN + 2M elements
return ret
https://triton-lang.org/
````

## slide_0682

PDF 第 341 页下半页 · `resources/lecture/slides/slide_0682.png`

````text
Triton:Fused Softmax:Compute Kernel
@triton.jit
Veach program loads a set of
def softmax_kernel（output_ptr,input_ptr,input_row_stride,output_row_stride,n_rows,n_cols,BLocK_SI
num_stages:tl.constexpr):
rows of the input matrix X
#starting row of the program
row_start=tl.program_id（e)
strided by number of
row_step =tl.num_programs(e)
programs, normalizes it
for row_idxin tl.range(row_start,n_rows,row_step,num_stages=num_stages):
#The stride represents how much we need to increase the pointer to advance 1row
andwrites back theresult
row_start_ptr=input_ptr+row_idx*input_row_stride
#The block size is the next power of two greater than n_cols,so we can fit each
to the output Y
#row ina single block
col_offsets =tl.arange(θ,BLocK_SIZE)
Note:each block must have
input_ptrs=row_start_ptr+ col_offsets
#Load therow into SRAM,using a mask since BLocK_SIZE may be>than n_cols
a power-of-twonumber of
mask=col_offsets<n_cols
row=tl.load(input_ptrs,mask=mask,other=-float('inf'))
elements,soweneedto
#Subtract maximum for numerical stability
row_minus_max =row-tl.max(row,axis=θ)
internally“pad"eachrow
#Note that exponentiation in Triton is fast but approximate （i.e.,think_expf in cuDA)
numerator=tl.exp（row_minus_max)
and guard the memory
denominator=tl.sum(numerator,axis=0)
softmax_output=numerator/denominator
operationsproperlyifwe
#Write back output to DRAM
want tohandleanypossible
output_row_start_ptr=output_ptr+row_idx*output_row_stride
output_ptrs=output_row_start_ptr + col_offsets
input shapes
tl.store(output_ptrs,softmax_output,mask=mask)
https://triton-lang.org/
````

## slide_0683

PDF 第 342 页上半页 · `resources/lecture/slides/slide_0683.png`

````text
Triton:Fused Softmax:helper function
device = torch.cuda.current_device()
properties = driver.active.utils.get_device_properties(device)
NUM_SM= properties["multiprocessor_count"]
NUM_REGS = properties["max_num_regs"]
SIZE_SMEM = properties["max_shared_mem"]
WARP_sIzE = properties["warpSize"]
target = triton.runtime.driver.active.get_current_target()
kernels={}
https://triton-lang.org/
````

## slide_0684

PDF 第 342 页下半页 · `resources/lecture/slides/slide_0684.png`

````text
Triton:Fused Softmax:helper function
def softmax(x):
n_rows,n_cols=x.shape
# The block size of each loop iteration is the smallest power of two greater than the number of col
BLocK_SIzE=triton.next_power_of_2(n_cols)
# Another trick we can use is to ask the compiler to use more threads per row by
# You will see in the next tutorial how to auto-tune this value in a more natural
# way so you don't have to come up with manual heuristics yourself.
8=sdJemwnu
#Number of software piepling stages
num_stages=4 if SIzE_SMEM>2ooooe else2
#Allocate output
y=torch.empty_like（x)
````

## slide_0685

PDF 第 343 页上半页 · `resources/lecture/slides/slide_0685.png`

````text
Triton:Fused Softmax:helper function
pre-compile kernel to get register usage and compute thread occupancy:
kernel,num_programs =kerneis.get（BLocK_SizE,（None,θ))
if kernel is None:
kernel=softmax_kernel.warmup(y,x,x.stride(e),y.stride(θ),n_rows,n_cols,BLocK_SIZE=BLocK
num_stages=num_stages,num_warps=num_warps,grid=(1,))
kernel._init_handles()
a =sa
size_smem =kernel.metadata.shared
if is_hip(）:
#NUM_REGS represents the number of regular purpose registers.On CDNA architectures this is

#ISA SECTION(3.6.4for CDNA3)
#VGPRs are allocated out of two pools:regular VGPRs and accumulation VGPRs. Accumulation
#with matrix VALu instructions, and can also be loaded directly from memory. A wave may hal
#VGPRs,256of each type.When a wave has fewer than 512 total VGPRs,the number of each ty
#not required to be equal numbers of both types.
if is_cdna():
NUM_GPRS=NUM_REGS*2
#MAX_NUM_THREADS represents maximum number of resident threads per multi-processor.
#When we divide this number with WARP_SIZE we get maximum number of waves that can
#execute on a Cu（multi-processor)in parallel.
MAX_NUM_THREADS = properties["max_threads_per_sm"]
max_num_waVes = MAX_NUM_THREADS // WARP_SIZE
else:
occupancy=NUM_REGS //（n_regs *WARP_SIZE*num_warps)
occupancy=min(occupancy,SIZE_SMEM // size_smem)
num_programs=NuM_SM*occupancy
kernels[BLock_SIze]=（kernel,httpsdgtriton-lang.org/
````

## slide_0686

PDF 第 343 页下半页 · `resources/lecture/slides/slide_0686.png`

````text
Triton:Fused Softmax:helper function
num_programs = min（num_programs,n_rows)
# Create a number of persistent programs.
kernel[（num_programs,1,1)](
y,
X,
x.stride(θ),
y.stride(θ),
n_rows,
n_cols,
return y
````

## slide_0687

PDF 第 344 页上半页 · `resources/lecture/slides/slide_0687.png`

````text
Triton:Fused Softmax:Unit Test
torch.manual_seed(θ)
x=torch.randn（1823,781,device='cuda')
y_triton = softmax(x)
y_torch = torch.softmax（x,axis=1)
assert torch.allclose(y_triton,y_torch),(y_triton,y_torch)
/We make sure that we test our kernel on a matrix with an
irregular number of rows and columns.
V This will allow us to verify that our padding mechanism
works.
https://triton-lang.org/
````

## slide_0688

PDF 第 344 页下半页 · `resources/lecture/slides/slide_0688.png`

````text
Triton:Fused Softmax:Benchmark
@triton.testing.perf_report(
triton.testing.Benchmark(
x_names=['N'],#argument names to use as an x-axis for the plot
line_arg='provider',#argument name whose value corresponds to a different line in the plot
line_vals=['triton','torch'],#possible values forline_arg”
line_names=[
"Triton",
"Torch",
],#labelname for the lines
styles=[（'blue'，'-）,（'green','-')],#line styles
ylabel="GB/s",#label name for the y-axis
plot_name="softmax-performance",# name for the plot.Used also as a file name for saving the
args={'M': 4096},#values for function arguments not in x_names′and y_name
）
def benchmark（M,N,provider）:
x=torch.randn(M,N,device='cuda'，dtype=torch.float32)
stream = torch.cuda.Stream()
torch.cuda.set_stream(stream)
if provider =='torch':
ms = triton.testing.do_bench(lambda:torch.softmax(x,axis=-1))
if provider =='triton':
ms = triton.testing.do_bench(lambda:softmax(x))
return gbps(ms)
Vbenchmark our operation as a function of the number of columns in the input matrix -
assuming 4096 rows.
V compare its performance against torchtsoftmtaxlandrshe naive_softmax defined above.
````

## slide_0689

PDF 第 345 页上半页 · `resources/lecture/slides/slide_0689.png`

````text
Triton:Fused Softmax:Run!
benchmark.run（show_plots=True,print_data=True)
https://triton-lang.org/
````

## slide_0690

PDF 第 345 页下半页 · `resources/lecture/slides/slide_0690.png`

````text
讲授内容：Triton（一）：Tutorials
I.
Vector Addition
I1.
Fused Softmax
m.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VII. Group GEMM
IX. Persistent Matmul
````

## slide_0691

PDF 第 346 页上半页 · `resources/lecture/slides/slide_0691.png`

````text
Triton:Matrix Multiplication(MM)
Vthe kernel that we will write will implement the following blocked algorithm to multiply a
(M, K) by a (K, N) matrix, where each iteration of the doubly-nested for-loop is performed
by a dedicated Triton program instance:
#Do inparallel
for m in range（O,M,BLOCK_SIZE_M):
#Doinparallel
forn in range（O,N,BLOCK_SIZE_N):
acc=zeros（（BLOCK_SIZE_M,BLOCK_SIZE_N),dtype=float32)
forkin range（O,K,BLOCK_SIZE_K):
a=A[m:m+BLOCK_SIZE_M,k:k+BLOCK_SIZE_K]
b=B[k:k+BLOCK_SIZE_K,n:n+BLOCK_SIZE_N]
acc+=dot（a,b)
C[m:m+BLOCK_SIZE_M,n:n+BLOCK_SIZE_N]=acC
````

## slide_0692

PDF 第 346 页下半页 · `resources/lecture/slides/slide_0692.png`

````text
Triton:Matrix Multiplication(MM)
VIn this tutorial, you will write a very short high-
performance FP16 matrix multiplication kernel that
achieves performance on par with cuBLAS or
rocBLAS:
VBlock-level matrix multiplications.
VMulti-dimensional pointer arithmetic.
VProgram re-ordering for improved L2 cache hit rate.
V Automatic performance tuning.
````

## slide_0693

PDF 第 347 页上半页 · `resources/lecture/slides/slide_0693.png`

````text
Triton:MM:Compute Kernel: Pointer Arithmetic
Vthe pointers for blocks of A and B can be initialized (i.e., k=o) in Triton as the following
code:
# Create pointers for the first blocks of A and B.
# We will advance this pointer as we move in the K direction
#and accumulate
a_ptrsis a block of [BLocK_SIzE_M, BLocK_SIZE_K] pointers
#b_ptrsis a block of [BLocK_SIZE_K,BLocK_SIZE_N] pointers
# See above Pointer Arithmeticsection for details
offs_am=（pid_m*BLoCK_SIZE_M + tl.arange（O,BLoCK_SIZE_M)) %M
offs_bn =（pid_n *BLoCK_SIZE_N +tl.arange（O,BLoCK_SIZE_N)) %N
offs_k=tl.arange(θ,BLocK_SIzE_K)
a_ptrs =a_ptr +（offs_am[:,None] *stride_am + offs_k[None,:] *stride_ak)
b_ptrs =b_ptr +（offs_k[:,None]* stride_bk + offs_bn[None,:]* stride_bn)
https://triton-lang.org/
````

## slide_0694

PDF 第 347 页下半页 · `resources/lecture/slides/slide_0694.png`

````text
Triton:MM:Compute Kernel: Pointer Arithmetic
V the pointers are updated in the inner loop as follows:
# Advance the ptrs to the next K block.
a_ptrs +=BLoCK_SIZE_K *stride_ak
b_ptrs += BLoCK_SIZE_K * stride_bk
https://triton-lang.org/
````

## slide_0695

PDF 第 348 页上半页 · `resources/lecture/slides/slide_0695.png`

````text
Triton:MM:Compute Kernel: L2 Cache Optimizations
/grouped ordering: For example, in the following matmul where each matrix is
9 blocks by 9 blocks, we can see that if we compute the output in row-major
ordering, we need to load 90 blocks into SRAM to compute the first 9 output
blocks, but if we do it in grouped ordering, we only need to load 54 blocks.
Row-major ordering
Load 9 blocks
Load81blocks
Write 9 blocks
Grouped ordering
Load 27blocks
Load 27 blocks
Write 9blocks
03
6
````

## slide_0696

PDF 第 348 页下半页 · `resources/lecture/slides/slide_0696.png`

````text
Triton:MM:Compute Kernel: L2 Cache Optimizations
V grouped ordering:
井
# Map program ids pid to the block of c it should compute.
# This is done in a grouped ordering to promote L2 data reuse.
# See above L2 Cache Optimizations section for details.
pid = tl.program_id（axis=0)
num_pid_m =tl.cdiv(M,BLocK_SIZE_M)
num_pid_n = tl.cdiv(N,BLocK_SIZE_N)
num_pid_in_group =GRouP_SIZE_M *num_pid_n
group_id =pid // num_pid_in_group
first_pid_m=group_id * GRouP_SIZE_M
group_size_m = min(num_pid_m - first_pid_m,GRouP_SIzE_M)
pid_m = first_pid_m + （（pid % num_pid_in_group)% group_size_m)
pid_n=（pid %num_pid_in_group) // group_size_m
https://triton-lang.org/
````

## slide_0697

PDF 第 349 页上半页 · `resources/lecture/slides/slide_0697.png`

````text
Triton:MM:Compute Kernel: Final Result
VWe can now create a convenience wrapper function that only takes two input tensors, and (1)
checks any shape constraint; (2) allocates the output; (3) launches the above kernel.
def matmul（a, b, activation="):
# Check constraints.
assert a.shape[1] ==b.shape[θ],"Incompatible dimensions"
assert a.is_contiguous(),"Matrix A must be contiguous"
M,K=a.shape
K,N=b.shape
# Allocates output.
c=torch.empty（(M,N),device=a.device,dtype=torch.float16)
# 1D launch kernel where each block gets its own program.
grid =lambda META:（triton.cdiv（M,META['BLoCK_SIZE_M']) *triton.cdiv(N,META['BLoCK_SIZE_N']）,)
matmul_kernel[grid](
a,b，c，#
M,N,K，#
a.stride(0),a.stride(1),
b.stride(0),b.stride(1),
c.stride(θ),c.stride（1),
ACTIVATIoN=activation#
returnc
````

## slide_0698

PDF 第 349 页下半页 · `resources/lecture/slides/slide_0698.png`

````text
Triton:MM:Compute Kernel: Unit Test
VWe can now create a convenience wrapper function that only takes two input tensors, and (1)
checks any shape constraint; (2) allocates the output; (3) launches the above kernel.
torch.manual_seed(e)
a=torch.randn(（512,512),device=′cuda',dtype=torch.float16)
b=torch.randn(（512,512）,device='cuda',dtype=torch.float16)
triton_output=matmul（a,b)
torch_output =torch.matmul（a,b)
print(f"triton_output_with_fp16_inputs={triton_output}")
print(f"torch_output_with_fp16_inputs={torch_output}")
#Bigger tolerance for AMD MI2oo devices.
#MI2o0 devices use reduced precision fp16 and bf16 and flush input and
#output denormal values to zero. Detailed info is at:https://pytorch.org/docs/stable/notes/numerical
rtol=1e-2ifis_hip_mi200()else0
if torch.allclose(triton_output,torch_output,atol=1e-2,rtol=rtol):
print(" Triton and Torch match")
else:
print("X Triton and Torch differ")
https://triton-lang.org/
````

## slide_0699

PDF 第 350 页上半页 · `resources/lecture/slides/slide_0699.png`

````text
Triton:MM:Compute Kernel: Benchmark
triton.testing.Benchmark(
x_names=["M","N","K"], # Argument names to use as an x-axis for the plot
x_vals=[128*i for i in range(2,33)], # Different possible values for x_name)
line_arg="provider",# Argument name whose value corresponds to a different line in the plc
#Possible values forline_arg
# Don't compare to cublas for fp8 cases as torch.matmul doesn't support fp8 at the moment.
line_vals=["triton"] if fp8_inputs else [ref_lib.lower(),"triton"], # Label name for the
line_names=["Triton"] if fp8_inputs else [ref_lib,“Triton"],#Line styles
styles=[("green",“-"),（"blue","-")],
ylabel="TFLoPS",#Label name for they-axis
plot_name="matmul-performance-"+
（"fp16" if not fp8_inputs else "fp8"), # Name for the plot,used also as a file name for Se
args={"fp8_inputs":fp8_inputs},
https://triton-lang.org
````

## slide_0700

PDF 第 350 页下半页 · `resources/lecture/slides/slide_0700.png`

````text
Triton:MM:perf_report
@triton.testing.perf_report(configs)
def benchmark（M,N,K,provider,fp8_inputs):
a=torch.randn（（M,K),device='cuda',dtype=torch.float16)
b=torch.randn(（K,N）,device='cuda',dtype=torch.float16)
ifTORCH_HAS_FP8 and fp8_inputs:
a=a.to（torch.float8_e5m2)
b=b.T
b=b.to（torch.float8_e5m2)
quantiles=[0.5,0.2,0.8]
if provider ==ref_lib.lower():
ms,min_ms,max_ms = triton.testing.do_bench（lambda:torch.matmul（a,b),quantiles=quantiles)
if provider =='triton':
ms,min_ms,max_ms = triton.testing.do_bench（lambda:matmul（a,b),quantiles=quantiles)
perf=lambdams:2*M*N*K*1e-12/（ms*1e-3)
return perf(ms),perf（max_ms),perf(min_ms)
https://triton-lang.org/
````

## slide_0701

PDF 第 351 页上半页 · `resources/lecture/slides/slide_0701.png`

````text
Triton:MM:run
benchmark.run(show_plots=True,print_data=True)
https://triton-lang.org/
````

## slide_0702

PDF 第 351 页下半页 · `resources/lecture/slides/slide_0702.png`

````text
讲授内容：Triton（一）：Tutorials
I.
Vector Addition
II.
Fused Softmax
m.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VII. Group GEMM
IX. Persistent Matmul
````

## slide_0703

PDF 第 352 页上半页 · `resources/lecture/slides/slide_0703.png`

````text
Triton:Dropout
RegularConnections
ApplyingDropout
VDilution and dropout: regularization techniques for reducing overfitting in
artificial neural networks by preventing complex co-adaptations on training
data.
````

## slide_0704

PDF 第 352 页下半页 · `resources/lecture/slides/slide_0704.png`

````text
Triton:Low-Memory Dropout:Baseline
def_dropout(
def matmul(a,b,activatiorAa ab
x_ptr，#pointer to the input
VIt takes a vector as input and
x_keep_ptr,#pointer to a mask of 0s and 1s
output_ptr，#pointer to the output
produces a vector of the same
n_elements,#number of elements in thextensor
p,#probability that an element ofxis changed to zero
BLOCK_SIZE:tl.constexpr,
shape as output.
pid=tl.program_id（axis=0)
block_start=pid * BLocK_SIZE
VEach scalar in the output has
offsets =block_start+ tl.arange(θ,BLocK_SIZE)
mask=offsets<n_elements
a probability of being changed
#Load data
x=tl.load（x_ptr+offsets,mask=mask)
to zero and otherwise it is
x_keep=tl.load(x_keep_ptr+offsets,mask=mask)
#The line below is the crucial part,described in the paragraph above!
output=tl.where（x_keep,x/（1-p),0.0)
copied from the input.
#Write-back output
tl.store（output_ptr+offsets,output,mask=mask)
VThis forces the network to
def dropout（x,x_keep,p):
perform well even when only
output = torch.empty_like(x)
assert x.is_contiguous()
n_elements =x.numel（)
scalars from the input are
grid =lambda meta:（triton.cdiv(n_elements,meta['BLocK_SIZE']),)
_dropout[grid]（x,x_keep,output,n_elements,P,BLocK_SIZE=1024)
available.
return output
````

## slide_0705

PDF 第 353 页上半页 · `resources/lecture/slides/slide_0705.png`

````text
Triton:Low-Memory Dropout:Seeded dropout
def
_seeded_dropout(
defmatmul（a,b,activatior Aa
VSeeded dropout:
n_elements,
P,
seed,
BLOCK_SIZE:tl.constexpr,
Vhas a smaller memory
#compute memory
offsets of elements handled by this instance
footprint;
pid = tl.program_id(axis=0)
block_start=pid * BLocK_SIZE
offsets =block_start +tl.arange(θ,BLocK_SIZE)
Vrequires less data
#load data from x
mask=offsets<n_elements
x=tl.load(x_ptr+offsets,mask=mask)
movement;
#randomly prune it
random =tl.rand(seed,offsets)
x_keep=random>p
Vsimplifies the
#write-back
output=tl.where（x_keep,x/（1-p）,0.θ)
tl.store(output_ptr +offsets,output,mask=mask)
management of persisting
randomness across
def seeded_dropout(x,P,seed):
output= torch.empty_like(x)
assert x.is_contiguous()
multiple invocations of
n_elements =x.numel()
grid =lambda meta:（triton.cdiv(n_elements,meta['BLocK_SIZE']),)
the kernel.
_seeded_dropout[grid](x,output,n_elements,P, seed,BLoCK_SIZE=1024)
return output
````

## slide_0706

PDF 第 353 页下半页 · `resources/lecture/slides/slide_0706.png`

````text
讲授内容：Triton（一）：Tutorials
I.
Vector Addition
11.
Fused Softmax
Ⅲ.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VIlI. Group GEMM
IX. Persistent Matmul
````

## slide_0707

PDF 第 354 页上半页 · `resources/lecture/slides/slide_0707.png`

````text
Triton:Layer Normalization
VUnlike batch normalization,
Layer Normalization
Batch Norm
Layer Norm
directly estimates the
normalization statistics
from the summed inputs to
H,W
H,W
the neurons within a hidden
layer so the normalization
does not introduce any new
N
N
dependencies between
training cases.
Jimmy Lei Ba, Jamie Ryan Kiros, Geoffrey E. Hinton, Layer Normalization, arXiv:1607.06450 [stat.ML];
````

## slide_0708

PDF 第 354 页下半页 · `resources/lecture/slides/slide_0708.png`

````text
Triton:Layer Normalization
performance of sequential models (e.g., Transformers) or
neural networks with small batch size.
VIt takes a vector x as input and produces a vector y of the
same shape as output.
V The normalization is performed by subtracting the mean
and dividing by the standard deviation of x.
VAfter the normalization, a learnable linear transformation
with weights w and biases b is applied.
````

## slide_0709

PDF 第 355 页上半页 · `resources/lecture/slides/slide_0709.png`

````text
Triton:Layer Normalization:Benchmark:The forward pass
def forward(ctx,x,normalized_shape,weight，bias,eps):
#allocate output
y=torch.empty_like(x)
#reshape input data into 2D tensor
x_arg=x.reshape(-1,x.shape[-1])
M,N=x_arg.shape
mean =torch.empty（（M,）,dtype=torch.float32,device=x.device)
rstd=torch.empty（（M,）,dtype=torch.float32,device=x.device)
#Less than 64KB per feature:enqueue fused kernel
MAX_FUSED_SIZE=65536 //x.element_size()
BLoCK_SIZE =min(MAX_FUSED_SIZE,triton.next_power_of_2（N))
ifN>BLOCK_SIZE:
raise RuntimeError("This layer norm doesn't support feature dim >= 64kB.")
#heuristics for number of warps
num_warps=min（max（BLocK_SIZE//256,1),8)
#enqueue kernel
_layer_norm_fwd_fused[（M,）](#
x_arg，y,weight，bias,mean，rstd，
x_arg.stride（θ),N,eps,#
BLOCK_SIZE=BLocK_SIZE,num_warps=num_warps,num_ctas=1)
ctx.save_for_backward(x,weight,bias,mean,rstd)
ctX.BLOCK_SIZE=BLOCK_SIZE
ctx.num_warps=num_warps
ctx.eps =eps
returny
https://triton-lang.org/
````

## slide_0710

PDF 第 355 页下半页 · `resources/lecture/slides/slide_0710.png`

````text
Triton:Layer Normalization:Benchmark:The Backward pass
def backward(ctx,dy):
X,W, b,m, v = ctx.savea_tensors
#heuristics for amount of parallel reduction stream for Dw/DB
N=w.shape[θ]
GROUP_SIZE_M=64
if N <= 8192:GROUP_SIZE_M=96
if N<= 4096:GROUP_SIZE_M= 128
ifN<=1024:GROUP_SIZE_M=256
#allocate output
locks = torch.zeros（2 *GRouP_SIZE_M,dtype=torch.int32,device=w.device)
_dw = torch.zeros(（GRouP_SIZE_M,N),dtype=x.dtype,device=W.device)
_db = torch.zeros（（GRouP_SIZE_M,N),dtype=x.dtype,device=w.device)
dw=torch.empty（(N,）,dtype=w.dtype,device=w.device)
db =torch.empty（(N,),dtype=w.dtype,device=w.device)
dx=torch.empty_like（dy)
# enqueue kernel using forward pass heuristics
#also compute partial sums for DW and DB
x_arg=x.reshape(-1,x.shape[-1])
M,N=x_arg.shape
https://triton-lang.org
````

## slide_0711

PDF 第 356 页上半页 · `resources/lecture/slides/slide_0711.png`

````text
讲授内容：Triton（一）：Tutorials
I.
Vector Addition
I1.
Fused Softmax
I1l.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VIll. Group GEMM
IX.
Persistent Matmul
````

## slide_0712

PDF 第 356 页下半页 · `resources/lecture/slides/slide_0712.png`

````text
Triton:Fused Attention
(K(1)T
(K(2)T
s(1) =Q(k(1)
s(2) =Q (K(2))
ndno
y(1)
0(1)
A(1)
V(1)
Stored in HBM
A(1) = exp(s(1)
A(2) = exp(s(2))
0(2)
[(1)
Computed in SRAM
#(2)(1)
Rescaling to
(not materialized in HBM)
V(2)
A(2)
correct
[(2)
V(2)
denominator
[(1) =Zexp(s(1)。 (2) = (1) + ∑exp(s(2)
VFlashAttention is an algorithm that reorders'the attention computation and leverages
classical techniques (tiling, recomputation) to significantly speed it up and reduce memory
usage from quadratic to linear in sequence length.
https://princeton-nlp.github.io/flash-atttention-2/
````

## slide_0713

PDF 第 357 页上半页 · `resources/lecture/slides/slide_0713.png`

````text
Triton:Fused Attention
KT
Warp 1
Warp 2
Warp3
Warp 4
Warp 1-4
Q
Warp 1-4
Warp1
Warp1
Warp 2
Warp2
Warp 1-4
Warp3
Warp3
Warp 4
Warp 4
Accessed by all warps
Splitacross different warps
(a)FLASHATTENTION
(b)FLASHATTENTION-2
VFlashAttention-2: Better Algorithm, Parallelism, and Work PartitioningPermalink.
https://princeton-nlp.github.io/flash-attention-2/
````

## slide_0714

PDF 第 357 页下半页 · `resources/lecture/slides/slide_0714.png`

````text
Triton:Fused Attention
KT
KT
Warp 1
Warp 2
Warp 3
Warp 4
Warp 1-4
Warp 1-4
Warp 1
Warp 1
Warp 2
Warp2
Warp 1-4
Warp 3
Warp3
Warp 4
Warp4
Accessed by all warps
Accessed by all warps
Split across different warps
(a)FLASHATTENTION
(b)FLASHATTENTION-2
VFlashAttention-2: Better Algorithm, Parallelism, and Work PartitioningPermalink.
https://princeton-nlp.github.io/flash-atttention-2/
````

## slide_0715

PDF 第 358 页上半页 · `resources/lecture/slides/slide_0715.png`

````text
Triton:Fused Attention:forward
def forward（ctx,q,k,v, causal, sm_scale):
# shape constraints
HEAD_DIM_Q,HEAD_DIM_K=q.shape[-1],k.shape[-1]
#when v is in float8_e5m2 it is transposed.
HEAD_DIM_V=V.shape[-1]
assert HEAD_DIM_K in {16,32,64,128,256}
o=torch.empty_like（q)
stage =3 if causal else 1
extra_kern_args ={}
# Tuning for AMD target
if is_hip(）:
waves_per_eu =3 if HEAD_DIM_K<= 64else2
extra_kern_args = {"waves_per_eu": waves_per_eu,"allow_flush_denorm": True}
https://triton-lang.org/
````

## slide_0716

PDF 第 358 页下半页 · `resources/lecture/slides/slide_0716.png`

````text
Triton:Fused Attention:backward
def backward（ctx,do):
q,k,v,o,M=ctx.saved_tensors
assert do.is_contiguous()
dq=torch.empty_like(q)
dk=torch.empty_like（k)
dv=torch.empty_like（v)
BATCH,N_HEAD,N_CTX=q.shape[:3]
PRE_BL0CK=128
NUM_WARPS,NUM_STAGES=4，5
BLOCK_M1,BLOCK_N1,BL0CK_M2,BLOCK_N2=32,128,128,32
BLK_SLICE_FACTOR=2
RCP_LN2=1.4426950408889634#=1.0/1n（2)
arg_k=k
arg_k=arg_k*（ctx.sm_scale*RCP_LN2)
PRE_BLOCK=128
assertN_CTX%PRE_BLOCK==θ
pre_grid=（N_CTX// PRE_BLOCK,BATCH *N_HEAD)
delta=torch.empty_like(M)
#op“
delta,#
BATCH,N_HEAD,N_CTX，#
BLOCK_M=PRE_BLOCK,HEAD_DIM=CtX.HEAD_DIM
grid=（N_CTX// BLOCK_N1,1,BATCH*N_HEAD)
````

## slide_0717

PDF 第 359 页上半页 · `resources/lecture/slides/slide_0717.png`

````text
Triton:Fused Attention:test
def test_op(Z,H,N_CTX,HEAD_DIM,causal,dtype=torch.float16):
torch.manual_seed(20)
q=（torch.empty（(Z,H,N_CTX,HEAD_DIM),dtype=dtype,device="cuda").normal_（mean=0.0,std=0.5).rec
k=（torch.empty(（Z,H,N_cTX,HEAD_DIM),dtype=dtype,device="cuda").normal_（mean=0.θ,std=0.5).reC
V=（torch.empty（(Z,H,N_cTX,HEAD_DIM),dtype=dtype,device="cuda").normal_（mean=0.0,std=0.5).rec
sm_scale=0.5
dout=torch.randn_like（q)
#reference implementation
M=torch.tril（torch.ones（（N_CTX,N_cTx),device="cuda"))
p=torch.matmul（q,k.transpose(2,3))*sm_scale
if causal:
p[:,:,M==θ]=float（"-inf")
p=torch.softmax(p.float(),dim=-1).half()
#p=torch.exp（p）
ref_out=torch.matmul(p,v)
ref_out.backward(dout)
ref_dv,v.grad=v.grad.clone（),None
ref_dk,k.grad =k.grad.clone(),None
ref_dq,q.grad=q.grad.clone(),None
#triton implementation
tri_out=attention(q,k,v,causal,sm_scale).half()
tri_out.backward(dout)
tri_dv,v.grad=v.grad.clone（),None
tri_dk,k.grad=k.grad.clone(),None
tri_dq,q.grad =q.grad.clone(),None
````

## slide_0718

PDF 第 359 页下半页 · `resources/lecture/slides/slide_0718.png`

````text
Triton:Fused Attention:perf report
@triton.testing.perf_report(configs)
def bench_flash_attention（BATCH,H,N_cTX,HEAD_DIM,causal,mode,provider,device="cuda"):
assert mode in ["fwd","bwd"]
warmup=25
rep=100
dtype = torch.float16
if"triton"in provider:
q=torch.randn（（BATCH,H,N_cTX,HEAD_DIM),dtype=dtype,device=device,requires_grad=True)
k=torch.randn（（BATCH,H,N_CTX,HEAD_DIM),dtype=dtype,device=device,requires_grad=True)
V=torch.randn（（BATCH,H,N_CTX,HEAD_DIM),dtype=dtype,device=device,requires_grad=True)
if mode ==“fwd"and "fp8"in provider:
q=q.to（torch.float8_e5m2)
k=k.to（torch.float8_e5m2)
v=v.permute（θ,1,3,2).contiguous()
v=v.permute（0,1，3，2)
v=v.to（torch.float8_e5m2)
sm_scale=1.3
fn=lambda:attention（q,k,v,causal,sm_scale)
if mode =="bwd":
o=fn（)
do=torch.randn_like（o)
fn=lambda:o.backward（do,retain_graph=True)
ms = triton.testing.do_bench(fn, warmyR=warmup.greprep)
````

## slide_0719

PDF 第 360 页上半页 · `resources/lecture/slides/slide_0719.png`

````text
Triton:Fused Attention:run
bench_flash_attention.run（save_path=".", print_data=True)
https://triton-lang.org/
````

## slide_0720

PDF 第 360 页下半页 · `resources/lecture/slides/slide_0720.png`

````text
讲授内容：Triton（一）：Tutorials
I.
Vector Addition
II.
Fused Softmax
m.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VII. Group GEMM
IX. Persistent Matmul
````

## slide_0721

PDF 第 361 页上半页 · `resources/lecture/slides/slide_0721.png`

````text
Triton:Libdevice (tl.extra.libdevice) function
VTriton can invoke a custom function from an
external library.
VIn this example, we will use the libdevice library
to apply asin on a tensor.
VIn libdevice.py, we try to aggregate functions
with the same computation but different data
types together.
https://triton-lang.org/
````

## slide_0722

PDF 第 361 页下半页 · `resources/lecture/slides/slide_0722.png`

````text
Triton:Libdevice (tl.extra.libdevice) function:asin Kernel
def asin_kernel(
x_ptr,
y_ptr,
n_elements,
BLoCK_SIzE:tl.constexpr,
pid = tl.program_id（axis=0)
block_start = pid * BLocK SIZE
offsets=block_start + tl.arange（θ,BLocK_SIzE)
mask = offsets < n_elements
x= tl.load（x_ptr + offsets,mask=mask)
x= libdevice.asin（x)
tl.store(y_ptr + offsets,x, mask=mask)
https://triton-lang.org/
````

## slide_0723

PDF 第 362 页上半页 · `resources/lecture/slides/slide_0723.png`

````text
Triton:Libdevice (tl.extra.libdevice) function:Using the default
libdevice library path
torch.manual_seed(o)
size= 98432
x= torch.rand（size,device='cuda')
output_triton = torch.zeros（size, device='cuda')
output_torch = torch.asin（x)
assert x.is_cuda and output_triton.is_cuda
n_elements =output_torch.numel()
grid = lambda meta:（triton.cdiv(n_elements,meta['BLocK_SIzE']),）
asin_kernel[grid](x,output_triton,n_elements,BLock_sIZE=1024)
print(output_torch)
print（output_triton)
print(f'The maximum difference between torch and triton is
f'{torch.max(torch.abs(output_torch -output_triton))}')
https://triton-lang.org/
````

## slide_0724

PDF 第 362 页下半页 · `resources/lecture/slides/slide_0724.png`

````text
Triton:Libdevice (tl.extra.libdevice) function:Customize the
libdevice library path
def is_cuda():
VWe can also
def is_hip():
customize the
current_file =inspect.getfile(inspect.currentframe())
current_dir=Path(os.path.dirname(os.path.abspath(current_file)))
libdevice library
ifis_cuda(）:
libdir=current_dir.parent.parent/'third_party/nvidia/backend/lib'
extern_libs ={'libdevice':str（libdir/'1ibdevice.10.bc'）}
path by passing
elif is_hip(）:
1ibdir=current_dir.parent.parent/'third_party/amd/backend/lib
extern_libs={}
the path to the
libs=["ocml","ock1"]
for lib in libs:
extern_libs[lib]=str(libdir/f'{lib}.bc')
else:
libdevice library
raise RuntimeError('unknown backend')
output_triton =torch.empty_like(x)
asin_kernel[grid](x,output_triton,n_elements,BLocK_SIZE=1024,extern_libs=extern_1ibs)
to the asin
print(output_torch)
print(output_triton)
print（f'The maximum difference between torch and triton is
kernel.
f'{torch.max(torch.abs（output_torch-output_triton))}')
https://triton-lang.org
````

## slide_0725

PDF 第 363 页上半页 · `resources/lecture/slides/slide_0725.png`

````text
讲授内容：Triton（一）：Tutorials
I.
Vector Addition
I1.
Fused Softmax
11.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VIII. Group GEMM
IX.
Persistent Matmul
````

## slide_0726

PDF 第 363 页下半页 · `resources/lecture/slides/slide_0726.png`

````text
Triton:Group GEMM
VThis group gemm kernel launches a fixed
number of CTA to compute a group of gemms.
VThe scheduling is static and we do it on device.
https://triton-lang.org/
````

## slide_0727

PDF 第 364 页上半页 · `resources/lecture/slides/slide_0727.png`

````text
Triton:Group GEMM:Compute Kernel
defgrouped_matmul_kernel(
# device tensor of matrices pointers
group_a_ptrs,
group_b_ptrs,
group_c_ptrs,
#device tensor of gemm sizes.its shape is [group_size,3]]
#dim θ is group_size,dim 1 is the values of<M,N,K>of each gemm
group_gemm_sizes,
# device tensor of leading dimension sizes. its shape is [group_size,3]
#dim θ is group_size,dim 1 is the values of<lda,ldb,ldc>of each gemm
g_lds,
#number of gemms
group_size,
#numberofvirtual SM
NUM_SM:tl.constexpr,
#tile sizes
BLOCK_SIZE_M:tl.constexpr,
BLOCK_SIZE_N:tl.constexpr,
BLoCK_SIZE_K:tl.constexpr,
https://triton-lang.org/
````

## slide_0728

PDF 第 364 页下半页 · `resources/lecture/slides/slide_0728.png`

````text
Triton:Group GEMM:benchmark
def benchmark(N,provider):
group_size=4
group_A=[]
group_B=[]
A_addrs=[]
B_addrs=
[]
C_addrs=[]
g_sizes=[]
g_lds=[]
group_c=[]
for i in range(group_size):
A=torch.rand（(N,N),device="cuda",dtype=torch.float16)
B=torch.rand((N,N),device="cuda",dtype=torch.float16)
C=torch.empty(（N,N),device="cuda",dtype=torch.float16)
group_A.append(A)
group_B.append(B)
group_C.append(c)
A_addrs.append(A.data_ptr())
B_addrs.append(B.data_ptr())
C_addrs.append(c.data_ptr())
g_sizes +=[N,N,N]
g_1ds+=[N,N,N]
https://triton-lang.org/
````

## slide_0729

PDF 第 365 页上半页 · `resources/lecture/slides/slide_0729.png`

````text
讲授内容：Triton（一）：Tutorials
I.
Vector Addition
I1.
Fused Softmax
11.
Matrix Multiplication
IV.
Low-Memory Dropout
V.
Layer Normalization
VI.
Fused Attention
VII.
Libdevice (tl.extra.libdevice) function
VIlI. Group GEMM
IX.
Persistent Matmul
````

## slide_0730

PDF 第 365 页下半页 · `resources/lecture/slides/slide_0730.png`

````text
Triton:Persistent Matmul
VThis script demonstrates persistent kernel
implementations of matrix multiplication using
Triton.
VIt includes various matmul methods, such as
naive, persistent, and TMA (Tensor Memory
Accelerator) based approaches, and only supports
GPUs with compute capability >= 9.0.
https://triton-lang.org/
````

## slide_0731

PDF 第 366 页上半页 · `resources/lecture/slides/slide_0731.png`

````text
Triton:Persistent Matmul:matmul kerne
@triton.jit（launch_metadata=_matmul_launch_metadata)
def matmul_kernel（a_ptr,b_ptr,c_ptr,#
M,N,K，#
stride_am,stride_ak,
#
stride_bk,stride_bn,
#
stride_cm,stride_cn,#
BLOCK_SIZE_M: tl.constexpr,
BLOCK_SIZE_N:tl.constexpr,
BLOCK_SIZE_K:tl.constexpr,
GROUP_SIZE_M:tl.constexpr,
：（
pid=tl.program_id(axis=0)
num_pid_m= tl.cdiv(M,BLoCK_SIZE_M)
num_pid_n=tl.cdiv(N,BLocK_SIZE_N)
num_pid_in_group = GRouP_SIZE_M *num_pid_n
group_id=pid // num_pid_in_group
first_pid_m = group_id *GRouP_SIzE_M
group_size_m=min(num_pid_m-first_pid_m,GRouP_SIZE_M)
pid_m=first_pid_m+（pid%group_size_m)
pid_n=(pid %num_pid_in_group)// group_size_m
https://triton-lang.org/
````

## slide_0732

PDF 第 366 页下半页 · `resources/lecture/slides/slide_0732.png`

````text
Triton:Persistent Matmul:matmul_kernel_persistent
def matmul_kernel_persistent(a_ptr,b_ptr,c_ptr,
#
M,N,K，#
stride_am,stride_ak,
#
stride_bk,stride_bn,
#
stride_cm,stride_cn,
#
BLOCK_SIZE_M: tl.constexpr,
#
BLOCK_SIZE_N: tl.constexpr,
#
BLOCK_SIZE_K:tl.constexpr,
#
GROUP_SIZE_M:tl.constexpr,
#
NUM_SMS:tl.constexpr,#
)：
start_pid = tl.program_id（axis=0)
num_pid_m = tl.cdiv(M,BLocK_SIZE_M)
num_pid_n = tl.cdiv（N,BLocK_SIZE_N)
k_tiles =tl.cdiv(K,BLoCK_SIZE_K)
num_tiles =num_pid_m*num_pid_n
https://triton-lang.org/
````

## slide_0733

PDF 第 367 页上半页 · `resources/lecture/slides/slide_0733.png`

````text
Triton:Persistent Matmul:matmul_persistent
def matmul_persistent(a,b):
o1g-
torch.float8_e4m3fn:{
"num_warps":8
,torch.float16:{
"num_warps":8
#Check constraints
assert a.shape[1]==b.shape[θ],"Incompatible dimensions"
assert a.dtype ==b.dtype,“Incompatible dtypes"
NUM_SMs=torch.cuda.get_device_properties("cuda").multi_processor_count
M,K=a.shape
K,N=b.shape
dtype=a.dtype
#Allocates output.
c=torch.empty（（M,N),device=a.device,dtype=dtype)
#1D launch kernel where each block gets its own program.
grid =lambda META:(min(NUM_SMS,triton.cdiv(M,META["BLOCK_SIZE_M"])*triton.cdiv(N, META["BLOCK
matmul_kernel_persistent[grid](
a,b，c，#
M,N，K，#
a.stride(0),a.stride(1),
b.stride(0),b.stride(1),
c.stride（θ),c.stride（1)，#
BLOCK_SIZE_M=configs[dtype]["BLOCK_SIZE_M"],
BLOCK_SIZE_N=configs[dtype]["BLoCK_SIZE_N"],
BLOCK_SIZE_K=configs[dtype]["BLOCK_SIZE_K"],
https://triton-lang.org/
````

## slide_0734

PDF 第 367 页下半页 · `resources/lecture/slides/slide_0734.png`

````text
Triton:Persistent Matmul:matmul_kernel_tma_persistent
def matmul_kernel_tma_persistent(a_desc_ptr,b_desc_ptr,c_desc_ptr,#
M,N,K，#
BLOCK_SIZE_M: tl.constexpr,
#
BLOCK_SIZE_N: tl.constexpr,
#
BLOCK_SIZE_K: tl.constexpr,
#
GROUP_SIZE_M: tl.constexpr,
#
FP8_oUTPUT:tl.constexpr,#
NUM_SMS:tl.constexpr):
dtype = tl.float8e4nv if FP8_oUTPUT else tl.float16
start_pid = tl.program_id（axis=0)
num_pid_m = tl.cdiv(M,BLocK_SIZE_M)
num_pid_n =tl.cdiv（N,BLocK_SIZE_N)
k_tiles = tl.cdiv(K,BLoCK_SIZE_K)
num_tiles=num_pid_m *num_pid_n
https://triton-lang.org/
````

## slide_0735

PDF 第 368 页上半页 · `resources/lecture/slides/slide_0735.png`

````text
Triton:Persistent Matmul:matmul_tma_persistent
#Autotuner does not work with TMA. Use manual config.
configs={
torch.float8_e4m3fn:{
"num_warps":8
,torch.float16:{
"BLOCK_SIZE_M":128,"BLOCK_SIZE_N":256,"BLOCK_SIZE_K":64,"GROUP_SIZE_M":8,"num_Stage
"num_warps":8
#Check constraints
assert a.shape[1]==b.shape[1],"Incompatible dimensions"#b is transposed
assert a.dtype ==b.dtype,"Incompatible dtypes"
M,K=a.shape
N,K=b.shape
dtype=a.dtype
c=torch.zeros(（M,N),device=a.device,dtype=dtype)
desc_a=triton.tools.experimental_descriptor.create_2d_tma_descriptor(a.data_ptr(),M,K,
configs[dtype]["BLoCK_SIZE_K
a.element_size())
desc_b=triton.tools.experimental_descriptor.create_2d_tma_descriptor(b.data_ptr(),N,K,
configs[dtype]["BLoCK_SIZE_K'
b.element_size())
https://triton-lang.org/
````

## slide_0736

PDF 第 368 页下半页 · `resources/lecture/slides/slide_0736.png`

````text
Triton:Persistent Matmul:bench
def bench(K,dtype,reps=10）:
M=8192
N=8192
a=torch.randn((M,K),device="cuda",dtype=torch.float16).to（dtype)
b=torch.randn((K,N),device="cuda"，dtype=torch.float16).to(dtype)
b=b.T.contiguous()
proton.activate(e)
if cublas is not None:
for_in range(reps):
cublas_matmul(a,b)
time.s1eep(0.01)
if dtype == torch.float16:
for_in range(reps):
torch_matmul(a,b)
time.sleep(0.01)
for_in range(reps):
matmul(a,b.T)
time.sleep(0.01)
for_in range(reps):
matmul_persistent(a,b.T)
time.sleep(0.01)
if supports_tma():
for_in range（reps):
matmul_tma_persistent(a,b)
time.sleep(0.01)
https://triton-lang.org/
````

## slide_0737

PDF 第 369 页上半页 · `resources/lecture/slides/slide_0737.png`

````text
讲授内容
>Triton编程
>Triton（一）：简介
>Triton（二）：高级编程
>TileLang编程
>cuTile编程
````

## slide_0738

PDF 第 369 页下半页 · `resources/lecture/slides/slide_0738.png`

````text
讲授内容：Triton（二）
L.
Python API
1.
Triton MLIR Dialects and Ops
II. Going Further
````

## slide_0739

PDF 第 370 页上半页 · `resources/lecture/slides/slide_0739.png`

````text
triton
jit
Decorator for JIT-compiling a function using the Triton compiler.
autotune
Decoratorforauto-tuningatriton.jit'dfunction.
Decoratorfor specifying how thevaluesof certainmeta-parametersmay
heuristics
becomputed.
Anobjectthatrepresentsapossiblekernelconfigurationfortheauto-
Config
tuner to try.
https://triton-lang.org/
````

## slide_0740

PDF 第 370 页下半页 · `resources/lecture/slides/slide_0740.png`

````text
triton.language: Programming Model
tensor
RepresentsanN-dimensionalarrayofvaluesorpointers.
program_id
Returnstheidofthecurrentprograminstancealongthegivenaxis
Returnsthenumberofprogram instanceslaunched alongthegiven
axis.
https://triton-lang.org/
````

## slide_0741

PDF 第 371 页上半页 · `resources/lecture/slides/slide_0741.png`

````text
triton.language: Creation Ops
arange
Returns contiguous values within the half-open interval [start, end).
cat
Concatenate the givenblocks
Returnsa tensorfilledwiththescalarvalueforthegivenshapeand
full
dtype.
Returnsa tensorfilledwiththescalarvalueOforthegivenshapeand
zeros
dtype.
zeros_like
Returnsatensorofzeroswiththesameshapeand typeasagiventensor.
cast
Casts a tensor to thegiven dtype
https://triton-lang.org/
````

## slide_0742

PDF 第 371 页下半页 · `resources/lecture/slides/slide_0742.png`

````text
triton.language: Shape Manipulation Ops
broadcast
Triestobroadcast thetwogivenblockstoa commoncompatibleshape.
broadcast_to
Triestobroadcastthegiven tensortoa newshape.
expand_dims
Expandtheshapeofatensor,byinsertingnewlength-1dimensions.
interleave
Interleavesthevaluesoftwotensorsalongtheirlastdimension.
join
Join thegiven tensorsina new,minor dimension.
permute
Permutesthedimensionsofatensor.
ravel
Returnsacontiguousflattenedviewofx
Returnsatensorwiththesamenumberofelementsasinputbutwith
reshape
theprovided shape.
split
Splitatensorintwoalongitslastdim,whichmusthavesize2.
trans
Permutesthedimensionsofatensor.
view
Returnsatensorwiththesameelementsasinputbutadifferentshape.
https://triton-lang.org/
````

## slide_0743

PDF 第 372 页上半页 · `resources/lecture/slides/slide_0743.png`

````text
triton.language: Linear Algebra Ops
dot
Returnsthematrixproductoftwoblocks.
dot_scaled
Returnsthematrixproductoftwoblocksinmicroscalingformat.
https://triton-lang.org/
````

## slide_0744

PDF 第 372 页下半页 · `resources/lecture/slides/slide_0744.png`

````text
triton.language: Memory/Pointer Ops
Returna tensorofdatawhosevaluesareloadedfrommemoryat
load
locationdefinedbypointer:
store
Storeatensorofdata intomemorylocationsdefinedbypointer.
make_block_ptr
Returnsapointertoablockinaparenttensor
advance
Advanceablockpointer
https://triton-lang.org/
````

## slide_0745

PDF 第 373 页上半页 · `resources/lecture/slides/slide_0745.png`

````text
triton.language: Indexing Ops
flip
Flipsatensorxalongthedimensiondim.
Returnsa tensorofelementsfromeitherxory,dependingon
where
condition.
Transforms the indices of arow-major size_i*size_jmatrixinto theindices
swizzle2d
ofacolumn-majormatrixforeachgroupofsize_grows.
https://triton-lang.org/
````

## slide_0746

PDF 第 373 页下半页 · `resources/lecture/slides/slide_0746.png`

````text
triton.language: Math Ops
abs
Computestheelement-wiseabsolutevalueofx.
cdiv
Computestheceilingdivisionofxbydiv
ceil
Computestheelement-wiseceil ofx
clamp
Clampstheinputtensorxwithin therange[min,max].
cos
Computes the element-wise cosine ofx
Computes the element-wiseprecise division(rounding to nearestwrt the
div_rn
IEEEstandard)ofxandy
erf
Computestheelement-wiseerrorfunctionofx
https://triton-lang.org/
````

## slide_0747

PDF 第 374 页上半页 · `resources/lecture/slides/slide_0747.png`

````text
triton.language: Math Ops
exp
Computestheelement-wiseexponentialofx.
exp2
Computes the element-wise exponential(base 2) of x
fdiv
Computestheelement-wisefastdivisionofxand y
floor
Computestheelement-wisefloorofx
fma
Computestheelement-wisefusedmultiply-addof x,y，andz
1og
Computestheelement-wisenatural logarithmofx
1og2
Computestheelement-wiselogarithm(base2)of x
https://triton-lang.org/
````

## slide_0748

PDF 第 374 页下半页 · `resources/lecture/slides/slide_0748.png`

````text
triton.language: Math Ops
maximum
Computestheelement-wisemaximumofxandy
minimum
Computestheelement-wiseminimumofxandy
rsqrt
Computestheelement-wiseinversesquarerootofx
sigmoid
Computes the element-wisesigmoid ofx.
sin
Computestheelement-wisesineofx
softmax
Computestheelement-wisesoftmaxofx.
sqrt
Computestheelement-wisefastsquarerootofx.
Computestheelement-wiseprecisesquareroot(roundingtonearestwrtthe
sqrt_rn
IEEE standard) of x.
Computestheelement-wisemostsignificantNbitsof the2N-bitproductof
umulhi
xandy.
https://triton-lang.org/
````

## slide_0749

PDF 第 375 页上半页 · `resources/lecture/slides/slide_0749.png`

````text
triton.language: Reduction Ops
Returnsthemaximumindexofallelementsintheinputtensoralongthe
argmax
provided axis
Returnstheminimumindexofallelementsintheinputtensoralongthe
argmin
providedaxis
Returnsthemaximumofallelementsintheinputtensoralongtheprovided
xew
axis
Returnstheminimumofallelementsintheinputtensoralongtheprovided
min
axis
Appliesthecombine_fntoallelementsininputtensorsalongtheprovided
reduce
axis
sum
Returnsthesumofallelementsintheinputtensoralongtheprovidedaxis
Returnsthexorsum of all elementsintheinputtensoralongtheprovided
xor_sum
axis
https://triton-lang.org
````

## slide_0750

PDF 第 375 页下半页 · `resources/lecture/slides/slide_0750.png`

````text
triton.language: Scan/Sort Ops
Applies the combine_fn to each elementswith a carry in input
associative_scan
tensors alongtheprovidedaxisand update thecarry
Returnsthecumprodofallelementsintheinputtensoralongthe
cumprod
provided axis
Returnsthecumsum ofall elements in theinput tensoralong the
cumsum
provided axis
computes anhistogrambased oninput tensorwithnum_binsbins,
histogram
thebinshaveawidthof1andstartat0.
sort
Sorts a tensor along a specified dimension.
https://triton-lang.org/
````

## slide_0751

PDF 第 376 页上半页 · `resources/lecture/slides/slide_0751.png`

````text
triton.language: Atomic Ops
atomic_add
Performsanatomicaddatthememorylocationspecifiedbypointer
Performsanatomiclogicalandatthememorylocationspecifiedby
atomic_and
pointer.
Performsanatomiccompare-and-swapatthememorylocationspecified
atomic_cas
bypointer.
atomic_max
Performsanatomicmaxatthememorylocationspecified bypointer
atomic_min
Performsanatomicminatthememorylocationspecifiedbypointer
Performsanatomiclogicaloratthememorylocationspecifiedby
atomic_or
pointer.
Performsanatomicexchangeatthememorylocationspecifiedby
atomic_xchg
pointer.
atomic_xor
Performsanatomiclogicalxoratthememorylocationspecifiedby
pointer.
https://triton-lang.org/
````

## slide_0752

PDF 第 376 页下半页 · `resources/lecture/slides/slide_0752.png`

````text
triton.language: Random Number Generation
Givenaseed scalarand an offset block,returnsfourblocksofrandom
randint4x
int32.
Given a seed scalar and anoffsetblock,returns a singleblockofrandom
randint
int32.
Givena seed scalar and an offset block,returnsa blockof random
rand
f1oat32inU(0,1).
Givenaseedscalarand anoffset block,returnsa blockofrandom
randn
f1oat32inN(0,1).
https://triton-lang.org/
````

## slide_0753

PDF 第 377 页上半页 · `resources/lecture/slides/slide_0753.png`

````text
triton.language: Iterators
range
Iterator that countsupward forever.
static_range
Iteratorthatcountsupwardforever.
https://triton-lang.org/
````

## slide_0754

PDF 第 377 页下半页 · `resources/lecture/slides/slide_0754.png`

````text
triton.language: Inline Assembly
inline_asm_elementwise
Executeinlineassemblyovera tensor.
https://triton-lang.org/
````

## slide_0755

PDF 第 378 页上半页 · `resources/lecture/slides/slide_0755.png`

````text
triton.language: Compiler Hint Ops
debug_barrier
Insertabarriertosynchronizeall threadsinablock
Letthecompilerknowthatthevaluefirstvaluesininputare
max_constancy
constant.
Let the compilerknow that thevaluefirstvaluesininput are
max_contiguous
contiguous.
Let the compiler know that thevalues in input are all multiples of
multiple_of
value.
https://triton-lang.org/
````

## slide_0756

PDF 第 378 页下半页 · `resources/lecture/slides/slide_0756.png`

````text
triton.language: Debug Ops
static_print
Print the values at compile time.
static_assert
Assert thecondition atcompiletime.
device_print
Print thevalues atruntime from the device.
device_assert
Asserttheconditionatruntimefromthedevice.
https://triton-lang.org/
````

## slide_0757

PDF 第 379 页上半页 · `resources/lecture/slides/slide_0757.png`

````text
triton.testing
This class is used by the perf_report function to generate line
Benchmark
plotswithaconciseAPl.
do_bench
Benchmarktheruntimeoftheprovidedfunction.
do_bench_cudagraph
Benchmark theruntime of theprovided function.
perf_report
Marka functionforbenchmarking.
assert_close
Assertsthattwoinputsareclosewithin acertaintolerance.
https://triton-lang.org/
````

## slide_0758

PDF 第 379 页下半页 · `resources/lecture/slides/slide_0758.png`

````text
讲授内容：Triton（二）
1.
Python API
Ⅱ.
Triton MLIR Dialects and Ops
I. Going Further
````

## slide_0759

PDF 第 380 页上半页 · `resources/lecture/slides/slide_0759.png`

````text
Triton MLIR Dialects and Ops
Dialects
·‘triton_nvidia_gpu'Dialect
.‘triton_gpu'Dialect
.‘nvgpu'Dialect
·‘tt'Dialect
.‘amdgpu' Dialect
Dialect Ops
·TritonAMDGPUOps
·TritonGPUOps
.TritonOps
·TritonNvidiaGPUOps
.NVGPUOps
https://triton-lang.org/
````

## slide_0760

PDF 第 380 页下半页 · `resources/lecture/slides/slide_0760.png`

````text
Triton MLIR Dialects and Ops: Dialect Ops:
TritonNvidiaGPUOps
triton_nvidia_gpu.async_tma_copy_global_to_local
(triton::nvidia_gpu::AsyncTMACopyGlobalToLocalOp)
triton_nvidia_gpu.async_tma_copy_local_to_global
(triton::nvidia_gpu::AsyncTMACopyLocalToGlobalOp)
triton_nvidia_gpu.barrier_expect
(triton::nvidia_gpu::BarrierExpectOp)
triton_nvidia_gpu.cluster_arrive
(triton::nvidia_gpu::ClusterArriveOp)
https://triton-lang.org/
````

## slide_0761

PDF 第 381 页上半页 · `resources/lecture/slides/slide_0761.png`

````text
Triton MLIR Dialects and Ops: Dialect Ops:
TritonNvidiaGPUOps
triton_nvidia_gpu.cluster_wait
(triton::nvidia_gpu::ClusterWaitOp)
triton_nvidia_gpu.init_barrier
(triton::nvidia_gpu::InitBarrierOp)
triton_nvidia_gpu.inval_barrier
(triton::nvidia_gpu::InvalBarrierOp)
triton_nvidia_gpu.async_tma_store_wait
(triton::nvidia_gpu::TMAStoreWait)
https://triton-lang.org/
````

## slide_0762

PDF 第 381 页下半页 · `resources/lecture/slides/slide_0762.png`

````text
Triton MLIR Dialects and Ops: Dialect Ops:
TritonNvidiaGPUOps
triton_nvidia_gpu.wait_barrier
(triton::nvidia_gpu::WaitBarrierOp)
triton_nvidia_gpu.warp_group_dot
(triton::nvidia_gpu::WarpGroupDotOp)
triton_nvidia_gpu.warp_group_dot_wait
(triton::nvidia_gpu::WarpGroupDotWaitOp)
https://triton-lang.org/
````

## slide_0763

PDF 第 382 页上半页 · `resources/lecture/slides/slide_0763.png`

````text
Triton MLIR Dialects and Ops: Dialect Ops:
NVGPUOpS
V nvgpu.cluster_arrive (triton::nvgpu::ClusterArriveOp)
V nvgpu.cluster_id (triton::nvgpu::ClusterCTAIdOp)
V nvgpu.cluster_wait (triton::nvgpu::ClusterWaitOp)
nvgpu.fence_async_shared
(triton::nvgpu::FenceAsyncSharedOp)
V nvgpu.stmatrix (triton::nvgpu::StoreMatrixOp)
https://triton-lang.org/
````

## slide_0764

PDF 第 382 页下半页 · `resources/lecture/slides/slide_0764.png`

````text
Triton MLIR Dialects and Ops: Dialect Ops:
NVGPUOps
nvgpu.wgmma_commit_group
(triton::nvgpu:: WGMMACommitGroupOp)
V nvgpu.wgmma_fence (triton::nvgpu::WGMMAFenceOp)
V nvgpu.wgmma (triton::nvgpu::WGMMAOp)
nvgpu.wgmma_wait_group
(triton::nvgpu:: WGMMAWaitGroupOp)
https://triton-lang.org/
````

## slide_0765

PDF 第 383 页上半页 · `resources/lecture/slides/slide_0765.png`

````text
讲授内容：Triton（二）
Python API
Triton MLIR Dialects and Ops
IlI. Going Further
````

## slide_0766

PDF 第 383 页下半页 · `resources/lecture/slides/slide_0766.png`

````text
Going Further: Introduction
CUDA ProgrammingModel
TritonProgrammingModel
(ScalarProgram,BlockedThreads)
(BlockedProgram,ScalarThreads)
#pragma parallel
#pragma parallel
for（int m=0;m<M; m++)
for（int m =0;m<M; m += MB)
#pragma parallel
#pragma paralle1
for（int n=0;n<N;n++）{
for(int n =0;n<N;n += NB){
float acc=0;
float acc[MB, NB]=0;
for(int k=θ;k<K;k++)
for(int k=θ;k<K;k+=KB)
aCc+=A[m,k] *B[k, n];
aCC +=A[m:m+MB, k:k+KB]
B[k:k+KB，n:n+NB];
C[m，n]=acc;
C[m:m+MB, n:n+NB] = acC;
https://triton-lang.org/
````

## slide_0767

PDF 第 384 页上半页 · `resources/lecture/slides/slide_0767.png`

````text
Going Further: Using Triton's Debugging
Operations
VTriton includes four debugging operators that
allow users to check and inspect tensor values:
Vstatic_print and static_assert
are
intended  for
compile-time debugging.
Vdevice_print and device_assert are used for runtime
debugging.
https://triton-lang.org/
````

## slide_0768

PDF 第 384 页下半页 · `resources/lecture/slides/slide_0768.png`

````text
Going Further: Using the Interpreter
VPrint the intermediate results of each operation
using the Python print function.
VTo inspect an entire tensor, use print(tensor). To
examine
individual
tensor
values  at  idx,
use
print(tensor.handle.data [idx]).
https://triton-lang.org/
````

## slide_0769

PDF 第 385 页上半页 · `resources/lecture/slides/slide_0769.png`

````text
Going Further: Using the Interpreter
VAttach pdb for step-by-step debugging of the
Triton program:
TRITON_INTERPRET=1pdbmain.py
bmain.py:<linenumber>
https://triton-lang.org/
````

## slide_0770

PDF 第 385 页下半页 · `resources/lecture/slides/slide_0770.png`

````text
Going Further: Using the Interpreter
VImport the pdb package and set breakpoints in
the Triton program:
import triton
import triton.language as tl
importpdb
@triton.jit
def kernel(x_ptr,y_ptr,BLOCK_SIZE:tl.constexpr):
pdb.set_trace()
offs=tl.arange（O,BLOCK_SIZE)
x=tl.load（x_ptr+offs)
tl.store(y_ptr+offs,x)
https://triton-lang.org/
````

## slide_0771

PDF 第 386 页上半页 · `resources/lecture/slides/slide_0771.png`

````text
智源FlagOS公开课：
https://github.com/flagos-ai/opencourse
````

## slide_0772

PDF 第 386 页下半页 · `resources/lecture/slides/slide_0772.png`

````text
讲授内容
>Triton编程
>Triton（一）：简介
>Triton（二）：高级编程
>TileLang编程
>cuTile编程
````

## slide_0773

PDF 第 387 页上半页 · `resources/lecture/slides/slide_0773.png`

````text
TileLang编程
定位：简洁领域特定语言（DSL)，基于TVM编译器，专注高性能GPU/CPU内核开发
核心优势：Pythonic语法+底层优化，兼顾生产力与尖端性能
TileLanguage核心框架O
目标场景：GEMM、Dequant GEMM、FlashAttention、LinearAttention等内核
核心资源入口：GitHub、APIReference、Privacy政策
安装与配置
安装方式：pip安装、源码构建、夜间版本（NightlyVersion)
辅助配置：IDEConfigs、编译缓存(Compilecache)、轮子修复（Repairingwheels)、开发者快速重建（Fasterrebuild)
基础介绍:TheTileLanguage:ABriefIntroduction
核心知识与编程○
编程核心：ProgrammingInterfaces、瓦片式编程模型（Tile-basedProgrammingModel)、编译流程（CompilationFlow)
实用教程：调试（DebuggingTileLanguagePrograms)、性能优化自动调优技术(Auto-TuningTechniques)
ElementWiseOperators（元素级算子）
深度学习算子支持○
矩阵运算：GEMV（通用矩阵-向量乘法)、GEMM（通用矩阵-矩阵乘法，基于TileLibrary)
专项能力：Hopper平台FlashMLA高性能开发（WriteHighPerformanceFlashMLA)
LetStmt内联(LetStmt InlininginTileLang)
编译器内部机制
InjectFenceProxyPass优化
https://tilelang.com/
````

## slide_0774

PDF 第 387 页下半页 · `resources/lecture/slides/slide_0774.png`

````text
讲授内容
>Triton编程
>Triton（一）：简介
>Triton（二）：高级编程
>TileLang编程
>cuTile编程
````

## slide_0775

PDF 第 388 页上半页 · `resources/lecture/slides/slide_0775.png`

````text
cuTile编程
oss(Github)
Documentation
oSSs(Github)
Documentation
cuTilePythonGitHub
cuTilePython
TileGym Github
CUDATileIR
Comprehensive
Repository
Documentation
cuTilePython
Documentation
TileGym
CUDATileIR
Accesstheofficial cuTilePython
cuTile Python
Head to the GitHubrepository for
GitHubpagetoexplorethesource
Visit the complete cuTilePython
TileGymaCUDA Tilekernel library
Building CUDATile compilers and
code,contributetotheproject,
documentationpage to explore
that provides a rich collection of
libraries?Consult theCUDATileIR
and reportissues.Get the
detailedinformationon
kernel tutorials and examplesfor
documentationtogainadeep
completeAPl documentationto
installationPusage,code
tile-based GPU programming.It
technical understanding of the
ensureyouhavealltheresources
examples,and best practices,
also demonstrates how to
specificationrequiredfor
needed to implement and
providing everything youneed to
integrate CUDA Tile intoreal-
implementing and targeting the
optimize your tiled kernels.
effectively leverage the CUDATile
world large language models such
CUDA Tile programming model.
programmingmodel within your
asLlama 3andDeepSeekV2.
Python projects.
https://developer.nvidia.com/cuda/tile
````

## slide_0776

PDF 第 388 页下半页 · `resources/lecture/slides/slide_0776.png`

````text
cuTile Python
V核心定位：
√cuTilePython是基于TileIR的并行编程模型与Python领
域特定语言（DSL），用于NVIDIAGPU编程。
√自动利用 tensor cores、tensor memory accelerators 等高级
硬件特性，同时支持不同NVIDIAGPU架构的可移植性，无
需修改代码即可启用最新硬件功能。
https://github.com/NVIDIA/cutile-python
````

## slide_0777

PDF 第 389 页上半页 · `resources/lecture/slides/slide_0777.png`

````text
cuTile Python
√使用方式：
√用@ct.kernel装饰器标记Python函数作为内核入口点，内
核需通过ct.launchO由主机代码在GPU上调度执行；
√tile是块（block）本地的不可变多维数据集合，通过
ct.loadO和ct.storeO）与全局数组（array）进行数据交互，
支持 shape、dtype 等属性及reshape、transpose、算术运算
等操作；
√提供丰富的函数与操作，包括matmul、mma（矩阵乘加）
原子操作（如atomic_add）、数值计算（如 sin、exp）等。
https://github.com/NVIDIA/cutile-python
````

## slide_0778

PDF 第 389 页下半页 · `resources/lecture/slides/slide_0778.png`

````text
cuTile Python
V系统要求：
√需NVIDIADriverr580及以上版本；13.1版本的tileiras编译器仅
支持BlackwellGPU，该限制将在后续版本移除，完整要求可参考
官方prerequisites。
https://github.com/NVIDIA/cutile-python
````

## slide_0779

PDF 第 390 页上半页 · `resources/lecture/slides/slide_0779.png`

````text
cuTile Python
V代码结构：
V包含Python代码与C++扩展，Python部分提供API（如
cuda.tile模块下的kernel、launch、Tile 类等），C++扩展处理底
层CUDA交互、内核加载等功能，还包含编译流程（从AST到Tile
IR再到cubin生成）。
https://github.com/NVIDIA/cutile-python
````

## slide_0780

PDF 第 390 页下半页 · `resources/lecture/slides/slide_0780.png`

````text
cuTile Python Doc
内核特性：GPU程序，在逻辑块网格上并行执行
ect.kermel：标记Python函数为内核入口
1.编程模型与关键语法O
核心装饰器/函数：
ct.launch0：主机端队列内核执行（需传入流、网格、内核、参数）
辅助函数：ct.bid(o）（获取块ID）、ct.cdiv(0（计算网格大小）、ct.load()/ct.store(（数据在数组与tile间迁移）
导入方式：import cuda.tile asct
存储位置：全局内存
Arrays (数组)：
特性：可变、物理步幅内存布局、支持有限操作（主要是与tile间的数据加载/存储）
兼容类型：PyTorch张量、CuPy数组等（可从主机端传入内核）
2.数据结构(Arrays vs Tiles)
cuTilePython核心总览O
存在范围：仅内核代码中
Tiles:
特性：不可变、无定义存储、维度为编译时常量（需是2的幂）
支持操作：元素级算术、矩阵乘法、归约、形状操作等
定义内核函数（用ect.kernel装饰）
3.核心使用流程○
实现主机端函数：校验数组形状、计算网格大小
调用ct.launch启动内核
内核中通过ct.load(/ct.store(处理数据
4.资源支持O
关键入口：Quickstart页面（含安装说明、完整可运行示例）
https://docs.nvidia.com/cuda/cutile-python/
````

## slide_0781

PDF 第 391 页上半页 · `resources/lecture/slides/slide_0781.png`

````text
TileGym
VTileGym是一个CUDATile内核库，提供丰富的
基于tile 的GPU编程教程和示例，专注于高效
GPU内核构建及与LLM（如Llama3.1、
DeepSeekV2）的集成。
TileGym+
☆
````

## slide_0782

PDF 第 391 页下半页 · `resources/lecture/slides/slide_0782.png`

````text
TileGym
V核心特性包括：多样的CUDATile内核示例、深
度学习算子实现、性能基准测试工具、端到端
LLM集成案例。
V依赖CUDA 13.1 和NVIDIABlackwell架构GPU
支持通过pip安装，提供Docker配置选项。
https://github.com/NVIDIA/TileGym/
````

## slide_0783

PDF 第 392 页上半页 · `resources/lecture/slides/slide_0783.png`

````text
TileGym
V主要使用方式：探索src/tilegym/ops/中的内核示
例、运行tests/benchmark/的性能测试、通过脚本
运行LLM推理示例。
√采用MIT许可证，欢迎社区贡献，提供详细的测
试和贡献指南。
https://github.com/NVIDIA/TileGym
````

## slide_0784

PDF 第 392 页下半页 · `resources/lecture/slides/slide_0784.png`

````text
CUDA Tile IR
定位：简洁领域特定语言（DSL），基于TVM编译器
核心优势：Pythonic语法+底层优化，兼顾生产力与尖端性能
1.TileLanguageO
目标场景：GEMM、DequantGEMM、FlashAttention等GPU/CPU内核开发
核心模块：安装配置、编程接口/模型、编译流程、深度学习算子、编译器内部机制
资源支持：GitHub、APIReference、教程（调试、自动调优）
Tile相关核心技术总览O
定义：可移植的低级瓦片虚拟机+指令集，将GPU建模为瓦片式处理器
核心差异：区别于传统SIMT模型，原生支持瓦片（多维数组片段）级硬件编程
2.TileIRO
核心价值：抽象硬件细节+暴露GPU大规模并行性，提供稳定版本化代码生成目标
规范模块：编程模型、语法、类型系统、语义、二进制格式、内存模型、操作等
目标用户：构建/调试生成TileIR字节码的系统开发人员
https://docs.nvidia.com/cuda/tile-ir/latest/index.html
````

## slide_0785

PDF 第 393 页上半页 · `resources/lecture/slides/slide_0785.png`

````text
DOAODS
````
