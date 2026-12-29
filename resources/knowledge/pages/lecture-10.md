# 第十三、十四课 · GPU架构简介（四）

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_1324

PDF 第 662 页下半页 · `resources/lecture/slides/slide_1324.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第十三、十四课：GPU架构简介（四）
赵地
中科院计算所
2026年秋季学期
````

## slide_1325

PDF 第 663 页上半页 · `resources/lecture/slides/slide_1325.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1326

PDF 第 663 页下半页 · `resources/lecture/slides/slide_1326.png`

````text
Scratchpad Memory and L1 Data Cache
VScratchpadMemory（暂存存储器，共享内存）和L1数据缓存
√硬件架构：2012年Minkin等人的专利
√每个lane（可以理解为硬件处理通道/流水线）对应一个存储
bank（存储体）;
√每个bank配备1个读端口+1个写端口（端口是内存与外部
电路的数据交互接口，1读1写意味着每个bank可以同时处理1
次读操作和1次写操作，提升了内存的并发访问效率）。
√共享内存是SRAM做的，按“lane对应bank、每个bank1读1写
端口”的方式设计，目的是让每个处理通道都能高效的读写自己
对应的内存区域。
````

## slide_1327

PDF 第 664 页上半页 · `resources/lecture/slides/slide_1327.png`

````text
Scratchpad Memory and L1 Data Cache
Vbank conflict
√触发条件
√多线程并发：至少2个线程同时发起内存访问；
V时间同步：这些访问发生在同一个时钟周期内（硬件的最
小操作时间单位）；
√目标重叠：所有线程都访问同一个bank；
√地址不同：线程要访问该bank内的不同存储位置（若访
问同一位置，属于“地址冲突”，不是bankconflict）。
√冲突的根源
√一个时钟周期内，单个bank的端口最多只能处理1次读操
作+1次写操作（或单读/单写）。
````

## slide_1328

PDF 第 664 页下半页 · `resources/lecture/slides/slide_1328.png`

````text
Scratchpad Memory and L1 Data Cache
VL1数据缓存（L1DataCache）核心功能的定义
VL1数据缓存的作用是：利用“程序访问数据的局部性”
（时间局部性：刚访问的数据可能再访问；空间局部
性：附近地址的数据可能被访问），把全局内存中近
期会用到的部分数据暂存到高速的L1缓存里，让处理
器不用每次都去访问慢速的全局内存，从而提升数据
访问速度。
````

## slide_1329

PDF 第 665 页上半页 · `resources/lecture/slides/slide_1329.png`

````text
Scratchpad Memory and L1 Data Cache
√部分架构中L1缓存的特殊设计
√原因：
√如果L1缓存存了“被内核修改过的数据”，多个GPU核
心的L1缓存里，同一数据的副本可能出现不一致（比如核
心A改了数据，核心B的L1缓存还是旧版本），会引发数
据错误。
√而只存“未被内核修改的只读数据”，就不会出现“数据被
修改后不一致”的问题，从而避开了缓存一致性缺失带来
的复杂问题。
V总得来说，这类L1缓存只存只读数据，是为了绕开GPU没
有缓存一致性的短板，避免数据错误。
````

## slide_1330

PDF 第 665 页下半页 · `resources/lecture/slides/slide_1330.png`

````text
Scratchpad Memory and L1 Data Cache
V访存合并（coalesced）
√触发条件
√访问主体：一个warp内的所有线程；
√地址范围：这些线程要访问的地址，都落在同一个L1缓存块里；
√缓存状态：这个L1缓存块当前不在L1缓存中（需要从下级存储加
载）。
√收益
√只需要向更低级缓存发送1个请求（而不是每个线程发一个请求）
原本一个warp的32个线程若分散访问不同缓存块，可能需要发32
个请求；而“合并访问”将多线程的请求合并为1个，大幅减少了
缓存请求的数量，既降低了访问延迟，也节省了内存带宽，是提
升GPU内存访问效率的关键优化方式之一。
````

## slide_1331

PDF 第 666 页上半页 · `resources/lecture/slides/slide_1331.png`

````text
Scratchpad Memory and L1 Data Cache
V非合并访问（uncoalesced）
√触发条件
访问主体：一个warp（GPU的基本并行线程单元）内的
线程；
√地址分布：这些线程要访问的地址，分散在不同的L1缓
存块中。
√结果：需要向更低级存储（如L2缓存、主存）生成多个内存
访问请求（每个被访问的缓存块都得单独发一个请求）。
````

## slide_1332

PDF 第 666 页下半页 · `resources/lecture/slides/slide_1332.png` · [查看配图](../../study/figures/slide_1332.png)

````text
Scratchpad Memory and L1 Data Cache
Load/StoreUnit
Arbiter
Pending
Tag Unit
Request
Table
Address
Crossbar
Load MissPath
Fill Unit
MMU
Write
Buffer
Data
10
Data Crossbar
StorePath
Register File
Figure 4.1: Unified L1 data cache and shared memory [Minkin et al., 2012]
````

