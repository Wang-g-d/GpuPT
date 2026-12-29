# 第五课 · CUDA编程（三）

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0360

PDF 第 180 页下半页 · `resources/lecture/slides/slide_0360.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第五课：CUDA编程（三）
赵地
中科院计算所
2026年秋季学期
````

## slide_0361

PDF 第 181 页上半页 · `resources/lecture/slides/slide_0361.png`

````text
讲授内容
>Floating-Point Considerations
>GPU as Part of the PC Architecture
>Efficient Host-Device Data Transfer
>Computational Thinking
>Dynamic Parallelism
>CUDA libraries
````

## slide_0362

PDF 第 181 页下半页 · `resources/lecture/slides/slide_0362.png`

````text
讲授内容：Floating-Point Considerations
 Floating-Point Precision and Accuracy
)Numerical Stability
````

## slide_0363

PDF 第 182 页上半页 · `resources/lecture/slides/slide_0363.png`

````text
What is IEEE floating-point format?
- An industrywide standard for representing floating-
point numbers to ensure that hardware from different
vendors generate results that are consistent with each
other
- A floating point binary number consists of three parts:
- sign (S), exponent (E), and mantissa (M)
-Each (S, E,M) pattern uniquely identifies a floating point number
- For each bit pattern, its IEEE floating-point value is
derived as:
-value =(-1)s *M *{2E},where 1.0 ≤ M < 10.0B
- The interpretation of S is simple: S=0 results in a
positive number and S=1 a negative number
````

## slide_0364

PDF 第 182 页下半页 · `resources/lecture/slides/slide_0364.png`

````text
Normalized Representation
- Specifying that 1.0; ≤ M < 10.0; makes the
mantissa value for each floating point number
unique.
- For example, the only mantissa value allowed for 0.5, is M =1.0
-0.5=1.0B *2-1
-Neither 10.0B*2-2nor 0.1B*20qualifies
- Because all mantissa values are of the form
1.XX..., one can omit the "1." part in the
representation.
- The mantissa value. of 0.5, in a 2-bit mantissa is 00, which is derived by
omitting "1."from 1.00.
-Mantissa without implied 1 is called the fraction
````

## slide_0365

PDF 第 183 页上半页 · `resources/lecture/slides/slide_0365.png`

````text
Exponent Representation
- In an n-bit exponent
2'scomplement
Actual decimal
Excess-3
representation, 2n-1-1 is
added to its 2's complement
representation to form its
000
0
011
excess representation.
001
1
100
-See Table for a 3-bit
010
2
101
exponent representation
011
3
110
- A simple unsigned integer
100
(reserved pattern)
111
comparator can be used to
compare the magnitude of
101
-3
000
two FP numbers
110
-2
001
 Symmetric range for +/-
111
-1
010
exponents (111 reserved)
````

## slide_0366

PDF 第 183 页下半页 · `resources/lecture/slides/slide_0366.png`

````text
A simple, hypothetical 5-bit FP format
●Assume 1-bit S, 2-
2's
Actual
Excess-1
bit E, and 2-bit M
complement
decimal
00
0
01
o0.5D = 1.00β * 2-1
01
1
10
•0.5D = 0 00 00, where
10
(reserved
11
S = 0, E = 00, and M =
pattern)
(1.)00
11
-1
00
````

## slide_0367

PDF 第 184 页上半页 · `resources/lecture/slides/slide_0367.png`

````text
Representable Numbers
·The representable numbers
000
0
of a given format is the set
001
1
of all numbers that can be
010
2
exactly represented in the
011
3
format.
100
4
·See Table for representable
101
5
numbers of an unsigned 3-
110
6
bit integer format
111
7
````

## slide_0368

PDF 第 184 页下半页 · `resources/lecture/slides/slide_0368.png`

````text
Representable Numbers of a 5-bit
Hypothetical IEEE Format
Non-zero
Abruptunderflow
Gradual underflow
E
M
S=0
S=1
S=0
S=1
S=0
S=1
00
00
2-1
-(2-1)
0
0
0
0
01
2-1+1*2-3
-(2-1+1*2-3)
0
0
1*2-2
-1*2-2
10
2-1+2*2-3
-(2-1+2*2-3)
0
0
2*2-2
-2*2-2
11
2-1+3*2-3
-(2-1+3*2-3)
0
0
3*2-2
-3*2-2
01
00
20
-(2)
2
-(20)
20
-(2)
10
20+1*2-2
-(20+1*2-2)
20+1*2-2
-(20+1*2-2)
20+1*2-2
-(20+1*2-2)
10
20+2*2-2
-(20+2*2-2)
20+2*2-2
-(20+2*2-2)
20+2*2-2
-(20+2*2-2)
11
20+3*2-2
-(20+3*2-2)
20+3*2-2
-(20+3*2-2)
20+3*2-2
-(20+3*2-2)
10
00
21
-(21)
21
-(21)
21
-(21)
01
21+1*2-1
-(21+1*2-1)
21+1*2-1
-(21+1*2-1)
21+1*2-1
-(21+1*2-1)
10
21+2*2-1
-(21+2*2-1)
21+2*2-1
-(21+2*2-1)
21+2*2-1
-(21+2*2-1)
11
21+3*2-1
-(21+3*2-1)
21+3*2-1
-(21+3*2-1)
21+3*2-1
-(21+3*2-1)
11
Reservedpattern
````

## slide_0369

PDF 第 185 页上半页 · `resources/lecture/slides/slide_0369.png`

````text
Flush to Zero
-Treat all bit patterns with E=0 as
0.0
-This takes away several representable
numbers near zero and lump them all into
0.0
-For a representation with large M, a large
number of representable numbers will be
removed
````

## slide_0370

PDF 第 185 页下半页 · `resources/lecture/slides/slide_0370.png`

````text
Flush to Zero
No-zero
Flush to Zero
Denormalized
E
M
S=0
S=1
S=0
S=1
S=0
S=1
00
00
2-1
-(2-1)
0
0
0
0
10
2-1+1*2-3
-(2-1+1*2-3)
0
0
1*2-2
-1*2-2
10
2-1+2*2-3
-(2-1+2*2-3)
0
0
2*2-2
-2*2-2
11
2-1+3*2-3
-(2-1+3*2-3)
0
0
3*2-2
-3*2-2
01
00
2
-(2)
20
-(2)
20
-(20)
10
20+1*2-2
-(20+1*2-2)
20+1*2-2
-(20+1*2-2)
20+1*2-2
-(20+1*2-2)
10
20+2*2-2
-(20+2*2-2)
20+2*2-2
-(20+2*2-2)
20+2*2-2
-(20+2*2-2)
11
20+3*2-2
-(20+3*2-2)
20+3*2-2
-(20+3*2-2)
20+3*2-2
-(20+3*2-2)
10
00
21
-(21)
21
-(21)
21
-(21)
10
21+1*2-1
-(21+1*2-1)
21+1*2-1
-(21+1*2-1)
21+1*2-1
-(21+1*2-1)
10
21+2*2-1
-(21+2*2-1)
21+2*2-1
-(21+2*2-1)
21+2*2-1
-(21+2*2-1)
11
21+3*2-1
-(21+3*2-1)
21+3*2-1
-(21+3*2-1)
21+3*2-1
-(21+3*2-1)
11
Reserved pattern
````

## slide_0371

PDF 第 186 页上半页 · `resources/lecture/slides/slide_0371.png`

````text
Why is flushing to zero problematic?
-Many physical model calculations work
on values that are very close to zero
-Dark (but not totally black) sky in movie rendering
-Small distance fields in electrostatic potential
calculation
-Without Denormalization, these
calculations tend to create artifacts that
compromise the integrity of the models
````

## slide_0372

PDF 第 186 页下半页 · `resources/lecture/slides/slide_0372.png`

````text
Denormalized Numbers
-The actual method adopted by the
IEEE standard is called
"denormalized numbers'" or "gradual
underflow'
-The method relaxes the normalization
requirement for numbers very close to 0.
-Whenever E=o, the mantissa is no longer
assumed to be of the form 1.XX. Rather, it is
assumed to be O.XX: In general, if the n-bit
exponent is 0, the value is 0.M * 2 - 2 ^(n-1) + 2
````

## slide_0373

PDF 第 187 页上半页 · `resources/lecture/slides/slide_0373.png`

````text
Denormalization
No-zero
Flush to Zero
Denormalized
国
M
S=0
S=1
S=0
S=1
S=0
S=1
00
00
2-1
-(2-1)
0
0
0
0
01
2-1+1*2-3
-(2-1+1*2-3)
0
0
1*2-2
-1*2-2
10
2-1+2*2-3
-(2-1+2*2-3)
0
0
2*2-2
-2*2-2
11
2-1+3*2-3
-(2-1+3*2-3)
0
0
3*2-2
-3*2-2
01
00
2
-(2%)
2
-(2")
2
-(2%)
01
20+1*2-2
-(20+1*2-2)
20+1*2-2
-(20+1*2-2)
20+1*2-2
-(20+1*2-2)
10
20+2*2-2
-(20+2*2-2)
20+2*2-2
-(20+2*2-2)
20+2*2-2
-(20+2*2-2)
11
20+3*2-2
-(20+3*2-2)
20+3*2-2
-(20+3*2-2)
20+3*2-2
-(20+3*2-2)
10
00
21
-(21)
21
-(21)
21
-(21)
01
21+1*2-1
-(21+1*2-1)
21+1*2-1
-(21+1*2-1)
21+1*2-1
-(21+1*2-1)
10
21+2*2-1
-(21+2*2-1)
21+2*2-1
-(21+2*2-1)
21+2*2-1
-(21+2*2-1)
11
21+3*2-1
-(21+3*2-1)
21+3*2-1
-(21+3*2-1)
21+3*2-1
-(21+3*2-1)
11
Reserved pattern
````

## slide_0374

PDF 第 187 页下半页 · `resources/lecture/slides/slide_0374.png`

````text
IEEE 754 Format and Precision
-Single Precision
-1-bit sign, 8 bit exponent (bias-127 excess), 23
bit fraction
-Double Precision
-1-bit sign, 11-bit exponent (1023-bias excess),
52 bit fraction
-The largest error for representing a number is
reduced to 1/229 of single precision
representation
````

## slide_0375

PDF 第 188 页上半页 · `resources/lecture/slides/slide_0375.png`

````text
Special Bit Patterns
exponent
mantissa
meaning
11...1
#0
NaN
11...1
=0
(-1)s * 00
00...0
≠0
denormalized
00...0
=0
0
An o can be created by overflow, e.g., divided by zero. Any
representable number divided by +o or -o results in 0.
NaN (Not a Number) is generated by operations whose input
values do not make sense, for example, 0/o, O*o, ∞/∞, ∞ - ∞.
-Also used to for data that has not been properly initialized in a program.
 Signaling NaNs (SNaNs) are represented with most significant mantissa bit cleared
whereas quiet NaNs are represented with most significant mantissa bit set.
````

## slide_0376

PDF 第 188 页下半页 · `resources/lecture/slides/slide_0376.png`

````text
Floating Point Accuracy and Rounding
-The accuracy of a floating point arithmetic
operation is measured by the maximal error
introduced by the operation.
-The most common source of error in floating
point arithmetic is when the operation
generates a result that cannot be exactly
represented and thus requires rounding.
-Rounding occurs if the mantissa of the result
value needs too many bits to be represented
exactly.
````

## slide_0377

PDF 第 189 页上半页 · `resources/lecture/slides/slide_0377.png`

````text
Rounding and Error
- Assume our 5-bit representation, consider
1.0*2-2(0，00，01）+1.00*21(0，10，00)
exponent is 00 —→denorm
The hardware needs to'shift the mantissa bits in order to align
the correct bits with equal place value
0.001*21（0，00，0001）+1.00*21
（0，10，00)
The ideal result would be 1.001 * 21 (0, 10, 001) but this would
require 3 mantissa bits!
````

## slide_0378

PDF 第 189 页下半页 · `resources/lecture/slides/slide_0378.png`

````text
Rounding and Error
-In some cases, the hardware may
only perform the operation on a
limited number of bits for speed and
area cost reasons
-An adder may only have 3 bit positions in our
example so the first operand would be treated
as a 0.00
0.001*21（0，00，0001）+1.00*21
（0，10，00)
````

## slide_0379

PDF 第 190 页上半页 · `resources/lecture/slides/slide_0379.png`

````text
Error Measure
- If a hardware adder has at least two more bit
positions than the total (both implicit and explicit)
number of mantissa bits, the error would never be
more than half of the place value of the mantissa
-0.001 in our5-bit format
- We refer to this as 0.5 ULP (Units in the Last Place,
the value 2-23, which is approximately 1.192093e-
07.)
-If the hardware is designed to perform arithmetic and rounding operations
perfectly, the most error that one should introduce should be no more
than0.5ULP
-The error is limited by the precision for this case.
````

## slide_0380

PDF 第 190 页下半页 · `resources/lecture/slides/slide_0380.png`

````text
Order of Operations Matter
-Floating point operations are not
strictly associative
-The root cause is that some times a
very small number can disappear
when added to or subtracted from a
very large number:
(Large + Small) + Small ≠ Large + (Small + Small)
````

## slide_0381

PDF 第 191 页上半页 · `resources/lecture/slides/slide_0381.png`

````text
Algorithm Considerations
-Sequential sum
1.00*20+1.00*20+1.00*2-2+1.00*2-2
=1.00*21+1.00*2-2+1.00*2-2
=1.00*21+1.00*2-2
=1.00*21
- Parallel reduction
(1.00*20 +1.00*20) +(1.00*2-2+ 1.00*2-2)
= 1.00*21 + 1.00*2-1
= 1.01*21
````

## slide_0382

PDF 第 191 页下半页 · `resources/lecture/slides/slide_0382.png`

````text
Runtime Math Library
There are two types of runtime math operations
func (): direct mapping to hardware ISA
Fastbutlowaccuracy
Examples: __sin(x), -_exp(x), -_pow(x,y)
func() : compile to multiple instructions
-Slower but higher accuracy (o.5 ulp, units in the least place, or less)
Examples: sin(x), exp(x), pow(x,y)
The -use fast math compiler option forces
every func() to compile to
func ()
````

## slide_0383

PDF 第 192 页上半页 · `resources/lecture/slides/slide_0383.png`

````text
Make your program float-safe!
 Double precision likely have performance cost
Careless use of double or undeclared types may run more
slowly
Important to be explicit whenever you want single
precision to avoid using double precision where it is
not needed
Add 'f' specifier on float literals:
- foo =bar * 0.123;
// double assumed
foo= bar *0.123f;
// float explicit
Use float version of standard library functions
-foo = sin(bar);
// double assumed
foo
= sinf(bar）;
// single precision explicit
````

## slide_0384

PDF 第 192 页下半页 · `resources/lecture/slides/slide_0384.png`

````text
讲授内容：Floating-Point Considerations
① Floating-Point Precision and Accuracy
② Numerical Stability
````

## slide_0385

PDF 第 193 页上半页 · `resources/lecture/slides/slide_0385.png`

````text
Numerical Stability
-Linear system solvers may require
different ordering of floating-point
operations for different input values in
order to find a solution
-An algorithm that can always find an
appropriate operation order and thus a
solution to the problem is a numerically
stable algorithm
-An algorithm that falls short is numerically unstable
````

## slide_0386

PDF 第 193 页下半页 · `resources/lecture/slides/slide_0386.png`

````text
讲授内容
>Floating-Point Considerations
>GPU as Part of the PC Architecture
>Efficient Host-Device Data Transfer
>Computational Thinking
>Dynamic Parallelism
>CUDA libraries
````

## slide_0387

PDF 第 194 页上半页 · `resources/lecture/slides/slide_0387.png`

````text
Review - Typical Structure of a CUDA Program
Globalvariablesdeclaration
Function prototypes
__global_
void kernelone(..)
Main ()
- allocate memory space on the device - cudaMalloc(&d_GlblvarPtr, bytes )
- transfer data from host to device - cudaMemCpy(d_GibivarPtr,
G1...
executionconfigurationsetup
-kernel call-kernelone<<<execution configuration>>>( ags..);
- transfer results from device to host - cudamemCpy (h_GibivarPtr,..)
-optional:compare against golden(host computed) solution
Kernel-void kernelone(type args,..)
- variables declaration - -_local_-' -_shared_-
automatic variables transparently assigned toregisters or local memory
syncthreads()...
````

## slide_0388

PDF 第 194 页下半页 · `resources/lecture/slides/slide_0388.png`

````text
Bandwidth - Gravity of Modern Computer Systems
-The bandwidth between key
components ultimately dictates
system performance
-Especially true for massively parallel systems
processing massive amount of data
-Tricks like buffering, reordering and caching
can temporarily defy the rules in some cases
-Ultimately, the performance falls back to what
the "speeds and feeds" dictate
````

## slide_0389

PDF 第 195 页上半页 · `resources/lecture/slides/slide_0389.png`

````text
History: Classic PC architecture
- Northbridge connects 3
components that must
communicate at high
speed
-CPU, DRAM, video
CPU
-Video also needs to have
Memory
itside Bus
1st-class access to
DRAM
- Previous NvIDlA cards
South
TABus
are connected to AGP, up
to 2 GB/s transfers
- Southbridge serves as
a concentrator for
slower I/o devices
Core Logic Chipset
````

## slide_0390

PDF 第 195 页下半页 · `resources/lecture/slides/slide_0390.png`

````text
(Original) PCl Bus Specification
- Connected to the Southbridge
-Originally33MHz,32-bitwide,132MB/secondpeaktransferrate
-Morerecently 66MHz,64-bit,528MB/second peak
Upstream bandwidth remain slow for device (~256 MB/s peak)
-Sharedbuswith arbitration
-Winnerof arbitrationbecomesbusmaster and can connecttoCPUor DRAM
through the Southbridge and Northbridge
Host
(Root)
````

## slide_0391

PDF 第 196 页上半页 · `resources/lecture/slides/slide_0391.png`

````text
PCl as Memory Mapped I/O
-Pcl device registers
are mapped into the
Dev2
PCIDevice
CPU's physical
MemorySpace
Dev3
address space
-Accessed through
loads/ stores (kernel
mode)
App1
Data
-Addresses are
MainMemory
Space
assigned to the PCI
App2
Data
devices at boot time
-All devices listen for
their addresses
````

## slide_0392

PDF 第 196 页下半页 · `resources/lecture/slides/slide_0392.png`

````text
PCI Express (PCle)
- Switched, point-to-point
connection
-Each card has a
dedicated "link" to the
central switch, no bus
arbitration
-Packet switches
Switch
messages form virtual
channel
- Prioritized packets for
Qos
-E.g., real-time video
streaming
````

## slide_0393

PDF 第 197 页上半页 · `resources/lecture/slides/slide_0393.png`

````text
PCle 2 Links and Lanes
Each link consists of one or more
lanes
x1Link
x2Link
-Each lane is 1-bit wide (4 wires, each
2-wire pair can transmit 2.5Gb/s in
one direction)
Switch
Switch
-Upstream and downstream now
simultaneous and symmetric
-Each Link can combine 1, 2,4, 8, 12,
16 Ianes- x1, x2, etc.
Lane
- Each byte data is 8b/10b encoded
into 10bits with equal number of 1's
and 0's; net data rate 2 Gb/s per lane
eachway
-Thus, the net data rates are 250 MB/s
(x1) 500 MB/s (x2), 1GB/s (x4),2 GB/s
(x8), 4 GB/s (x16), each way
````

## slide_0394

PDF 第 197 页下半页 · `resources/lecture/slides/slide_0394.png`

````text
8/10 bit encoding
·Goal is to maintain DC
-00000000, 00000111,
11000001 bad
balance while have sufficient
state transition for clock
-01010101,11001100
poob
recovery:
·The difference of 1s and 0s in
- Find 256 good
a 20-bit stream should be ≤ 2
patterns among
1024 total patterns
There should be no more than
of 10 bits to encode
5 consecutive 1s or 0s in any
an 8-bit data
stream
- 20% overhead
````

## slide_0395

PDF 第 198 页上半页 · `resources/lecture/slides/slide_0395.png`

````text
PCle PC Architecture
- PCle forms the
interconnect backbone
-Northbridge and
Southbridge are both PCle
PCle
Link
switches
- Some Southbridge designs
have built-in PCi-PCle
MemoryBus
North
Frontside Bus
Bridge
bridge to allow old PCl
cards
- Some Pcle I/O cards are PCI
cards with a PCI-PCle bridge
pCle
Source: Jon Stokes, Pcl
Link
South
ATABus
Bridge
PCle
Express: An Overview
Link
-http://arstechnica.com/articl
PCle
Link
es/paedia/hardware/pcie.ars
````

## slide_0396

PDF 第 198 页下半页 · `resources/lecture/slides/slide_0396.png`

````text
PCle 3
-A total of 4 Giga Transfers per second in
each direction
-No more 8/10 encoding but uses a
polynomial transformation at the
transmitter and its inverse at the
receiver to achieve the same effect
-So the effective bandwidth is double of
PCle 2
````

## slide_0397

PDF 第 199 页上半页 · `resources/lecture/slides/slide_0397.png`

````text
PCle Data Transfer using DMA
- DMA (Direct Memory
Access) is used to fully
Main Memory (DRAM)
utilize the bandwidth of
an I/o bus
-DMA uses physical address for
source and destination
CPU
- Transfers a number of bytes
requested by Os
- Needs pinned memory
Global
DMA
-DMAhardwareismuchfaster
Memory
than CPU software and frees the
CPU for other tasks during the
GPU card
data transfer
(or other I/O cards)
````

## slide_0398

PDF 第 199 页下半页 · `resources/lecture/slides/slide_0398.png`

````text
Pinned Memory
- DMA uses physical
·lf a source or destination of
addresses
a cudaMemCpy() in the host
- The OS could
accidentally page out
memory is not pinned, it
the data that is being
needs to be first copied to a
read or written by a
DMA and page in
pinned memory - extra
another virtual page
overhead
into the same location
OcudaMemcpy is much faster
 Pinned memory
cannot not be paged
with pinned host memory
out
source or destination
````

## slide_0399

PDF 第 200 页上半页 · `resources/lecture/slides/slide_0399.png`

````text
Allocate/Free Pinned Memory
(a.k.a. Page Locked Memory)
-cudaHostAlloc ()
-Three parameters
- Address of pointer to the allocated memory
- Size of the allocated memory in bytes
- Option - use cudaHostAllocDefault for
now
-cudaFreeHost()
-One parameter
- Pointer to the memory to be freed
````

## slide_0400

PDF 第 200 页下半页 · `resources/lecture/slides/slide_0400.png`

````text
Using Pinned Memory
-Use the allocated memory and its pointer
the same way those returned by malloc () ;
-The only difference is that the allocated
memory cannot be paged by the OS
-The cudaMemcpy function should be about
2X faster with pinned memory
-Pinned memory is a limited resource whose
over-subscription can have serious
consequences
````

## slide_0401

PDF 第 201 页上半页 · `resources/lecture/slides/slide_0401.png`

````text
Important Trends
-Knowing yesterday, today, and
tomorrow
-The PC world is becoming flatter
-CPU and GPU are being fused together
-Outsourcing of computation is
becoming easier...
````

## slide_0402

PDF 第 201 页下半页 · `resources/lecture/slides/slide_0402.png`

````text
讲授内容
>Floating-Point Considerations
>GPU as Part of the PC Architecture
>Efficient Host-Device Data Transfer
>Computational Thinking
>Dynamic Parallelism
>CUDA libraries
````

## slide_0403

PDF 第 202 页上半页 · `resources/lecture/slides/slide_0403.png` · [查看配图](../../study/figures/slide_0403.png)

````text
讲授内容：Efficient Host-Device Data
Transfer
① Pinned Host Memory
Task Parallelism in CUDA
Overlapping Data Transfer with Computation
CUDA Unified Memory
````

## slide_0404

PDF 第 202 页下半页 · `resources/lecture/slides/slide_0404.png`

````text
CPU-GPU Data Transfer using DMA
- DMA (Direct Memory Access) hardware is used by
cudaMemcpy () for better efficiency
-Frees CPU for other tasks
- Hardware unit specialized to transfer a number of bytes requested by OS
I/omemorylocations)
- Uses system interconnect, typically Pcle in today's systems
CPU Main Memory (DRAM)
PCle
Global
DMA
Memory
GPU card
(or other I/O cards)
````

## slide_0405

PDF 第 203 页上半页 · `resources/lecture/slides/slide_0405.png`

````text
Virtual Memory Management
 Modern computers use virtual memory management
- Many virtual memory spaces mapped into a single physical memory
- Virtual addresses (pointer values) are translated into physical
addresses
Not all variables and data structures are always in the
physical memory
- Each virtual address space is divided into pages that are mapped
into and out of the physical memory
- Virtual memory pages can be mapped out of the physical memory
(page-out) to make room
- Whether or not a variable is in the physical memory is checked at
address translation time
````

## slide_0406

PDF 第 203 页下半页 · `resources/lecture/slides/slide_0406.png`

````text
Data Transfer and Virtual Memory
- DMA uses physical addresses
-When cudaMemcpy () copies an array, it is implemented as
one or more DMA transfers
-Address is translated and page presence checked for the
entire source and destination regions at the beginning of
each DMA transfer
-No address translation for the rest of the same DMA
transfer so that high efficiency can be achieved
The Os could accidentally page-out the data that is
being read or written by a DMA, and page-in another
virtual page into the same physical location.
````

## slide_0407

PDF 第 204 页上半页 · `resources/lecture/slides/slide_0407.png`

````text
Pinned Memory and DMA Data Transfer
-Pinned memory are virtual memory pages that
are specially marked so that they cannot be
paged out
-Allocated with a special system APl function call
a.k.a. Page Locked Memory, Locked Pages, etc.
CPU memory that serve as the source or
destination of a DMA transfer must be allocated
as pinned memory
````

## slide_0408

PDF 第 204 页下半页 · `resources/lecture/slides/slide_0408.png`

````text
CUDA data transfer uses pinned memory.
The DMA used by cudaMemcpy() requires that
any source or destination in the host memory is
allocated as pinned memory
-If a source or destination of a cudaMemcpy () in
the host memory is not allocated in pinned
memory, it needs to be first copied to a pinned
memory - extra overhead
cudaMemcpy () is faster if the host memory
source or destination is allocated in pinned
memory since no extra copy is needed
````

## slide_0409

PDF 第 205 页上半页 · `resources/lecture/slides/slide_0409.png`

````text
Allocate/Free Pinned Memory
cudaHostAlloc (), three parameters
-Address of pointer to the allocated memory
-Size of the allocated memory in bytes
-Option - use cudaHostAllocDefault for now
cudaFreeHost(), one parameter
-Pointer to the memory to be freed
````

## slide_0410

PDF 第 205 页下半页 · `resources/lecture/slides/slide_0410.png`

````text
Using Pinned Memory in CUDA
-Use the allocated pinned memory and its
pointer the same way as those returned by
malloc() ;
-The only difference is that the allocated
memory cannot be paged by the OS
-The cudaMemcpy () function should be
about 2X faster with pinned memory
- Pinned memory is a limited resource
-over-subscription can have serious consequences
````

## slide_0411

PDF 第 206 页上半页 · `resources/lecture/slides/slide_0411.png`

````text
Putting It Together - Vector Addition Host
Code Example
int main()
float *h_A， *h_B， *h_C;
cudaHostAlloc（(void **） &h_A， N* sizeof(float）,
cudaHostAllocDefault);
cudaHostAlloc（(void **） &h_B， N* sizeof(float）,
cudaHostAllocDefault);
cudaHostAlloc（(void **） &h_C， N* sizeof(float）,
cudaHostAllocDefault);
cudaMemcpy()runs 2x faster
````

## slide_0412

PDF 第 206 页下半页 · `resources/lecture/slides/slide_0412.png`

````text
讲授内容：EfficientHost-Device Data
Transfer
① Pinned Host Memory
 Task Parallelism in CUDA
Overlapping Data Transfer with Computation
CUDA Unified Memory
````

## slide_0413

PDF 第 207 页上半页 · `resources/lecture/slides/slide_0413.png`

````text
Serialized Data Transfer and Computation
-So far, the way we use
cudaMemcpy serializes data
transfer and GPU computation for
VecAddKernel()
Trans.A
Trans.B
Comp
Trans. C
time
Onlyuseone
PCleIdle
Only use one
direction,GPUidle
direction,GPU
idle
````

## slide_0414

PDF 第 207 页下半页 · `resources/lecture/slides/slide_0414.png`

````text
Device Overlap
-Some CUDA devices support device overlap
-Simultaneously execute a kernel while copying data
between device and host memory
int dev count;
cudaDeviceProp prop;
cudaGetDeviceCount( &dev_count) ;
for(int i = O; i < dev_count; i++）{
cudaGetDeviceProperties(&prop, i);
if (prop.deviceOverlap)
````

## slide_0415

PDF 第 208 页上半页 · `resources/lecture/slides/slide_0415.png` · [查看配图](../../study/figures/slide_0415.png)

````text
Ideal, Pipelined Timing
-Divide large vectors into segments
-Overlap transfer and compute of
adjacent segments
Trans
Trans
Comp
Trans
A.0
B.0
C.0=A.0+B.0
C.0
Trans
Trans
Comp
Trans
A.1
B.1
C.1 =A.1 + B.1
C.1
Trans
Trans
Comp
A.2
B.2
C.2=A.2+B.2
Trans
Trans
A.3
B.3
````

## slide_0416

PDF 第 208 页下半页 · `resources/lecture/slides/slide_0416.png`

````text
CUDA Streams
-CUDA supports parallel execution of
kernels and cudaMemcpy () with
"Streams"
-Each stream is a queue of operations
(kernel launches and cudaMemcpy () calls)
-Operations (tasks) in different streams
can go in parallel
-"Task parallelism"
````

## slide_0417

PDF 第 209 页上半页 · `resources/lecture/slides/slide_0417.png`

````text
Streams
- Requests made from the host code are put into
First-ln-First-Out queues
- Queues are read and processed asynchronously by the driver
and device
-- Driver ensures that commands in a queue are processed in
sequence. E.g., Memory copies end before kernel launch, etc.
host thread
cudaMemcpy()
FIFO
kernel launch
device sync
cudaMemcpy()
device driver
````

## slide_0418

PDF 第 209 页下半页 · `resources/lecture/slides/slide_0418.png`

````text
Streams cont.
-To allow concurrent copying and kernel
execution, use multiple queues, called
"streams"
-CUDA "events" allow the host thread to query and
synchronize with individual queues (i.e. streams).
host thread
Stream 0
Stream 1
Event
device driver
````

## slide_0419

PDF 第 210 页上半页 · `resources/lecture/slides/slide_0419.png`

````text
Conceptual View of Streams
PCle
PCle
up
down
CopyEngine
Kernel
Engine
MemCpyA.o
MemCpyA.1
MemCpy B.0
MemCpy B.1
Kernel0
Kernel 1
MemCpyC.o
MemCpyC.1
Stream 0
Stream 1
Operations (Kernel launches, cudaMemcpy () calls)
````

## slide_0420

PDF 第 210 页下半页 · `resources/lecture/slides/slide_0420.png`

````text
讲授内容：EfficientHost-Device Data
Transfer
① Pinned Host Memory
 Task Parallelism in CUDA
Overlapping Data Transfer with Computation
CUDA Unified Memory
````

## slide_0421

PDF 第 211 页上半页 · `resources/lecture/slides/slide_0421.png`

````text
Simple Multi-Stream Host Code
cudaStream t stream0, streaml;
cudaStreamCreate(&stream0);
cudaStreamCreate(&streaml);
float *d A0， *d B0， *d c0; // device memory for
stream o
float *d_Al, *d_Bl, *d_Cl; // device memory for
stream 1
// cudaMalloc(） calls for d_A0， d_B0, d_C0， d_Al,
d B1, d_C1 go here
````

## slide_0422

PDF 第 211 页下半页 · `resources/lecture/slides/slide_0422.png`

````text
Simple Multi-Stream Host Code (Cont.)
for (int i=0;i<n; i+=SegSize*2）{
cudaMemcpyAsync(d_Ao, h_A+i, SegSize*sizeof(float),., stream0);
cudaMemcpyAsync(d_B0， h_B+i， SegSize*sizeof(float),…， stream0);
vecAdd<<<SegSize/256， 256， 0， stream0>>>(d_A0， d_B0,.);
cudaMemcpyAsync(h_C+i， d_C0， SegSize*sizeof(float),…, stream0);
cudaMemcpyAsync(d_Al, h_A+i+SegSize, SegSize*sizeof(float),.;
streaml）;
cudaMemcpyAsync(d_Bl, h_B+i+SegSize, SegSize*sizeof(float),…;
stream1);
vecAdd<<<SegSize/256， 256， 0， stream1>>>(d_A1， d_B1， .);
cudaMemcpyAsync(d_Cl, h_C+i+SegSize, SegSize*sizeof(float),.
streaml);
?
````

## slide_0423

PDF 第 212 页上半页 · `resources/lecture/slides/slide_0423.png`

````text
A View Closer to Reality in Previous GPUs
PCle
PCle
up
down
Copy
KernelEngine
Engine
MemCpy A.0
Kernel 0
MemCpyB.0
Kernel 1
MemCpyC.0
MemCpyA.1
MemCpyB.1
MemCpy C.1
Stream 0
Stream
Operations (Kernel launches, cudaMemcpy () calls)
````

## slide_0424

PDF 第 212 页下半页 · `resources/lecture/slides/slide_0424.png`

````text
Not quite the overlap we want in some
GPUS
-C.0 blocks A.1 and B.1 in the copy
engine queue
Trans
Trans
Comp
Trans
A.0
B.0
C.0=A.0+B.0
C.0
Trans
Trans
Comp
Trans
A.1
B.1
C.1= A.1 + B.1
C.1
````

## slide_0425

PDF 第 213 页上半页 · `resources/lecture/slides/slide_0425.png`

````text
Better Multi-Stream Host Code
for（int i=0;i<n;i+=SegSize*2）{
cudaMemcpyAsync(d_A0， h_A+i， SegSize*sizeof(float),.， stream0);
cudaMemcpyAsync(d_B0, h_B+i, SegSize*sizeof(float),.， stream0);
cudaMemcpyAsync(d_Al，h_A+i+SegSize，SegSize*sizeof(float),.,
streaml);
cudaMemcpyAsync(d_Bl, h_B+i+SegSize, SegSize*sizeof(float),…,
streaml);
vecAdd<<<SegSize/256， 256，0， stream0>>>(d_A0， d_B0，）;
vecAdd<<<SegSize/256， 256，0， stream1>>>(d_A1，d_B1，.）;
cudaMemcpyAsync(h_C+i，d_co， SegSize*sizeof(float),.， streamo）;
cudaMemcpyAsync(h_C+i+SegSize, d_Cl, SegSize*sizeof(float),.;
streaml);
````

## slide_0426

PDF 第 213 页下半页 · `resources/lecture/slides/slide_0426.png`

````text
C.0 no longer blocks A.1 and B.1
PCle
PCle
dn
down
Copy
KernelEngine
Engine
MemCpyA.0
Kernel 0
MemCpy B.0
Kernel 1
MemCpyA.1
MemCpy B.1
MemCpyC.0
MemCpyC.1
Stream
Operations (Kernel launches, cudaMemcpyO calls)
````

## slide_0427

PDF 第 214 页上半页 · `resources/lecture/slides/slide_0427.png`

````text
Better, not quite the best overlap
-C.1 blocks next iteration A.0
and B.o in the copy engine
queue
Trans
Trans
Comp
Trans
A.0
B.0
C.0=A.0+
C.0
Iterationn
B.0
Trans
Trans
Comp
Trans
A.1
B.1
C.1= A.1 + B.1
C.1
Trans
Trans
Comp
Iterationn+1
A.2
B.2
C.2 = A.2
土
Trans
A.2
````

## slide_0428

PDF 第 214 页下半页 · `resources/lecture/slides/slide_0428.png`

````text
Ideal, Pipelined Timing
-Will need at least three buffers for
each original A, B, and C, code is
more complicated
Trans
Trans
Comp
Trans
A.0
B.0
C.0 = A.0 + B.0
C.0
Trans
Trans
Comp
Trans
A.1
B.1
C.1 =A.1 + B.1
C.1
Trans
Trans
Comp
A.2
B.2
C.2=A.2+B.2
Trans
Trans
A.3
B.3
````

## slide_0429

PDF 第 215 页上半页 · `resources/lecture/slides/slide_0429.png`

````text
Hyper Queues
-Provide multiple queues for each
engine
-Allow more concurrency by allowing
some streams to make progress for
an engine while others are blocked
A --B --C
A--B--C
P--Q--R
P --Q --R
X--Y--Z
X -- Y -- z
````

## slide_0430

PDF 第 215 页下半页 · `resources/lecture/slides/slide_0430.png`

````text
Wait until all tasks have completed
 cudaStreamSynchronize(stream id)
-Used inhostcode
- Takes one parameter - stream identifier
-Wait until all tasks in a stream have completed
- E.g., cudaStreamSynchronize(streamo)in host code ensures that all
tasksinthequeuesofstreamohavecompleted
- This is different from cudaDeviceSynchronize ()
-Alsoused inhostcode
-No parameter
cudaDeviceSynchronize() waits until all tasks in all streams have
completedfor thecurrentdevice
````

## slide_0431

PDF 第 216 页上半页 · `resources/lecture/slides/slide_0431.png`

````text
讲授内容：Efficient Host-Device Data
Transfer
① Pinned Host Memory
Task Parallelism in CUDA
Overlapping Data Transfer with Computation
CUDA Unified Memory
````

## slide_0432

PDF 第 216 页下半页 · `resources/lecture/slides/slide_0432.png`

````text
Data Prefetching in CUDA Unified
Memory
·Main purpose being to avoid page faults
·Establishes data locality, providing a mechanism
to improve the performance of the application
·Used to migrate data to a device or the host and
map page tables onto the processor before it
begins using data
·Most useful when the data is accessed from a
single processor
````

## slide_0433

PDF 第 217 页上半页 · `resources/lecture/slides/slide_0433.png`

````text
Data Prefetching CUDA APl
·cudaMemPrefetchAsy
Prefetching is an asynchronous
operation with respect to the
nc()
device, however the call may not
· Four parameters
be fully asynchronous with
Unified Memory
respect to the host .
Address of the memory
The destination processor must be
region to prefetch
a valid device ID
Size of the region to
or cudaCpuDeviceld, the later will
prefetch in terms of
prefetch the memory to the host.
bytes
If the prefetch processor is a GPU,
Destination processor
the device property
CUDA stream
cudaDevAttrConcurrentManagedAccess
must be nonzero.
````

## slide_0434

PDF 第 217 页下半页 · `resources/lecture/slides/slide_0434.png`

````text
Putting it all together
void function(int * data， cudaStream_t stream)
// data must've beenallocated with
cudaMallocManaged（ (void**） &data， N);
init(data,
N);
//Initdataonthehost
cudaMemPrefetchAsync(data, N * sizeof(int)， myGpuId,
stream) ;
//Prefetchtothedevice
kernel<<<...
stream>>>(dat
a，...);
// Execute on the device
cudaMemPrefetchAsync(data， N * sizeof(int)， cudaCpuDeviceId,
stream);//Prefetchtothehost
cudaStreamSynchronize(stream);
hostFunction(data， N);
````

## slide_0435

PDF 第 218 页上半页 · `resources/lecture/slides/slide_0435.png`

````text
CUDA Unified Memory - Memory Advisor
- Hints that can be provided to the driver
on how data will be used during runtime
- One example of when we can give an
advice is when data will be accessed
from multiple processors at the same
time
````

## slide_0436

PDF 第 218 页下半页 · `resources/lecture/slides/slide_0436.png`

````text
Memory Advisor CUDA APl
The destination processor must
cudaMemAdvise()
be a valid device ID
Four parameters
or cudaCpuDeviceld.
Unified Memory
Address of the
Available memory hints are:
memory region to
·cudaMemAdviseSetReadMostly
advise
·cudaMemAdviseSetPreferredLocati
Size of the region
on
to advise in terms
·cudaMemAdviseSetAccessedBy
of bytes
To unset the advice:
Memory advise
· cudaMemAdviseUnsetReadMostly
Destination
·cudaMemAdviseUnsetPreferredLoc
processor
ation
·cudaMemAdviseUnsetAccessedBy
````

## slide_0437

PDF 第 219 页上半页 · `resources/lecture/slides/slide_0437.png`

````text
Memory Advisor CuDA APl
cudaMemAdviseSetReadMostly:
This tells the UM driver that the memory region is mostly for reading purposes and occasionally
writing.
All read accesses from a processor will create a read only copy to be accessed.
Thedeviceargumentisignored.
WhenusedinconjunctionwithcudaMemPrefetchAsync()areadonlycopywill be createdinthe
specifieddevice.
cudaMemAdviseSetPreferredLocation:
ThistellstheUMdriverthepreferredlocationofthedata.
However thisdoesnotcauseimmediatedatamigration to thelocation,itonlyguides the
migrationpolicyfortheUMdriver.
If thedestinationprocessoris a GPU,then that GPUneeds a nonzerovalue for the deviceflag
cudaDevAttrConcurrentManagedAccess.
````

## slide_0438

PDF 第 219 页下半页 · `resources/lecture/slides/slide_0438.png`

````text
Memory Advisor CuDA APl
cudaMemAdviseSetAccessedBy:
 This tell the UM driver that the data will be accessed
by the specified processor.
 This advice does not cause immediate data migration
to the location, it only causes data to always be
mapped in the specified processor's pages.
It is useful to avoid page faulting, like when in a
multi-GPU system one device wants to access
another GPU's memory but migrating the data may
be more expensive than just reading it through the
PCIE link.
````

## slide_0439

PDF 第 220 页上半页 · `resources/lecture/slides/slide_0439.png`

````text
Putting it all together
void function(int * data,
//Prefetchtothe 2nd device.
cudaStream_t stream){
cudaSetDevice(myGpuIdl);
// data must be addressable by
// Execute read only operations
the Unified Memory driver.
kernel<<<...;
init(data，N);
//Init
stream>>>(data，...）;
dataon the host
//on the lst device.
cudaMemAdvise(data，N *
cudaSetDevice(myGpuId2);
sizeof(int),
/1
cudaMemAdviseSetReadMostly，0）;
Execute readonlyoperations
// Set the advice for read only.
kernel<<<...
cudaMemPrefetchAsync(data，N*
stream>>>(data，...）;
sizeof(int），myGpuId1,
//on the 2nddevice.
streaml);
//
Prefetch to the lst device.
cudaMemPrefetchAsync(data， N *
sizeof(int），myGpuId2,
stream2);
//
````

## slide_0440

PDF 第 220 页下半页 · `resources/lecture/slides/slide_0440.png`

````text
讲授内容
>Floating-Point Considerations
>GPU as Part of the PC Architecture
>Efficient Host-Device Data Transfer
>Computational Thinking
>Dynamic Parallelism
>CUDA libraries
````

## slide_0441

PDF 第 221 页上半页 · `resources/lecture/slides/slide_0441.png`

````text
Fundamentals of Parallel Computing
- Parallel computing requires that
- The problem can be decomposed into sub-problems that can be safely
solvedatthesame time
- The programmer structures the code and data to solve these sub-
problems concurrently
- The goals of parallel computing are
- To solve problems in less time (strong scaling), and/or
- To solve bigger problems (weak scaling), and/or
-To achieve better solutions (advancing science)
The problems must be large enough to justify parallel
computing and to exhibit exploitable concurrency.
````

## slide_0442

PDF 第 221 页下半页 · `resources/lecture/slides/slide_0442.png`

````text
Shared Memory vs. Message Passing
-We have focused on shared memory parallel
programming
-This is what CUDA (and OpenMP, OpenCL) is based on
support shared memory at the chip level
-The programming considerations of
message passing model is quite different!
you learned in this course
- Need to be aware of space-time constraints
````

## slide_0443

PDF 第 222 页上半页 · `resources/lecture/slides/slide_0443.png`

````text
Data Sharing
- Data sharing can be a double-edged sword
-Excessive data sharing drastically reduces advantage of parallel execution
- Localized sharing can improve memory bandwidth efficiency
- Efficient memory bandwidth usage can be achieved by
synchronizing the execution of task groups and
coordinating their usage of memory data
- Efficient use of on-chip, shared storage and datapaths
- Read-only sharing can usually be done at much higher
efficiency than read-write sharing, which often requires
more synchronization
- Many:Many, One:Many, Many:One, One:One
````

## slide_0444

PDF 第 222 页下半页 · `resources/lecture/slides/slide_0444.png`

````text
Synchronization
-Synchronization == Control Sharing
-Barriers make threads wait until all threads
catch up
-Waiting is lost opportunity for work
-Atomic operations may reduce waiting
- Watch out for serialization
-Important: be aware of which items of work
are truly independent
````

## slide_0445

PDF 第 223 页上半页 · `resources/lecture/slides/slide_0445.png`

````text
Parallel Programming Coding Styles -
Program and Data Models
Program Models
Data Models
SPMD
Shared Data
Master/Worker
Shared Queue
Loop Parallelism
DistributedArray
Fork/Join
These arenotnecessarily
mutually exclusive.
````

## slide_0446

PDF 第 223 页下半页 · `resources/lecture/slides/slide_0446.png`

````text
Program Models
- SPMD (Single Program, Multiple Data)
- All PE's (Processor Elements) execute the same program in
parallel, but has its own data
- Each PE uses a unique ID to access its portion of data
-Different PE can follow different paths through the same code
-This is essentially the CUDA Grid model (also OpenCL, MPl)
- SIMD is a special case - wARP used for efficiency
-Master/Worker
- Loop Parallelism
-Fork/Join
````

## slide_0447

PDF 第 224 页上半页 · `resources/lecture/slides/slide_0447.png`

````text
Program Models
- SPMD (Single Program, Multiple Data)
- Master/Worker (OpenMP, OpenACC, TBB)
- A Master thread sets up a pool of worker threads and a bag of tasks
-Workers execute concurrently, removing tasks until done
- Loop Parallelism (OpenMP, OpenACC, C++AMP)
-Loop iterations executein parallel
- FORTRAN do-all (truly parallel), do-across (with dependence)
- Fork/Join (Posix p-threads)
- Most general, generic way of creation of threads
````

## slide_0448

PDF 第 224 页下半页 · `resources/lecture/slides/slide_0448.png`

````text
Algorithm Structure
Start
Organize
Organizeby
Organize by
by Task
Data
Data Flow
Linear
Recursive
Linear
Recursive
Regular
Irregular
Task
Divide and
Geometric
Recursive
Pipeline
EventDriven
Parallelism
Conquer
Decomposition
Data
````

## slide_0449

PDF 第 225 页上半页 · `resources/lecture/slides/slide_0449.png`

````text
More on SPMD
- Dominant coding style of scalable parallel
computing
-MPI code is mostly developed inSPMDstyle
-Many OpenMP code is also in SPMD (next to loop parallelism)
- Particularly suitable for algorithms based on task parallelism and
geometric decomposition.
- Main advantage
- Tasks and their interactions visible in one piece of source code, no need
to correlated multiple sources
SPMD is by far the most commonly used pattern for
structuring massively parallel programs.
````

## slide_0450

PDF 第 225 页下半页 · `resources/lecture/slides/slide_0450.png`

````text
Typical SPMD Program Phases
-Initialize
-Establish localized data structure and communication channels
Obtain a unique identifier
-Each thread acquires a unique identifier,typically range from 0 to N-1,where N is the
number ofthreads.
-BothOpenMPandCUDAhavebuilt-insupportforthis.
- Distribute Data
-Decomposeglobaldataintochunksandlocalizethem,or
-Sharing/replicating major data structure using thread ID to associate subsetof the data
tothreads
- Run the core computation
-More details in next slide...
-Finalize
-Reconcile global data structure,prepare for the next major iteration
````

## slide_0451

PDF 第 226 页上半页 · `resources/lecture/slides/slide_0451.png`

````text
Core Computation Phase
-Thread IDs are used to differentiate
behavior of threads
-Use thread ID in loop index calculations to split loop
iterations among threads
-Potential for memory/data divergence
-Use thread ID or conditions based on thread ID to
branch to their specific actions
-Potential for instruction/execution divergence
Both can have very different performance results and
code complexity depending on the way they are done.
````

## slide_0452

PDF 第 226 页下半页 · `resources/lecture/slides/slide_0452.png`

````text
Making Science Better, not just Faster
or... in other words:
There will be no Nobel Prizes or Turing
Awards awarded for "just recompile" or
using more threads
````

## slide_0453

PDF 第 227 页上半页 · `resources/lecture/slides/slide_0453.png`

````text
As in Many Computation-hungry Applications
-Three-step approach:
Restructure the mathematical formulation
- Innovate at the algorithm level
- Tune core software for hardware
architecture
````

## slide_0454

PDF 第 227 页下半页 · `resources/lecture/slides/slide_0454.png`

````text
Conclusion: Three Options
- Good: "Accelerate" Legacy Codes
-Recompile/Run
-CallCUBLAS/CUFFT/thrust/matlab/PGIpragmas/etc.
=> good work for domain scientists (minimal cs required)
- Better: Rewrite / Create new codes
- Opportunity for clever algorithmic thinking
- Best: Rethink Numerical Methods & Algorithms
- Potential for biggest performance advantage
=>Interdisciplinary:requires CS and domain insight
=>Exciting time tobea computationalscientist
````

## slide_0455

PDF 第 228 页上半页 · `resources/lecture/slides/slide_0455.png`

````text
Think, Understand... then, Program
- Think about the problem you are trying to solve
- Understand the structure of the problem
- Apply mathematical techniques to find solution
- Map the problem to an algorithmic approach
- Plan the structure of computation
- Be aware of in/dependence, interactions, bottlenecks
- Plan the organization of data
-Be explicitly aware of locality, and minimize global data
- Finally, write some code! (this is the easy part )
````

## slide_0456

PDF 第 228 页下半页 · `resources/lecture/slides/slide_0456.png`

````text
Future Studies
- More complex data structures
-More scalable algorithms and building
blocks
-More scalable math models
-Thread-aware approaches
- More available parallelism
Locality-aware approaches
- Computing is becoming bigger, and everything is further away
````

## slide_0457

PDF 第 229 页上半页 · `resources/lecture/slides/slide_0457.png`

````text
讲授内容
>Floating-Point Considerations
>GPU as Part of the PC Architecture
>Efficient Host-Device Data Transfer
>Computational Thinking
>Dynamic Parallelism
>CUDA libraries
````

## slide_0458

PDF 第 229 页下半页 · `resources/lecture/slides/slide_0458.png`

````text
Dynamic Parallelism
·CUDA dynamic parallelism refers to the
ability of threads executing on the GPU to
launch new grids
````

## slide_0459

PDF 第 230 页上半页 · `resources/lecture/slides/slide_0459.png`

````text
Nested Parallelism
·Dynamic parallelism is useful for programming
applications with nested parallelism where each thread
discovers more work that can be parallelized
·Dynamic parallelism is particularly useful when the
amount of nested work is dynamically determined at
execution time, so enough threads cannot be launched
upfront
````

## slide_0460

PDF 第 230 页下半页 · `resources/lecture/slides/slide_0460.png`

````text
Applications of Dynamic Parallelism
·Applications whose amount of nested work
may be unknown before execution time:
·Nested parallel work is irregular (varies across threads)
·e.g.,graph algorithms(each vertex has a different
L(CC
#neighbors)
·e.g.,Bezier curves(each curve needs different
#points to draw)
·Nested parallel work is recursive with data-depdent
depth
·e.g., tree traversal algorithms (e.g., quadtrees and
octrees)
·e.g.,divide and conquer algorithms (e.g.,quicksort)
````

## slide_0461

PDF 第 231 页上半页 · `resources/lecture/slides/slide_0461.png`

````text
讲授内容
>Floating-Point Considerations
>GPU as Part of the PC Architecture
>Efficient Host-Device Data Transfer
>Computational Thinking
>Dynamic Parallelism
>CUDA libraries
````

## slide_0462

PDF 第 231 页下半页 · `resources/lecture/slides/slide_0462.png`

````text
讲授内容：CUDAlibraries
1
cuBLAS
cuSOLVER
cuFFT
Thrust
````

## slide_0463

PDF 第 232 页上半页 · `resources/lecture/slides/slide_0463.png`

````text
BLAS and cuBLAS
·BLAS (Basic Linear Algebra Subprograms) is a low-level linear
algebra library originally written in Fortran and standardized by
theBLASTechnical Forum
·It provides three levels of routines:
·Level1:ScalarandVector-Vectoroperations
·Example:Dot product and SAxPY
·Level2:Matrix-Vector operations
·Example:Matrix vector multiplication, solving a triangular system
·Level3:Matrix-Matrixoperations
·Example:GEMM
OcuBLAS is a BLAS implementation for CUDA devices
````

## slide_0464

PDF 第 232 页下半页 · `resources/lecture/slides/slide_0464.png`

````text
Data layout in cuBLAS
·There are two natural data layouts to
linearly store dense matrices:
A1,1
A1,2
A1,1
A1,2
A2,1
A2,2
Aij = A[i *cols +j]
·Row major order:
A2.1
A[0]  A[1]  A[2]  A[3]
·Eachrowis stored contiguously
Matrix A
Rowmajor order
Addressing in row
· Used by C, C++ and derivatives
with 0 indexing
major order
·Column mayor order:
·Each
column
is
stored
contiguously
A1,1
A1,2
A1,1A2,1
A1,2A2.2
Aij = A[j *rows + i]
·Used by Fortran and derivatives
A2,1
A2.2
A[1]  A[2]  A[3]  A[4]
cuBLAS uses column major order with
Matrix A
Column major
Addressing in
1indexing
forcompatibility
with
order
column major
with1indexing
order
Fortran numeric libraries
````

## slide_0465

PDF 第 233 页上半页 · `resources/lecture/slides/slide_0465.png`

````text
Creation and destruction of a cuBLAS
environment
cuBLAS needs an execution context to
·cublasHandle_t
store internal resources.This context
·Type used by cuBLAS to store contexts
needs tobe createdbefore executing
·cublasCreate(cublasHandle_t*handle)
any cuBLASroutine
·CreatesacuBLAScontext
·After
all
cuBLAS
executions
are
·Parameters:
finished
the
context
tneeds
be
·PointertocuBLAShandletocreate
destroyedtofreeresources
·cublasDestroy(cublasHandle_t handle)
· Creating
and
destroying
contexts
should
Ibe
considered
an
expensive
·Destroys a cuBLAS context
operation.
Recommended
that each
·Parameters:
threadandeachdevicehaveitsown
·cuBLAS handle with the context todestroy
context
cublasStatus_t
·Tocreateacontextinaspecificdevice
·Type usedby cuBLASfor reportingerrors
call cudaSetDevice before the creation
·Every cuBLAS returns an error status
````

## slide_0466

PDF 第 233 页下半页 · `resources/lecture/slides/slide_0466.png`

````text
cuBLAS streams APl and thread safety
·cublasSetStream():
●cuBLAS permits the use
of cuda streams
·Sets the stream tobe used by cuBLASfor
(cudaStream_t) for
subsequent computations
increasing resource
· Parameters:
usage and introduce
·cuBLAShandletoset thestream
other levels of
cudastreamtouse
parallelism
·cuBLASis a thread safe
 cublasGetStream():
library, meaning that the
·Gets the stream being used by cuBLAS
cuBLAS host functions
·Parameters:
can be called from
·cuBLAShandletoget thestream
multiple threadssafely
·pointer to cuda stream
````

## slide_0467

PDF 第 234 页上半页 · `resources/lecture/slides/slide_0467.png`

````text
cuBLAs APl naming convention for
BLAS routines
Each of the three levels of BLAS routines in cuBLAS have multiple interfaces
for the same operation, having the naming convention:
·cublas<t>operationwhere<t>isoneof:
·S for float parameters
·D for double parameters
·C for complex float parameters
·Z for complex double parameters
·Example: For the axpy operation(y[i] = αx[i] + y[i]), the available functions
are:
·cublasSaxpy, cublasDaxpy, cublasCaxpy, cublasZaxpy
````

## slide_0468

PDF 第 234 页下半页 · `resources/lecture/slides/slide_0468.png`

````text
cuBLAS memory API
·cuBLAS offers specialized data migration and copy
functions for strided matrix and vector transfers
·Available functions:
 cublasGetVector & cudaGetMatrix for device to host transfers
·cublasSetVector & cudaSetMatrix for host to device transfers
O cublas<t>copy for device to device transfers
·Useful for obtaining a row in a matrix with column
major order
````

## slide_0469

PDF 第 235 页上半页 · `resources/lecture/slides/slide_0469.png`

````text
cuBLAS memory API
cublasGetVector():
·Parameters:
·Number of elements to transfer in bytes
·Element size in bytes
·Source device pointer
A1,1
A1,1 A2.1
A1,1
A2,1
A2.2
·Stridetousefor thesourcevector
A2,1
A2,2
A[0A[1] A[2]A[3]
y[0]
y[1]
·Destination host pointer
Matrix A
Columnmajororder
Transferred datatoy
·Stridetousefor thedestinationvector
·Example
·cublasGetVector(2*sizeof(float), sizeof(float),A,
2,y, 1);
````

## slide_0470

PDF 第 235 页下半页 · `resources/lecture/slides/slide_0470.png`

````text
cuBLAS example: Conjugate Gradient
Algorithm:
·The Conjugate Gradient
1. ro = b - A *xo
method is an iterative method
2. po = ro
3.k=0
to compute an approximation
4.loop
for the solution of the linear
1.αk=
rk*rk
Pk*A*pk
algebraic system Ax = b
2. xk+1 = xk+ αkPk
·Assumptions:
3. rk+1 = rk- αkA *pk
4. if llrk+1ll2 < ε, break the loop
·Let A be a n * n symmetric and
5.βk=
rk+1*rk+1
positive definite matrix (all the
rk*rk
eigenvalues are positive)
6. pk+1 = rk+1 + βkPk
·Letbbe a n-dimensionalvector
7.k=k+1
5.return xk+1
````

## slide_0471

PDF 第 236 页上半页 · `resources/lecture/slides/slide_0471.png`

````text
cuBLAS implementation of the Conjugate
Gradient method
1.double zero = 0，minusOne = -1，one = 1， alpha = 0，beta = 0， rxr = 0， tmp;
2.cublasDcopy(handle，n，b，1，r，1);
//ro=b
3.cublasDgemv(handle，CUBLAS_OP_N，n，n， &minusOne，A， rows，x，l， &one，r，l);
//ro=b-A*xo
4.cublasDcopy(handle，n，r，1，P，l);
//po=ro
5.cublasDdot(handle， n， r， l， r， l， &rxr);
//r*rk
6.while(k<maxit）{
7
cublasDgemv(handle，CUBLAS_OP_N，n， n， &minusOne，A， rows，P，1， &zero， Axp，l）;
//A*Pk
cublasDdot(handle，n，p，1，Axp，1，&tmp）;
//pk*A*pk
9
alpha = rxr / tmp;
10.
cublasDaxpy(handle，n，&alpha，P，l，x，l);
//xk+1=xk+αkPk
````

## slide_0472

PDF 第 236 页下半页 · `resources/lecture/slides/slide_0472.png`

````text
cuBLAS implementation of the Conjugate
Gradient method
tmp = -alpha;
2.
cublasDaxpy(handle，n， &tmp， Axp， l，r，l);
// rk+1=rk-αkA*pk
3.
cublasDdot(handle，n， r，l，r，l， &tmp）;
1/rk*rk
if(sqrt(tmp）< epsilon） break;
5.
beta = tmp / rxr;
6.
rxr = tmp;
7
cublasDscal(handle， n， beta， P， l);
//βkPk
cublasDaxpy(handle， n， &one， r，l，p，l);
//Pk+1=rk+1+βkPk
9.
k +=k;
10.}
````

## slide_0473

PDF 第 237 页上半页 · `resources/lecture/slides/slide_0473.png`

````text
讲授内容：CUDAlibraries
①cuBLAS
cuSOLVER
cuFFT
Thrust
````

## slide_0474

PDF 第 237 页下半页 · `resources/lecture/slides/slide_0474.png`

````text
CUSOLVER
·cuSOLVER is linear algebra library with LAPACK-
like features focused on:
·Direct factorization methods for dense matrices
·Linear systems solving methods for dense and sparse
matrices
·Eigenvalue problems for dense and sparse matrices
·Refactorization techniques for sparse matrices
·Least square problems for sparse matrices
·ln cases where the sparsity pattern produces low
GPU utilization cuSOLVER provides CPU routines
to handle those sparse matrices
````

## slide_0475

PDF 第 238 页上半页 · `resources/lecture/slides/slide_0475.png`

````text
cuSOLVER dense APII
·cuSOLVER densematrices
·<T>is thedatatypeusedbythematrices:
routines are available
<T>
Type
under the cuSolverDN API
S
float
D
double
●cuSolverDN provides two
C
cuComplex
Z
cuDoubleComplex
different APls:
X
Generictype
· Legacy naming convention:
·<operation>is the operation to be performed,
·cusolverDn<T><operation
someexamplesare:
>
·portf for Cholesky factorization
·Generic naming convention:
·gesvd for theSvDdecomposition
●cusolverDn<operation>
·Example:
cusolverDnDportf calls the routine performing the
Choleskydecomposition formatricesoftypedouble
````

## slide_0476

PDF 第 238 页下半页 · `resources/lecture/slides/slide_0476.png`

````text
cuSolverDN dense APlll
ocuSolverDN assumes that matrices are stored in
column-major format
·The cuSolverDN generic APl provides 64bit support for
integer parameters
·The cuSolverDN generic APl uses the type
cudaDataType in the routines arguments to specify the
type of the input matrix
cudaDataType Type
CUDA_R_32F
Single precision real number
CUDA_R_64F
Double precision real number
CUDA_C_32F
Single precision complex number
CUDA_C_64F
Doubleprecisioncomplexnumber
````

## slide_0477

PDF 第 239 页上半页 · `resources/lecture/slides/slide_0477.png`

````text
cuSoLVER dense environment
·cuSolverDN
needsanexecution
·cusolverDnHandle_t
context to storeinternalresources.
·Type used by cuSolverDN to store contexts
handles
Thiscontextneedstobecreated
cusolverDnCreate(cusolverDnHandle_t*handle)
before executing any cuSolverDN
·CreatesacuSolverDNcontext
routine
·Parameters:
·AfterallcuSolverDNexecutionsare
Pointerto cuSolverDN handle to create
cusolverDnDestroy(cusolverDnHandle_thandle)
finishedthecontext needs tobe
·DestroysacuSolverDNcontext
destroyed to free resources
·Parameters:
·Tocreate acontextin a specific
·cuSolverDN handle with the context to destroy
cusolverStatus_t
device call cudaSetDevice before
·Typeusedby cuSoLVERforreporting
the creation
errors
````

## slide_0478

PDF 第 239 页下半页 · `resources/lecture/slides/slide_0478.png`

````text
cuSoLVER dense environment
·cuSolverDN routines don't allocate workspace memory by
themselves, the user needs to allocate the device workspace
·To find the size in bytes needed by a cuSolverDN routine, the
user must call:
·<routine>_bufferSize()
·The arguments of the function varies according to the routine
·<routine>is the name of the cuSolverDN routine
·Once the user allocates the workspace region the user can call
theroutine
·cuSolverDN routines accept an info parameter, if info is less
than 0 this tells the user that the i-th parameter (not counting
thehandle)is invalid
````

## slide_0479

PDF 第 240 页上半页 · `resources/lecture/slides/slide_0479.png`

````text
cuSolverDN streams APl and thread safety
·cuSolverDN permits the use
cusolverDnSetStream():
of cuda streams
· Sets the stream to be used by cuSolverDN
(cudaStream_t) for increasing
for subsequent computations
resource usage and introduce
·Parameters:
· cuSolverDN handle to set the stream
other levels of parallelism
·cuda stream touse
OcuSolverDN is a thread safe
cusolverDnGetStream():
library, meaning that the
· Gets the stream being used by cuSolverDN
cuSolverDN host functions
·Parameters:
can be called from multiple
·cuSolverDN handle to get the stream
threads safely
·pointertocudastream
````

## slide_0480

PDF 第 240 页下半页 · `resources/lecture/slides/slide_0480.png`

````text
cuSolverDN LU factorization with generic API
·Given a matrix A, the LU factorization is given by:
P *A =L *U
where P is a permutation matrix produced by the algorithm
with the row pivots. L is a lower triangular matrix with unit
diagonal and U is an upper triangular matrix.
·The matrix A is assumed to be in column-major order
·lf info=i and is positive, it means the factorization failed
and U(i,i) = 0
````

## slide_0481

PDF 第 241 页上半页 · `resources/lecture/slides/slide_0481.png`

````text
cuSolverDN LU factorization with generic APl
cusolverDnHandle_t handle;
//
cuSolverDN handle
//Create and initialize options struct:
cusolverDnParams_t params; // Routine
options
cusolverDnCreateParams(&params);
void* A;
//
cusolverDnSetAdvOptions(params,
Matrix to factorize
CUSOLVERDN_GETRF，CUSOLVER_ALG_O）;
int64_tm，n;
/
Rows
//Get the buffersize andallocateit:
and columns respectively
cusolverDnGetrf_bufferSize(handle, params,
int64_t* ipiv;
// Row
m， n， typeA，A， n， typeA， &workSize）;
pivots， vector of m elements
cudaMalloc（(void**）&buffer，workSize）;
size_t workSize;
//Workspace
//Computethefactorization
size in bytes
cusolverDnGetrf(handle, params, m, n,
void* buffer;
//
typeA， A， n， ipiv， typeA， buffer， workSize,
Workspace buffer
&info）;
cudaDataType typeA;
// Type of matrix A
// Destroy the options struct
int info=0;
//Info
cusolverDnDestroyParams(params);
parameter
````

## slide_0482

PDF 第 241 页下半页 · `resources/lecture/slides/slide_0482.png`

````text
cuSolverDN Cholesky factorization with
legacy API
cusolverDnHandle_t handle;
//cuSolverDN handle
·GivenamatrixA,the
double* A;
//Matrix to factorize
Choleskyfactorizationis
given by either of:
cublasFillMode_t uplo;
//Type indicating filling mode
int n;
// Number of rows
A=L*LH
and columns
A=UH*U
int workSize;
//Workspacesizein
WhereLisalowertriangular
bytes
matrix and Uis anupper
void* buffer;
//Workspace buffer
triangular matrix.
int info=0;
// Info parameter
·cuSolverDNusesafillmode
//Getthebuffersizeand allocateit:
parameter to determine
cusolverDnSpotrf_bufferSize(handle， uplo， n，A， n,
whichdecompositionto
&workSize);
compute
cudaMalloc（(void**） &buffer，workSize）;
·If info=i and is positive,it
//Computethefactorization
meansthefactorization
failed and U(i,i) = 0
cusolverDnDpotrf(handle， uplo n， A， n， buffer， workSize,
&info);
````

## slide_0483

PDF 第 242 页上半页 · `resources/lecture/slides/slide_0483.png`

````text
List of some available routines in
cuSolverDN
·Factorization:
potrf, potrs for Cholesky factorization and linear system solving,see
potrfBatched and potrsBatched for batchedversions
· getrf, getrs for Lu factorization and linear system solving
·geqrf for QR factorization
·sytrf for LDL factorization
Eigenvalue problems:
·gesvd for SVD decomposition
·syevdfor Eigenvaluedecomposition
·sygvdforgeneral Eigenvaluedecomposition
````

## slide_0484

PDF 第 242 页下半页 · `resources/lecture/slides/slide_0484.png`

````text
Compiling and linking against cuSoLVER
·ln order to compile and link against cuSOLVER, the
user needs to:
·Include the appropriate header in the required files
·#include <cusolverDn.h> for cuSOLVER dense functionality
·#include <cusolverSp.h> for cuSOLVER sparse functionality
·#include <cusolverRf.h> for cuSoLVER refactorization
functionality
·Link against the cuSOLVER library:
·For dynamic linking use the flag -lcusolver
·For static linking use the flags -lcusolver_static -llapack_static
````

## slide_0485

PDF 第 243 页上半页 · `resources/lecture/slides/slide_0485.png`

````text
讲授内容：CUDAlibraries
① cuBLAS
cuSOLVER
cuFFT
Thrust
````

## slide_0486

PDF 第 243 页下半页 · `resources/lecture/slides/slide_0486.png`

````text
Discrete Fourier Transform (DFT)
·Widely used in signal processing from astronomical radio
signals to image processing and many other areas
·The forward Discrete Fourier Transform is given by:
N-1
Xk
Xne-iwkn
where (xo,, xv-1) is the input signal, (Xo,..., Xv-1) the
2π
transformed signal, w :
and i the imaginary unit
N
·Given the transformed signal it's possible to recover the input
signal, this process is known as the inverse transform
````

## slide_0487

PDF 第 244 页上半页 · `resources/lecture/slides/slide_0487.png`

````text
Fast Fourier Transform (FFT) & cuFFT
·A fast method to compute the DFT of a signal, with computational
complexity of O(Nlog2 N) whereas the DFT has O(N2) complexity
·A cornerstone of numeric algorithms for its many applications and
speed
·cuFFT is CUDA implementation of several FFT algorithms
●cuFFT is especially fast for input sizes of 2a3b5c7d elements
OcuFFT provides 1D,2D and 3D transforms, as well as:
·C2C complexinput to complex output
·R2C real input to complex output
·C2R complex input to realoutput
·cuFFT provides Multi-GPU support trough the cuFFT Xt APl
````

## slide_0488

PDF 第 244 页下半页 · `resources/lecture/slides/slide_0488.png`

````text
cuFFT plans & environment
·Plans
 contain
necessary
·There exists 2 mains way to
information  to
compute
a
create plans:
transform, such as:
· Through the basic plan APl:
·The best algorithm to use for the
·cufftPlan1D, cufftPlan2D,
specified size
cufftPlan3D,cufftPlanMany
·Memory resources needed
by
·Aimed for easy setup
cuFFT to compute the transform
·Through theextensibleplanAPl:
·Plans need to be created
cufftCreate,cufftMakePlan1D,
cufftMakePlan2D,cufftMakePlan3D,
before
executing
the
cufftMakePlanMany,
transform and destroyed
cufftMakePlanMany64
aftert
the
user is done
·Aimed for customization and
using them
extensibility
````

## slide_0489

PDF 第 245 页上半页 · `resources/lecture/slides/slide_0489.png`

````text
cuFFT numeric data types
●cuFFT offers the following numeric types:
·cufftReal for single precision real numbers
·cufftDouble for double precision real numbers
·cufftComplex for single precision complex numbers
cufftDoubleComplexfordoubleprecisioncomplexnumbers
·For simplicity, the rest of the slides will use real and
complex for referring to cufftReal/cufftDouble and
cufftComplex/cufftDoubleComplex respectively
·For memory size considerations is important to note that:
sizeof(complex) = 2 * sizeof(real)
````

## slide_0490

PDF 第 245 页下半页 · `resources/lecture/slides/slide_0490.png`

````text
Data layout for 1D out-of-place transforms
·Out of place transforms have different memory regions for the input
and output signal
·Input and output sizes for each transform:
Type
Input size in bytes
Output size in bytes
C2C
N * sizeof(complex)
N * sizeof(complex)
C2R
(IN/2] + 1) * sizeof(complex)
N * sizeof(real)
R2C
N * sizeof(real)
(IN/2] + 1) * sizeof(complex)
·Custom strides in the layout causes cuFFT to overwrite the input
array in the C2R transform
·The size of the output array in R2C consists of [N/2↓ + 1 complex
numbers due to "Hermitan" redundancy property of the transform
````

## slide_0491

PDF 第 246 页上半页 · `resources/lecture/slides/slide_0491.png`

````text
Datalayout for 1D in-place transforms
·ln place transforms stores the output result in the input
array
·Array sizes for each transform:
Type
Array size in bytes
C2C
N *sizeof(complex)
C2R
(IN/2] + 1)* sizeof(complex)
R2C
(IN/2l + 1) * sizeof(complex)
·The sizes of C2R and R2C are due to the transform needs to hold at most (IN/2]+ 1)
complexnumbers
·In R2C only the first N realentries are filledwith input data,therest of the array is
allocatedfortheoutput
````

## slide_0492

PDF 第 246 页下半页 · `resources/lecture/slides/slide_0492.png`

````text
cuFFT extensible API
·Provided for customization
·cufftHandle
and extensibility compared
·Type used by cuFFT to store plans
to the basic API
·cufftCreate(cufftHandle*handle)
·Typical usage of the
·Creates a cuFFT handle
extensible APl:
·Parameters:
OInitialize cufftHandle
·Pointer tocuFFThandletocreate
·Make a plan
·cufftDestroy(cufftHandle handle)
·Compute transforms
·Destroys resources of a cuFFT plan
· Destroy the plan in
·Parameters:
cufftHandle
·cuFFThandlewiththecontexttodestroy
·Everyfunctionreturns an
cufftResult
error status with type
·Type used by cuFFT for reporting errors
cufftResult
·Every cuFFT returns an error status
````

## slide_0493

PDF 第 247 页上半页 · `resources/lecture/slides/slide_0493.png`

````text
cuFFT workspace memory
·cuFFT by default auto allocates on
plan creation the workspace
·cufftSetAutoAllocation():
memory needed for computations
·Sets if cuFFT should use
auto workspace allocation
OcuFFT allows the user toprovide the
·Parameters:
memory region to be used for the
·cufftHandle plan
workspace
handle
·To disable auto allocation, the user
·integer indicating
needs to call
whether to allocate
cufftSetAutoAllocation() after
workspace area,
cufftCreate() and before
0:false & 1:true
cufftMakeplan*()
````

## slide_0494

PDF 第 247 页下半页 · `resources/lecture/slides/slide_0494.png`

````text
cuFFT workspace memory
·If auto allocationhas beendisabled,
·cufftGetSize():
the user needs to:
·Gets the size in bytes needed by the cuFFT
·Getthesizeoftheworkspacearea
needed by cuFFT
plan
·Allocatedevicememorywiththesize
·Parameters:
Specified by cuFFT
·Setthememoryregiontobeusedby
·cufftHandle plan handle
theplan
·pointer to size_t variable to store the size
·Allocatingandsettingtheworkspace
memoryneeds tobe doneafterplan
cufftSetWorkArea():
creationandbeforeplanexecution
·Sets the memory region to be used by the
·cuFFTprovidesasimpleconfiguration
cuFFT plan
mechanismcalledaplanthatuses
·Parameters:
internalbuildingblockstooptimize
the transform for the given
·cufftHandleplan handle
configuration and theparticular GPU
·Pointer todevicememoryregion
hardware selected.
````

## slide_0495

PDF 第 248 页上半页 · `resources/lecture/slides/slide_0495.png`

````text
Creating cuFFT plans
●cuFFTallows1,2and3
·cufftMakePlan1d():
dimensional transforms
·Creates aplanfor a 1D transform
·Available plaining routines:
·Parameters:
·cufftMakePlan1d:for 1d
· cufftHandle plan handle
transforms
cufftMakePlan2d:for2d
·Sizeofthetransform
transforms
·cufftType type of the transform
cufftMakePlan3d:for3d
transforms
·Numberoftransformstoperforminbatch
·cufftMakePlanMany:for 1,2
·size_t pointer to the size inbytes of the
and3Dtransformswith
workspacearea
support for strided input and
·cufftType types:
outputmemorylayouts
·cufftMakePlanMany64:same
·CUFFT_R2C,CUFFT_C2R,CUFFT_C2Cfor
ascufftMakePlanManybut
single precision transforms
with64-bitsupportforsizes
and strides
·CUFFT_D2Z,CUFFT_Z2D,CUFFT_Z2Zfor
doubleprecisiontransforms
````

## slide_0496

PDF 第 248 页下半页 · `resources/lecture/slides/slide_0496.png`

````text
cuFFT plan and transform execution
· After plan creation the user ·cufftExec<t>():
can execute the transform
·Executes the transform specified by the plan:
·The execution function
·Parameters:
dependsonthetypeofthe
·cufftHandle plan handle
transform:
· pointer to input array
cufftExecC2C and
cufftExecZ2Zfor complex
· pointer to output array
to complex transforms
·(*) Transform direction:
·cufftExecR2C and
·CUFFT_FORWARDforforward transform
cufftExecD2Zforreal to
CUFFT_INVERSEfortheinversetransform
complex transforms
·(*)Thisargumentonly exists when<t>is
cufftExecC2R and
eitherC2CorZ2Z
cufftExecZ2Dforcomplex
·If theinput and outputpointers are the same
tocompreallextransforms
cuFFT will perform an in-place transform
````

## slide_0497

PDF 第 249 页上半页 · `resources/lecture/slides/slide_0497.png`

````text
cuFFT streams APl and thread safety
·cuFFT permits the use of cuda
·cufftSetStream():
streams (cudaStream_t) for
·Sets the stream to be
increasing resource usage and
used by cuFFT for
introduce other levels of
subsequent
parallelism
computations
OcuFFT is a thread safelibrary if
·Parameters:
functions host threads execute
ocuFFT handle to set
computations on different plans
the stream
and output memory regions
ocuda stream to use
````

## slide_0498

PDF 第 249 页下半页 · `resources/lecture/slides/slide_0498.png`

````text
Example: Cross correlation of two signals
cufftComplex *x，*y，*z;
// Allocate and initialize the signals
cufftHandle plan;
cufftCreate(&plan);
// Create the handle
cufftMakePlanld(plan， n，CUFFT_C2C ， 1）;
//Create the plan
cufftExecC2C(plan， x， x， CUFFT_FORWARD）;
//Compute the forward x
transform
cufftExecC2C(plan， Y， Y， CUFFT_FORWARD）;
// Compute the forward y
transform
// Launch a kernel executing z[i]=x[i] * y[i]
cufftExecC2C(plan， z，z，CUFFT_INVERSE）;
cufftDestroy(&plan);
// Destroy the plan
````

## slide_0499

PDF 第 250 页上半页 · `resources/lecture/slides/slide_0499.png`

````text
Compiling and linking against cuFFT
·ln order to compile and link against cuFFT,
the user needs to:
·lnclude the header "#include <cufft.h>" in the
appropriate files
·Link against the cuFFT library:
·For dynamic linking use the flag -lcufft
·For static linking and a version of cuda 9.0 or later
use the flags -lcufft_static
-lculibos
````

## slide_0500

PDF 第 250 页下半页 · `resources/lecture/slides/slide_0500.png`

````text
讲授内容：CUDAlibraries
① cuBLAS
cuSOLVER
cuFFT
Thrust
````

## slide_0501

PDF 第 251 页上半页 · `resources/lecture/slides/slide_0501.png`

````text
C++ STL
·C++Standard TemplateLibrary
· Example:
provides a set of type agnostic
#include <algorithm>
features as a way of simplifying
#include <vector>
C++ programming,some
examplesofthesefeaturesare:
// Creates int vector with lo elements
·Type agnostic data
std::vector<int> a(10);
structures: lists, map,
//Fill vector with 1098.1
vectors, etc.
·Type agnostic algorithms:
for(int i= 0；i< a.size();++i)
sort, fill, max, etc.
a[i] = a.size(） - i;
·Iterators for data structures
//Sortthevector
·C++STL features resideinside
std::sort(a.begin()，a.end());
the C++ namespace std
//avector now contains 1 2 3..10
````

## slide_0502

PDF 第 251 页下半页 · `resources/lecture/slides/slide_0502.png`

````text
Thrust
·Thrust is a C++ template library written for CuDA devices and based on the
C++ STL with the intention of simplifying certain aspects of the CUDA
programming model
·Thrust provides users with three main functionalities:
·The host and device vector containers
·A collection of parallel primitives such as, sort, reduce and
transformations
·Fancy iterators
·All Thrust functions and containersreside inside the thrust namespace
·Thrust allows either host or device execution
· Since thrust is a template library it doesn't need to be linked against a library
````

## slide_0503

PDF 第 252 页上半页 · `resources/lecture/slides/slide_0503.png`

````text
Thrust vector containers
·Thrust provides 2 vector containers:
· thrust::host_vector<T> for a vector stored in host memory
· thrust::device_vector<T> for a vector stored in device memory
·Containers features:
·Interoperability between the host_vector<T> and device_vector<T>, specifically:
·Memory transfers using the assign operator and constructors
·InteroperabilitywithSTLcontainers throughiterators
·APlsimilartotheSTLstd::vector
·Dynamic resizing of the container
·To use them include:
●#<include>"thrust/host_vector.h"
●#<include>"thrust/device_vector.h"
````

## slide_0504

PDF 第 252 页下半页 · `resources/lecture/slides/slide_0504.png`

````text
STL and Thrust Iterators
·Iterators provide a high-level
·Example:
abstractionfordataaccessto
thrust::host_vector<int> a(lo);
containers,specifically:
//Fillawith012..9
· Contains information of a
specificelementin the container
auto it= a.begin();// Iterator pointing to the
·Contains information on how to
first element
access otherelementsinthe
int tmp = *it;// Dereference the iterator， tmp
container
holds 0
·Thereareseveralkindsof
iteratorsforexample:
it =a.begin(） +5;// Iterator pointing to a[5]
·Randomaccessiterators,allows
++it;// Iterator pointing to a[6]
access to any element in the
container
*it = tmp;// Equivalent to performinga[6] = tmp;
·Bidirectionaliterators，allows
for（it =a.begin();it!= a.end();++it)
access tothepreviousandnext
element
std::cout<<*it<<std::endl;//Printacontents
·Forwarditerators,allowsaccess
*** It's important to observe that a.end() doesn't point to a[9], it
tothenextelement
referstoapositionpastthefinalelement
````

## slide_0505

PDF 第 253 页上半页 · `resources/lecture/slides/slide_0505.png`

````text
Example: Thrust vector containers
interoperability
#include<thrust/host_vector.h>
#include <thrust/device_vector.h>
#include <list>
//Declare and initialize STL list container
std::list<float> stl_list;
stl_list.push_back(3.14);
stl_list.push_back(2.71);
stl_list.push_back(0.）;
// Initialize thrust device vector with the STL list containing (3.14，2.71，0.}
thrust::device_vector<float> vector_D(stl_list.begin()， stl_list.end());
//Performcomputationsonvector_D
//Createhostvectorandcopybackresultstohostmemory
thrust::host_vector<float> vector_H = vector_D;
````

## slide_0506

PDF 第 253 页下半页 · `resources/lecture/slides/slide_0506.png`

````text
Thrust pointers and memory
· Thrust provides a pointer
·Example:
interface
thrust::device_ptr<T>tobe
#include <thrust/device_ptr.h>
used when data was
allocated using cudaMalloc
float*a;
or similar mechanisms
//Allocatedevicememory
·The thrust::device_ptr<T>
interfaceis compatiblewith
cudaMalloc（(void**)&a，1024 * sizeof(float)）;
allThrust algorithms and
//Initialize thrust pointer with a
allows similarsemantics as
thrust::device_ptr<float> a_thrust(a);
iterators
//Assign to a_thrust 0，0+2，2+2，…，2046
·To use Thrust device
pointer the user needs to
thrust::sequence(a_thrust，a_thrust + 1024，0,
include:
2）;
·#include
//Extract the pointer being used by a_thrust
<thrust/device_ptr.h>
float *b = thrust::raw_pointer_cast(a_thrust);
````

## slide_0507

PDF 第 254 页上半页 · `resources/lecture/slides/slide_0507.png`

````text
Thrust algorithms
·Provides common parallel algorithms like:
·Reductions
·Sorting
·Reorderings
Prefix-sums
·Transformations
·All Thrust algorithms have host and device implementations
·If an algorithm is invoked with an iterator, thrust will execute
the operation in the host or device according to the iterator
memory region
·Except for thrust::copy which can copy data between host and
device all other routines must have all its arguments reside in
the same place
````

## slide_0508

PDF 第 254 页下半页 · `resources/lecture/slides/slide_0508.png`

````text
Thrust transformations
#include <thrust/transform.h>
·Transformations apply afunction
toeachelementintheinputrange
and stores the result in the output
struct saxpy_functional{
range
float alpha;
·Existsadiversesetofavailable
float operator()(float &x,float &y){
transformations suchas:
return alpha *x + y;
othrust::transformappliesout-
of-placeafunctiontoeach
elementinadatarange
{
thrust::transform_if applies
out-of-placeafunctionifa
condition ismet
thrust::device_vector<float> a(1024);
●thrust::for_each applies in-
thrust::device_vector<float> b(1024);
placeaunaryfunction
thrust::device_vector<float> c(1024);
TouseThrusttransormation
algorithmstheuserneedsto
// Initialize a and b
include:
saxpy_functional saxpy;
●#include<thrust/transform.h>
saxpy.alpha = 2;
[]q +[]e=[1]o wod // :(<dxes ()ubaq ()ubaqq ()uae ()ubaqe)osue::snu
````

## slide_0509

PDF 第 255 页上半页 · `resources/lecture/slides/slide_0509.png`

````text
Thrust function objects
·Example:
algorithms
#include<thrust/functional.h>
#include <thrust/transform_reduce.h>
Bitwise_oporatofs
Gs.neralized_identity_o.perato.r:
thrust::device_vector<double> x;
double zero = 0;
double norm;
//Initializedata
//Compute x norm using the thrust::square (x * x)
and
thrust::plus (x + y)operators
norm = std::sqrt(thrust::transform_reduce(x.begin(),
x.end()，thrust::square <double>()，zero,
thrust::plus<double>()));
````

## slide_0510

PDF 第 255 页下半页 · `resources/lecture/slides/slide_0510.png`

````text
Thrust sorting routines
·Thrustprovides
·Example:
sorting algorithms for
#include <thrust/sort.h>
GPU namely:
● thrust::sort for
sortinganarray
.thrust::sort_by_key
thrust::device_vector<int> keys(4);
forsortinganarrayby
akey array
thrust::device_vector<double> values(4);
·Stable sorting
routines are also
//Initializedatawith:
available:
//
keys = {3， 1， 2， 7}
●thrust::stable_sort
· thrust::stable_sort_by
//
values={1.，2.，3.，4.}
_key
·To use Thrust sorting
//
Launchthrust sortingbykeyalgorithm
algorithms the user
needs toinclude
thrust::sort_by_key(keys.begin()， keys.end(), values.begin())
·#include
//Values after sorting:
<thrust/sort.h>
keys = {1， 2， 3， 7}
values = {2.， 3.， 1.， 4.}
````

## slide_0511

PDF 第 256 页上半页 · `resources/lecture/slides/slide_0511.png`

````text
Thrust fancy iterators
·Thrust provides a collection of
·Example:
special iterators to be usedby
#include <thrust/iterator/zip_iterator.h>
Thrustalgorithmsenhancing
language programmability:
thrust::device_vector<int> A;
.thrust::constant_iterator<T
thrust::device_vector<float> B;
>is an iterator with
constant value
Othrust::counting_iterator<T
auto begin =
thrust::make_zip_iterator(thrust::make_tuple(A.be
>is an iterator addressing
gin()，B.begin())）;
a range of numbers
autoend
=
· thrust::zip_iterator is an
thrust::make_zip_iterator(thrust::make_tuple(A.en
iterator zipping two
d(）;
B.end())）;
memory regions together
thrust::maximum< thrust::tuple<int,float>> max_op;
intoa singleobjectof
pairs
thrust::reduce(begin， lendast， init， max _op）;
````

## slide_0512

PDF 第 256 页下半页 · `resources/lecture/slides/slide_0512.png`

````text
Thrust execution policies and streams
·Executionpolicies
·Thrust allows the use of CUDA streams
gives users control
through the execution policy:
over certain runtime
execution decisions
● thrust::cuda::par.on(stream):
Commonexecution
·Sets the stream touseby theThrust algorithm
policies are:
· Parameters:
● thrust::seq for
·Stream to use
sequentialexecution
·To use this policy the user needs to include:
● thrust::omp::par for
parallel execution
·#include<thrust/system/cuda/execution_policy.h>
using the OpenMP
backend
·Example:
● thrust::cuda::par for
cudaStream_t stream;
CUDAexecution
● thrust::host for host
execution
thrust::sort(thrust::cuda::par.on(stream),
● thrust::device for
dev_vector.begin(),dev_vector.end())
device execution
````

## slide_0513

PDF 第 257 页上半页 · `resources/lecture/slides/slide_0513.png`

````text
DOAODS
````