## slide_1333

PDF 第 667 页上半页 · `resources/lecture/slides/slide_1333.png`

````text
Scratchpad Memory and L1 Data Cache
SRAM：ScratchpadMemory（共享内存）和L1 缓存的硬件
基础
√关键术语
直接映射访问（direct mapped access）：一种简单的地
址映射方式；内存地址直接对应到存储阵列的固定位置，
访问速度快（无需查找），常用于共享内存的直接访问；
√组相联缓存（setassociativecache）：缓存的一种组织方
式（介于“直接映射”和“全相联”之间）；将缓存分成多
个“组”，每个地址对应到固定组内的多个位置，既能平
衡访问速度，又能减少缓存冲突。
````

## slide_1334

PDF 第 667 页下半页 · `resources/lecture/slides/slide_1334.png`

````text
Scratchpad Memory and L1 Data Cache
VSRAM通过重新执行机制（replaymechanism）实现指令流水
线的非阻塞运行
√关键概念
√非阻塞接口（non-stallinginterface）：让处理器的指令
流水线（指令分“取指、译码、执行”等阶段并行执行的
流程）尽量不“卡住（stall）”，持续高效运转；
V重新执行机制（replaymechanism）：暂存未完成的内存
访问请求，后续重新执行的机制；
√处理场景：针对存储体冲突（多线程同周期访问同一
bank）和L1数据缓存缺失（要访问的数据不在L1缓存，
需从下级存储加载）。
````

## slide_1335

PDF 第 668 页上半页 · `resources/lecture/slides/slide_1335.png`

````text
Scratchpad Memory and L1 Data Cache
√SRAM通过重新执行机制（replaymechanism）实现指令流水线的非
阻塞运行
√运作逻辑
√如果直接等待解决bankconflict或加载L1缓存数据，会导致指
令流水线停滞（后续指令无法推进）；
√当遇到这两类问题时，先把当前未完成的访问请求暂存起来，让
指令流水线继续执行其他可处理的指令；
V等冲突解决、缓存数据加载完成后，再重新执行（重新执行）这
个暂存的请求，完成后续处理。
√总而言之，这种“非阻塞接口+重新执行机制”的组合，避免了指令
流水线因内存访问异常而停滞，让处理器能持续高效的执行指令，
提升了整体运行效率。
````

## slide_1336

PDF 第 668 页下半页 · `resources/lecture/slides/slide_1336.png`

````text
Scratchpad Memory and L1 Data Cache
√内存访问请求的第一步
√关键术语
√内存访问请求（memoryaccessrequest）：处理器执行“读数据
（load）”或“写数据（store）”操作时，发起的获取／写入数据
的请求；
V加载/存储单元（load/storeunit）：是指令流水线（处理器分阶
段并行执行指令的硬件结构）内部的功能模块，专门负责处理
“数据加载（从内存读数据到寄存器）”和“数据存储（从寄存器
写数据到内存）”这两类操作；
VL1缓存是处理器能直接访问的存储中速度最快、延迟最低的，把L1
作为访问的第一站，能优先尝试用L1里已缓存的数据（避免访问更
慢的下级存储），从而最大化内存访问的效率。
````

## slide_1337

PDF 第 669 页上半页 · `resources/lecture/slides/slide_1337.png`

````text
Scratchpad Memory and L1 Data Cache
VGPU中内存访问请求的组成
√关键术语
√内存访问请求（memoryaccessrequest）：GPU发起的“读
／写数据”的请求（针对一个warp，因为warp是GPU的基本
并行执行单元）；
V内存地址集合（setofmemoryaddresses）：一个warp包含
多个线程（比如32个），每个线程对应一个独立的内存地址
（即每个线程要访问的目标地址），这些地址共同组成一个
地址集合；
√操作类型（operationtype）：指该请求是“读操作（load,
从内存取数据到寄存器）”还是“写操作（store，从寄存器存
数据到内存）”。
````

## slide_1338

PDF 第 669 页下半页 · `resources/lecture/slides/slide_1338.png`

````text
Scratchpad Memory and L1 Data Cache
/GPU中内存访问请求的组成
√内存访问请求的完整构成
√一个GPU的内存访问请求，本质是一个warp内所有线程的
目标地址集合”+“本次请求的操作类型（读/写）"的组合。
√例如：一个32线程的warp要读数据，这个请求会包含32个
独立的内存地址（每个线程对应一个要读的地址），再加上
“读操作”这个类型标识，共同构成一次内存访问请求。
````

## slide_1339

PDF 第 670 页上半页 · `resources/lecture/slides/slide_1339.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
VGPU中共享内存（SharedMemory）的访问机制
√定义：
√在GPU架构中，ScratchpadMemory（暂存内存）通常
就是指共享内存（SharedMemory）
V片上、高速、用户可管理的内存（类似“可编程的L1缓
存"），用于线程块（ThreadBlock）内的线程间数据共
享。
````

## slide_1340

PDF 第 670 页下半页 · `resources/lecture/slides/slide_1340.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
VGPU中共享内存（SharedMemory）的访问机制
√仲裁器（Arbiter）的作用
√在Warp发起共享内存访问请求时，判断请求的地址是否会导致
Bank冲突。
√如果没有冲突：请求直接被处理，数据并行返回；
√如果有冲突：仲裁器会将请求拆分为多个“无冲突的子请求”，
分批次串行处理（这个过程称为：重新执行Replay）。
V当Warp访问共享内存时，仲裁器会检测请求地址是否导致Bank
冲突；若冲突，则拆分请求、串行处理，从而影响访问效率。
````

## slide_1341

PDF 第 671 页上半页 · `resources/lecture/slides/slide_1341.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
V共享内存Bank冲突的后续处理流程
V当仲裁器检测到“当前Warp的请求会引l发1个或多个Bank冲突”
时，会执行：
√将整个Warp的共享内存请求拆分为两部分，拆分的原则是：
让每一部分的子请求内部无Bank冲突（即同一批的线程访问
不同Bank）。
√拆分后，仲裁器会分两次处理这两部分请求（每次处理一批
无冲突的子请求）。
√总结：把“高冲突的批量请求”拆解为“低冲突／无冲突的子请
求”，通过“分批次处理”降低冲突的严重程度，但代价是访问
延迟增加（因为要处理多次）。
````

## slide_1342

PDF 第 671 页下半页 · `resources/lecture/slides/slide_1342.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√共享内存请求拆分后“第一部分”
√拆分后的第一部分请求：
√Warp（GPU基本执行单元）中一部分线程的地址；这部分地址对
应的访问是没有Bank冲突的（即这些线程访问的是不同的
Bank）。
√因为这部分请求无冲突，所以仲裁器会直接接收并处理，将其交
给缓存（这里实际是共享内存的存储模块）完成数据访问。
√之前提到“仲裁器拆分冲突请求”，拆分的目的是优先处理无冲突的
部分：
√无冲突的请求可以“并行处理”（每个Bank对应一个请求），效率
高；
√这部分不需要串行等待，能快速完成访问。
````

## slide_1343

PDF 第 672 页上半页 · `resources/lecture/slides/slide_1343.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
V共享内存请求拆分后“第二部分”的处理逻辑
√拆分后的第二部分请求：
√与“第一部分请求的地址”产生Bank冲突的那些地址
（即这些地址对应的线程，和第一部分线程访问了同一个
Bank) 。
/由于这部分存在冲突，仲裁器不会直接处理，而是将这部
分请求返回给GPU的指令流水线，需要重新执行（Replay
这部分的访问操作。
````

## slide_1344

PDF 第 672 页下半页 · `resources/lecture/slides/slide_1344.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√共享内存请求拆分后“第二部分”的处理逻辑
√假设Warp的32个线程中：
√第一部分：线程0-15（访问Bank0-15，无冲突）→被处理；
√第二部分：线程16-31（访问Bank0-15，和第一部分的Bank重复
→冲突）→被返回流水线重新执行；重新执行时，仲裁器可能把
（Bank8-15）”→先处理线程16-23（无冲突），再回退线程24-
31，直到全部完成。
V关键结论：第二部分的“回退重新执行”是GPU处理Bank冲突的核
心机制；通过多次拆分+分批次处理，把“高冲突的批量请求”拆解
为“多个无冲突的小请求”，代价是指令需要多次执行，增加了访问
延迟。
````

## slide_1345

PDF 第 673 页上半页 · `resources/lecture/slides/slide_1345.png` · [查看配图](../../study/figures/slide_1345.png)

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√共享内存请求重新执行（Replay）
VReplay（重新执行）：之前被返回给指令流水线的冲突请求
部分，后续再次执行的过程。
√共享内存访问的完整冲突处理流程：
√Warp发起请求→仲裁器检测冲突→拆分请求→处理
无冲突的第一部分→冲突的第二部分暂存并触发Replay
（重新执行）一重新执行时再次检测／拆分／处理，直到
所有请求完成。
````

## slide_1346

PDF 第 673 页下半页 · `resources/lecture/slides/slide_1346.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√共享内存访问“重新执行（Replay）机制”的面积－能耗权衡
√节省硬件面积（Area）：重新执行内存访问指令时，直接从
指令缓冲区（instructionbuffer）重新读取原指令（而非额
外设计硬件存储重新执行请求），这样可以减少芯片上的硬
件电路／存储资源占用，从而节省芯片物理面积。
V增加能耗（EnergyConsumption）：重新执行指令执行时，
需要重新访问大型寄存器文件（registerfile）：GPU的寄
存器文件很大，因为要同时为数千个线程存储私有数据，频
繁读取寄存器中的地址、参数等数据，会带来额外的能量消
耗。
````

## slide_1347

PDF 第 674 页上半页 · `resources/lecture/slides/slide_1347.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
V共享内存访问“重新执行（Replay）机制”的面积－能耗权衡
√GPU架构设计中，“重新执行机制”选择了“用能耗换硬件面
积”：
√好处：不用为暂存重新执行请求额外设计硬件，芯片更紧
凑、成本更低；
V代价：寄存器文件的重复访问会增加功耗，尤其在重新执
行次数多的场景下（比如严重Bank冲突时），能耗开销
更明显。
````

## slide_1348

PDF 第 674 页下半页 · `resources/lecture/slides/slide_1348.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
V共享内存重新执行机制的“能效优化替代方案”
√核心方案：“有限缓冲区+调度控制”
√在加载/存储单元（Load/StoreUnit，负责内存访问的硬
件模块）中，增加“有限的缓冲区”：专门用来暂存需要
重新执行的内存访问指令（不再从指令缓冲区重复读取）。
√当缓冲区空闲空间不足时，避免从指令缓冲区调度新的内
存访问操作：等缓冲区有空间后，再继续调度新请求。
````

## slide_1349

PDF 第 675 页上半页 · `resources/lecture/slides/slide_1349.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√共享内存重新执行机制的“能效优化替代方案”
√为什么这个方案更节能？
√之前的重新执行需要反复访问大型寄存器文件（能耗高）；
现在重新执行指令存在加载／存储单元的专用缓冲区里，无
需重复访问大寄存器，能耗大幅降低。
√“有限的缓冲区”是权衡：既不会因为缓冲区太大而占用过
多芯片面积（控制硬件成本），又能覆盖大部分重新执行场
景的暂存需求。
“暂停新调度”是为了避免缓冲区溢出，保证重新执行操作
有序完成，同时避免新请求涌入导致更混乱的调度、更高的
能耗。
````

## slide_1350

PDF 第 675 页下半页 · `resources/lecture/slides/slide_1350.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√共享内存请求“被接收部分”的访问优化（跳过标签查找）
√核心概念
“被仲裁器接收、无Bank冲突的那部分共享内存请求”
（比如拆分后的第一部分）。
VTaglookup（标签查找）+Tagunit（标签单元）：这是
缓存（如L1Cache）的标准操作，缓存需要通过“地址的
高位标签（Tag）”匹配缓存行，确认数据是否在缓存中、
以及具体位置，这个过程由Tagunit完成。
````

## slide_1351

PDF 第 676 页上半页 · `resources/lecture/slides/slide_1351.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√共享内存请求“被接收部分”的访问优化（跳过标签查找）
√核心概念
√Directmapped（直接映射）：共享内存（Scratchpad）
是直接映射的存储结构；地址的特定位直接对应共享内存
的物理存储位置（比如低几位对应Bank编号、中间位对
应Bank内的偏移），不需要“标签匹配”来定位数据。
√总结：因为共享内存是直接映射的（地址→存储位置是固定
对应关系），所以“被接收的请求部分”在访问时，可以直
接跳过Tagunit的标签查找步骤，直接定位到目标存储位置。
````

## slide_1352

PDF 第 676 页下半页 · `resources/lecture/slides/slide_1352.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
V当仲裁器（arbiter）接受一个共享内存加
载请求时，会在指令流水线内为寄存器堆
调度一次写回事件（write-backevent）；
V在无bank冲突的情况下，直接映射内存查
找的延迟是恒定的。
````

## slide_1353

PDF 第 677 页上半页 · `resources/lecture/slides/slide_1353.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√Tag单元：判定每个线程的请求映射
到哪一个bank（存储体）。
√地址交叉开关（addresscrossbar
④）：由其控制，把地址分发到数据
阵列内部的各个独立bank。
````

## slide_1354

PDF 第 677 页下半页 · `resources/lecture/slides/slide_1354.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
V数据阵列（dataarray
5）内的每个
bank宽度为32位。
V每个bank都配有独立译码器（own
decoder），从而可对本bank内的不同行
（row）进行独立访问。
````

## slide_1355

PDF 第 678 页上半页 · `resources/lecture/slides/slide_1355.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
VArbiter接收共享内存加载请求，调度write-back
event;
VTag单元判定请求落到哪个bank，地址经address
crossbar ④分发;
/各bank包含32位宽、自带译码器，可以独立访问
不同行；
√数据再经datacrossbar6返回到对应线程lane，
写入寄存器堆。
````

## slide_1356

PDF 第 678 页下半页 · `resources/lecture/slides/slide_1356.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
V数据经数据交叉开关
( data
crossbar）返回;
送回对应线程的线程通道（lane）；
最终存储到寄存器堆（registerfile）
````

## slide_1357

PDF 第 679 页上半页 · `resources/lecture/slides/slide_1357.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
V只有warp中处于活跃（active）状态线程
对应的lane，才会向寄存器堆写入一个值。
````

## slide_1358

PDF 第 679 页下半页 · `resources/lecture/slides/slide_1358.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
√假设共享内存查找为单周期延迟，那么一
个共享内存请求中被重新执行的部分，可
以在前一被接收部分之后的下一个周期，
访问L1缓存的仲裁器。
````

## slide_1359

PDF 第 680 页上半页 · `resources/lecture/slides/slide_1359.png`

````text
Scratchpad Memory and L1 Data Cache:
Shared Memory Access Operations
/如果该重新执行部分遇到bank冲突，重新
执行部分会被进一步拆分为：被接收部分、
重新执行部分。
````

## slide_1360

PDF 第 680 页下半页 · `resources/lecture/slides/slide_1360.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
√由于L1只缓存全局内存空间的一个子集，
标签单元（tagunit）需要检查数据是否存
在于缓存中。
````

## slide_1361

PDF 第 681 页上半页 · `resources/lecture/slides/slide_1361.png`

````text
Scratchpad Memory and L1 Data Cache:
CacheRead Operations
V数据阵列采用多bank组织，以便各个
warp能灵活访问共享内存；
/而对全局内存的访问则被限制为每个周期
只能访问一个缓存块。
````

## slide_1362

PDF 第 681 页下半页 · `resources/lecture/slides/slide_1362.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
/这一限制有助于在缓存数据量不变的前提
下减少标签存储开销；
/同时也是标准DRAM芯片的标准接口带来
的结果。
````

## slide_1363

PDF 第 682 页上半页 · `resources/lecture/slides/slide_1363.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V在Fermi和Kepler架构中，L1缓存块大小
为128字节；
V在Maxwell和Pascal架构中，每个缓存块
进一步划分为四个32字节扇区（sector）
[Liptay, 1968] [NVIDIA Corp.] 。
````

## slide_1364

PDF 第 682 页下半页 · `resources/lecture/slides/slide_1364.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
/32字节的扇区大小，对应于近期图形
DRAM芯片（如GDDR5）单次访问所能
读取的最小数据量。
````

## slide_1365

PDF 第 683 页上半页 · `resources/lecture/slides/slide_1365.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V每个128字节缓存块，由32个bank中同一
行上的32位条目组成。
````

## slide_1366

PDF 第 683 页下半页 · `resources/lecture/slides/slide_1366.png`

````text
Scratchpad Memory and L1 Data Cache:
CacheRead Operations
/加载/存储单元①计算内存地址，并按访
存合并规则，把一个warp的内存访问拆成
若干个合并访问，再送入仲裁器
/如果可用资源不足，仲裁器可能拒绝该请
求。
````

## slide_1367

PDF 第 684 页上半页 · `resources/lecture/slides/slide_1367.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V例如：当访问所映射到的缓存组（cache
set）中所有路（way）都忙，或待处理请
求表?中已无空闲条目时。
````

## slide_1368

PDF 第 684 页下半页 · `resources/lecture/slides/slide_1368.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
√假设已有足够资源处理一次缺失（miss）
仲裁器会请求指令流水线在若干周期后
（对应一次缓存命中的延迟）向寄存器堆
安排一次写回。
````

## slide_1369

PDF 第 685 页上半页 · `resources/lecture/slides/slide_1369.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
√与此同时，仲裁器还会请求标签单元
检查本次访问究竟是“缓存命中”还是“缓存
缺失”。
````

## slide_1370

PDF 第 685 页下半页 · `resources/lecture/slides/slide_1370.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V若为缓存命中，则在所有bank中访问数据
阵列5的相应行，并把数据经指令流水线
送回寄存器堆。
````

## slide_1371

PDF 第 686 页上半页 · `resources/lecture/slides/slide_1371.png` · [查看配图](../../study/figures/slide_1371.png)

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
√访问标签单元时，若判定请求触发缓存缺
失，仲裁器会通知加载/存储单元必须重新
执行该请求；
（同时把请求信息送入待处理请求表（PRT）
````

## slide_1372

PDF 第 686 页下半页 · `resources/lecture/slides/slide_1372.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V待处理请求表所提供的功能，与CPU缓存
系统中传统的缺失状态保持寄存器
（MSHR）[Kroft,1981] 类似。
````

## slide_1373

PDF 第 687 页上半页 · `resources/lecture/slides/slide_1373.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
图4.1中与该L1缓存架构配套的版本，与
传统MSHR有些相似。
````

## slide_1374

PDF 第 687 页下半页 · `resources/lecture/slides/slide_1374.png`

````text
Scratchpad Memory and L1 Data Cache:
CacheRead Operations
V用于数据缓存的传统MISHR，记录一次缓
存缺失的块地址，以及块内偏移、待写入
的关联寄存器等信息：待该块填入缓存时
使用。
√通过记录多个块偏移和寄存器，可支持对
同一缓存块的多次缺失。
````

## slide_1375

PDF 第 688 页上半页 · `resources/lecture/slides/slide_1375.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
图4.1中的PRT支持合并：
√发往同一缓存块的两个请求；
√记录所需信息，以通知指令流水线重新
执行哪一次被推迟的内存访问。
````

## slide_1376

PDF 第 688 页下半页 · `resources/lecture/slides/slide_1376.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
/图4.1所示的L1数据缓存采用虚拟索引、
虚拟标记（virtuallyindexedandvirtually
tagged) .
V相比之下，现代CPU微架构大多采用虚拟
索引/物理标记的L1数据缓存，这一点显得
有些不同寻常。
````

## slide_1377

PDF 第 689 页上半页 · `resources/lecture/slides/slide_1377.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V尽管GPU在每个warp发出指令的周期都
相当于进行了一次上下文切换，但这些
warp仍属于同一个应用程序。
````

## slide_1378

PDF 第 689 页下半页 · `resources/lecture/slides/slide_1378.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V即便GPU一次只运行一个操作系统应用程
序，基于页的虚拟内存仍然有优势：有助
于简化内存分配、减少内存碎片。
````

## slide_1379

PDF 第 690 页上半页 · `resources/lecture/slides/slide_1379.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V在PRT中分配一个条目后，内存请求被送
往内存管理单元（MMU）⑧进行虚拟地
址到物理地址的转换，再经交叉开关互连
送到相应的内存分区单元。
````

## slide_1380

PDF 第 690 页下半页 · `resources/lecture/slides/slide_1380.png`

````text
Scratchpad Memory and L1 Data Cache:
CacheRead Operations
/除了要访问的物理内存地址、读取字节数
等信息外，内存请求还包含一个“subid”；
/当请求返回核心时，可用这个“subid"在
PRT中查找该请求对应的条目。
````

## slide_1381

PDF 第 691 页上半页 · `resources/lecture/slides/slide_1381.png`

````text
Scratchpad Memory and L1 Data Cache:
CacheRead Operations
V当一次加载请求的响应返回核心后，由
MMU把这个“subid"交给填充单元
/填充单元（
再利用内存请求中的subid字
段，在PRT中查找该请求的相关信息。
````

## slide_1382

PDF 第 691 页下半页 · `resources/lecture/slides/slide_1382.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Read Operations
V这些信息可由填充单元9经仲裁器
②传
给加载/存储单元，以重新调度该加载；
/在数据被放入数据阵列5后，通过把该
缓存行锁定在缓存中，保证这次加载能够
命中。
````

## slide_1383

PDF 第 692 页上半页 · `resources/lecture/slides/slide_1383.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Write Operations
图4.1中的L1数据缓存可同时支持写穿透
（write through）和写回（write back)
两种策略。
（因此，对全局内存的存储指令（写操作）
可以有多种处理方式。
/具体采用写穿透还是写回，取决于所写入
的内存空间类型。
````

## slide_1384

PDF 第 692 页下半页 · `resources/lecture/slides/slide_1384.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Write Operations
V在许多GPGPU应用中，对全局内存的访
问时间局部性通常很差：内核往往在退出
前才把数据写出到一个大型数组。
V对于这类访问，采用“写穿透、不写分配
（no write allocate）"策略[Hennessy and
Patterson，2011l可能是合理的。
````

## slide_1385

PDF 第 693 页上半页 · `resources/lecture/slides/slide_1385.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Write Operations
√与之相反，为把寄存器溢出到栈而进行的
本地内存写，与后续的加载之间可能具有
良好的时间局部性，因而适合采用“写回
+写分配”策略[Hennessy andPatterson,
2011]。
````

## slide_1386

PDF 第 693 页下半页 · `resources/lecture/slides/slide_1386.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Write Operations
V待写入共享内存或全局内存的数据，首先
放入写数据缓冲区（WDB）O
/对于非合并访问，或部分线程被屏蔽
（maskedoff）的情况，只会写入一个缓
存块的一部分。
````

## slide_1387

PDF 第 694 页上半页 · `resources/lecture/slides/slide_1387.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Write Operations
V若该缓存块已在缓存中，数据可经数据交
叉开关6写入数据阵列。
V若数据不在缓存中，则必须先从L2缓存或
DRAM内存读入该缓存块。
V完全填满一个缓存块的合并写，可以绕过
缓存，前提是它们使缓存中任何陈旧数据
的标签失效。
````

## slide_1388

PDF 第 694 页下半页 · `resources/lecture/slides/slide_1388.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Write Operations
V注意：图4.1所述的缓存组织方式并不支
持缓存一致性。
V例如，假设运行在SM①上的线程读取内
存位置A，其值存入SM①
的L1数据缓存：
随后运行在SM②上的另一个线程写入内
存位置A。
````

## slide_1389

PDF 第 695 页上半页 · `resources/lecture/slides/slide_1389.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Write Operations
V如果SM①上的某个线程在A被逐出SM
的L1数据缓存之前再次读取它，读到的
将是旧值，而不是新值。
/为避免这一问题，从Kepler开始，
NVIDIAGPU只允许把用于寄存器溢出和
栈数据的本地内存访问，或只读的全局内
存数据，放入L1数据缓存。
````

## slide_1390

PDF 第 695 页下半页 · `resources/lecture/slides/slide_1390.png`

````text
Scratchpad Memory and L1 Data Cache:
Cache Write Operations
V近期研究探索了如何在GPU上实现具备一
致性的L1数据缓存[RenandLis，2017；
Singhet al.，2013]，以及如何明确定义
GPU内存一致性模型[Alglaveetal.，2015]
````

## slide_1391

PDF 第 696 页上半页 · `resources/lecture/slides/slide_1391.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1392

PDF 第 696 页下半页 · `resources/lecture/slides/slide_1392.png`

````text
L1 Texture Cache
V近期NVIDIA的GPU架构把L1数据缓存与
纹理缓存合并，以节省面积。
要理解这种缓存如何工作，有必要先了解
独立纹理缓存的基本设计。
````

## slide_1393

PDF 第 697 页上半页 · `resources/lecture/slides/slide_1393.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1394

PDF 第 697 页下半页 · `resources/lecture/slides/slide_1394.png`

````text
Unified Texture and Data Cache
V在近期NVIDIA和AMD的GPU架构中，
数据值与纹理值的缓存由统一的L1缓存结
构完成。
/最直接的做法是：只有那些可保证为只读
的数据值，才会被缓存到L1中。
````

## slide_1395

PDF 第 698 页上半页 · `resources/lecture/slides/slide_1395.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1396

PDF 第 698 页下半页 · `resources/lecture/slides/slide_1396.png`

````text
On-Chip Interconnection Network
V为给SIMT核心提供所需的大量内存带宽，
高性能GPU通过内存分区单元（见4.3节）
并行连接多颗DRAM芯片。
/内存流量通过地址交错（address
interleaving）分布到各个内存分区单元。
````

## slide_1397

PDF 第 699 页上半页 · `resources/lecture/slides/slide_1397.png`

````text
On-Chip Interconnection Network
V一项NVIDIA专利描述了地址交错方案：
以256字节或1024字节为粒度，在最多6个
内存分区间均衡流量[Edmondsonand
Van Dyke, 2011].
````

## slide_1398

PDF 第 699 页下半页 · `resources/lecture/slides/slide_1398.png`

````text
On-Chip Interconnection Network
VSIMT核心通过片上互连网络连接到各内
存分区单元。
VNVIDIA近期专利中描述的片上互连网络
采用交叉开关（crossbar）[Glascoet al.,
2013; Treichler et al., 2015l;
VAMD的GPU有时则采用环网（ring
network) [Shrout, 2007]。
````

## slide_1399

PDF 第 700 页上半页 · `resources/lecture/slides/slide_1399.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1400

PDF 第 700 页下半页 · `resources/lecture/slides/slide_1400.png`

````text
Memory Partition Unit
（每个内存分区单元包含一部分二级（L2）
缓存，以及一个或多个内存访问调度器
（也称帧缓冲，FB，FrameBuffer）和一
个光栅操作（ROP）单元。
````

## slide_1401

PDF 第 701 页上半页 · `resources/lecture/slides/slide_1401.png`

````text
Memory Partition Unit
VL2缓存同时存放图形数据与计算数据。
/内存访问调度器对内存读写操作重新排序
以减少访问DRAM的开销。
VROP单元主要用于图形操作（如alpha混
合），并支持图形表面的压缩。
VROP单元还支持与CUDA编程模型中类似
的原子操作。
````

## slide_1402

PDF 第 701 页下半页 · `resources/lecture/slides/slide_1402.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1403

PDF 第 702 页上半页 · `resources/lecture/slides/slide_1403.png`

````text
L2 Cache: Memory partition unit overview
To/From
CrossbarUnit
210
Partition
Unit
215
L2Cache
350
FB
ROP
355
360
To/From
PPMemory
204
Figure 4.3: Memory partition unit overview (based on Figure 3B in Edmondson
et al. [2013])
````

## slide_1404

PDF 第 702 页下半页 · `resources/lecture/slides/slide_1404.png`

````text
L2 Cache
VL2缓存的设计包含若干优化，以提升
GPU单位面积上的整体吞吐率。
V每个内存分区内部的L2缓存部分由两个片
(slice） 组成[Edmondson et al.,2013]。
√每个片包含独立的标签阵列和数据阵列，
并按顺序处理进入的请求[Robertsetal.,
2012]。
````

## slide_1405

PDF 第 703 页上半页 · `resources/lecture/slides/slide_1405.png`

````text
L2Cache
V为匹配GDDR5中32字节的DRAM原子访
问大小，片内每条缓存行包含四个32字节
扇区。
/缓存行既可分配给存储指令使用，也可分
配给加载指令使用。
````

## slide_1406

PDF 第 703 页下半页 · `resources/lecture/slides/slide_1406.png`

````text
L2 Cache
√对于写缺失时完全覆盖每个扇区的合并写
这一常见情形，为优化吞吐率，不会先从
内存读取数据。
√为减小内存访问调度器的面积，待写入内
存的数据在等待调度期间，先缓冲在L2的
缓存行中。
````

## slide_1407

PDF 第 704 页上半页 · `resources/lecture/slides/slide_1407.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1408

PDF 第 704 页下半页 · `resources/lecture/slides/slide_1408.png`

````text
Atomic Operations
V如Glasco等人[2012】所述，ROP单元包
含用于执行原子操作和归约（reduction）
操作的功能单元。
````

## slide_1409

PDF 第 705 页上半页 · `resources/lecture/slides/slide_1409.png`

````text
Atomic Operations
V由于ROP单元带有本地ROP缓存，访问
同一内存位置的一串原子操作可以流水线
化执行。
V由于ROP单元带有本地ROP缓存，访问
同一内存位置的一串原子操作可以流水线
化执行。
/原子操作可用于实现运行在不同线程块中
线程之间的同步。
````

## slide_1410

PDF 第 705 页下半页 · `resources/lecture/slides/slide_1410.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1411

PDF 第 706 页上半页 · `resources/lecture/slides/slide_1411.png`

````text
Memory Access Scheduler
V为存储大量数据，GPU采用专用的动态
随机存取存储器（DRAM），如GDDR5。
VDRAM用小型电容存储单个比特。
/例如，要从这些电容读出数据，首先要把
一整行比特（称为一页，page）读入一个
称为行缓冲（rowbuffer）的小型存储结
构。
````

## slide_1412

PDF 第 706 页下半页 · `resources/lecture/slides/slide_1412.png`

````text
Memory Access Scheduler
V完成这一操作时，连接各存储电容与行缓
冲、自身也带有电容的位线（bitline），
必须先预充电（precharge）到o与供电电
压之间的中间电平。
V在激活（activate）操作中，当电容通过
访问晶体管连接到位线时，电荷流入或流
出存储单元，位线电压会被轻微上拉或下
拉。
````

## slide_1413

PDF 第 707 页上半页 · `resources/lecture/slides/slide_1413.png`

````text
Memory Access Scheduler
V随后灵敏放大器（senseamplifier）放大
这一微小变化，直到读出清晰的逻辑0或1。
/把数据读入行缓冲的过程，同时也刷新了
电容中存储的值。
√预充电和激活操作会引入延迟，在此期间
无法对DRAM阵列进行读写。
````

## slide_1414

PDF 第 707 页下半页 · `resources/lecture/slides/slide_1414.png`

````text
Memory Access Scheduler
V为缓解这些开销，DRAM内部包含多个
bank，每个bank都有自己的行缓冲。
V然而，即便有多个DRAMbank，也往往
无法完全隐藏在不同行之间切换访问所带
来的延迟。
````

## slide_1415

PDF 第 708 页上半页 · `resources/lecture/slides/slide_1415.png`

````text
Memory Access Scheduler
V这促使人们采用内存访问调度器[Rixner
et al., 2ooo; Zuravleff and Robinson,
1997]，对DRAM访问请求重新排序，以减
少在行缓冲与DRAM单元之间搬运数据的
次数。
````

## slide_1416

PDF 第 708 页下半页 · `resources/lecture/slides/slide_1416.png`

````text
Memory Access Scheduler
V为访问DRAM，GPU中每个内存分区可
包含多个内存访问调度器[Keiland
Edmondson，2012l，把其所辖的L2缓存部
分连接到片外DRAM。
````

## slide_1417

PDF 第 709 页上半页 · `resources/lecture/slides/slide_1417.png`

````text
Memory Access Scheduler
√最简单的做法是：L2缓存的每个片都配备
自己的内存访问调度器。
√每个内存访问调度器包含独立的逻辑，分
别对来自L2缓存的读请求和写请求（“脏
数据通知”）进行排序[Keiletal.，2012]。
````

## slide_1418

PDF 第 709 页下半页 · `resources/lecture/slides/slide_1418.png`

````text
Memory Access Scheduler
V为把发往同一DRAMbank同一行的读取
请求归并到一起，采用了两张独立的表：
````

## slide_1419

PDF 第 710 页上半页 · `resources/lecture/slides/slide_1419.png`

````text
Memory Access Scheduler
/第一张表称为读请求排序器（read
requestsorter），是一种按内存地址索引
的组相联结构；它把发往给定bank同一行
的所有读请求映射到同一个指针。
````

## slide_1420

PDF 第 710 页下半页 · `resources/lecture/slides/slide_1420.png`

````text
Memory Access Scheduler
√该指针用于在第二张表（读请求存储表，
readrequeststore）中查找一个个独立读
请求的列表。
````

## slide_1421

PDF 第 711 页上半页 · `resources/lecture/slides/slide_1421.png`

````text
讲授内容
>First-Level Memory Structures
>Scratchpad Memory and L1 Data Cache
>L1 Texture Cache
>Unified Texture and Data Cache
>On-Chip Interconnection Network
>Memory Partition Unit
>L2 Cache
>Atomic Operations
>Memory Access Scheduler
>总复习
````

## slide_1422

PDF 第 711 页下半页 · `resources/lecture/slides/slide_1422.png`

````text
DOANNS
````
