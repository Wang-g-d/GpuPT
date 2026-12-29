# 第十、十一课 · GPU架构简介（三）

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0977

PDF 第 489 页上半页 · `resources/lecture/slides/slide_0977.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第十、十一课：GPU架构简介（三）
赵地
中科院计算所
2026年秋季学期
````

## slide_0978

PDF 第 489 页下半页 · `resources/lecture/slides/slide_0978.png`

````text
讲授内容：TheSIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
> Intra-Warp Divergent Path Management
>AddingMIMDCapability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform or AffineVariables
> Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
>DrowsyStateRegisterFile
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_0979

PDF 第 490 页上半页 · `resources/lecture/slides/slide_0979.png`

````text
Research Directions on Branch Divergence
V关键术语
√数据依赖型分支：代码中基于数据内容决定执行路径
的分支结构（例如if-else语句，判断条件由输入数据
的值决定）。
√分支分歧：warp内的多个线程，在“数据依赖型分支”
处选择了不同的执行路径，导致warp无法同步执行指
令的现象。
√分支分歧的成因：由于线程具备一定自主性，当warp中
的线程在“数据依赖型分支”处，各自走向了不同的执
行目标，该warp就会出现分支分歧。
````

## slide_0980

PDF 第 490 页下半页 · `resources/lecture/slides/slide_0980.png`

````text
Research Directions on Branch Divergence
VSIMT栈：GPU中基于SIMT架构的基础分支处理机制。
V处理机制
√当warp出现分支分歧（warp内线程走向不同执行路
径）时，基准SIMT栈的处理逻辑是：将不同执行路
径的任务串行化执行
V这种“串行化”处理会直接降低warp的并行效率
````

## slide_0981

PDF 第 491 页上半页 · `resources/lecture/slides/slide_0981.png`

````text
Research Directions on Branch Divergence
√关键术语
VSIMD（单指令多数据）：GPU核心并行架构之一
指“一条指令同时操作多组数据”，是GPU并行计算的
基础。
√MIMD（多指令多数据）：另一类并行架构，指“不
同线程可同时执行不同指令、处理不同数据”，灵活性
更高。
````

## slide_0982

PDF 第 491 页下半页 · `resources/lecture/slides/slide_0982.png`

````text
Research Directions on Branch Divergence
VSIMT栈的缺陷
VSIMD 效率降低（Lower SIMD Efficiency)
V不必要的串行化（NeedlessSerialization）
√MIMD抽象能力不足（InadequateMIMD
Abstraction)
面积开销（AreaCost）
````

## slide_0983

PDF 第 492 页上半页 · `resources/lecture/slides/slide_0983.png`

````text
Research Directions on Branch Divergence
V基准SIMT栈处理分支分歧的缺陷，提出的4项改进措施：
√warp压缩 （Warp compaction)
√针对“SIMD效率降低”的缺陷：通过将warp中处于活跃
状态的线程（正在执行任务的线程）紧凑排列，减少空闲
线程的资源占用，让GPU的SIMD硬件能更充分地利用并
行能力，提升计算效率。
√warp内分歧路径管理（Intra-warpdivergentpath
management)
√针对“不必要的串行化”的缺陷：更智能地调度warp内不
同分支路径的执行流程（例如动态分配资源、并行处理部
分可协同的路径），避免无意义的串行执行，减少资源浪
费。
````

## slide_0984

PDF 第 492 页下半页 · `resources/lecture/slides/slide_0984.png`

````text
讲授内容：TheSIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
> Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detectionof Uniform orAffineVariables
>ExploitingUniform or AffineVariables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
>Drowsy State Register File
>Register FileVirtualization
>Partitioned Register File
>RegLess
````

## slide_0985

PDF 第 493 页上半页 · `resources/lecture/slides/slide_0985.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VGPU延迟隐藏机制（LatencyTolerance）
√延迟隐藏（LatencyTolerance）：GPU应对“内存访
问延迟”的能力；内存读写通常是较慢的操作，GPU
需通过特定机制“隐藏”该延迟，避免硬件资源空闲。
V细粒度多线程（fine-grainedmulti-threading）：
GPU的核心调度方式之一，通过频繁切换不同线程
warp的执行，来隐藏内存访问延迟（例如：当一个
warp等待内存数据时，立即切换到另一个warp执
行）。
````

## slide_0986

PDF 第 493 页下半页 · `resources/lecture/slides/slide_0986.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VGPU延迟隐藏机制（LatencyTolerance）
√核心思想：通过充足的线程/warp储备，保证硬件始
终有可执行的任务，从而“隐藏”内存访问的等待时
间，维持GPU的高利用率。
√关键概念
VSIMT核心（SIMTcore）：GPU中基于SIMT架构
的计算核心，是执行warp的基础硬件单元。
√标量线程（scalar threads）：GPU中单个独立的
计算线程（warp是由多个标量线程组成的调度单
元）。
````

## slide_0987

PDF 第 494 页上半页 · `resources/lecture/slides/slide_0987.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VGPU延迟隐藏机制（LatencyTolerance）
V为了隐藏“长内存访问延迟”，GPU会采用细粒度多
线程的调度方式：
√每个SIMT核心内会同时存在大量warp；
√整个GPU（或单个核心）的标量线程总数可达数百
到数千个。
````

## slide_0988

PDF 第 494 页下半页 · `resources/lecture/slides/slide_0988.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/同一SIMT核心内的warp的运行特点：
V由于同一SIMT核心内的warp，通常都在运行同一个
计算核函数，其执行逻辑是完全一致的；
√这些warp大概率会遵循相同的执行路径；
／“warp压缩”技术的重要前提：多个warp的分支分歧时
机、路径高度统一，后续才能通过统一的压缩策略（例
如整合不同warp的活跃线程），高效提升GPU的并行计
算效率。
````

## slide_0989

PDF 第 495 页上半页 · `resources/lecture/slides/slide_0989.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/静态warp（static warps）:
√定义：GPU中预先分配、线程组成固定的warp（与后续
“warp压缩”中动态调整的warp相对）。
√特点：
√分支分歧的每个执行目标（如if/else路径），实际上会有
大量线程参与执行；
V这些线程并非集中在同一个warp中，而是分散在多个静
态warp里；
V每个静态warp会单独处理自身的分支分歧（而非统一调
度）。
````

## slide_0990

PDF 第 495 页下半页 · `resources/lecture/slides/slide_0990.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V静态warp（staticwarps）:
√潜在问题（warp压缩的必要性）：
√这种“线程分散+单独处理分歧”的模式，会导致每个静
态warp内的活跃线程占比低（大量线程处于空闲状态），
进而浪费GPU的SIMD并行资源；
√“warp压缩”技术要解决的核心问题（通过整合分散的活
跃线程，提升并行效率）。
````

## slide_0991

PDF 第 496 页上半页 · `resources/lecture/slides/slide_0991.png`

````text
Research Directions on Branch Divergence: Warp Compaction
√GPU中“分支发散”问题的另一种解决思路：动态warp
形成（DWF）
√动态warp形成（DWF，Fung等人2007、2009年提出
是“warp压缩”方向的技术
V定义：将分散在不同warp里、执行相同指令的线程重
新排列，组成新的“动态warp”。
V这样新warp里的线程都执行同一条指令，就能避免分
支发散带来的闲置，提升GPU的执行效率。
````

## slide_0992

PDF 第 496 页下半页 · `resources/lecture/slides/slide_0992.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V动态warp形成（DWF）核心思想
√关键术语
√分支发散（Divergentbranch）：指if-else这类分支语句；
此时同一个“静态warp”（GPU启动线程时，按固定大小
<如 32个>划分的初始warp）里的线程，会因分支选择
不同执行路径，导致warp“发散”（部分线程等待另一部
分执行，硬件闲置）。
V静态warp（Staticwarp）：GPU启动线程时，按固定规
分组”。
√动态warp（Dynamic warp）：由DWF技术重新组合出
来的warp，不是初始分配的，是临时调整后的分组。
````

## slide_0993

PDF 第 497 页上半页 · `resources/lecture/slides/slide_0993.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/动态warp形成（DWF）核心思想
√核心操作
√当程序执行到“发散分支”时：
√原本多个已经发散的静态warp里，会散落着执行同一
程）。
VDWF会把这些分散在不同静态warp里、执行同一路径
的线程进行“压缩整合”，最终组成更少的、没有分支
发散的动态warp。
````

## slide_0994

PDF 第 497 页下半页 · `resources/lecture/slides/slide_0994.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VDWF（动态warp形成）核心思想
√效果：因为新的“动态warp”里的线程，都执行同一条指令
（没有分支发散），GPU的SIMT硬件能被充分利用，从而
提升应用的整体执行效率。
√总结：DWF在分支发散处，把“散落在不同静态warp里的
同路径线程”，重新打包成无分支发散的动态warp，以此减
少硬件闲置、提高GPU效率。
````

## slide_0995

PDF 第 498 页上半页 · `resources/lecture/slides/slide_0995.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V动态warp形成（DWF）技术的缺点
VDWF的前提限制
VDWF要发挥作用，需要多个warp在“短时间窗口
内”遇到同一个发散分支。
√只有当不同的静态warp差不多“同时”执行到同一
个分支语句（例如同一个if-else）时，DWF才能收
集这些warp里散落的同路径线程；
V如果warp到达该分支的时间差太大，DWF就没法
整合这些线程了。
````

## slide_0996

PDF 第 498 页下半页 · `resources/lecture/slides/slide_0996.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/动态warp形成（DWF）的缺点：对warp调度策略高度敏感
√warp调度策略：决定哪个warp先执行、哪个warp后执行的规
则。
VDWF的效果依赖“warp在短时间内同分支”这个时间条件，
所以调度策略的微小变化，都会影响warp到达分支的时间窗
口；
√如果调度策略没让warp及时合并到同一个分支，DWF就会失
效。这种“依赖调度策略”的特性，让DWF的效果很不稳定。
√简单总结：DWF的缺点是“需要warp短时间内遇同分支”的
前提太严格，且效果严重受GPU的warp调度策略影响。
````

## slide_0997

PDF 第 499 页上半页 · `resources/lecture/slides/slide_0997.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V线程块压缩（TBC）：基于DWF发展来的优化方案
√TBC的基础：继承DWF的思路
VTBC是Fung和Aamodt在2011年提出的，TBC基于
DWF的核心思路（通过重排线程组成新动态warp来解决
分支发散），属于对DWF的改进技术。
VTBC改进的依据
√持续不断地把线程重排为新的动态warp，并不能一直带
来额外的性能收益。
VDWF那种“反复、持续的拆分-重组动态warp”的操作，
到一定阶段后，再继续重排已经无法提升效率，甚至可能
因为重排本身的开销，反而降低性能。
````

## slide_0998

PDF 第 499 页下半页 · `resources/lecture/slides/slide_0998.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V线程块压缩（TBC）：基于DWF发展来的优化方案
VTBC的改进
√基于这个观察，TBC不再像DWF那样“持续重排动态
warp”，而是以“线程块（ThreadBlock，包含多个warp
的更大线程分组）”为单位进行压缩，避免无意义的持续
重排，从而在DWF的基础上进一步优化分支发散的解决
效率。
√总结：TBC是DWF的升级版，TBC发现“持续重排动态
warp没额外收益”，于是转向线程块级别的压缩来优化性能。
````

## slide_0999

PDF 第 500 页上半页 · `resources/lecture/slides/slide_0999.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V线程块压缩（TBC）的核心优化逻辑：线程重排/压缩操作的
关键时机
√关键区域
√发散区域（Divergentregion）：分支发散后，线程们执
行不同路径的那段代码区间（例如if和else各自的代码
块）。
收敛点（Reconvergence point）：分支结束后，所有线
程重新回到同一条执行路径的位置（例如if-else之后的第
一行公共代码）。
/一致区域（Coherentregion）：收敛点之后，所有线程
又执行相同指令的代码区间。
````

## slide_1000

PDF 第 500 页下半页 · `resources/lecture/slides/slide_1000.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V线程块压缩（TBC）关键节点
√刚遇到“发散分支”之后；
√“发散区域”开始执行时；
√“收敛点”之前（也就是“一致区域”开始之前）。
V线程块压缩（TBC）收益：
√既在分支发散的关键阶段通过压缩解决了线程闲置问题，
V又避免了“持续重排”带来的额外开销（这正是DWF的弊
端），让压缩操作的收益最大化。
````

## slide_1001

PDF 第 501 页上半页 · `resources/lecture/slides/slide_1001.png`

````text
Research Directions on Branch Divergence: Warp Compaction
现有“per-warpSIMTStack”在分支收敛时的作用
√关键术语
per-warp SIMT stack（每个 warp 的 SIMT 栈）：GPU
的SIMT（单指令多线程）架构中，每个静态warp都有专
属的栈结构，用于记录分支执行时的状态（例如分支的跳
转地址、返回位置）。
Reconvergencepoint（收敛点）：之前提过的“分支结束
后，所有线程回到同一条执行路径的位置”。
````

## slide_1002

PDF 第 501 页下半页 · `resources/lecture/slides/slide_1002.png`

````text
Research Directions on Branch Divergence: Warp Compaction
现有“per-warpSIMTStack”在分支收敛时的作用
√核心逻辑：现有“每个warp专属的SIMT栈”会在发散分支
的收敛点
√隐式同步：把走了不同执行路径的发散线程，同步到同一
时间点；
√合并线程：将这些发散的线程重新合并回原来的“静态
warp”中。
√结果：warp所有线程就能以完整的静态warp形式，执行
后续的“一致区域”（所有线程执行相同指令的代码段）。
√总结：每个warp的SIMT栈会在分支收敛时，自动把发散的
线程同步、合并回原静态warp，准备后续的一致执行。
````

## slide_1003

PDF 第 502 页上半页 · `resources/lecture/slides/slide_1003.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V线程块压缩（TBC）的核心创新点
V核心：扩展SIMT栈来解决DWF的“效果不稳定”问
题
VTBC的具体实现：
√“per-warpSIMT栈”是每个静态warp专属的：只
管理单个warp的分支状态；
√TBC把SIMT栈扩展为覆盖“同一个GPU核心中所
有正在执行的warp”：相当于把多个warp的分支状
态统一管理，不再是每个warp各自为战。
````

## slide_1004

PDF 第 502 页下半页 · `resources/lecture/slides/slide_1004.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V线程块压缩（TBC）的核心创新点
√TBC关键行为
√通过扩展后的SIMT栈，TBC会强制这些同核心的
warp，在两个节点同步执行“同步+压缩”操作：
√节点1：遇到“发散分支”时；
√节点2：到达“收敛点”时。
````

## slide_1005

PDF 第 503 页上半页 · `resources/lecture/slides/slide_1005.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V线程块压缩
（TBC）的核心创新点
√TBC收益
VDWF的性能收益很不稳定（依赖warp调度策
略），而TBC通过“统一管理同核心warp+强
制同步压缩”，让DWF的性能提升变得更稳定、
可靠。
√总结：TBC把SIMT栈从“单warp专属”改成
“同核心warp共享”，强制SIMT栈在分支/收敛点
同步压缩，以此让DWF的性能收益更稳定。
````

## slide_1006

PDF 第 503 页下半页 · `resources/lecture/slides/slide_1006.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VTBC（线程块压缩）的“妥协策略”：在“SIMD执行效率”和
“TLP并行度可用性”之间找平衡
√关键术语
SIMDefficiency：GPU（SIMT架构）的执行效率，
warp内的线程越“不闲置”，效率越高。
√TLPavailability：TLP是“线程级并行”，可用性指“能
同时执行的线程数量”（并行度越高，TLP可用性越好）。
VThreadblock：GPU中由多个warp组成的线程分组（一
个threadblock包含若干warp，是GPU资源调度的基本单
位之一）。
````

## slide_1007

PDF 第 504 页上半页 · `resources/lecture/slides/slide_1007.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VTBC选择妥协：压缩操作的范围限制在单个threadblock内
√最大化SIMD效率：可能需要跨更大范围（例如跨多个
threadblock）压缩线程，但这会占用更多硬件资源，导致
能同时跑的线程数（TLP）减少；
√最大化TLP可用性：压缩范围就得很小（例如只在单个
warp内），但SIMD效率会很低。
V既保证了“同一threadblock内的warp可以压缩，提升
SIMD效率”，又不会过度占用资源，保留了足够的TLP可用
性。
V总结：TBC通过“压缩仅在单个线程块内进行”，在“warp执
行效率”和“整体线程并行度”之间找到了平衡。
````

## slide_1008

PDF 第 504 页下半页 · `resources/lecture/slides/slide_1008.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VGPU应用利用多线程块并发执行来隐藏延迟的策略
√关键术语
√线程块
√并发执行（Concurrently）：多个线程块在单个GPU核心上“交
替执行”（不是严格同时做同一件事），让核心看起来在同时处理
多个任务。
V隐藏/重叠（Overlap）：当一个任务（线程块）处于等待状态时，
核心切换到另一个任务执行，把等待时间利用起来，避免核心闲
置。
V同步／内存延迟（Synchronization/memorylatency）
V同步延迟：线程间等待彼此完成某步操作的时间；
V内存延迟：GPU从内存读写数据时的等待时间（内存速度远慢于
核心）。
````

## slide_1009

PDF 第 505 页上半页 · `resources/lecture/slides/slide_1009.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VGPU应用利用多线程块并发执行来隐藏延迟的策略
√核心逻辑
√GPU应用通常会在单个核心上同时（并发）执行多
个线程块；
√当其中一个线程块在等待“同步完成”或“内存操作
响应”时，核心可以立刻切换到另一个线程块继续
执行，把等待延迟的时间“隐藏”掉，让核心始终保
持高利用率。
````

## slide_1010

PDF 第 505 页下半页 · `resources/lecture/slides/slide_1010.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VTBC利用多线程块并发来隐藏压缩开销
√关键术语
压缩的开销（Compactionoverhead）：TBC在发
散分支处执行“线程同步+压缩”操作时，产生的
额外时间/资源消耗。
V隐藏（Overlap）：通过让不同任务的耗时操作
“错开执行”，把闲置时间利用起来，避免硬件空转。
````

## slide_1011

PDF 第 506 页上半页 · `resources/lecture/slides/slide_1011.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VTBC利用多线程块并发来隐藏压缩开销
√当某一个线程块里的warp，在发散分支处停下来同步
执行压缩操作时（这时候这个线程块的warp处于“忙
压缩”的状态），其他线程块里的warp可以继续执行
自己的任务：硬件不会因为“单个线程块的压缩开销”
而闲置，始终保持忙碌状态。
/总结：TBC把“单个线程块的压缩开销”，通过“其他
线程块继续干活”来隐藏，既完成了压缩优化，又没
让硬件闲下来。
````

## slide_1012

PDF 第 506 页下半页 · `resources/lecture/slides/slide_1012.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/大warp微架构 (Large Warp Microarchitecture，LWM)
VLWM是Narasiman等人在2011年提出的GPU微架构技术
全称为“Large Warp Microarchitecture”。
√与TBC的相似点：和TBC一样，LWM也对SIMT栈进行
了扩展，不再是“单个warp专属的SIMT栈”。
√核心：管理“一组warp”的收敛过程，让这一组warp
在分支后的收敛点，能更高效地回到同步执行的状态。
√总结：和TBC类似，LWM扩展了SIMT栈，但LWM的
核心是用扩展后的栈来专门管理“一组warp”的分支收
敛问题。
````

## slide_1013

PDF 第 507 页上半页 · `resources/lecture/slides/slide_1013.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VLWM与TBC在压缩策略上的核心差异
√TBC的压缩策略：
√限制在两个特定节点执行的：仅在“发散分支处”
和“收敛点”这两个关键位置，才对线程进行同步+
压缩。
````

## slide_1014

PDF 第 507 页下半页 · `resources/lecture/slides/slide_1014.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VLWM与TBC在压缩策略上的核心差异
VLWM的压缩策略：
√组内warp完全锁步执行（completelockstep）
√锁步（lockstep）指组内所有warp必须完全同步执行：
每一条指令都要同时执行，步调完全一致，不能有任何
执行进度的差异。
√每条指令都执行压缩
√组内warp是锁步执行的，LWM可以在每一条指令执行
时，都对这个warp组进行压缩操作（不再局限于分支/
收敛点）。
V总结：TBC是“特定节点（分支／收敛点）压缩”，而LWM
是“让组内warp完全同步执行，然后每条指令都压缩”。
````

## slide_1015

PDF 第 508 页上半页 · `resources/lecture/slides/slide_1015.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/LWM策略的权衡（trade-off）：牺牲更多TLP并行度，换更
广泛的压缩适用场景
√术语
√线程级并行（TLP）可用性：能同时执行的线程数量（数
值越高，并行度越好）。
√谓词指令（Predicatedinstructions）：带“执行条件”的
指令，只有满足条件的线程才会执行这条指令，不满足的
线程会跳过（类似简化版的分支）。
√无条件跳转（Unconditionaljumps）：不管任何条件，
直接跳转到指定代码位置的指令（例如goto）。
````

## slide_1016

PDF 第 508 页下半页 · `resources/lecture/slides/slide_1016.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VLWM策略的权衡（trade-off）：牺牲更多TLP并行度，换更广泛的压
缩适用场景
√代价：TLP并行度比TBC更低
√LWM的“组内warp完全锁步执行+每条指令都压缩”策略：因
为锁步要求组内warp必须同步执行，无法像TBC那样靠“多线
程块并发”隐藏开销，所以能同时运行的线程数量（TLP可用性）
比TBC还要少，并行度下降得更明显。
√收益：
V更灵活的压缩能力：LWM的压缩不仅能处理“分支／收敛点”
还能支持谓词指令和无条件跳转场景下的压缩优化（TBC的压缩
是限制在分支/收敛点的，不支持这两类场景）。
√总结：LWM为了让压缩能覆盖更多指令场景（谓词、无条件跳转）：
牺牲了比TBC更多的线程并行度。
````

## slide_1017

PDF 第 509 页上半页 · `resources/lecture/slides/slide_1017.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VLWM与TBC在“压缩范围限制”上的相似设计思路
VLWM和TBC的相同：
√设计思路把“在同一个GPU核心上运行的所有warp”，划
分成多个独立的组；同时规定：压缩操作只能在每个组的
内部执行，不能跨组进行压缩。
VTBC和LWM都通过“限定压缩的局部范围”，在“压缩优
化的收益”和“全局资源／并行度的开销”之间做平衡。
VLWM和TBC的区别：
√TBC是把压缩范围限制在“线程块（threadblock）”内，
而LWM是把压缩范围限制在“自己划分的warp组”内；
````

## slide_1018

PDF 第 509 页下半页 · `resources/lecture/slides/slide_1018.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/WM在硬件微架构上的设计选择：更复杂的记分板，以支持细
粒度的寄存器依赖跟踪
√关键术语
V记分板（Scoreboard microarchitecture）：GPU/CPU
中的硬件结构，作用是跟踪指令的“数据依赖”，避免指
令乱序执行时出现错误。
√寄存器依赖（Register dependency）：当一条指令需要
读取另一条指令写入的寄存器时，两条指令就存在“寄存
器依赖”（后一条必须等前一条执行完才能运行）。
√线程粒度（Thread-granularity）：跟踪操作的最小单位
是“单个线程”，而非更大的分组（如warp、线程块）。
````

## slide_1019

PDF 第 510 页上半页 · `resources/lecture/slides/slide_1019.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/WM在硬件微架构上的设计选择：更复杂的记分板，以支持细
粒度的寄存器依赖跟踪
√核心逻辑
VLWM采用了更复杂的记分板硬件，特殊之处在于：LWM
记分板能以“单个线程”为最小单位，精准跟踪寄存器之
间的依赖关系。
VLWM记分板设计：为了配合LWM的核心策略（组内
warp锁步执行+每条指令压缩），因为LWM需要处理单
个线程的寄存器状态，所以必须用“线程粒度”的记分板
来保障指令执行的正确性。
````

## slide_1020

PDF 第 510 页下半页 · `resources/lecture/slides/slide_1020.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VLWM对“严格锁步导致TLP损失”的补偿策略
目的：LWM原本要求“组内warp完全锁步执行”（所有warp严
格同步，每条指令都同时执行），但这个策略导致了TLP（线程
级并行度）的明显下降（能同时运行的线程数量减少）。
VLWM的补偿调整：为了弥补锁步带来的TLP损失，LWM做了
灵活妥协，允许组内的部分warp，比其他warp“稍微超前一点”
执行（不再是完全严格的同步）。
√最终效果：通过让部分warp轻微超前，LWM能在不破坏核心压
缩逻辑的前提下，多处理一些任务，以此挽回一部分因严格锁步
而丢失的线程并行度。
√总结：WM放松了“完全锁步”的严格性，允许组内部分warp
轻微超前，用来弥补之前损失的并行度。
````

## slide_1021

PDF 第 511 页上半页 · `resources/lecture/slides/slide_1021.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/TBC的扩展技术：压缩充分性预测器（CAPRI）
√CAPRI定义：CAPRI是Rhu和Erez在2012年提出的，是对TBC技术的
扩展，全称为“CompactionAdequacyPredictor”（压缩充分性预测器）
VCAPRI的核心思想
VTBC原本是“在所有发散分支处都执行线程同步+压缩”，但CAPRI
加了一个“预测判断”的环节：
√这个预测器会在每个发散分支处，评估“把线程压缩到更少warp
里”这件事的实际收益（effectiveness）；
√只在预测出“压缩能带来收益”的分支处，才让线程同步、执行压
缩操作；
√如果预测出“压缩没收益”，就不做同步和压缩，避免额外的开销。
√总结：CAPRI给TBC加了个“智能筛选器”，只在“压缩有用”的分支处
执行压缩，让TBC的优化更精准、更高效。
````

## slide_1022

PDF 第 511 页下半页 · `resources/lecture/slides/slide_1022.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VCAPRI预测器的设计特点
VCAPRI的核心效果：挽回TLP损失
√TBC在所有发散分支都执行同步+压缩，哪怕有些
分支的压缩其实没收益，也会让线程停滞（stall），
导致TLP（线程级并行度）损失。
VCAPRI通过“只在预测有收益的分支做压缩”，避
免了“无收益的停滞和压缩操作”，从而把TBC中因
这些无意义操作丢失的TLP（并行度）重新找了回
来。
````

## slide_1023

PDF 第 512 页上半页 · `resources/lecture/slides/slide_1023.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VCAPRI预测器的设计特点
√简单但高效
VCAPRI用的是基于历史的简单预测器
√类似“单级分支预测器”：基于历史的简单预测器
会记录“某个分支之前的执行情况”，例如之前这
个分支压缩有没有收益；
√不需要复杂设计，就能达到很高的预测准确率。
V总结：CAPRI既挽回了TBC损失的并行度，又靠“基于
历史的简单预测器”实现了高准确率的收益判断。
````

## slide_1024

PDF 第 512 页下半页 · `resources/lecture/slides/slide_1024.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/warp内压缩（Intra-Warp Compaction)
√核心特点：低复杂度的压缩技术。
√适用场景：
warp内压缩（Intra-WarpCompaction）针对“宽SIMD
执行组”的执行场景
√“Wide SIMD execution groups”：指 SIMD 宽度较大
的执行组（例如设计为32/64路SIMD）；
V实际硬件可能是“Narrowerhardwareunits”（更窄的
硬件单元，例如实际只有16路SIMD），所以宽SIMID
执行组需要分多个周期在窄硬件单元上执行。
````

## slide_1025

PDF 第 513 页上半页 · `resources/lecture/slides/slide_1025.png`

````text
Research Directions on Branch Divergence: Warp Compaction
warp内压缩（Intra-Warp Compaction)
Intra-WarpCompaction的作用：通过“warp内部的压缩”，
升执行效率。
√总结：一种低复杂度的“warp内压缩”技术，专门优化“宽
SIMD执行组在窄硬件单元上分多周期执行”的场景。
````

## slide_1026

PDF 第 513 页下半页 · `resources/lecture/slides/slide_1026.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/Intra-WarpCompaction（warp内压缩）的核心思想
√关键术语
执行组（Execution group）：对应之前提到的“wide
SIMDexecution groups”（宽SIMD执行组，例如设计为
32路的SIMD组）；
/硬件宽度（Hardwarewidth）：对应
"narrower
hardwareunits”（硬件实际支持的SIMD宽度，例如实际
只有16路的硬件单元）。
√核心逻辑：把单个宽SIMD执行组，拆分成多个子组，且每
个子组的宽度刚好和“硬件实际支持的宽度”完全匹配。
````

## slide_1027

PDF 第 514 页上半页 · `resources/lecture/slides/slide_1027.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VIntra-WarpCompaction（warp内压缩）的核心思想
√例子
√执行组是32路的宽SIMD，但硬件实际只能支持16路的
SIMD单元。
/Intra-WarpCompaction会把32路的执行组，拆成两个
16路的子组；
√每个子组都能直接适配硬件宽度，不用像之前那样“宽执
行组分多个周期在窄硬件上执行”，从而更高效的利用硬
件资源。
````

## slide_1028

PDF 第 514 页下半页 · `resources/lecture/slides/slide_1028.png`

````text
Research Directions on Branch Divergence: Warp Compaction
√分支发散时，warp内压缩（Intra-WarpCompaction）的提速：
V前提
√当一个SIMD执行组出现分支发散时，组内会有部分线程处于闲置
状态；例如：if分支的线程在执行，else分支的线程在等待。
√提速方式
VIntra-WarpCompaction已经把“宽SIMD执行组”拆成了匹配硬
件宽度的子组；如果某个子组里的线程是“完全闲置”的（例如：
这个子组里的所有线程都没进入当前执行路径），硬件就可以直
接跳过这个闲置子组，不用花时间执行这个子组。
V加速效果
√通过跳过完全闲置的子组，避免了对“无意义闲置线程”的执行开
销，所以即使在分支发散的情况下，这个SIMD执行组在窄硬件上
的运行速度也会更快。
````

## slide_1029

PDF 第 515 页上半页 · `resources/lecture/slides/slide_1029.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V进一步提速：Intra-WarpCompaction的swizzle机制
√目标
VIntra-WarpCompaction的不足：“跳过完全闲置的子组”，但如
果分支发散时，活跃线程分散在多个子组里（每个子组都有部分
线程活跃、部分线程闲置），就没法跳过这些子组。
√解决方案：
√创造更多“完全闲置的子组”，这样能跳过更多子组、进一步提升
效率，即Swizzle机制
√在分支发散时，Swizzle机制会把活跃的线程压缩到更少的子组
里；
V让活跃线程集中在少数子组，剩下的子组就会变成“完全闲置”
的状态。
````

## slide_1030

PDF 第 515 页下半页 · `resources/lecture/slides/slide_1030.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/同时warp交织(Simultaneous WarpInterweaving，SWI)
VSWI是Brunie等人在2012年提出的，通常与同时分支交织
（Simultaneous Branch Interweaving，SBI）配套使用
VSWI目的：提升指令发射的密度，让GPU硬件在单位时间内
处理更多指令，从而提高硬件资源的利用率。
√核心创新：
√SWI扩展了SIMT前端的能力，让SIMT支持每个时钟周
期发射两条不同的指令；
VSIMT是GPU中负责“取指令、译码、向执行单元发射指
令”的模块，原本GPU的SIMT前端通常每个周期只能发
射一条指令。
````

## slide_1031

PDF 第 516 页上半页 · `resources/lecture/slides/slide_1031.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/同时warp交织（sWI）的两个核心优化策略
√补偿复杂度：拓宽warp尺寸
√为了支持每周期发两条指令，SWI扩展SIMT前端会增加
硬件复杂度，而sWI的补偿方式是：把warp的尺寸拓宽到
原来的两倍（例如，原本warp是32线程，现在变成64线
程）。
√通过增大warp的规模，硬件能匹配“每周期发两条指令”
带来的复杂度提升，让资源利用更合理。
````

## slide_1032

PDF 第 516 页下半页 · `resources/lecture/slides/slide_1032.png`

````text
Research Directions on Branch Divergence: Warp Compaction
（同时warp交织（swI）的两个核心优化策略
√填补发散缺口：共发射不同warp的指令
√当某个warp因分支发散出现执行资源闲置时，SWI会同
时发射两条指令：
√一条指令来自这个“发散闲置的warp”
√另一条指令来自另一个同样处于发散状态的warp
V总结：同时warp交织（sWI）填上分支发散导致的闲置资
源缺口”，避免硬件资源空转。
````

## slide_1033

PDF 第 517 页上半页 · `resources/lecture/slides/slide_1033.png`

````text
Research Directions on Branch Divergence: Warp Compaction
硬件warp压缩（Hardware Warp Compaction，HWC）带来
的寄存器文件适配问题，及解决方案
√HWC的不足：寄存器冲突
VHWC会生成“动态warp”（不是固定的静态warp），而
这些动态warp的线程排列方式，不符合寄存器文件的固定
布局规则，导致寄存器访问的不兼容问题。
√解决方案：更灵活的寄存器文件设计
√采用窄端口SRAM存储体（SRAMbankswithnarrow
ports）：相比传统寄存器文件的宽端口SRAM，窄端口
SRAM能更好的适配动态warp的不规则寄存器访问需求。
````

## slide_1034

PDF 第 517 页下半页 · `resources/lecture/slides/slide_1034.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/性能补偿：增加存储体数量维持带宽
V窄端口会降低单个SRAM存储体的带宽，通过增加SRAM存
储体的数量，来抵消窄端口的带宽损失，最终保持寄存器文
件的整体带宽和原来一致。
V总结
VHWC打破了寄存器的固定布局，“窄端口SRAM存储体+
更多存储体数量”的设计，既解决了HWC的兼容性问题，又
维持了带宽性能。
````

## slide_1035

PDF 第 518 页上半页 · `resources/lecture/slides/slide_1035.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V2010年，Steffen和Zambreno研究：通过“动态微内核”来改
善GPU光线追踪的SIMD效率
√动机：
√光线追踪是图形学中计算光线传播/碰撞的技术，但在GPU
上执行时，因为光线的路径、碰撞结果差异大，warp内的线
程容易出现分支发散，导致SIMD效率很低。
V动态微内核的实现逻辑
√基于原语（primitives），程序员将“数据依赖的循环”（循
环的执行逻辑由输入数据决定，例如光线是否碰撞到物体）
里的迭代过程，拆分成连续的“微内核”启动。
````

## slide_1036

PDF 第 518 页下半页 · `resources/lecture/slides/slide_1036.png`

````text
Research Directions on Branch Divergence: Warp Compaction
√分解（decomposition）：将数据依赖的循环拆成连续微内核。
√总结：
果），所以这些微内核只能按顺序执行，没法同时并行跑，
自然也就不会提升并行性。
V这个分解的核心价值是减少分支发散、提升SIMD效率，而
非提升并行性
V原本一个大的GPU内核里，线程因数据差异发散严重；现在
把这个大内核拆成多个小的“微内核”，每个微内核里的线程
处理的是数据特征更一致的任务（分支发散更少），从而提
升SIMD的执行效率。
````

## slide_1037

PDF 第 519 页上半页 · `resources/lecture/slides/slide_1037.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VGPU启动机制通过压缩活跃线程来改善负载不均衡
√关键术语
V负载不均衡（Loadimbalance）：同一个GPU核心内，
不同线程的工作量/执行状态不一致（例如部分线程已完
成任务闲置，部分还在忙碌），导致硬件资源没被充分利
用。
√剩余活跃线程（Remainingactivethreads）：核心内还
在执行任务、未闲置的线程。
````

## slide_1038

PDF 第 519 页下半页 · `resources/lecture/slides/slide_1038.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VGPU启动机制通过压缩活跃线程来改善负载不均衡
√GPU启动机制
√把核心内“分散在多个warp里的剩余活跃线程”，压缩到
更少的warp中；
√让活跃线程集中在少数warp里，减少闲置warp的数量，
从而让核心内的负载分布更均匀，提升硬件资源的利用率。
````

## slide_1039

PDF 第 520 页上半页 · `resources/lecture/slides/slide_1039.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V与其他HWC的核心差异
√差异核心：迁移线程时携带架构状态
√其他HWC通常仅调整线程的排布，而这个HWC机
制在压缩时，会同时迁移线程对应的“架构状态”；
V这里的“架构状态”是线程执行的关键信息（例如：
寄存器数据、程序计数器、执行状态标记等），确
保线程被压缩到新warp后能无缝继续执行。
````

## slide_1040

PDF 第 520 页下半页 · `resources/lecture/slides/slide_1040.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V与其他HWC的核心差异
√实现载体：用每核心暂存存储器做中转
√为了完成“线程+架构状态”的迁移，这个HWC机
制会将每个GPU核心自带的暂存存储器（per-core
scratchpadmemory）作为暂存区域（staging
area);
/先把线程的架构状态临时存放到这里，再转移到目
标warp对应的资源中，既保障了迁移的正确性，又
利用了暂存存储器的高速特性。
````

## slide_1041

PDF 第 521 页上半页 · `resources/lecture/slides/slide_1041.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V软件Warp压缩（Warp Compactionin Software）
√核心目标
√提升warp分支发散造成的SIMD执行效率低
√实现方式
√通过软件手段，按照线程的“控制流行为”（例如具体走
哪个分支、执行哪段代码）进行分组
√让“控制流行为一致”的线程被分到同一个warp里。
√优化效果
√同一Warp内的线程控制流一致，就不会出现分支发散导
致的闲置，SIMD执行时所有线程都能参与计算，从而提
升执行效率。
````

## slide_1042

PDF 第 521 页下半页 · `resources/lecture/slides/slide_1042.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V软件Warp压缩的缺点：增大内存带宽开销
√软件Warp压缩的“重新分组线程”操作，需要把线程及其对
应的私有数据（线程的局部变量等）在内存中进行迁移：从
原位置移动到新分组对应的内存区域。
V而这种“线程+私有数据”的内存迁移，会占用大量的内存
读写资源，因此可能带来显著的内存带宽开销。
````

## slide_1043

PDF 第 522 页上半页 · `resources/lecture/slides/slide_1043.png`

````text
Research Directions on Branch Divergence: Warp Compaction
√4个经典的软件压缩（softwarecompaction）：
VConditionalstreams（Kapasi等，2ooo）：将“软件Warp压缩”
的思路，应用到流计算场景中（适配流计算的线程／数据特征）。
V并行前缀和（Billeter等，2009）：提出用并行前缀和（一种并
行算法），来实现“SIMD流压缩”（用算法手段完成流数据的线
程分组压缩）。
V动态warp映射运行时系统（Zhang等，2010）：设计了一个运行
时系统，能动态的把线程重映射到不同Warp；既提升了SIMD执
行效率，还优化了“内存访问的空间局部性”（让内存访问更集中，
减少内存延迟）。
VCollective Context Collection， CCC （Khorasani 等， 2015） :
这是一种编译器技术，通过改造“存在分支发散代价的GPU计算
核函数”，来提升现有GPU上的SIMD执行效率。
````

## slide_1044

PDF 第 522 页下半页 · `resources/lecture/slides/slide_1044.png`

````text
Research Directions on Branch Divergence: Warp Compaction
V线程在Warp内部的分配方式，会对GPU执行效率产生影响
√基线的GPU架构的线程分配方法
√线程是按照线程ID的连续性来分配的；
V采用静态融合的方式：程序启动时就把“线程ID连续的线
程”固定合并在一起，组成Warp；
√若Warp规模是32线程，那么线程ID0~31会被静态组
成一个Warp，32~63组成下一个Warp，且运行过程中
这个分组不会动态调整。
````

## slide_1045

PDF 第 523 页上半页 · `resources/lecture/slides/slide_1045.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/Warp内线程分配的研究现状+默认分配方式的有效性
√学术界研究现状
目前学术界对“线程到Warp的静态分配”，或是“Warp
内线程到执行lane的静态分配”的研究非常少
√现有研究更多聚焦于运行时的动态优化（例如之前的
Warp压缩），而非程序启动时的静态分配阶段。
V默认顺序映射的有效性
√相邻线程往往会访问相邻的内存数据，这种访问模式能
提升“内存合并（memorycoalescing）”的效率；
V内存合并会把多个线程的分散内存访问，合并成更少的
内存事务，从而降低内存延迟、提升内存带宽利用率。
````

## slide_1046

PDF 第 523 页下半页 · `resources/lecture/slides/slide_1046.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VSIMDLane置换（SIMDLanePermutation)
SIMD Lane Permutation（Rhu，Erez，2013b），聚焦于
Warp内线程与SIMD执行lane的映射方式
V动机
√“将连续线程ID映射到Warp内连续SIMDlane”的默认顺序
映射方式，对于前文介绍的Warp压缩技术来说是“次优
（suboptimal）”的。
V默认的“线程ID连续→lane连续”的分配方式，会限制
Warp压缩技术（无论是硬件还是软件的压缩）的效果，无
法充分发挥优化分支发散、提升SIMD效率的作用。
````

## slide_1047

PDF 第 524 页上半页 · `resources/lecture/slides/slide_1047.png`

````text
Research Directions on Branch Divergence: Warp Compaction
warp内周期压缩（Intra-warp Cycle Compaction)
√2013年，Vaidya等研究：利用了一个硬件特点：SIMD数
据通路的宽度，不一定和warp宽度相等（例如warp是32
线程，但硬件的SIMD通路宽度是16）。
√基于这个特点，当warp里部分线程因分支发散空闲时，可
以把活跃线程“压缩”到SIMID通路中，充分利用硬件资源，
减少空闲周期，提升执行效率。
````

## slide_1048

PDF 第 524 页下半页 · `resources/lecture/slides/slide_1048.png`

````text
Research Directions on Branch Divergence: Warp Compaction
warp标量化（Warp Scalarization）
√目标：解决GPU分支发散、提升warp效率
√当一个warp内的所有线程，操作的是“相同的数据"时，
SIMT模型会出现效率浪费
√每个线程都在重复执行同一指令、计算同一结果（数
据相同，操作相同），相当于多线程做了单线程就能完
成的事，完全没必要让整个warp的线程都参与计算。
√解决思路：warp标量化
√把原本的多线程并行操作，转换成单线程的标量操作
√只用1个线程计算一次结果，再把结果广播给warp内
的其他线程，以此避免重复计算、节省硬件资源，提升
执行效率。
````

## slide_1049

PDF 第 525 页上半页 · `resources/lecture/slides/slide_1049.png`

````text
Research Directions on Branch Divergence: Warp Compaction
）
√寄存器文件是GPU的SIMT核心内部、用于存储线程数据的
硬件组件：
√warp压缩的操作需要和寄存器文件配合，因此压缩的执行
位置会影响寄存器文件的微架构设计。
√为了避免SIMT核心之间产生额外的通信流量（跨核心通信
会带来延迟、带宽开销），硬件层面的warp压缩方案，通常
会在单个SIMT核心内部“本地执行”：这样既不用跨核心传
输数据，也能匹配寄存器文件“本地存储线程数据”的特性，
减少额外开销。
````

## slide_1050

PDF 第 525 页下半页 · `resources/lecture/slides/slide_1050.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/灵活寄存器文件设计降低压缩开销
√硬件压缩在单个SIMT核心内本地执行，所以压缩后的线程
都处于同一个核心，共享该核心的寄存器文件
√借助更灵活的寄存器文件设计（Fung等人2007年的方案）
执行warp压缩时，不需要移动线程的状态信息（例如线程存
在寄存器里的数据、程序计数器等关键信息）就能完成压缩。
√总结：因为线程都在同一个核心的寄存器文件里，灵活的寄
存器文件可以直接在“原地”完成压缩，不用额外搬运线程
的状态数据，减少数据移动的开销，让压缩更高效。
````

## slide_1051

PDF 第 526 页上半页 · `resources/lecture/slides/slide_1051.png`

````text
Research Directions on Branch Divergence: Warp Compaction
VGPU寄存器文件的硬件实现逻辑：平衡面积效率与SIMT线程
的访问需求
√GPU寄存器文件的存储体选择：大型单端口SRAM
VSRAM是静态随机存取存储器：速度快、适合做寄存器；
““与，（，回一回口>
多端口SRAM的芯片面积会大很多；
V用单端口SRAM的目的是最大化面积效率：在有限的芯片
面积里塞下更多寄存器资源。
````

## slide_1052

PDF 第 526 页下半页 · `resources/lecture/slides/slide_1052.png`

````text
Research Directions on Branch Divergence: Warp Compaction
/“GPU寄存器文件用单宽端口访问SRAM”的优势
√实现高带宽的寄存器访问
同一个warp的寄存器存在SRAM的连续区域，通过“单个
宽端口”访问整个warp的寄存器数据。
√单次访问就能传输多个线程的寄存器内容，从而实现高带
宽的寄存器文件访问。
````

## slide_1053

PDF 第 527 页上半页 · `resources/lecture/slides/slide_1053.png`

````text
Research Directions on Branch Divergence: Warp Compaction
√“GPU寄存器文件用单宽端口访问SRAM”的优势
√分摊访问控制硬件的开销
√寄存器文件访问控制硬件：管理寄存器读写的电路（例如
地址译码、读写权限控制、等）。
√如果是单个线程单独访问寄存器，每次访问都要启动一次
控制硬件；访问整个warp，一次控制硬件的开销就能覆盖
多个线程的访问需求：控制硬件的成本“分摊”到了多个
线程上，减少了硬件的余开销。
/总结：这种设计既靠“宽端口+连续存储”实现高访问带
宽，又通过“批量访问”节省控制硬件的成本，兼顾性能
和硬件开销。
````

## slide_1054

PDF 第 527 页下半页 · `resources/lecture/slides/slide_1054.png`

````text
讲授内容：The SIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
> Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detectionof Uniform orAffineVariables
>ExploitingUniform or AffineVariables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
>Drowsy State Register File
>Register FileVirtualization
>Partitioned Register File
>RegLess
````

## slide_1055

PDF 第 528 页上半页 · `resources/lecture/slides/slide_1055.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VSIMT栈在分支发散处理中的能力与优化空间
√关键术语：立即后支配点聚合点（immediatepost-
dominator reconvergence point)
√后支配点：程序控制流里的一个位置，所有从当前分支出
发的执行路径，最终都会汇聚到这个点；
√立即后支配点：是“离当前分支最近”的那个后支配点；
√“立即后支配点”：线程发散后重新同步（聚合）的位置。
/带有“以立即后支配点为聚合点”的SIMT栈，已经能处理
“任意控制流”下的分支发散，但SIMT栈这个机制本身，还
有很多可以优化的维度（例如性能、资源开销等）。
````

## slide_1056

PDF 第 528 页下半页 · `resources/lecture/slides/slide_1056.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/分支发散后线程“交织执行”提升SIMD硬件利用率
√问题：
V当一个warp发生分支发散时，线程会分成多组、走向不
同的分支目标
√SIMD硬件同一时间只能执行“同一分支”的指令；导致
其他分支的线程处于空闲状态，硬件出现“空闲周期”。
√解决思路：
√不同分支的线程交织执行：例如先让分支A的线程执行一
个周期，再切换到分支B的线程执行一个周期，交替利用
硬件资源。
√利用闲置硬件周期，提升SIMD硬件的整体利用率。
````

## slide_1057

PDF 第 529 页上半页 · `resources/lecture/slides/slide_1057.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent PathManagement
/虽然“立即后支配点”是分支的“确定聚合点”，但实际中走到不
同分支目标的线程，有可能在“立即后支配点”之前，提前完成
各自分支的执行，实现聚合。
√例子：假设if分支只有1条指令、else分支只有2条指令，当
if分支的线程执行完1条指令后，可能刚好else分支的线程也
执行完了2条指令；此时这两组线程就会提前聚合，不用等
到原本默认的“立即后支配点”。
````

## slide_1058

PDF 第 529 页下半页 · `resources/lecture/slides/slide_1058.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）：让不同分支的线程同
时并行执行
√实现方式：Warp拆分（Warp-splits）
√当Warp遇到分支时，会把线程拆分成多个小组，每个小
组叫warp-split
√每个warp-split里的线程，都走同一条分支路径
√拆分后，这些warp-split可以被GPU的硬件同时调度执行，
从而利用并行性，避免传统的串行等待
√总结：通过将Warp拆分为“同分支的线程组（warp-
splits）”，并让这些分组并行执行，来解决分支发散导致的
性能损失，实现“多路径并行”。
````

## slide_1059

PDF 第 530 页上半页 · `resources/lecture/slides/slide_1059.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）
√传统（基线）方案中，处理分支发散的流程
√当一个Warp因分支拆分成多个warp-splits后，这些
warp-splits会逐个串行执行：
√先让其中一个warp-split执行它对应的分支路径，直到
该分组走到“收敛点”；
√然后再执行下一个warp-split，直到所有分组都到达收
敛点，线程才重新聚合。
````

## slide_1060

PDF 第 530 页下半页 · `resources/lecture/slides/slide_1060.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/多路径并行（Multi-PathParallelism）
√既然串行化不是“正确运行”的必要条件，且串行会降低性
能，可以设计“多路径并行”方案（让warp-splits同时执
行)；
V既保证结果正确，又提升GPU在分支发散场景下的效率。
````

## slide_1061

PDF 第 531 页上半页 · `resources/lecture/slides/slide_1061.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）的硬件基础：Warp内
线程的资源与通信方式
√Warp内线程有独立寄存器（independentregisters）：
GPU的一个Warp包含多个线程（通常32个），但每个线程
都有专属的寄存器空间
√线程之间的寄存器数据不会互相覆盖、干扰，每个线程可
以独立存储自己的计算中间结果。
V当Warp拆分成多个warp-splits（不同分支的线程组）并
同时执行时，各分组的线程可以用自己的独立寄存器存数
据，不会出现数据混乱，保证了并行执行的正确性。
````

## slide_1062

PDF 第 531 页下半页 · `resources/lecture/slides/slide_1062.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/多路径并行（Multi-PathParallelism）
√多路径执行模式（multi-pathexecutionmode）：让同一个
Warp的多个warp-splits并行执行
````

## slide_1063

PDF 第 532 页上半页 · `resources/lecture/slides/slide_1063.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/多路径并行（Multi-PathParallelism）
√warp-splits的实际硬件执行逻辑：不同的warp-splits，不能
在同一个硬件单元的同一时钟周期内执行
√warp-splits实际执行方式：指令交织（interleave）
````

## slide_1064

PDF 第 532 页下半页 · `resources/lecture/slides/slide_1064.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）
√warp-splits虽然做不到“同周期同硬件”，但warp-splits可
以在同一个硬件上“穿插执行指令”（即“交织”）
√第1个时钟周期：执行warp-splitA的一条指令；
√第2个时钟周期：执行warp-splitB的一条指令；
√第3个时钟周期：再回到warp-splitA的下一条指令
/warp-splits“交替穿插”的方式，和GPU中“多个Warp在
同一个数据通路（datapath）上交织执行指令”的逻辑是一
样的：本质是在时间维度上利用硬件资源，避免传统串行方
式下的硬件闲置。
````

## slide_1065

PDF 第 533 页上半页 · `resources/lecture/slides/slide_1065.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）的实际形态
√不是“空间上同时跑多个warp-splits”（硬件限制做不到），
而是“时间上穿插执行多个warp-splits的指令”
√既适配了GPU的SIMT硬件特性，又实现了分支路径的并行
利用：提升硬件利用率。
````

## slide_1066

PDF 第 533 页下半页 · `resources/lecture/slides/slide_1066.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）：提升线程级并行以隐
藏内存延迟
√线程级并行（Thread-LevelParallelism，TLP）：可同时/
交替执行的线程数量，TLP越高，硬件越容易通过切换线程
来利用空闲时间。
√收益：通过交织执行不同warp-splits的指令，多路径执行模
式能提升应用的TLP
√传统方案是串行处理单个warp-split，TLP仅对应一个分组
的线程数；多路径并行（Multi-PathParallelism），多个
warp-splits的指令交织执行，相当于同时有多个分组的线程
处于可执行状态，可用的TLP变高了。
````

## slide_1067

PDF 第 534 页上半页 · `resources/lecture/slides/slide_1067.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）
√GPU的核心优化思路之一是“隐藏延迟”：当某个线程
/warp/线程块在等待内存访问结果时，切换到其他线程
/warp/线程块执行指令，避免硬件闲置。
V多路径模式提升了TLP：更多的线程/warp/线程块可以切换
执行，从而更充分的填充”内存访问带来的空闲时间，最终
隐藏内存延迟，提升了硬件的整体利用率。
````

## slide_1068

PDF 第 534 页下半页 · `resources/lecture/slides/slide_1068.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/多路径并行（Multi-PathParallelism）
Algorithm 3.1 Example of multi-path parallelism with branch divergence.
X=data[i];
//blockA
if（X>3）
result =Y[i] *i;// block B
result = Z[i] +i;
//blockC
return result;
//block D
Single-Path SIMTStack
A
A
Time
Multi-PathSIMTStack
A
Time
Multi-path execution at branch divergence
````

## slide_1069

PDF 第 535 页上半页 · `resources/lecture/slides/slide_1069.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）示例
√传统串行方式：先执行分支A的内存加载（等待延迟）→再
执行分支B的内存加载（再等延迟），两次延迟是“串行叠
加”的；
√多路径并行（Multi-PathParallelism）方式：分支A的内存
加载发起后，不等分支A完成，直接切换到分支B执行其内
存加载；两次内存延迟可以“部分重叠”，硬件在等待时不闲
置，从而提升执行效率。
````

## slide_1070

PDF 第 535 页下半页 · `resources/lecture/slides/slide_1070.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）
√单路径SIMT栈在“分支+内存等待”场景下的低效性
√在单路径SIMT栈中
√对应两个分支的blockB和blockC，会严格串行执行；
先让走B的warp-split完整跑完B块，再让走C的warp-
split跑完C块，直到两个分组都到达收敛点D。
V如果其中一个warp-split因等待内存数据而停滞
（stalled），传统方案也会等待恢复，不会切换到另一
个分支的block执行。
````

## slide_1071

PDF 第 536 页上半页 · `resources/lecture/slides/slide_1071.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）
对比维度
传统单路径方案
多路径并行方案
空闲周期填补逻
切换到其他Warp的任务来填补空
用同一个Warp内的其他
辑
闲
warp-splits（交织执行）填
补空闲
填补依赖的资源需足够多的“外部活跃Warp”
依赖自身Warp拆分出的多
个warp-splits
适用场景限制
仅在Warp数量多、分支少的场景适配分支多、Warp数量少
能有效填补
的场景 (如短计算核)
填补效率
被动、不稳定（依赖外部Warp状主动、稳定（利用自身
（焰
Warp内的并行资源）
````

## slide_1072

PDF 第 536 页下半页 · `resources/lecture/slides/slide_1072.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径并行（Multi-PathParallelism）
√当Warp拆分后的warp-splits执行时，若遇到内存访问
（GPU中内存访问延迟较高，线程会进入空闲等待），可以
让其他Block中拆分后的warp-splits“交错执行”（例如
BlockB和BlockC的warp-splits穿插运行），隐藏内存访问
导致的空闲周期，避免闲置计算资源，提升GPU的执行效率
V多路径并行通过交错执行不同warp-splits的路径，掩盖内存
延迟，解决分支发散带来的资源浪费
````

## slide_1073

PDF 第 537 页上半页 · `resources/lecture/slides/slide_1073.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/动态Warp细分（Dynamic Warp Subdivision，DWS)
√为了解决GPU中Warp内分支分歧导致的性能损失，研究方向包括多
路径并行（Multi-PathParallelism，让分歧路径同时执行）和动态
Warp细分（DynamicWarpSubdivision，拆分Warp为子单元独立
调度），其中DWS是首个利用多路径执行提升TLP的方案。
√引l用：Meng等人在2010年提出DWS
√定义：将一个Warp动态拆分成多个小的子Warp（WarpSplit），
每个Split对应一条分歧路径，这些Split可以独立调度执行。
√Warp内16个线程走if、16个走else，就拆成两个16线程的Split，
分别执行各自的路径。
√优点：既保留了SIMT的效率，又能利用多路径的TLP，同时还能容
忍内存延迟分歧（例如部分线程因缓存命中可以先执行）。
````

## slide_1074

PDF 第 537 页下半页 · `resources/lecture/slides/slide_1074.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/动态Warp细分（Dynamic Warp Subdivision，DWS)
VSIMT栈的作用：在GPU的SIMT架构中，SIMT栈是用来记录
Warp执行状态（分支上下文、程序计数器、等）的硬件结构。
传统SIMT栈只跟踪整个Warp的状态，所以分支分歧时只能“串
行执行不同路径”（等一条路径跑完再跑下一条）。
/DWS的技术改进：扩展SIMT栈+Warp-SplitTable，在原有的
SIMT栈基础上，新增一个“warp-split table（Warp拆分表）
V当Warp出现分支分歧时，把这个“分歧的Warp”拆分成多个
独立的子单元（warp-splits），每个warp-split对应一条分歧
路径；而warp-splittable会记录每个子单元的执行状态。
````

## slide_1075

PDF 第 538 页上半页 · `resources/lecture/slides/slide_1075.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V动态Warp细分(Dynamic Warp Subdivision，DWs)
VDWS的效果：
√通过“扩展SIMT栈+warp-splittable”，原本只能串行执行
的分歧路径，现在可以让拆分出的warp-splits并发调度执行；
√相当于把“整个Warp的串行分支”，变成了“子Warp的并行
分支”，从而落实了“多路径并行”的思路，提升分支分歧时
的执行效率。
√总结：
√DWS通过新增warp-splittable扩展SIMT栈，将分歧Warp
拆分为并发的子Warp（warp-splits），实现了多路径并行，
解决传统SIMT分支分歧的串行低效问题。
````

## slide_1076

PDF 第 538 页下半页 · `resources/lecture/slides/slide_1076.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V双路径执行（Dual-PathExecution，DPS）
VMotivations： 动态Warp细分 (Dynamic Warp Subdivision，DWS)
带来硬件实现复杂度高的问题（管理多个子Warp的状态、调度逻辑
更复杂、等）。
VRhu和Erez在2013年提出了双路径执行（Dual-PathExecution，
DPS），限制每个Warp最多同时执行2个并发的warp-splits，即只
支持“双路径并行”
√总结：
√通过“双路径”的限制，既保留了多路径并行的核心优势（解决分
支分歧的串行低效问题），又降低了硬件实现的复杂度
VDPS是多路径并行方向下的轻量化方案，用“双路径限制”平衡了
分支分歧的性能提升与硬件实现成本。
````

## slide_1077

PDF 第 539 页上半页 · `resources/lecture/slides/slide_1077.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径执行（Multi-PathExecution，MPE）
VMotivations :
√双路径执行（Dual-PathExecution，DPS）为了简
化硬件，限制每个Warp最多同时仅执行2个warp-
splits。当Warp遇到超过2条的分歧路径（比如嵌套
if/else）时，DPS的双路径限制会让多余路径只能串
行执行，无法充分发挥多路径并行的性能。
````

## slide_1078

PDF 第 539 页下半页 · `resources/lecture/slides/slide_1078.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径执行（Multi-PathExecution，MPE）
VMotivations:
√传统GPU的SIMT栈（包括之前DWS、DPS的扩展
方案），要么只能管理少量路径（如DPS的双路
径），要么在多路径场景下难以高效处理“分支后
的收敛同步”（不同路径执行完后如何重新合并线
程）。
````

## slide_1079

PDF 第 540 页上半页 · `resources/lecture/slides/slide_1079.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径执行模型（Multi-PathexecutionModel，MPM）
√2014年，ElTantaway等人提出了多路径执行（Multi-Path
Execution，MPE），移除了DPS的“双路径限制”，支持
Warp同时执行多条分歧路径（不再局限于2条），从而适配
更复杂的分支场景，更充分的利用多路径并行的性能潜力。
√总结：MPM通过“拆分表管多路径状态+收敛表管分支后
聚合”的双表设计，既突破了DPS的双路径限制，又解决了
多路径执行后的收敛同步问题，让Warp内的复杂分支分歧
能更高效地并行执行。
````

## slide_1080

PDF 第 540 页下半页 · `resources/lecture/slides/slide_1080.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/多路径执行模型（Multi-PathexecutionModel，MPM）
√技术方案：
√用“warp拆分表+收敛表”替代传统SIMT栈，同时实现
“多路径状态管理”和“分支后收敛同步”
VWarp拆分表（WarpSplitTable）
√记录被拆分后的每个warp-split（子Warp）的执行状
态（当前路径、程序计数器、线程掩码、等），负责管
理多路径下的子Warp单元（类似DWS的warp-split
table，配合收敛表使用）。
````

## slide_1081

PDF 第 541 页上半页 · `resources/lecture/slides/slide_1081.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径执行模型（Multi-PathexecutionModel，MPM)
√技术方案：
√用“warp拆分表+收敛表”替代传统SIMT栈，同时实现
“多路径状态管理”和“分支后收敛同步”
√收敛表（Reconvergence Table)
√MPM新增的关键组件，作用是记录各个warp-split
的收敛点（即分支执行结束后，所有路径需要重新聚
合的程序位置）。
/当不同路径的warp-split执行到收敛点时，能通过这
个表高效地重新合并为原Warp，避免多路径执行后
的同步混乱。
````

## slide_1082

PDF 第 541 页下半页 · `resources/lecture/slides/slide_1082.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V多路径执行模型（Multi-PathexecutionModel，MPM)
√技术方案：
√用“warp拆分表+收敛表”替代传统SIMT栈，同时实现
“多路径状态管理”和“分支后收敛同步”
√Warp拆分表（WarpSplitTable）和收敛表
（ReconvergenceTable）是MPM实现多路径并行的核
心分工组件；拆分表管“子Warp的维护”，收敛表管
“子Warp的同步聚合”，共同支撑Warp内多分支的高效
并行。
````

## slide_1083

PDF 第 542 页上半页 · `resources/lecture/slides/slide_1083.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
√更优收敛
VPDOM 栈 收 敛 机 制（The post-dominator stack-based
reconvergence mechanism , PDOM） [Fung et al., 2007,
Fung et al., 2009]
√motivations：分支发散会导致warp无法并行执行，只能
串行处理不同分支，大幅降低GPU执行效率；因此需要
管理发散路径，让线程尽快“重新收敛”（Reconverge）
（回到同一执行路径）。
V优点：基于PDOM栈的收敛机制，更通用、更自动化：
对于多种源码的控制流，都能通过统一算法找到正确的收
敛点，比传统依赖源码控制流的方案更灵活、高效。
````

## slide_1084

PDF 第 542 页下半页 · `resources/lecture/slides/slide_1084.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
/更优收敛
VPDOM 栈 收 敛 机 制（The post-dominator stack-based
reconvergence mechanism , PDOM)
对比维度
传统收敛方案（如AMD等）
基于PDOM栈的收敛机制
核心思路
依赖源码控制流习惯，转译为硬件
通过统一算法识别“后支配者”
指令确定收敛点
（天然收敛点）
收敛点确定方式
手动/半手动翻译源码的if/else等控
自动识别：所有分支路径必经
制流结构
过的“后支配者”位置
通用性
依赖源码写法，不同控制流需不同
不依赖源码结构，适配任意控
指令适配
制流场景
实现复杂度
需针对不同控制流写对应指令逻辑
统一算法，逻辑更简洁
````

## slide_1085

PDF 第 543 页上半页 · `resources/lecture/slides/slide_1085.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
V更优收敛
√立即后支配点（ImmediatePost-Dominator）：节点A的后
支配点中，距离节点A最近的节点。
√对于发散的分支（比如 if-else 的分支起点），立即后支
配点”是所有发散线程的执行路径都会经过的最近节点；
因此把这个点作为“收敛点”，能让发散的线程最早回到
同一执行路径，从而最大化的减少分支发散带来的性能损
耗。
````

## slide_1086

PDF 第 543 页下半页 · `resources/lecture/slides/slide_1086.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence
√2011年，Fung和Aamodt提出的一个代码示例：分支收敛的
时机，比“立即后支配点”还要早；这体现了更好的收敛
（Better Convergence）的目标。
√结论：
√传统的“以立即后支配点为收敛点”的策略不是最优的；
√Fung和Aamodt找到了比“立即后支配点”更早的收敛时
机，能让发散线程更快回到同一执行路径；
````

## slide_1087

PDF 第 544 页上半页 · `resources/lecture/slides/slide_1087.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√可能收敛点（Likely-Convergence Points）
VSIMT栈（SIMTStack）：warp的分支执行状态（分支
入口、收敛点、线程活跃掩码、等）是由SIMT栈来管理
的；SIMT栈相当于warp的“分支状态记录器”，确保分支
后线程能正确恢复执行。
````

## slide_1088

PDF 第 544 页下半页 · `resources/lecture/slides/slide_1088.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√可能收敛点（Likely-ConvergencePoints）
√SIMT栈（SIMTStack）：warp的分支执行状态（分支
入口、收敛点、线程活跃掩码、等）是由SIMT栈来管理
的；SIMT栈相当于warp的“分支状态记录器”，确保分支
后线程能正确恢复执行。
V2011年，Fung和Aamodt提出：扩展SIMT栈，加入可能
收敛点（Likely-Convergence Points）
````

## slide_1089

PDF 第 545 页上半页 · `resources/lecture/slides/slide_1089.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
V可能收敛点（Likely-Convergence Points）
√2011年，Fung和Aamodt提出：扩展SIMT栈，加入可能
收敛点（Likely-Convergence Points）
√传统的SIMT栈只记录“保证收敛的点”（立即后支配点、
等），但这些点位置较晚；
V扩展SIMT栈的功能，让SIMT栈额外记录“可能收敛点”：
即“不是完全保证所有线程都会聚合，但大概率会聚合”
的更早的节点；
收敛点”更早的收敛，进一步降低分支发散的性能损耗。
````

## slide_1090

PDF 第 545 页下半页 · `resources/lecture/slides/slide_1090.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√可能收敛点（Likely-Convergence Points）
√研究方法：
VSIMT栈条目（StackEntry）
√SIMT栈的每个“entry”，是记录单个分支执行状态
的单元（分支的入口程序地址、线程活跃掩码、收敛
点信息、等）。
V传统的SIMT栈条目只包含“保证收敛点”的信息，
增加新字段来管理“可能收敛点”。
````

## slide_1091

PDF 第 546 页上半页 · `resources/lecture/slides/slide_1091.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√可能收敛点（Likely-Convergence Points）
√研究方法：
√新增两个字段：LPC、LPos，记录“可能收敛点”
VLPC
VLikely Convergence Program Counter，可能收
敛点的程序计数器
V作用：用于记录“可能收敛点”对应的代码位置；
让warp知道“可以尝试提前聚合的代码位置”。
````

## slide_1092

PDF 第 546 页下半页 · `resources/lecture/slides/slide_1092.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√可能收敛点（Likely-ConvergencePoints）
√研究方法：
√新增两个字段：LPC、LPos，记录“可能收敛点”
VLPos：LikelyConvergence Position，可能收敛条目的栈位
置
√作用：
√当某个分支的可能收敛点≠立即后支配点（即存在更早的
潜在收敛点）时，会在SIMT栈中创建一个“特殊的可能
收敛条目”；
V记录这个“特殊可能收敛条目”在SIMT栈中的位置，以
便warp后续找到并使用这个更早的收敛点。
````

## slide_1093

PDF 第 547 页上半页 · `resources/lecture/slides/slide_1093.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√可能收敛点（Likely-ConvergencePoints）
VLPC记录可能收敛点的代码位置，LPos定位SIMT栈中对
应这个收敛点的特殊条目
V通过给每个SIMT栈条目增加这两个字段，SIMT栈就能
同时管理“保证收敛点”和“可能收敛点”的状态，让
warp在执行时可以尝试在更早的“可能收敛点”聚合，从
而实现更好的收敛。
````

## slide_1094

PDF 第 547 页下半页 · `resources/lecture/slides/slide_1094.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√可能收敛点（Likely-ConvergencePoints）
VLPC的PC：“可能收敛点”对应的指令地址（即线程会在此处重
新汇合的指令位置）。
VLPoS：“栈指针”，作用是记录特殊可能收敛项的栈位置。GPU
“立即后支配者”不一致，就会创建一个“特殊可能收敛项”，
LPos负责记录这个项在栈中的位置，以便Warp管理发散线程的
路径。
V通过识别“线程更可能汇合的位置（LPC）”，并借助LPC的PC
和LPos两个组件管理发散路径，让Warp内的线程更快收敛，最
终提升GPU处理分支发散场景的执行效率。
````

## slide_1095

PDF 第 548 页上半页 · `resources/lecture/slides/slide_1095.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√线程前沿（ThreadFrontiers）
V2011年Diamos等人提出的方案
√目标：更好的收敛（BetterConvergence），通过线程前沿
（ThreadFrontiers）跟踪线程的执行路径，让不同分支的线
程在合适的节点重新合并执行，减少串行执行的时间。
√脱离传统SIMT的“栈（Stack）”机制：传统SIMT处理分
支时，会用栈保存不同分支的执行状态（比如if分支的上下
文）；而线程前沿（ThreadFrontiers）完全抛弃了这个栈，
转而通过线程前沿（ThreadFrontiers）的方式，让发散后
的线程重新汇合。
````

## slide_1096

PDF 第 548 页下半页 · `resources/lecture/slides/slide_1096.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√线程前沿（ThreadFrontiers）
√编译器的支持：支持线程前沿（ThreadFrontiers）机制
的编译器会将内核（Kernel）中的“基本块（Basic
Block）”按拓扑顺序排序，能让线程的执行路径更规整，
便于线程前沿（ThreadFrontiers）跟踪和管理线程的收
敛。
V小结：线程前沿（ThreadFrontiers）是一种“放弃
SIMT栈、用线程前沿+编译器拓扑排序”的方案，目的
是解决GPUwarp分支发散的效率问题。
````

## slide_1097

PDF 第 549 页上半页 · `resources/lecture/slides/slide_1097.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√线程前沿（ThreadFrontiers）
√核心思想（Keyidea）：在线程前沿（ThreadFrontiers）
机制下，已经执行到“更高PC指令”的线程，永远不能跳转
到“更低PC的指令”。
√作用：结合之前提到的“编译器按拓扑顺序排序基本块”，线
程前沿（ThreadFrontiers）让线程的执行路径是单向递增的
（PC只增不减），避免了传统SIMT中分支导致的“PC回
溯”（比如if分支执行完跳回分支点），从而让线程的执行轨
迹更规整，便于跟踪和管理线程前沿（ThreadFrontiers），
最终实现更快的收敛。
````

## slide_1098

PDF 第 549 页下半页 · `resources/lecture/slides/slide_1098.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√线程前沿（ThreadFrontiers）
√循环（Loops）的处理：传统循环可能存在“提前跳出”（比如
break），导致PC跳转到循环外的低PC 指令，违背了上一页
提到的“PC单向递增”的核心思想，因此ThreadFrontiers 对循
环的处理是：将“循环出口”放在循环体的末尾。
√循环必须执行到循环体的最后一条指令才会退出，避免了“中途
跳出导致PC回溯”的情况，保证线程执行的PC始终是递增的，
从而适配ThreadFrontiers的单向执行规则。
√小结：线程前沿（ThreadFrontiers）的“规则保障”，通过限制
PC单向递增+调整循环结构，让线程执行路径更可控，从而实
现分支发散后的高效收敛。
````

## slide_1099

PDF 第 550 页上半页 · `resources/lecture/slides/slide_1099.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√线程前沿（ThreadFrontiers）“warp重新收敛”的机制
√前提：排序后的代码布局（sortedcodelayout），代码
的指令执行顺序（PC的递增顺序）是符合程序控制流依
赖的，同时保证了线程执行的PC只能单向递增（之前的
核心思想）。
````

## slide_1100

PDF 第 550 页下半页 · `resources/lecture/slides/slide_1100.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√线程前沿（ThreadFrontiers）“warp重新收敛”的机制
√发散warp的收敛方式
√当warp出现分支发散（不同线程处于不同PC位置）时，
线程前沿（ThreadFrontiers）会优先处理PC更低的线程
（即执行进度更慢的线程），让这些线程快速执行指令、
“追上”PC更高的线程（执行进度更快的线程）。
/由于代码布局是排序后的（PC单向递增），低PC线程的
执行路径是连续向前的，不会出现回溯；当低PC线程的
PC 逐渐增加到与高PC 线程的PC一致时，整个warp就
重新回到了“执行相同指令”的状态：完成了收敛。
````

## slide_1101

PDF 第 551 页上半页 · `resources/lecture/slides/slide_1101.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent PathManagement
VBetter Convergence:
√线程前沿（ThreadFrontiers）“warp重新收敛”的机制
√核心作用：线程前沿（ThreadFrontiers）的“优先低
PC线程”的策略，避免了传统SIMT中“串行执行不同
分支”的低效模式，而是通过“追赶式”的并行执行，让
发散的线程更快汇合，从而提升GPU的执行效率。
````

## slide_1102

PDF 第 551 页下半页 · `resources/lecture/slides/slide_1102.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
√机会性早期收敛（Opportunistic EarlyReconvengence，
OREC)
√2014年ElTantaway等人提出的策略
V核心目标：提升非结构化控制流的GPU应用的SIMD效
率。“非结构化控制流”指复杂／混乱的分支逻辑，比如嵌
套if、多条件跳转等，这类场景分支发散会更严重，传统
SIMT效率极低）。
√关键优势是：不需要额外的编译器分析；相比于线程前
沿（ThreadFrontiers）依赖编译器对基本块做拓扑排序，
OREC对编译器的依赖更弱，落地成本更低。
````

## slide_1103

PDF 第 552 页上半页 · `resources/lecture/slides/slide_1103.png`

````text
Research Directions on Branch Divergence: Intra-Warp
Divergent Path Management
VBetter Convergence:
机会性早期收敛（Opportunistic Early Reconvengence，OREC）
VOREC的技术基础：多路径SIMT栈（Multi-PathSIMTStack）
√传统SIMT栈只能保存单个分支路径的执行上下文（比如if分支
的状态）；
√“多路径SIMT栈”：同时管理多个分支路径的状态，让线程在执
行过程中，只要遇到“不同分支可提前汇合”的机会（比如部分线
程的分支执行完毕、可与其他线程合并），就能利用这个栈快速
收敛，不用等到所有分支都执行完，这也是“机会性
（Opportunistic）”和“早期（Early）”的由来。
√总结：OREC是一种“轻依赖编译器、针对复杂分支场景”的收
敛方案，通过改进的多路径SIMT栈，让发散线程“能早收敛就
早收敛”，提升GPU执行效率。
````

## slide_1104

PDF 第 552 页下半页 · `resources/lecture/slides/slide_1104.png`

````text
讲授内容：TheSIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
> Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detectionof Uniform orAffineVariables
>ExploitingUniform or AffineVariables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
>Drowsy State Register File
>RegisterFileVirtualization
>Partitioned Register File
>RegLess
````

## slide_1105

PDF 第 553 页上半页 · `resources/lecture/slides/slide_1105.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√基础概念：
√SIMT/SIMD（GPU传统架构）：一个warp内的所有线程执
行相同指令，分支发散时会串行执行不同分支，效率低下；
VMIMD（多指令多线程）：不同线程可以同时执行不同指令，
天然适配分支发散的场景（每个分支的线程直接并行执行不
同指令）。
√基本思想：给GPU加入有限的MIMD能力（不是完全改成
MIMD架构），以此提升GPU对“发散控制流”（比如复杂分
支、多条件跳转）的兼容性一一让发散的线程不用再串行执行，
而是能并行跑不同指令。
````

## slide_1106

PDF 第 553 页下半页 · `resources/lecture/slides/slide_1106.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√运行模式：双模式切换
VSIMD模式（对应GPU传统的SIMT模式）：用于“无
分支发散”或“分支简单”的场景，保持GPU原本的高并
行效率；
VMIMD模式：当遇到严重的分支发散时，切换到该模式，
让不同线程执行不同指令，直接并行处理不同分支，避免
SIMT下的串行开销。
√小结：“按需切换架构模式”：平时用高效的SIMT，发散严
重时切MIMD，兼顾了常规场景的效率和发散场景的兼容性
````

## slide_1107

PDF 第 554 页上半页 · `resources/lecture/slides/slide_1107.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√运行模式：双模式切换
VSIMD模式（对应GPU传统的SIMT模式）
√指令发射逻辑：GPU前端（负责取指、发指的模块）
只发出一条指令，让当前warp内的所有线程都执行这
条指令。
√适用场景：warp无分支发散的场景（比如所有线程走
相同逻辑），这是GPU原本的高效运行模式；通过
“单指令多线程”最大化并行效率。
````

## slide_1108

PDF 第 554 页下半页 · `resources/lecture/slides/slide_1108.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√运行模式：双模式切换
VMIMD模式
√指令发射逻辑：当warp出现分支发散时，GPU前端会
给这个warp内的每个线程单独发射不同的指令（例如
走if分支的线程发if内的指令，走else分支的线程发else
内的指令）。
/适用场景：分支发散严重的场景，让不同分支的线程能
并行执行各自的指令，避免了传统SIMT模式下“串行
执行不同分支”的效率损耗。
````

## slide_1109

PDF 第 555 页上半页 · `resources/lecture/slides/slide_1109.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√运行模式：双模式切换
√SIMD模式（对应GPU传统的SIMT模式）
√优势1：利用“控制流局部性”
√控制流局部性（control-flowlocality），指warp内
所有线程的执行路径（控制流）是一致的（例如：都
走相同的分支、执行相同的指令序列）。
√SIMD模式正好适配这种“控制流一致”的特点；通
过“单指令驱动多线程”，可以最大化利用这种局部
性，让warp以最高效的方式并行执行。
````

## slide_1110

PDF 第 555 页下半页 · `resources/lecture/slides/slide_1110.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√运行模式：双模式切换
VSIMD模式（对应GPU传统的SIMT模式）
√优势2：保证能效
√此时SIMD模式的能效（energyefficiency）和传
统SIMD架构（也就是GPU原本的SIMT架构）相
同：新增MIMD能力"不会让GPU在“无发散”的
常规场景下损失性能或增加能耗，兼顾了新功能与原
有场景的效率。
````

## slide_1111

PDF 第 556 页上半页 · `resources/lecture/slides/slide_1111.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√运行模式：双模式切换
√warp出现分支发散时，会切换到MIMD模式
√原本GPU用SIMD执行WarP，但分支发散会让SIMD的
“同步执行”失效；此时切换到MIMD模式，让不同线程可以
独立执行不同分支的指令。
√MIMD模式下warp效率会降低，但性能损失比传统SIMD架构
更小
√MIMD本身没有SIMD“一条指令处理多数据”的效率优势，
所以运行会更低效；但传统SIMD处理分支发散时，需要串行
执行不同分支（比如先执行if分支的线程，再执行else分支的线
程），开销极大，因此“发散时切MIMD”的方式，整体性能
损失反而比传统SIMD的分支发散处理更小。
````

## slide_1112

PDF 第 556 页下半页 · `resources/lecture/slides/slide_1112.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√向量线程架构（Vector-ThreadArchitecture，VT）
√2004年Krashinsky等人提出的架构，核心是融合SIMD
和MIMD的优点：
√保留SIMD的优势：单指令多数据带来的高并行效率
（适合无分支的批量任务）；
√吸收MIMD的优势：多指令多数据带来的分支灵活性
（适合线程执行不同逻辑的场景）；
√最终目标是同时兼顾“并行效率”和“分支处理能力”，解
决传统SIMD分支发散低效、纯MIMD单线程性能差的
问题。
````

## slide_1113

PDF 第 557 页上半页 · `resources/lecture/slides/slide_1113.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√向量线程架构（Vector-ThreadArchitecture，VT）
√核心思想：一组执行lane+共享L1指令缓存
√Lane（执行通道）：可以理解为独立的计算单元（类似
MIMD的单个线程核心），每个lane能独立执行指令；
V共享L1指令缓存：所有lane共用同一块指令缓存
既像
SIMD那样“共享指令”（减少指令冗余、提升缓存利用率），
又能让不同lane基于缓存里的指令灵活执行不同操作（实现
MIMD的分支处理能力）。
√总得来说，VT架构用“共享指令缓存+独立执行lane”的设计，把
SIMD的“高效并行”和MIMD的“分支灵活”捏到了一起，是解决
GPU分支发散问题的一种经典思路。
````

## slide_1114

PDF 第 557 页下半页 · `resources/lecture/slides/slide_1114.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
VTemporal SIMT 架构
√2011年Keckler、Krashinsky等人提出的架构
V核心思想：让每个执行lane（计算单元）可以以MIMD
方式独立执行指令。
√与Vector-Thread（VT）架构是一致的：通过“让单个
计算单元灵活执行不同指令”，既保留GPU原有的并
行能力，又能处理分支发散场景下线程执行不同分支的
需求。
````

## slide_1115

PDF 第 558 页上半页 · `resources/lecture/slides/slide_1115.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√Temporal SIMT 架构
√和VT架构的关联
√与VT架构的设计目标、核心逻辑是相似的：都是通过
“融合MIMD的灵活性”来解决传统SIMD/SIMT架构
的分支发散低效问题，只是具体实现细节（比如指令调
度、缓存协作）可能有差异。
√总而言之，TemporalSIMT是VT架构思路的延续／变体，
核心都是靠“lane的MIMD执行能力”来降低分支发散的性
能损失。
````

## slide_1116

PDF 第 558 页下半页 · `resources/lecture/slides/slide_1116.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
VTemporal SIMT 架构
√传统SIMT的执行方式：
√一个warp（线程束）是跨所有执行lane（计算单元）
“锁步（lockstep）”执行的
√所有lane同时执行同一条指令，严格同步推进（比如
32个lane同时执行warp里32个线程的同一条指令）
√在无分支时效率很高，但遇到分支发散时，必须串行执
行不同分支，性能损失大。
````

## slide_1117

PDF 第 559 页上半页 · `resources/lecture/slides/slide_1117.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
VTemporalSIMT架构
√TemporalSIMT的执行逻辑：改变了warp与lane的绑
定方式，时间复用（time-multiplex）+lane独立运行
warp
√不再让一个warp跨所有lane锁步执行，而是把单个
warp的执行拆分成时间片，放到一个lane里分时完
成，例如：一个warp的32个线程，在同一个lane 的
不同时间片里依次执行；
√每个lane会独立运行一组属于自己的warp，不是多个
lane共享一个warp。
````

## slide_1118

PDF 第 559 页下半页 · `resources/lecture/slides/slide_1118.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√Temporal SIMT 架构
√通过“摆脱锁步+lane独立运行warp”，让每个lane可
以自主调度自己的warp执行逻辑：当遇到分支发散时，
每个lane的warp可以独立选择分支指令，不用和其他
lane同步，从而降低分支发散带来的性能损失。
√总而言之，TemporalSIMT用“时间复用单个lane执行
warp+lane独立管理warp”的方式，打破了传统SIMT的
锁步限制，提升了分支场景的灵活性。
````

## slide_1119

PDF 第 560 页上半页 · `resources/lecture/slides/slide_1119.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
√多指令多线程（MIMD）：解决分支发散
√可变Warp 尺寸架构（Variable Warp Size,VWS)
VRogers等人在2015年提出
V关键特点：
√架构包含多个“切片（Slice）”（例如8个切片）；
√每个切片都独立配备取指和解码单元（fetchand
decode unit) ;
V效果：每个切片可以同时执行不同的指令（类似MIMD
的能力），从而让Warp内的线程可以拆分到不同切片执
行不同分支，减少分支发散带来的性能损失。
````

## slide_1120

PDF 第 560 页下半页 · `resources/lecture/slides/slide_1120.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√可变Warp尺寸架构（Variable Warp Size,VWS）
V与其他架构的关联：VWS的设计思路和向量线程
(Vector-thread,VT）、时间 SIMT (Temporal SIMT)
架构类似：都是通过拆分线程组、增加执行单元的独立性，
来提升分支场景下的并行效率。
VVWS是通过多切片+每个切片独立取指译码的方式，
让GPU具备部分MIMD能力，从而缓解SIMT架构中
分支发散的性能问题。
````

## slide_1121

PDF 第 561 页上半页 · `resources/lecture/slides/slide_1121.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
√多指令多线程（MIMD）：解决分支发散
√传统GPU的大Warp处理方式
Y通过时间复用（time-multiplexing）+窄数据通路
（narrow datapath）来处理;
V简单说就是：大Warp里的线程不是同时执行，而是“分
时”使用硬件中较窄的运算／数据通路，串行化处理部分
任务。
V在分支发散时，大Warp内的线程会被迫串行执行不同分
支，性能损失较明显。
````

## slide_1122

PDF 第 561 页下半页 · `resources/lecture/slides/slide_1122.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
VVwS架构的Warp设计：窄Warp
√每个切片（Slice）中包含的是窄Warp，例如：4线程
宽的 Warp，即 4-wide warps
V每个切片的窄Warp能独立并行，最终缓解了传统大
Warp在分支场景下的性能瓶颈。
√总而言之，VWS用每个切片配窄Warp的方式，替代了传
统大Warp分时复用窄通路，进一步强化了MIMD能力以
应对分支发散。
````

## slide_1123

PDF 第 562 页上半页 · `resources/lecture/slides/slide_1123.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
√多指令多线程（MIMD）：解决分支发散
√VWS架构中执行实体的分组设计
√核心：引入“gangs”这个概念，把之前的“窄Warp”整
合起来，既保留MIMD能力，又实现大规模并行
gangs 的定义：窄Warp 的分组
VVWS里每个切片的窄Warp，例如4线程宽，会被组
合成一个更大的执行实体，这个实体被称为 gangs。
````

## slide_1124

PDF 第 562 页下半页 · `resources/lecture/slides/slide_1124.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
VVWS架构中执行实体的分组设计
gangs的组成规则
√每个 gang 的成员是：来自每个切片的一个Warp。
√例如，如果VWS有8个切片，每个切片都有1个窄
Warp，那么1个gang就包含这8个切片各自的窄
Warp；相当于把不同切片的独立Warp凑成一组，作
为整体执行单元。
````

## slide_1125

PDF 第 563 页上半页 · `resources/lecture/slides/slide_1125.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
VVWS架构中执行实体的分组设计
√作用：
√保留MIMD能力：因为每个切片的Warp有独立的取指／解
码单元，所以gang里的每个Warp（来自不同切片）可以并
行执行不同指令，继续缓解分支发散；
√实现大规模并行：gang作为“更大的执行实体”，能同时调度
多个切片的窄Warp，兼顾了“窄Warp应对分支”和“大规模
线程并行”的需求。
V总而言之，gangs 是VWS里“窄Warp 的组合单元”，通过“每
个gang包含各切片的一个Warp”，既维持了MIMD 特性（应对
分支），又实现了更大规模的线程并行。
````

## slide_1126

PDF 第 563 页下半页 · `resources/lecture/slides/slide_1126.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
Y同时分支交织（SimultaneousBranchInterweaving）
VBrunie等人在2012年提出
√目标：让不同分支的指令并行执行，减少分支发散的性能
损失。
````

## slide_1127

PDF 第 564 页上半页 · `resources/lecture/slides/slide_1127.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√同时分支交织（Simultaneous BranchInterweaving）
√技术路线：
VSBI （ Simultaneous Branch Interweaving ）:单
Warp内的分支交织，在同一个Warp内，同时执行不
同分支的指令：
√传统SIMT 中，Warp只能执行同一条指令；
VSBI允许Warp同时处理多个分支的指令（类似
MIMD），用“活跃线程”填充闲置的硬件资源（比
如if分支的活跃线程和else分支的活跃线程同时执
行）。
````

## slide_1128

PDF 第 564 页下半页 · `resources/lecture/slides/slide_1128.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√同时分支交织（SimultaneousBranchInterweaving）
VSBI技术路线：
√把SIMT前端扩展为每个周期能发射2条不同的指令：这是从“单
（（），（（S）
√当同一个Warp遇到分支发散（比如部分线程走if分支、部分走else
分支）时，传统SIMT会“先执行if分支指令、再执行else分支指令
（串行）；
V而SBI会从同一个Warp中，同时发射这两个分支的指令（比如if
分支的指令和else分支的指令，在同一个周期内被前端一起发出
去）。
√总而言之，改进让GPU在“单Warp分支发散”的场景下，能同时处
理两个分支的指令（靠前端“每周期发2条不同指令”的能力），从而
减少分支发散导致的硬件闲置，提升执行效率。
````

## slide_1129

PDF 第 565 页上半页 · `resources/lecture/slides/slide_1129.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
√同时分支交织（SimultaneousBranchInterweaving）
VBrunie等人在2012年提出
√目标：让不同分支的指令并行执行，减少分支发散的性能损
失。
V技术路线：
VSWI （Simultaneous Warp Interweaving）：多 Warp 间
的交织，在不同Warp之间，同时执行不同分支的指令
√传统GPU的Warp调度是“单指令多Warp”；
VSWI允许调度器同时从多个Warp中选择不同分支的指
令执行，进一步利用硬件的并行能力。
````

## slide_1130

PDF 第 565 页下半页 · `resources/lecture/slides/slide_1130.png`

````text
Research Directions on Branch Divergence: Adding MIMD
Capability
V多指令多线程（MIMD）：解决分支发散
同时分支交织（Simultaneous BranchInterweaving)
√关键：当GPU遇到分支发散（即同一个Warp内的线程
要走不同的分支路径，比如if和else两个目标）时，不再
像传统SIMT那样“先执行其中一个分支、再执行另一个
分支”（串行执行），而是同时执行这两个分支的目标路
径。
V总而言之，SBI技术把分支发散时的SIMTStack的串行
执行变成SBI的并行执行，从根源上降低了SIMT架构
在控制流不规则场景下的性能损耗。
````

## slide_1131

PDF 第 566 页上半页 · `resources/lecture/slides/slide_1131.png`

````text
讲授内容：The SIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
> Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform orAffineVariables
>Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
> Drowsy State Register File
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1132

PDF 第 566 页下半页 · `resources/lecture/slides/slide_1132.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT架构中分支管理硬件（SIMT栈）的低
面积成本设计
VSIMT栈的作用
V在GPU的SIMT架构中，Warp 遇到分支（如if-else)
时，需要保存分支的上下文信息（例如，程序计数器PC、
分支掩码、等），用来后续恢复不同分支的执行：这些信
息的存储硬件就是“SIMT栈”，每个Warp对应一个独立
的SIMT栈。
````

## slide_1133

PDF 第 567 页上半页 · `resources/lecture/slides/slide_1133.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT架构中分支管理硬件（SIMT栈）的低
面积成本设计
√硬件面积需求的优化
√基准（baseline）情况：每个Warp对应的SIMT栈，面
积需求仅为32×64位；这里32是栈的深度（支持最多32
层嵌套分支），64位是每个栈项的宽度（存储64位的地
址／上下文信息），总存储规模很小。
VAMDGCN架构的优化：通过设计改进（例如，减少不
必要的栈深度、紧凑存储格式），SIMT栈的面积需求可
以进一步降低到6×64位，硬件复杂度大幅减少。
````

## slide_1134

PDF 第 567 页下半页 · `resources/lecture/slides/slide_1134.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT架构中分支管理硬件（SIMT栈）的低
面积成本设计
√硬件面积需求的目标
√复杂度有效发散管理：处理分支发散的硬件（SIMT栈）
不需要占用大量芯片面积，既满足了分支上下文管理的功
能，又控制了硬件复杂度（成本、功耗），属于高效的设
计方案。
````

## slide_1135

PDF 第 568 页上半页 · `resources/lecture/slides/slide_1135.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT架构中分支管理硬件（SIMT栈）的规模性复杂
度问题
√SIMT栈的总面积随着GPU的两个设计参数增加而同步变大
V活跃Warp数量（in-flightwarps）：GPU为了隐藏内存延迟，
会同时维护大量“处于活跃／调度状态”的Warp（比如几十甚至
上百个）。而每个Warp 都需要独立的SIMT栈，因此Warp数
量越多，SIMT栈的总数量就越多，总面积会线性增长。
√每个Warp的线程数：如果Warp的线程数增加（比如从 32线
程扩到64线程），SIMT栈可能需要更大的存储规模（比如栈深
度／宽度增加），单个SIMT栈的面积会变大，进而推高总面积。
````

## slide_1136

PDF 第 568 页下半页 · `resources/lecture/slides/slide_1136.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT架构中分支管理硬件（SIMT栈）的规模性复杂
度问题
√现实挑战：
√虽然单个SIMT栈面积小，但GPU的Warp数量、线程数越多，
SIMT栈的总面积会越可观，可能带来硬件成本（面积、功耗）
的上升；
√需要“复杂度有效”的设计来控制这种规模增长的影响。
√总而言之，SIMT栈单个小、规模大，GPU的Warp／线程越多，
它的总面积会跟着膨胀，这是分支发散管理中需要优化的复杂度问
题之一。
````

## slide_1137

PDF 第 569 页上半页 · `resources/lecture/slides/slide_1137.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT栈硬件设计的资源浪费
√前提：多数GPU应用的分支发散并不常见
√典型的GPU应用中，分支发散的场景其实很少：大部分
情况下，Warp内的线程会执行相同的指令，很少遇到if-
else这类导致分支发散的代码。
````

## slide_1138

PDF 第 569 页下半页 · `resources/lecture/slides/slide_1138.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT栈硬件设计的资源浪费
√核心问题：SIMT栈的面积是闲置浪费SIMT栈是专门为
管理分支发散设计的硬件，但在上述分支发散很少的应用中
√因为不需要频繁保存／恢复分支上下文，SIMT栈虽然占
用了芯片上的物理面积，但大部分时间处于闲置状态；
V这些被SIMT栈占用的面积，原本可以用来提升GPU的
吞吐量：增加寄存器数量、扩充计算单元等，这些硬件能
直接加速应用执行。
````

## slide_1139

PDF 第 570 页上半页 · `resources/lecture/slides/slide_1139.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT栈硬件设计的资源浪费
√核心问题：SIMT栈的面积是闲置浪费SIMT栈是专门为
管理分支发散设计的硬件，但在上述分支发散很少的应用中
√因为不需要频繁保存／恢复分支上下文，SIMT栈虽然占
用了芯片上的物理面积，但大部分时间处于闲置状态；
V这些被SIMT栈占用的面积，原本可以用来提升GPU的
吞吐量：增加寄存器数量、扩充计算单元等，这些硬件能
直接加速应用执行。
````

## slide_1140

PDF 第 570 页下半页 · `resources/lecture/slides/slide_1140.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management）：SIMT栈硬件设计的资源浪费
√核心问题：SIMT栈的面积是闲置浪费SIMT栈是专门为
管理分支发散设计的硬件，但在上述分支发散很少的应用中
√当前为分支发散准备的SIMT栈，在多数场景下是余，
需要更高效的设计，例如：动态分配栈资源、共享栈空间、
等，来避免SIMT Stack带来的面积浪费，让硬件资源用
在更能提升性能的地方。
√总而言之，多数GPU应用很少遇到分支发散，但SIMT栈
还是占了硬件面积，这些面积本来能用来提升性能，所以需
要更“省资源”的分支管理方案。
````

## slide_1141

PDF 第 571 页上半页 · `resources/lecture/slides/slide_1141.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√核心：用替代机制取代独立的SIMT栈
V针对之前SIMT栈每个Warp独立分配、闲置时浪费资源的问
题，目前有很多研究提议：不再给每个Warp分配专属的SIMT
栈，而是用资源共享的替代机制来管理分支发散的上下文。
√替代机制的关键：资源动态复用
√管理分支发散的硬件资源（原本是每个Warp的专属SIMT栈）：
变成了“全局／动态分配”的共享资源；
V当某个Warp没有遇到分支发散时，它原本会占用的SIMT栈资
源，现在可以被调配给其他用途，例如：扩充计算单元、增加寄
存器容量、等，直接提升GPU的吞吐量。
````

## slide_1142

PDF 第 571 页下半页 · `resources/lecture/slides/slide_1142.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√意义：通过资源共享的替代机制，既实现了分支发散的上下
文管理，又避免了资源闲置浪费；硬件资源的利用效率更高，
同时控制了芯片面积、功耗等复杂度成本。
√总而言之，用共享资源的替代方案换掉每个Warp独有的
SIMT栈，这样没分支发散时，这些资源还能用于其他用途，
既解决了分支管理，又不浪费硬件。
````

## slide_1143

PDF 第 572 页上半页 · `resources/lecture/slides/slide_1143.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√常见SIMT栈的替代机制
√动态栈资源池：不再给每个Warp预分配专属SIMT栈，
而是建立一个全局的“栈资源池”，只有遇到分支发散的
Warp才从池里申请栈资源；无分支的Warp不占用栈资
源，池内资源可动态分配给有需要的Warp。
V寄存器复用机制：利用线程的通用寄存器（原本存计算数
据），临时存储分支上下文信息，不需要额外的SIMT栈
硬件；复用已有硬件资源，完全避免单独栈的面积开销。
````

## slide_1144

PDF 第 572 页下半页 · `resources/lecture/slides/slide_1144.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√常见SIMT栈的替代机制
V全局分支上下文池：将所有Warp的分支上下文（如PC、掩
码）统一存到一个“全局池”中，用索引标记每个Warp的上
下文，而非每个Warp独立存储；全局池的存储规模远小于
“每个Warp专属栈”的总面积，资源利用率更高。
/按需栈项分配：不是预分配整个SIMT栈（比如32层深度）
而是仅在Warp遇到分支时，按需分配“当前分支需要的栈项
（比如1-2层）；避免预分配带来的余存储，栈资源随分
支深度动态扩展。
````

## slide_1145

PDF 第 573 页上半页 · `resources/lecture/slides/slide_1145.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√标量寄存器文件（Scalar Register File）：GPU中通常有两类
寄存器
√向量寄存器：每个线程独立拥有，存储线程私有的计算数据；
√标量寄存器：Warp内所有线程共享，不是每个线程独立，而
是整个Warp共用一份；存储Warp级的公共信息，例如：
统一的程序计数器、分支状态、等。
VAMDGCN架构的标量寄存器文件，Warp内所有线程共
享的存储资源；AMDGCN架构的标量寄存器文能替代
SIMT栈的基础。
````

## slide_1146

PDF 第 573 页下半页 · `resources/lecture/slides/slide_1146.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√替代SIMT栈的功能：作为谓词寄存器（PredicationRegisters）
√谓词寄存器的作用：控制Warp内每个线程的活跃状态，例如：
分支发散时，标记执行if分支的线程、执行else分支的线程。
V在GCN架构中，共享的标量寄存器文件被直接用作谓词寄存器
√分支发散时，标量寄存器存储“线程活跃掩码”（记录每个线
程是否参与当前指令执行）；
V不需要额外的SIMT栈来存储分支上下文；直接复用了已有
的标量寄存器资源。
````

## slide_1147

PDF 第 574 页上半页 · `resources/lecture/slides/slide_1147.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√替代SIMT栈的功能：作为谓词寄存器（PredicationRegisters）
√谓词寄存器的作用：控制Warp内每个线程的活跃状态，例
如：分支发散时，标记执行if分支的线程、执行else分支的线
程。
V在GCN架构中，共享的标量寄存器文件被直接用作谓词寄
存器：
√分支发散时，标量寄存器存储“线程活跃掩码”（记录每个
线程是否参与当前指令执行）；
√不需要额外的SIMT栈来存储分支上下文；直接复用了已
有的标量寄存器资源。
````

## slide_1148

PDF 第 574 页下半页 · `resources/lecture/slides/slide_1148.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
√分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√替代SIMT栈的功能：作为谓词寄存器（PredicationRegisters）
√核心优势：资源复用
√不用为分支管理单独设计SIMT栈硬件，节省了芯片面积；
√标量寄存器本就是Warp共享的基础资源，用标量寄存器
实现分支控制，既满足了功能，又避免了资源闲置浪费，
是低成本管理分支发散的典型设计。
V总而言之，AMDGCN用Warp共享的标量寄存器文件当谓
词寄存器，既管了分支发散的线程活跃状态，又省了单独
SIMT栈的硬件开销，属于复杂度很低的分支管理方案。
````

## slide_1149

PDF 第 575 页上半页 · `resources/lecture/slides/slide_1149.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
√分支发散的复杂度有效管理（Complexity-EffectiveDivergenceManagement）
√AMDGCN架构中“用标量寄存器文件模拟SIMT栈”的软硬件协同
细节
√软件层：编译器用标量寄存器文件模拟SIMT栈
√当编译器分析GPU计算核函数（Kernel）时，若检测到潜在的
分支发散代码（比如if-else），不会依赖硬件SIMT栈，而是通
过软件逻辑利用Warp共享的标量寄存器文件，模拟出SIMT栈
的功能
√把分支上下文（如程序计数器、线程活跃掩码）存储到标量寄
存器中；
√用软件代码实现“栈的压入／弹出”操作，替代传统硬件
SIMT栈的功能。
√优势：完全复用已有标量寄存器资源，无需额外硬件栈的面积开
销。
````

## slide_1150

PDF 第 575 页下半页 · `resources/lecture/slides/slide_1150.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
√分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√AMDGCN架构中“用标量寄存器文件模拟SIMT栈”的软
硬件协同细节
V硬件层：GCN的特殊指令加速模拟过程
√软件模拟SIMT栈可能带来性能开销，因此GCN架构
设计了专用硬件指令：
√专用硬件指令针对“模拟SIMT栈”的操作（比如栈压
入、弹出、上下文切换）做了硬件加速；
√让软件模拟的效率接近甚至媲美传统硬件SIMT栈的
性能。
````

## slide_1151

PDF 第 576 页上半页 · `resources/lecture/slides/slide_1151.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
√分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√AMDGCN架构中“用标量寄存器文件模拟SIMT栈”的软硬件协
同细节
√软件层（编译器）复用已有资源，避免硬件余；
√硬件层（专用指令）弥补软件模拟的性能短板；
√既控制了硬件复杂度（无额外SIMT栈），又保证了分支管理的
效率。
√总而言之，GCN靠编译器用标量寄存器“软件模拟”SIMT栈，再
配合专用硬件指令加速，既省了硬件成本，又没丢性能，是低成本
管分支发散的妙招。
````

## slide_1152

PDF 第 576 页下半页 · `resources/lecture/slides/slide_1152.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-Effective
Divergence Management)
√线程前沿（ThreadFrontiers）：前面章节已经讨论过。
````

## slide_1153

PDF 第 577 页上半页 · `resources/lecture/slides/slide_1153.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√无栈SIMT（Stackless SIMT)
√Asanovic等人在2013年提出
√SIMT的时间维度（Temporal）扩展
√传统SIMT是空间并行：同一时间多个线程执行同一条指令；
TemporalSIMT”是在时间维度复用硬件资源：让线程在不同
时间片复用计算单元），进一步提升资源利用率。
V无栈（Stackless）设计
√传统SIMT中，每个线程需要维护独立的栈结构，用于保存分
支跳转的上下文
√无栈（Stackless）SIMT：去掉线程的独立栈，通过架构设计
减少资源开销，实现轻量级的线程管理。
````

## slide_1154

PDF 第 577 页下半页 · `resources/lecture/slides/slide_1154.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√无栈SIMT（Stackless SIMT)
√关键指令：syncwarp，管理分支发散的指令
√Warp是GPU中线程的基本调度单元
Vsyncwarp的作用：在Warp内的线程间做同步；当分支发散导
致线程组拆分后，通过该指令可以更高效的协调不同分支的线
程执行节奏，避免无意义的等待或资源浪费，最终实现复杂度
高效的分支发散管理
V总得来说，无栈SIMT（StacklessSIMT）通过无栈SMIT+时
间维度SIMT扩展+syncwarp同步指令，在不增加过多复杂度
的前提下，优化GPU中分支发散带来的性能损失。
````

## slide_1155

PDF 第 578 页上半页 · `resources/lecture/slides/slide_1155.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√无栈SIMT（Stackless SIMT)
√关键概念：
√收敛区域（ConvergentRegions）：编译器通过静态分析，识别出
代码中Warp内所有线程的控制流必然一致的区域，例如，没有分
支、或分支条件对Warp内所有线程结果相同的代码段。
√锁步执行（Lock-step）：在收敛区域内，Warp内的线程完全同步
执行同一条指令，无需处理分支发散（因为编译器已保证不会发
散）。
√Stackless（无栈）：传统SIMT处理分支发散时，会用栈（Stack）
记录不同分支的同步点（比如分支结束处），但“Stackless”方案
通过编译器静态分析收敛区域，避免了对栈的依赖，从而降低硬件
复杂度和开销。
````

## slide_1156

PDF 第 578 页下半页 · `resources/lecture/slides/slide_1156.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-Effective
Divergence Management)
√无栈SIMT（Stackless SIMT)
√复杂度有效的发散管理
√利用编译器静态分析提前识别收敛区域，减少运行时的分
支发散处理；
√仅在收敛区域保持锁步，既保证效率，又避免了栈结构的
硬件开销。
√总而言之，StacklessSIMT通过编译器提前锁定不会发散
的代码段，让Warp在这些区域高效锁步执行，从而降低分
支发散的复杂度和性能损失。
````

## slide_1157

PDF 第 579 页上半页 · `resources/lecture/slides/slide_1157.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√无栈SIMT（Stackless SIMT)
√关键技术
√线程拥有私有PC：Warp内的每个线程都有独立的程序计数器
（privatePC），因此可以各走各的控制流路径。例如，有的
线程执行if分支指令，有的执行else分支指令。
√利用临时MIMD能力：SIMT架构本身是“单指令多线程”，
但StacklessSIMT在发散分支时，会临时启用MIMD（多指
令多数据）模式；让同一Warp的线程同时执行不同指令（靠
私有PC实现），不再强制锁步。
````

## slide_1158

PDF 第 579 页下半页 · `resources/lecture/slides/slide_1158.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√无栈SIMT（Stackless SIMT)
√创新点：
√无栈（Stackless）：传统SIMT需要栈来管理分支的上下文，
例如，记录不同分支的返回点，而StacklessSIMT通过线程
私有PC让每个线程自主管理控制流，不需要栈来保存同步点，
因此减少了硬件复杂度，这也是“Stackless”名称的来源。
V总而言之，StacklessSIMT在分支发散时，通过私有PC+临时
MIMD模式，让线程独立执行不同分支，既避免了传统SIMT的
线程屏蔽开销，又省去了栈的硬件成本。
````

## slide_1159

PDF 第 580 页上半页 · `resources/lecture/slides/slide_1159.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-Effective
Divergence Management)
√谓词执行（Predication）：控制指令是否生效的机制
√每个线程（或向量元素）会绑定一个谓词标记（布尔值，
比如true/false）;
V当指令被谓词化后，只有谓词标记为true的线程，会实
际执行这条指令并写入结果；谓词为false的线程，会跳
过这条指令：仅空跑、不产生实际效果。
````

## slide_1160

PDF 第 580 页下半页 · `resources/lecture/slides/slide_1160.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-Effective
Divergence Management)
√谓词执行（Predication）
√背景：早期GPU的控制流限制
√在GPU架构引I入完整的SIMT栈之前，早期带可编
程着色器的GPU，无法支持复杂的分支控制流（比如
嵌套if/else）。
VGPU只能通过谓词执行来实现有限的控制流结构：
本质是把分支逻辑转换为谓词化的指令流，而不是真
正的分支跳转。
````

## slide_1161

PDF 第 581 页上半页 · `resources/lecture/slides/slide_1161.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√谓词执行（Predication）
√背景：早期GPU的控制流限制
√在GPU架构引入完整的SIMT栈之前，早期带可编程着色器的
GPU，无法支持复杂的分支控制流（比如嵌套if/else）。
√GPU只能通过谓词执行来实现有限的控制流结构：本质是把分支
逻辑转换为谓词化的指令流，而不是真正的分支跳转。
√早期GPU的可编程着色器，正是借鉴了传统向量CPU处理器的谓
词执行方式，来实现简单的控制流。
V总而言之，在GPU还没有完整SIMT栈的阶段，谓词执行是早期
可编程着色器支持控制流的核心方式：谓词执行通过线程级的谓词
标记，让符合条件的线程执行指令，以此模拟有限的分支逻辑，功
能上类似传统向量处理器的处理模式。
````

## slide_1162

PDF 第 581 页下半页 · `resources/lecture/slides/slide_1162.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√谓词执行（Predication）
√谓词执行在现代GPU中的留存价值：现代GPU虽然已经具备完
整的SIMT栈，用于处理复杂分支发散，但谓词执行依然被保留，
专门用来处理简单的if分支场景：谓词执行（Predication）是一
种低开销的处理分支的方式。
````

## slide_1163

PDF 第 582 页上半页 · `resources/lecture/slides/slide_1163.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-EffectiveDivergence
Management)
√谓词执行（Predication）
√谓词执行“低开销”的原因：
√传统SIMT处理分支发散时，需要对SIMT栈执行“入栈（push）"
和“出栈（pop）”操作，用来保存／恢复分支的同步点，这个过程
会带来硬件开销，例如，栈的读写、线程同步等。
√对于简单的if分支，例如：无嵌套、分支代码段很短，用谓词执行
可以直接通过线程的谓词标记控制指令是否生效，不需要动用
SIMT栈，因此避免了栈操作的额外开销，效率更高。
√总而言之，现代GPU中，谓词执行是“轻量级分支处理工具”：它不
负责复杂分支，但能以极低的开销处理简单if分支，弥补了SIMT栈
在轻量场景下的开销劣势。
````

## slide_1164

PDF 第 582 页下半页 · `resources/lecture/slides/slide_1164.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-Effective
Divergence Management)
VNVIDIAGPU中谓词执行的硬件实现
√核心：指令扩展+专用谓词寄存器
√指令的硬件扩展
√在NVIDIA的实现中，每条指令都被增加了一个额外
的操作数字段：这个字段的作用是指定该指令对应的
谓词寄存器。
√原本的指令只包含运算、地址等信息，现在额外加了一
个关联标记，告诉硬件：这条指令是否执行，要参考
哪个谓词寄存器的状态。
````

## slide_1165

PDF 第 583 页上半页 · `resources/lecture/slides/slide_1165.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-Effective
Divergence Management)
VNVIDIAGPU中谓词执行的硬件实现
√核心：指令扩展+专用谓词寄存器
V谓词寄存器的本质：专门用于控制流的标量寄存器
√标量寄存器意味着这个寄存器存储的是单个布尔值
（true/false），而非向量数据；
√专门用于控制流是指：这个寄存器里的布尔值，就是
决定“对应指令是否在当前线程上生效”的开关（true
则执行指令，false则跳过）。
````

## slide_1166

PDF 第 583 页下半页 · `resources/lecture/slides/slide_1166.png`

````text
Research Directions on Branch Divergence: Complexity-
Effective Divergence Management
V分支发散的复杂度有效管理（Complexity-Effective
Divergence Management)
VNVIDIAGPU中谓词执行的硬件实现
√总而言之，NVIDIA通过指令扩展（绑定谓词寄存器）+
专用标量谓词寄存器（存控制开关）的硬件设计，实现了
谓词执行：线程执行指令时，会先检查指令绑定的谓词寄
存器状态，以此决定是否实际执行这条指令，从而以极低
的硬件开销完成简单分支的控制。
````

## slide_1167

PDF 第 584 页上半页 · `resources/lecture/slides/slide_1167.png`

````text
讲授内容：The SIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
>Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform or AffineVariables
>Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
> Drowsy State Register File
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1168

PDF 第 584 页下半页 · `resources/lecture/slides/slide_1168.png`

````text
Research Directions on Scalarization and Affine Execution
V统一变量（UniformVariable）
√定义：统一变量是指在同一个计算核函数（computekernel）
中，所有线程（thread）都共享同一个固定值的变量。
√场景理解：在GPU等并行计算架构中，一个核函数会被大
量线程同时执行。如果某个变量的值对所有线程来说是完全
一样的，不会因线程不同而变化，这个变量就属于“统一变
量”。
√例子：假设GPU核函数要计算数组中每个元素乘以10，
这里的10就是统一变量；所有线程在执行时，用到的乘数
都是10，不会有任何线程用不同的数值。
````

## slide_1169

PDF 第 585 页上半页 · `resources/lecture/slides/slide_1169.png`

````text
Research Directions on Scalarization and Affine Execution
V统一变量（UniformVariable）
√核心内容：vsadd核函数例子，指出：在标量+仿射操作
的核函数中，变量a、THRESHOLD、YMAXVALUE在
整个计算核的所有线程中，都具有统一的值；符合“统一变
量”的定义。
````

## slide_1170

PDF 第 585 页下半页 · `resources/lecture/slides/slide_1170.png`

````text
Research Directions on Scalarization and Affine Execution
V统一变量（UniformVariable）的存储与复用特性
√关键优势：
√存储效率高。在核函数的所有线程中是同一个值，所以不需
要给每个线程单独分配存储单元；只需要把统一变量
（UniformVariable）存在一个标量寄存器（scalarregister，
即存储单个数值的硬件寄存器）里，就能被核函数的所有线
程复用。
√原因：
√普通线程私有变量：每个线程需要单独的寄存器存储（比如
之前例子里的idx，每个线程的索引不同，得给每个线程分配
寄存器）；
√统一变量：值是全局一致的，所以一份存储，所有线程共享
使用，既节省了寄存器资源，也避免了数据余。
````

## slide_1171

PDF 第 586 页上半页 · `resources/lecture/slides/slide_1171.png`

````text
Research Directions on Scalarization and Affine Execution
/仿射变量（AffineVariable）
√定义：在计算核的每个线程中，仿射变量（AffineVariable）的
值是线程ID 的线性函数，即变量值=系数× 线程ID+常数
项”的形式。
√和“统一变量（所有线程值完全相同）”不同，仿射变量的值
会随线程ID变化；
√变化规律是固定的“线性关系”（不是随机或任意变化）。
````

## slide_1172

PDF 第 586 页下半页 · `resources/lecture/slides/slide_1172.png`

````text
Research Directions on Scalarization and Affine Execution
/仿射变量（AffineVariable）的例子
√核函数例子（y[idx]是数组元素，idx=threadIdx.x是线程ID）
y[idx]的内存地址可以表示为线程ID（threadIdx.x）的仿射
变换
Vy[idx]的内存地址是线程ID 的线性函数，符合仿射变量的定
义。
````

## slide_1173

PDF 第 587 页上半页 · `resources/lecture/slides/slide_1173.png`

````text
讲授内容：The SIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
>Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform or Affine Variables
>Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
> Drowsy State Register File
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1174

PDF 第 587 页下半页 · `resources/lecture/slides/slide_1174.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√GPU程序优化的两个重要方向：
V统一变量（UniformVariable）：将原本并行处理的向量运
算，转化为适合标量处理器执行的指令序列，以提升某些场
景下的效率。
V仿射变量（AffineVariable）：利用仿射变换（如线性映射）
来优化循环和内存访问模式，让GPU硬件更高效地执行。
````

## slide_1175

PDF 第 588 页上半页 · `resources/lecture/slides/slide_1175.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√在GPU并行计算中，识别出核函数里的统一变量、仿射变量
是优化性能的关键，例如：节省寄存器、提升执行效率，检测这
些变量主要有两类途径：
√编译器驱动的检测（Compiler-DrivenDetection）：编译阶
段的静态检测
√GPU程序的编译器，例如 CUDA的nvcc编译器，在编译
核函数代码时，通过静态代码分析识别变量类型：
√分析变量的取值是否依赖线程ID；
√若不依赖→标记为统一变量；
√若依赖且是线程ID的线性函数→标记为仿射变量。
````

## slide_1176

PDF 第 588 页下半页 · `resources/lecture/slides/slide_1176.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√在GPU并行计算中，识别出核函数里的统一变量、仿射变量
是优化性能的关键，例如：节省寄存器、提升执行效率，检测这
些变量主要有两类途径：
√硬件层面的检测（DetectionviaHardware）：运行阶段的动
态检测，GPU硬件本身在核函数执行过程中，实时跟踪不同
线程中变量的取值规律：
√若所有线程中该变量值完全一致一判定为统一变量
√若变量值随线程ID呈线性变化→判定为仿射变量
````

## slide_1177

PDF 第 589 页上半页 · `resources/lecture/slides/slide_1177.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√在GPU并行计算中，识别出核函数里的统一变量、仿射变量
是优化性能的关键，例如：节省寄存器、提升执行效率，检测这
些变量主要有两类途径：
√编译器驱动的检测（Compiler-DrivenDetection）：编译阶
段的静态检测
VGPU程序的编译器，例如CUDA的nvcc编译器，在编译
核函数代码时，通过静态代码分析识别变量类型：
√分析变量的取值是否依赖线程ID；
√若不依赖一标记为统一变量；
√若依赖且是线程ID的线性函数→标记为仿射变量。
````

## slide_1178

PDF 第 589 页下半页 · `resources/lecture/slides/slide_1178.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√编译器驱动的检测（Compiler-Driven Detection）
√现有GPU编程模型（CUDA/OpenCL）的支撑：
V常量声明（constantvariable）：程序员可以用
constant__（CUDA）或__constant（OpenCL）关键字，
声明在整个计算内核（kernel）执行期间保持不变的变量。
√这类变量会被GPU硬件缓存，所有线程可以高效读取，
编译器能利用其“不变性”做优化。
````

## slide_1179

PDF 第 590 页上半页 · `resources/lecture/slides/slide_1179.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
√统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√编译器驱动的检测（Compiler-DrivenDetection）
√现有GPU编程模型（CUDA/OpenCL）的支撑：
√线程ID变量（threadID）：程序员可以用__constant
（CUDA）或__constant（OpenCL）关键字，声明在整个
计算内核（kernel）执行期间保持不变的变量。
√这类变量会被GPU硬件缓存，所有线程可以高效读取，
编译器能利用其“不变性”做优化。
````

## slide_1180

PDF 第 590 页下半页 · `resources/lecture/slides/slide_1180.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√编译器驱动的检测（Compiler-DrivenDetection）
√编译器可以通过分析代码中的常量和线程ID的使用模式，自
动识别出：
√哪些计算可以被标量化，从而生成更高效的标量指令。
√哪些内存访问和循环可以通过仿射变换来优化，以提升缓
存命中率和并行度。
````

## slide_1181

PDF 第 591 页上半页 · `resources/lecture/slides/slide_1181.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√编译器驱动的检测（Compiler-DrivenDetection）
√实际意义：
√减轻程序员负担：不需要开发者手动分析和优化每一段代
码，编译器会自动检测并优化可标量化／仿射执行的部分。
V提升GPU程序性能：通过编译器的自动优化，能更充分的
利用GPU硬件的特性，让程序运行得更快。
√兼容性与可移植性：这种检测基于CUDA和OpenCL的
标准特性，因此优化后的代码可以在不同GPU平台上保持
较好的兼容性。
````

## slide_1182

PDF 第 591 页下半页 · `resources/lecture/slides/slide_1182.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
编译器驱动的检测（Compiler-Driven Detection）
√技术可行性：依赖CUDA/OpenCL的原生特性
√编译器的作用：
√线程ID与数组索引的映射往往是仿射关系（线性映射，
如 index = a * threadIdx.x + b) 。
√编译器可以识别这种仿射模式，进而优化内存访问和执行
调度，实现「仿射执行」优化（例如合并内存访问、向量
化执行）。
````

## slide_1183

PDF 第 592 页上半页 · `resources/lecture/slides/slide_1183.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√编译器驱动的检测（Compiler-DrivenDetection）
√控制依赖分析（Control-DependencyAnalysis）：
√核心：识别“仅依赖常量和线程ID”的变量
√特点：取值可预测、无动态依赖。编译器在编译期就能确定每
个线程中该变量的取值，无需运行时动态计算。
√常量（Constants）：在整个计算内核（Kernel）生命周期
中值保持不变的变量（如CUDA的__constant__变量），
所有线程可见且只读。
√线程ID（ThreadIDs）：硬件分配的线程唯一标识（如
threadldx、blockIdx），线程启动时确定，执行过程中不
会变化。
````

## slide_1184

PDF 第 592 页下半页 · `resources/lecture/slides/slide_1184.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√编译器驱动的检测（Compiler-DrivenDetection）
标记类型
含义与优化价值
Uniform（统一）
指在一个GPU波前（Warp/Wavefront，通常含
32/64个线程）内，所有线程的该变量取值相同。
<br>→优化价值：编译器可以让整个波前共享该变
量的计算结果，避免冗余计算，提升标量化
（Scalarization）效率。
Affine（仿射）
指变量与线程ID呈仿射关系（线性映射，如var：
a*threadIdx.x+b，其中a/b为常量）。<br>一
优化价值：编译器可利用这种线性关系优化内存访
问（如合并访存）和循环调度，实现仿射执行
（AffineExecution），提升GPU硬件利用率。
````

## slide_1185

PDF 第 593 页上半页 · `resources/lecture/slides/slide_1185.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or AffineVariables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√编译器驱动的检测（Compiler-DrivenDetection）总结：
√标量化（Scalarization）：在GPU并行执行模型中，标量化是将原
本需要多线程重复执行的操作，转换为单线程标量执行的优化技术。
如果一个操作对所有线程的输入是相同的（如统一变量），只需计
算一次再广播结果，即可消除冗余计算、提升执行效率。
V仿射执行（AffineExecution）：仿射指满足线性变换关系（如索引l
表达式为i=a*j+b，其中 a、b为常数）。仿射执行是指执行轨迹
和数据依赖可通过仿射表达式描述的操作，这类操作的规律易被编
译器分析，适合并行化或标量化优化。
√统一变量：在一个线程组（如Warp/ThreadBlock）内，所有线程
取相同值的变量，其计算无需每个线程独立进行。
√仿射变量：变量的索引或取值满足仿射关系，依赖关系清晰，便于
编译器静态分析与优化。
````

## slide_1186

PDF 第 593 页下半页 · `resources/lecture/slides/slide_1186.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：在硬件中直接检测
uniform/affine变量，比传统的编译器静态检测有两大关键优势。
√优势一：兼容原有GPU指令集，无需额外编译器开发
√传统编译器驱动的标量化，需要开发专用编译器来识别并生成
优化代码，而且编译器必须和硬件同步迭代开发，成本高、周
期长。
√硬件检测方案直接在原有GPU指令集架构上运行，不需要重
新开发专用标量化编译器，大幅降低了硬件与软件协同开发的
复杂度和工作量。
√好处：硬件升级或优化时，无需同步修改编译器，提升了硬件
设计的灵活性和选代效率。
````

## slide_1187

PDF 第 594 页上半页 · `resources/lecture/slides/slide_1187.png`

````text
Research Directions on Scalarization and Affine Execution
Detectionof Uniform or AffineVariables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：在硬件中直接检测
uniform/affine变量，比传统的编译器静态检测有两大关键优势。
√优势二：动态检测能力，覆盖静态分析的遗漏
息（如变量声明、分支结构）推断变量是否为uniform/affine。
但程序运行时可能出现动态生成的uniform/affine变量（比如某
些分支仅在特定输入下触发，导致变量在运行时才呈现一致性或
仿射规律），这些静态分析无法捕捉。
√硬件检测：在计算核函数运行期间实时进行的，能动态跟踪变量
在每个线程中的取值，从而识别那些静态分析漏掉的动态
uniform/affine变量。
√好处：优化覆盖范围更广，能挖掘更多运行时才显现的优化机会，
进一步提升GPU执行效率。
````

## slide_1188

PDF 第 594 页下半页 · `resources/lecture/slides/slide_1188.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
V硬件检测（HardwareDetection）：在硬件中直接检测
uniform/affine变量，比传统的编译器静态检测有两大关键优势。
特性
编译器驱动检测 （静态分硬件检测 （动态运行时）
析)
检测时机
编译阶段 (离线)
运行阶段 (在线)
依赖依据
代码静态结构
变量实际取值
动态变量检测能力
无（无法预判运行时输入）有（实时跟踪取值）
优化覆盖范围
仅静态可推断的变量
静态+动态可推断的变量
对代码复杂度的容忍度低（复杂分支易失效）
高 (不依赖代码结构)
````

## slide_1189

PDF 第 595 页上半页 · `resources/lecture/slides/slide_1189.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）
的检测
√硬件检测（HardwareDetection）：在硬件中直接检测
uniform/affine变量，比传统的编译器静态检测有两大关键
优势。
√技术意义：
√硬件检测方案解决了传统编译器驱动优化的两大痛点：
开发成本高（需要专用编译器）和静态分析覆盖不全
（漏过动态Uniform／仿射变量），让标量化与仿射执
行的优化更实用、更高效，也更易部署到现有GPU架
构中。
````

## slide_1190

PDF 第 595 页下半页 · `resources/lecture/slides/slide_1190.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
V硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
V2010年，Collange等人在提出基于标签的检测（Tag-Based
Detection)
V核心设计：给GPU寄存器加“类型标签”
√统一值（Uniform）：所有线程的该寄存器取值完全相同（如
广播的常量、全局共享参数）。
V仿射值（Affine）：取值与线程ID呈线性映射关系（如var：
a X threadIdx.x + b) 。
V通用向量值（GenericVector）：不满足前两类的普通并行值，
需要全线程独立计算。
````

## slide_1191

PDF 第 596 页上半页 · `resources/lecture/slides/slide_1191.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
V2010年，Collange等人在提出基于标签的检测（Tag-Based
Detection)
V核心设计：给GPU寄存器加“类型标签”
√统一值（Uniform）：所有线程的该寄存器取值完全相同（如
广播的常量、全局共享参数）。
√仿射值（Affine）：取值与线程ID呈线性映射关系（如var：
a X threadIdx.x + b) 。
V通用向量值（GenericVector）：不满足前两类的普通并行值，
需要全线程独立计算。
````

## slide_1192

PDF 第 596 页下半页 · `resources/lecture/slides/slide_1192.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
√2010年，Collange等人在提出基于标签的检测（Tag-BasedDetection）
√标签的动态检测的高效硬件实现：
√动态跟踪，覆盖静态遗漏：标签在运行时动态更新，能捕捉到编译
器静态分析无法预判的动态Uniform/Affine变量（如运行时才触
发的广播、动态生成的仿射关系）。
√兼容原有指令集：不需要修改GPU指令集架构，也不需要开发专
用编译器，仅通过寄存器标签扩展和硬件逻辑就能实现检测，降低
了部署成本。
√支撑后续优化：标签为标量化（对Uniform值，只需计算一次、全
线程复用）和仿射执行（对Affine值，用硬件专用路径加速）提供
了精准的硬件级判断，提升GPU执行效率。
````

## slide_1193

PDF 第 597 页上半页 · `resources/lecture/slides/slide_1193.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
√2010年，Collange等人提出：GPU编译器中标量化（Scalarization）
与仿射执行（AffineExecution）的核心分析规则
状态
含义与优化价值
Uniform（U）Warp所有线程的变量值完全相同（如常量、线程组共享变量），可标量化优
化：整个warp共享一个值，减少冗余计算。
Affine (A)
变量值与线程ID呈仿射关系（线性映射，如var=a*threadIdx.x+b，其中
a/b为Uniform值），可仿射执行优化：利用线性映射优化内存访问、循环调
度。
Vector (V)
变量值无规律，每个线程独立且不满足U/A条件，无法标量化/仿射优化，只
能按普通向量执行。
````

## slide_1194

PDF 第 597 页下半页 · `resources/lecture/slides/slide_1194.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-BasedDetection
√GPU编译器中标量化（Scalarization）与仿射执行（AffineExecution）
的核心分析规则
√加法（+）运算的状态传播规则
√U+U→U：两个全线程相同的值相加，结果仍全线程相同。
√U+A→A：Uniform与Affine 相加，结果仍为Affine（如c+
(a*tid+b）=a*tid+（b+c)，保持线性映射）。
VU+V→V：Uniform与任意Vector相加，结果无规律。
√A+U→A：与U+A对称，Affine加Uniform仍为Affine。
VA+A→V：两个Affine 相加（如（a*tid+b）+（c*tid +d)），原
论文规则中直接降级为Vector（即使数学上仍为线性，编译器保守
处理）。
VA+V→V：Affine与Vector相加，结果无规律。
√V+任何→V：Vector参与的加法，结果必然是Vector。
````

## slide_1195

PDF 第 598 页上半页 · `resources/lecture/slides/slide_1195.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Basec
Detection)
√GPU编译器中标量化（Scalarization）与仿射执行（Affine
Execution）的核心分析规则
√加法（+）运算的状态传播规则
左操作数\右操作数
U (Uniform)
A (Affine)
V (Vector)
U (Uniform)
U
A
V
A (Affine)
A
V
V
V (Vector)
V
V
````

## slide_1196

PDF 第 598 页下半页 · `resources/lecture/slides/slide_1196.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-BasedDetection）
√GPU编译器中标量化（Scalarization）与仿射执行（AffineExecution）的
核心分析规则
√乘法（×）运算的状态传播规则
√U×U→U：两个全线程相同的值相乘，结果仍全线程相同。
√U×A→V：Uniform 乘以Affine（如c*（a*tid+b)），原论文规
则中直接降级为Vector（乘法易引l入非线性或编译器难以跟踪的系
数）。
√U×V→V：Uniform与Vector相乘，结果无规律。
√A×U→V：与U×A对称，Affine乘Uniform直接降级为
Vector。
VA×A→V：两个Affine 相乘（如（a*tid+b)*(c*tid+d)）会产生
二次项，不再是仿射关系，结果为Vector。
√A×V→V：Affine与Vector相乘，结果无规律。
√V×任何→V：Vector参与的乘法，结果必然是Vector。
````

## slide_1197

PDF 第 599 页上半页 · `resources/lecture/slides/slide_1197.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
√GPU编译器中标量化（Scalarization）与仿射执行（Affine
Execution）的核心分析规则
√乘法（×）运算的状态传播规则
左操作数\右操作数
U (Uniform)
A (Affine)
V (Vector)
U (Uniform)
U
V
V
A (Affine)
V
V
V
V (Vector)
V
V
````

## slide_1198

PDF 第 599 页下半页 · `resources/lecture/slides/slide_1198.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-BasedDetection
√GPU编译器中标量化（Scalarization）与仿射执行（AffineExecution）
的核心分析规则
√左移（<<）运算的状态传播规则
√U<<U→U：两个全线程相同的值左移，结果仍全线程相同。
VU<<A→A：Uniform 左移Affine 位（如c<<（a*tid +b)），原
论文认为位移量的线性映射可保持结果为Affine。
VU<<V→V：Uniform左移Vector位，结果无规律。
VA<<U→V：Affine 左移Uniform 位（如（a*tid +b)<<c），原
论文规则中直接降级为Vector（即使数学上仍为Affine，编译器保
守处理）。
√A<<A→V：Affine左移Affine位，结果无规律。
√A<<V→V：Affine左移Vector位，结果无规律。
√V<<任何→V：Vector参与的左移，结果必然是Vector。
````

## slide_1199

PDF 第 600 页上半页 · `resources/lecture/slides/slide_1199.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
√GPU编译器中标量化（Scalarization）与仿射执行（AffineExecution）
的核心分析规则
√左移（<<）运算的状态传播规则
左操作数\右操U (Uniform)
A (Affine)
V (Vector)
作数
U (Uniform)
U
A
A (Affine)
V
V (Vector)
````

## slide_1200

PDF 第 600 页下半页 · `resources/lecture/slides/slide_1200.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
VGPU编译器中标量化（Scalarization）与仿射执行（Affine
Execution）的核心分析规则
√核心价值
√识别可优化变量：如果变量运算后仍为U或A，编译器可以
进行标量化或仿射执行优化，提升GPU利用率。
√保守降级策略：只要运算可能破坏U/A特性（如乘法、
Affine间的加法），就直接降级为V，避免优化错误。
√指导代码生成：基于状态结果，编译器可以选择更高效的执
行路径（如标量单元处理U/A变量，向量单元处理V变
量）。
````

## slide_1201

PDF 第 601 页上半页 · `resources/lecture/slides/slide_1201.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
√GPU编译器中标量化（Scalarization）与仿射执行（Affine
Execution）的核心分析规则
√状态转换表的设计
√表格结构
√第一行和第一列：用来表示输入操作数（inputoperands）
的状态。
√其余单元格：用来表示输出操作数（outputoperand）的
状态，对应了所有输入操作数状态的排列组合（every
permutation of input operand states) .
````

## slide_1202

PDF 第 601 页下半页 · `resources/lecture/slides/slide_1202.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-BasedDetection
√GPU编译器中标量化（Scalarization）与仿射执行（AffineExecution）
的核心分析规则
√状态转换表的设计
√状态定义
√UDuniform（Uniform，统一状态）：操作数的所有元素在整
个计算中取值都相同。例如：在并行线程中，所有线程使用同一
个常量值。
ADaffine（Affine，仿射状态）：操作数的值遵循仿射函数关
系，例如：value=a*thread_id+b，这种状态在循环展开和
并行计算中很常见。
√VDvector（Vector，向量状态）：操作数是一个普通的向量，
每个元素可以独立变化，没有统一或仿射的规律。
````

## slide_1203

PDF 第 602 页上半页 · `resources/lecture/slides/slide_1203.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
√GPU编译器中标量化（Scalarization）与仿射执行（AffineExecution）
的核心分析规则
√状态转换表的设计
√例子：二元运算（如加法A+B）
A=U
A=A
A=V
B=U
O=U
O=A
O=V
B=A
O=A
O=A
O=V
B=V
O=V
O=V
O=V
````

## slide_1204

PDF 第 602 页下半页 · `resources/lecture/slides/slide_1204.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√硬件检测（HardwareDetection）：基于标签的检测（Tag-Based
Detection)
√GPU编译器中标量化（Scalarization）与仿射执行（AffineExecution）
的核心分析规则
√状态转换表的设计
√例子：二元运算（如加法A+B）
V第一行：A=U、A=A、A=V是输入A的状态。
√第一列：B=U、B=A、B=V是输入B的状态。
√单元格：比如A=U且B=A时，输出O=A，表示统一状态和
仿射状态相加后，结果仍为仿射状态。
√作用：让编译器或硬件在并行执行时，能快速判断输出的状态，
从而选择最优的执行路径。例如，是否可以标量化、是否可以保
持仿射性以优化性能。
````

## slide_1205

PDF 第 603 页上半页 · `resources/lecture/slides/slide_1205.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）
的检测
√回写时比较（Comparison atWrite-Back)
√2013年，Gilani等人提出
√核心术语
√激进的机制（Aggressivemechanism）：比传统方法更
主动、更动态的检测策略，不依赖静态编译分析，而是
在运行时直接验证结果。
````

## slide_1206

PDF 第 603 页下半页 · `resources/lecture/slides/slide_1206.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）
的检测
Y回写时比较（Comparison at Write-Back)
√核心思想（KeyIdea）
√在每条向量指令的回写阶段，硬件会自动比较当前
warp中所有线程的目标寄存器值
√如果所有线程的寄存器值完全相同→标记该寄存器
为Uniform变量。
V后续指令处理该变量时，就可以触发标量化优化
（Scalarization），只计算一次结果再广播给所有线
程，避免32次重复计算。
````

## slide_1207

PDF 第 604 页上半页 · `resources/lecture/slides/slide_1207.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√回写时比较（Comparison atWrite-Back）
√传统Uniform变量检测痛点
√多依赖静态编译分析（比如识别常量、函数参数），或在指令发
射前做保守检测，容易遗漏运行时才动态出现的Uniform变量。
VGilani的方案优势在于：
√动态精准：直接在回写阶段验证实际执行结果，能发现静态分析
无法识别的动态Uniform变量（例如计算后所有线程结果恰好相
同的情况）。
√覆盖更广：激进的检测策略能挖掘更多标量化机会，进一步提升
GPU执行效率。
√硬件级优化：通过硬件在回写阶段的比较，无需编译器额外干预，
运行时自动完成检测与优化。
````

## slide_1208

PDF 第 604 页下半页 · `resources/lecture/slides/slide_1208.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）
的检测
Y回写时比较（Comparison atWrite-Back)
√潜在代价
√激进”也意味着额外硬件开销：每次回写都要比较
warp内所有线程的寄存器值，会增加硬件复杂度和少
量延迟。
√在实际场景中，标量化带来的性能收益通常远大于这一
开销。
````

## slide_1209

PDF 第 605 页上半页 · `resources/lecture/slides/slide_1209.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）
的检测
√回写时比较（Comparison atWrite-Back)
V在GPU架构中，寄存器文件通常分为两类：
√向量寄存器文件（VectorRegisterFile，VRF）：为每
个线程存储独立的向量值，每个线程有自己的寄存器副
本。
√标量寄存器文件（ScalarRegisterFile，SRF）：存储
所有线程共享的标量值（Uniform变量），只存一份，
供所有线程广播访问。
````

## slide_1210

PDF 第 605 页下半页 · `resources/lecture/slides/slide_1210.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的
检测
√回写时比较（ComparisonatWrite-Back)
√触发条件
√检测时机：发生在向量指令的回写阶段（Write-Back
Stage）。硬件会比较当前线程束（Warp，通常32个线程）
中所有线程的目标寄存器值。
√判定标准：如果所有线程的寄存器值完全相同一标记该寄
存器为动态Uniform变量（区别于编译期静态分析发现的
静态Uniform变量）。
√关键价值：传统静态分析容易遗漏“运行时才动态出现的
Uniform变量”，而这种动态检测能覆盖这类场景。
````

## slide_1211

PDF 第 606 页上半页 · `resources/lecture/slides/slide_1211.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√回写时比较（ComparisonatWrite-Back）
√核心动作
Vthe detection logic reroutes the write-back to a scalar register file
√传统流程：向量指令执行完毕后，结果会默认回写到向量寄存器文
件（VRF），因为每个线程需要存储自已的独立值。
√优化重定向：当检测到Uniform变量时，硬件会动态修改回写路径
将结果写入标量寄存器文件（SRF），而非VRF。
√技术意义：
√SRF只存储一份值，所有线程共享，避免了VRF中32个线程
存储相同值的余。
√后续指令访问该变量时，只需从SRF读取一次，再广播给所有
线程，大幅减少内存带宽占用和访问延迟。
√重定向是硬件级动态调整，无需编译器或软件介入，完全透明。
````

## slide_1212

PDF 第 606 页下半页 · `resources/lecture/slides/slide_1212.png`

````text
Research Directions on Scalarization and Affine Execution
Detectionof Uniform or AffineVariables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√回写时比较（Comparison atWrite-Back）
√核心动作
V updates an internal table to remember the state of the register
√内部状态表（InternalTable）：硬件维护的一个快速查找表，记录每
个寄存器的状态，通常按“寄存器ID一状态位”的映射存储。
√状态标记：检测到Uniform并回写到SRF后，状态表会将该寄存器
标记为Uniform（Scalar）状态；若后续写操作导致线程值不同，则
会动态更新为Vector状态。
√后续指令的作用：
√读操作：后续指令读取该寄存器时，硬件先查状态表。如果是
Uniform，则从SRF读取并广播；如果是Vector，则从VRF读
取每个线程的独立值。
√写操作：如果后续写操作修改了该寄存器且导致线程值不一致，硬
件会立即更新状态表，将其从Uniform改为Vector，并将后续回
写重定向回VRF，保证状态一致性。
````

## slide_1213

PDF 第 607 页上半页 · `resources/lecture/slides/slide_1213.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√回写时比较（ComparisonatWrite-Back)
√技术价值
√动态优化的优势
√传统静态分析只能处理编译期可预判的Uniform变量，而该机制能
捕获“运行时动态生成的Uniform变量”，进一步挖掘标量化潜力。
√硬件级重定向和状态表维护，无需软件干预，性能开销极小。
√硬件实现
√SRF容量：由于Uniform变量的数量通常远小于向量变量，SRF的
容量无需很大，硬件成本可控。
√状态表粒度：按寄存器粒度记录状态（每个寄存器对应1~2位状态
位），查找速度快，不影响流水线效率。
√一致性保证：状态表的动态更新确保了寄存器状态的实时正确性，
避免了Uniform状态过期导致的错误。
````

## slide_1214

PDF 第 607 页下半页 · `resources/lecture/slides/slide_1214.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√回写时比较（Comparison atWrite-Back)
V示例
√假设一个Warp包含32个线程，执行加法指令R1=R2+R3：
√回写检测：硬件发现所有线程的R1值均为100一判定为动
态Uniform变量。
√重定向回写：硬件将R1的回写路径从VRF重定向到SRF，
仅存储1份100。
√状态表更新：状态表中R1的状态被标记为Uniform。
√后续指令优化：下一条指令R4=R1＊2执行时，硬件查询
状态表发现R1是Uniform，从SRF读取100，计算得到
200后直接广播给所有线程的R4寄存器，无需32次独立读
操作，大幅提升执行效率。
````

## slide_1215

PDF 第 608 页上半页 · `resources/lecture/slides/slide_1215.png`

````text
Research Directions on Scalarization and Affine Execution
Detection of Uniform or Affine Variables
V统一变量（UniformVariable）和仿射变量（AffineVariable）的检测
√回写时比较（Comparison atWrite-Back）
√两类流水线的核心差异：
特性
向量流水线（VectorPipeline）标量流水线（ScalarPipeline）
执行次数
每个线程执行一次（32次/
仅执行一次 （1次/warp)
warp)
结果传播方式
每个线程存储独立结果
结果广播给所有线程
资源占用
占用向量计算单元
占用标量计算单元（独立资
源)
````

## slide_1216

PDF 第 608 页下半页 · `resources/lecture/slides/slide_1216.png`

````text
讲授内容
>GPU编程补充知识（五）
>Research Directions on Branch Divergence
>Warp Compaction
> Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection ofUniform orAffineVariables
>Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
>Drowsy State Register File
>Register File Virtualization
> Partitioned Register File
>RegLess
>期中考试题库讲解（三）
````

## slide_1217

PDF 第 609 页上半页 · `resources/lecture/slides/slide_1217.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√Uniform变量和Affine变量存在余性，可以被针对性优化
减少寄存器文件（GPU的关键瓶颈之一）的压力。包括：
压缩寄存器存储（CompressedRegister Storage）
√标量寄存器文件（ScalarRegisterFile）：解决Uniform
变量的存储余。
√部分寄存器文件访问（Partial RegisterFileAccess）：解
决有规律（Affine）变量的存储余
V专用仿射Warp（DedicatedAffineWarp）：解决Affine
变量的计算余
````

## slide_1218

PDF 第 609 页下半页 · `resources/lecture/slides/slide_1218.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√Uniform变量和Affine变量存在冗余性，可以被针对性优化
减少寄存器文件（GPU的关键瓶颈之一）的压力。包括：
√压缩寄存器存储（CompressedRegisterStorage）
√通过识别Uniform/Affine变量的余性，用更紧凑的
格式存储寄存器数据，从而减少寄存器文件的容量需求，
带宽占用和功耗。
````

## slide_1219

PDF 第 610 页上半页 · `resources/lecture/slides/slide_1219.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√Uniform变量和Affine变量存在冗余性，可以被针对性优化，减少
寄存器文件（GPU的关键瓶颈之一）的压力。包括：
√标量寄存器文件（ScalarRegisterFile）
√背景：GPU架构中非常经典的优化手段，早期GPGPU设计就
开始区分标量与矢量寄存器，现代GPU（如NVIDIAAmpere、
AMDRDNA）也延续了这一思路。
√核心思路：既然Uniform变量对所有线程都相同，就不需要为
每个线程单独存储一份，只需存一次让所有线程共享。
√技术实现：在GPU中设计专用的标量寄存器文件（Scalar
RF），专门存储标量（Uniform）或仿射（Affine）变量，与
传统的矢量寄存器文件（VectorRF）（存储每个线程的私有变
量）分离。
````

## slide_1220

PDF 第 610 页下半页 · `resources/lecture/slides/slide_1220.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√Uniform变量和Affine变量存在余性，可以被针对性优化
减少寄存器文件（GPU的关键瓶颈之一）的压力。包括：
√标量寄存器文件（ScalarRegisterFile）
√优势：
√大幅减少存储余，降低寄存器文件的总容量需求。
√标量数据的访问更高效，所有线程读同一个值时无需
广播或重复存储。
````

## slide_1221

PDF 第 611 页上半页 · `resources/lecture/slides/slide_1221.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
VUniform变量和Affine变量存在余性，可以被针对性优化，
减少寄存器文件（GPU的关键瓶颈之一）的压力。包括：
√部分寄存器文件访问（Partial Register File Access）
√2015年，Lee等提出
√技术思路：对写回寄存器文件的数据应用BDI压缩（Base,
Delta, Immediate)
√基址（Base）：存储一组值的基准值。
√增量（Delta）：存储值与基址的偏移量，适用于Affine
等有规律的变量
V立即数（Immediate）：存储小的常量值，直接用立即
数编码，无需额外存储。
````

## slide_1222

PDF 第 611 页下半页 · `resources/lecture/slides/slide_1222.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√Uniform变量和Affine变量存在余性，可以被针对性优化，减少
寄存器文件（GPU的关键瓶颈之一）的压力。包括：
√部分寄存器文件访问（Partial RegisterFileAccess）
√工作流程：
√写回时压缩：当数据要写入寄存器文件时，检测其规律（如
Affine关系），用BDI格式压缩存储，减少占用的寄存器
空间。
√读取时解压：当压缩后的寄存器作为源操作数被读取时，实
时解压为完整的矢量（每个线程对应的值），供计算使用。
√优势：
√减少寄存器文件的带宽压力（压缩后数据量更小）。
√提升寄存器的有效利用率，让有限的寄存器能存储更多数据。
````

## slide_1223

PDF 第 612 页上半页 · `resources/lecture/slides/slide_1223.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√Uniform变量和Affine变量存在余性，可以被针对性优化
减少寄存器文件（GPU的关键瓶颈之一）的压力。包括：
√专用仿射Warp（DedicatedAffineWarp)
√2017年，Wang 和Lin提出了DAC（Decoupled Affine
Computation，解耦仿射计算）
V核心思路：仿射变量的计算，例如 x=a*tid +b，对
每个线程都是重复的，因此可以把这类计算“解耦”出
来，交给一个专用的仿射Warp统一处理，避免每个线
程重复计算。
````

## slide_1224

PDF 第 612 页下半页 · `resources/lecture/slides/slide_1224.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
/利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√Uniform变量和Affine变量存在余性，可以被针对性优化，减少
寄存器文件（GPU的关键瓶颈之一）的压力。包括：
√专用仿射Warp（Dedicated Affine Warp)
√技术实现：
√编译器提取：编译器先从Kernel代码中识别出所有仿射变
量的定义。
√专用Warp缓冲：这些仿射变量的计算被分配给一个专门的
AffineWarp，它的寄存器用来缓冲所有提取出的仿射变量
值。
V计算Warp复用：其他负责通用计算的Warp（Compute
Warp）需要这些仿射变量时，直接从AffineWarp的寄存
器中读取，无需自己重复计算。
````

## slide_1225

PDF 第 613 页上半页 · `resources/lecture/slides/slide_1225.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√Uniform变量和Affine变量存在余性，可以被针对性优化，
减少寄存器文件（GPU的关键瓶颈之一）的压力。包括：
√专用仿射Warp（Dedicated Affine Warp)
√优势：
√消除计算余：仿射计算只在AffineWarp中执行一次，
节省计算资源。
√提升数据复用：仿射变量被缓冲在专用寄存器中，多个
Warp可以共享，减少重复加载。
√资源解耦：把简单的仿射计算与复杂的通用计算分离，
让GPU资源分配更高效。
````

## slide_1226

PDF 第 613 页下半页 · `resources/lecture/slides/slide_1226.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√核心：GPU的并行执行模型中，线程间的计算余是常
见的性能瓶颈，而Uniform变量和Affine变量是编译器
可以用来消除沉余的关键线索。
````

## slide_1227

PDF 第 614 页上半页 · `resources/lecture/slides/slide_1227.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
/利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（Scalarize Operations）
√技术背景
√GPU是SIMT架构，同一个Warp内的线程会同步执行相
同指令。如果变量是统一／仿射的，就意味着存在大量余
计算和存储
√标量化正是为了消除这些冗余，让GPU的硬件资源（标量
单元、内存带宽）得到更高效的利用。
√定义
√标量化（Scalarization）：把原本需要每个线程重复执行
的并行操作，转化为仅执行一次的标量（单值）操作，再
让所有线程共享结果。
````

## slide_1228

PDF 第 614 页下半页 · `resources/lecture/slides/slide_1228.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
V步骤
√第一步：高效存储
√统一／仿射变量不需要为每个线程单独存储一份，只需要存储1
份供整个线程组共享，大幅节省寄存器、内存带宽等硬件资源。
√第二步：标量化计算
√对于统一变量：所有线程计算逻辑完全相同，只需用标量单元执
行1次计算，结果直接共享给所有线程，避免32次重复计算。
V对于仿射变量：因为其值是线程ID的线性函数，硬件可以识别
这种规律，用标量单元计算出线性函数的参数，每个线程只需代
入自身ID即可快速得到结果，无需重复执行乘法、加法等运算。
````

## slide_1229

PDF 第 615 页上半页 · `resources/lecture/slides/slide_1229.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√关键术语
√向量数据通路（SIMDdatapath）：GPU的向量运算
单元，设计目标是同时对多个不同数据执行相同操作，
例如：32个线程各带一个不同数据做加法。
V标量数据通路（Scalardatapath）：GPU的标量运算
单元，设计目标是对单个数据执行操作，硬件结构更简
单，能耗更低。
````

## slide_1230

PDF 第 615 页下半页 · `resources/lecture/slides/slide_1230.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
方式
执行过程
能耗与效率
传统SIMD方式
SIMD通路会让32个线程各自执行a高能耗（32次并行计算）、低效率
+b，虽然结果完全相同，但SIMD
（冗余计算）
仍会重复执行32次加法，浪费硬件
资源。
标量化方式
标量通路仅执行1次a+b，得到结
低能耗（仅1次标量计算）、高效率
果后直接广播给整个Warp的32个线
（消除冗余）
程，无需重复计算。
````

## slide_1231

PDF 第 616 页上半页 · `resources/lecture/slides/slide_1231.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√应用条件
√一般来说，如果一个算术运算的所有输入操作数都仅由
Uniform变量或Affine变量组成，那么这个运算就可
以被标量化。
````

## slide_1232

PDF 第 616 页下半页 · `resources/lecture/slides/slide_1232.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√技术方案
√专用标量流水线（DedicatedScalarPipeline）
√时钟门控SIMD数据通路（Clock-GatedSIMD
Datapath)
````

## slide_1233

PDF 第 617 页上半页 · `resources/lecture/slides/slide_1233.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（Scalarize Operations）
√技术方案
√专用标量流水线（DedicatedScalarPipeline）
√典型代表：AMDGCN架构和FG-SIMT架构
√AMD GCN架构：
V在每个计算单元（CU）中，都包含一条独立的标
量流水线。
√编译器识别出可标量化的指令（如统一变量计算）
后，会将其发送到这条流水线执行。
V整个线程组（Wavefront）只需计算一次，结果即
可被所有线程共享，避免了重复计算。
````

## slide_1234

PDF 第 617 页下半页 · `resources/lecture/slides/slide_1234.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√技术方案
√专用标量流水线（DedicatedScalarPipeline）
√典型代表：AMDGCN架构和FG-SIMT架构
√FG-SIMT架构：引I入了一个独立的控制处理器
（ControlProcessor），可以动态检测仿射操作，
并直接执行，完全不需要唤醒SIMD数据通路
（datapath），从而进一步降低了能耗和延迟。
````

## slide_1235

PDF 第 618 页上半页 · `resources/lecture/slides/slide_1235.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√技术方案
√专用标量流水线（DedicatedScalarPipeline）
V时钟门控SIMD数据通路（Clock-GatedSIMD
Datapath)
````

## slide_1236

PDF 第 618 页下半页 · `resources/lecture/slides/slide_1236.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
√专用标量流水线（DedicatedScalarPipeline）
VFG-SIMT架构：引入了一个独立的控制处理器（Control
Processor)
√动态检测仿射操作：这个控制处理器可以在运行时动态
检测出哪些操作是仿射操作（输入仅包含统一变量或仿
射变量）。
√直接执行标量计算：一旦检测到仿射操作，控制处理器
会直接执行该计算，而不是唤醒整个SIMD数据通路。
√结果广播共享：计算完成后，结果会被广播到整个线程
组，供所有线程使用。
````

## slide_1237

PDF 第 619 页上半页 · `resources/lecture/slides/slide_1237.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
/利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
√专用标量流水线（DedicatedScalarPipeline）
√典型代表：FG-SIMT架构
√关键优势
√极致节能：避免了唤醒整个SIMD数据通路的能耗，
尤其在处理大量标量/仿射操作时，能效比提升显著。
√降低延迟：控制处理器的轻量级设计使其启动和执行
速度更快，减少了指令等待时间。
√提升吞吐量：通过卸载标量计算，让SIMD数据通路
可以更专注于处理矢量操作，提升了整体计算效率。
````

## slide_1238

PDF 第 619 页下半页 · `resources/lecture/slides/slide_1238.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（Scalarize Operations）
√专用标量流水线（DedicatedScalarPipeline）
√典型代表：FG-SIMT架构
√意义
√代表了GPU从“粗粒度并行”向“细粒度优化”的演
进方向。
√不再满足于简单的并行计算，而是通过硬件的精细化
设计，来挖掘每一个指令的执行效率，这在高性能计
算和移动GPU等对能效比要求极高的场景中尤为重
要。
````

## slide_1239

PDF 第 620 页上半页 · `resources/lecture/slides/slide_1239.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√专用标量流水线（Dedicated ScalarPipeline）
聚合到仿射Warp（Aggregate to Affine Warp)
√基于DAC（Decoupled AffineComputation，解耦
仿射计算）技术的一种GPU优化，核心是将多个
Warp中的仿射操作聚合起来，集中到一个专门的
“仿射Warp”中执行，从而最大化计算效率、减少冗
余。
````

## slide_1240

PDF 第 620 页下半页 · `resources/lecture/slides/slide_1240.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
√专用标量流水线（DedicatedScalarPipeline）
√聚合到仿射 Warp（Aggregate to Affine Warp)
警鼎人
√仿射操作的分布性问题：在传统GPU执行中，仿射
操作（如地址计算base+thread_id*stride）会分散
在各个Warp中。
√每个Warp 都要独立执行这些相似的仿射计算，导
致大量重复的硬件唤醒和计算开销。
V这些计算本质上是标量／规律性的，并不需要全
SIMD宽度的并行资源。
````

## slide_1241

PDF 第 621 页上半页 · `resources/lecture/slides/slide_1241.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√专用标量流水线（DedicatedScalarPipeline）
V聚合到仿射Warp（Aggregate toAffineWarp）
√核心创新：解耦与聚合
√解耦（Decouple）：将所有Warp中的仿射操作
从原有的矢量计算流中分离出来。
√聚合（Aggregate）：把这些分散的仿射操作收集
起来，在每个SIMT核心上，集中到一个专门的
仿射Warp（AffineWarp）中统一执行。
````

## slide_1242

PDF 第 621 页下半页 · `resources/lecture/slides/slide_1242.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
√专用标量流水线（Dedicated ScalarPipeline）
√聚合到仿射Warp（Aggregate toAffineWarp）
√工作原理
√单核心专属：每个SIMT核心会维护一个仿射Warp，它
不处理普通的矢量指令，只负责执行从其他Warp 中收集
来的仿射操作。
√批量处理：仿射Warp会批量执行这些高度规律的计算，
利用其规律性只计算一次，然后将结果广播给所有需要的
原始Warp。
V资源复用：避免了每个原始Warp都唤醒SIMD数据通
路来执行少量仿射计算的资源浪费。
````

## slide_1243

PDF 第 622 页上半页 · `resources/lecture/slides/slide_1243.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
√专用标量流水线（Dedicated ScalarPipeline）
√聚合到仿射Warp（Aggregate to Affine Warp）
√关键优势
√更高的计算密度：将分散的小计算任务聚合为一个大
任务，让硬件资源得到更充分的利用。
√更低的能耗：减少了频繁唤醒和切换SIMD数据通路
带来的能源开销。
V更优的吞吐量：仿射Warp的批量处理模式，显著提
升了仿射操作的整体执行效率，间接加速了依赖这些
操作的后续矢量计算。
````

## slide_1244

PDF 第 622 页下半页 · `resources/lecture/slides/slide_1244.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√专用标量流水线（DedicatedScalarPipeline）
√聚合到仿射Warp（Aggregate to AffineWarp)
√执行机制：虽然在SIMD数据通路上执行，但通过
独特的批量处理方式，能同时对多个Warp的仿射表
示进行操作，从而实现跨Warp的计算复用和效率提
升。
````

## slide_1245

PDF 第 623 页上半页 · `resources/lecture/slides/slide_1245.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
/利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
√专用标量流水线（DedicatedScalarPipeline）
√聚合到仿射Warp（Aggregate to Affine Warp）
√执行方式：
√硬件兼容性：仿射Warp与普通Warp一样，在
GPU的SIMD数据通路上执行，无需额外的专用硬
件。
√独特的计算模式：每条指令不是只处理单个Warp的
数据，而是同时处理来自多个原始Warp的仿射操作。
````

## slide_1246

PDF 第 623 页下半页 · `resources/lecture/slides/slide_1246.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
√专用标量流水线（DedicatedScalarPipeline）
√聚合到仿射Warp（Aggregate to Affine Warp）
√仿射表示（AffineRepresentation）：
√仿射操作（如地址计算base+thread_id*stride）
可以被抽象为一个线性公式。
√多个Warp的仿射操作可以被统一表示为一组系数和
常量，这就是“仿射表示”。
√仿射Warp直接对这些抽象的仿射表示进行批量计算，
而不是对每个线程的具体数据进行计算。
````

## slide_1247

PDF 第 624 页上半页 · `resources/lecture/slides/slide_1247.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√标量化操作（ScalarizeOperations）
√专用标量流水线（DedicatedScalarPipeline）
√聚合到仿射 Warp（Aggregate to Affine Warp)
√核心原理：
√计算复用：一次计算可以同时服务于多个原始Warp，
避免了重复计算。
√并行性挖掘：将原本分散在多个Warp中的小计算任
务，聚合为一个可以充分利用SIMD宽度的大任务。
√降低调度开销：减少了多个小Warp频繁切换带来的
调度延迟。
````

## slide_1248

PDF 第 624 页下半页 · `resources/lecture/slides/slide_1248.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√标量化操作（ScalarizeOperations）
√专用标量流水线（Dedicated ScalarPipeline）
聚合到仿射 Warp（Aggregate to Affine Warp)
√技术意义：
√仿射Warp（AffineWarp）是DAC（Decoupled
AffineComputation）技术的关键环节。
√仿射Warp（AffineWarp）通过软件层面的聚合和
硬件层面的高效执行，将仿射操作的效率提升到了
新的高度，尤其在处理大规模并行计算中的地址计
算等场景时，能显著提升GPU的整体性能和能效比
````

## slide_1249

PDF 第 625 页上半页 · `resources/lecture/slides/slide_1249.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√内存访问加速（MemoryAccessAcceleration）
Y原理：当内存地址由统一变量（UniformVariable）和仿射
变量（AffineVariable）表示时，访问模式变得高度可预测，
从而可以实现多种硬件和软件层面的优化。
√内存访问的可预测性：当内存操作（加载／存储）的地址由
统一变量或仿射变量表示时，其访问模式具有以下特征
√统一变量地址：所有线程访问完全相同的内存地址，是最
简单的可预测模式。
√仿射变量地址：地址可以表示为base+thread_id*stride
的线性形式。这意味着线程组内的内存访问是连续的，且
相邻地址之间的步长（stride）是已知的固定值。
````

## slide_1250

PDF 第 625 页下半页 · `resources/lecture/slides/slide_1250.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（AffineVariable）
√内存访问加速（MemoryAccessAcceleration）
√优化技术：
√硬件预取（HardwarePrefetching）：硬件可以根据已知
的步长，提前将后续需要的数据从高延迟的全局内存预取
到低延迟的缓存中，让线程在需要数据时可以直接从缓存
中获取。
√合并访问（CoalescedAccess）：硬件会将多个线程的内
存请求合并为更少的、更大的内存事务。对于仿射地址，
这通常可以实现高的合并效率，最大化内存带宽利用率。
````

## slide_1251

PDF 第 626 页上半页 · `resources/lecture/slides/slide_1251.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√内存访问加速（MemoryAccessAcceleration）
√优化技术：
缓存优化（CacheOptimization）：连续的访问模式可
以显著提高缓存命中率。对于步长为1的连续访问，缓
存行可以被多个线程重复利用。
√软件引l导预取（Software-ControlledPrefetching）：
编译器或程序员可以插入预取指令，显式地将数据提前
载入缓存，进一步隐藏内存延迟。
````

## slide_1252

PDF 第 626 页下半页 · `resources/lecture/slides/slide_1252.png`

````text
Research Directions on Scalarization and Affine Execution
Exploiting Uniform or Affine Variables in GPU
V利用统一变量（UniformVariable）和仿射变量（Affine
Variable)
√内存访问加速（MemoryAccessAcceleration）
√技术意义：
√内存访问延迟是GPU性能的主要瓶颈之一
√通过识别和利用统一/仿射变量的可预测内存访问模式
可以显著提升内存子系统的效率，从而释放GPU的计
算潜力。
√利用统一／仿射变量的可预测内存访问模式在处理大
规模数组、矩阵等规则数据结构时尤为重要，是实现高
性能GPGPU计算的关键。
````

## slide_1253

PDF 第 627 页上半页 · `resources/lecture/slides/slide_1253.png`

````text
讲授内容：TheSIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
>Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform orAffineVariables
> Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
> Drowsy State Register File
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1254

PDF 第 627 页下半页 · `resources/lecture/slides/slide_1254.png`

````text
Research Directions on Register File Architecture
V寄存器文件（RegisterFile）
√寄存器文件（RegisterFile）的能耗问题：为了满足大规模并行
线程的需求，寄存器文件的容量变得非常庞大，这不仅导致每次
访问的动态能耗很高，其本身的静态功耗也成为GPU总功耗的
重要组成部分。
√寄存器文件的双重能耗问题
√动态能耗（DynamicEnergy）：每次访问寄存器文件时，都
需要驱动大量的晶体管进行数据读写，这会产生显著的动态
能耗。访问频率越高，动态能耗就越大。
V静态功耗（StaticPower）：寄存器文件由大量的SRAM单
元构成，这些单元即使在不进行读写操作时，也会因为漏电
而消耗能量。其容量越大，静态功耗就越高。
````

## slide_1255

PDF 第 628 页上半页 · `resources/lecture/slides/slide_1255.png`

````text
Research Directions on Register File Architecture
V寄存器文件（RegisterFile）
√寄存器文件（RegisterFile）的能耗问题：
V以NVIDIAGTX 280GPU为例：
√寄存器文件消耗了接近10%的总GPU功耗。
√寄存器文件消耗比例在后续的GPU 架构中甚至可能更高，因为
现代GPU为了支持更多并发线程，配备了容量更大的寄存器文
件。
/问题的根源
VGPU采用SIMT（单指令多线程）架构，需要为每个线程分配独
立的寄存器来保存其私有状态。
√为了支持成千上万的并发线程以隐藏内存延迟，寄存器文件的容
量必须非常巨大。
√GPU为每个线程分配独立的寄存器来保存其私有状态，在提升性
能的同时，也带来了巨大的能耗代价。
````

## slide_1256

PDF 第 628 页下半页 · `resources/lecture/slides/slide_1256.png`

````text
Research Directions on Register File Architecture
V寄存器文件（RegisterFile）
√寄存器文件（RegisterFile）的能耗问题：
√解决方案
√寄存器文件架构优化：探索更节能的SRAM电路设计
和层次化寄存器文件结构。
√寄存器复用技术：通过编译器或硬件机制，让不同的线
程或阶段复用同一个寄存器，从而减少所需的寄存器总
数。
√电源管理：对不活跃的寄存器区域进行时钟门控
（ClockGating）或电源门控（Power Gating），以降
低静态功耗。
````

## slide_1257

PDF 第 629 页上半页 · `resources/lecture/slides/slide_1257.png`

````text
讲授内容：The SIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
>Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform orAffineVariables
> Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
> Drowsy State Register File
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1258

PDF 第 629 页下半页 · `resources/lecture/slides/slide_1258.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V分层寄存器架构（HierarchicalRegisterFile）
√寄存器文件的访问模式特征
√70%的值仅被读取一次：指令计算出的结果里，大
部分数据在后续执行中只用一次就不再被访问。
V仅10%的值被读取超过两次：只有极少数数据需
要被多次复用，生命周期较长。
V总而言之，GPU处理的数据中，大部分是“一次性
的短期数据，只有很小一部分是需要反复使用的长
期数据。
````

## slide_1259

PDF 第 630 页上半页 · `resources/lecture/slides/slide_1259.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V分层寄存器架构（HierarchicalRegisterFile）
√寄存器文件的访问模式特征
√70%的值仅被读取一次：指令计算出的结果里，大
部分数据在后续执行中只用一次就不再被访问。
√仅10%的值被读取超过两次：只有极少数数据需
要被多次复用，生命周期较长。
√总而言之，GPU处理的数据中，大部分是“一次性
的短期数据，只有很小一部分是需要反复使用的长
期数据。
````

## slide_1260

PDF 第 630 页下半页 · `resources/lecture/slides/slide_1260.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
√分层寄存器架构（Hierarchical RegisterFile）
√寄存器文件的访问模式特征的意义
√减少存储浪费：既然70%的数据只用一次，就没必要把它们
都写入功耗高昂的寄存器文件，可以用更轻量的临时缓冲区
（例如，寄存器旁路、共享临时存储）来传递这些一次性数
据，从而降低寄存器的动态功耗和面积开销。
√分层存储优化：针对10%高频复用的数据，可以设计更靠近
计算单元的高速存储层级，而对低频数据则用更低功耗的存
储方式，实现能效平衡。
V编译与硬件协同优化：编译器可以识别数据的访问频率，指
导硬件动态分配存储资源，进一步提升寄存器文件的使用效
率。
````

## slide_1261

PDF 第 631 页上半页 · `resources/lecture/slides/slide_1261.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V分层寄存器架构（HierarchicalRegisterFile）
√寄存器文件的访问模式特征的后续研究
√寄存器旁路（RegisterBypassing）：让一次性数
据直接在计算单元间传递，不写入寄存器。
V动态容量调整：根据数据访问模式动态开启/关闭
部分寄存器单元，降低泄漏功耗。
V非均匀存储架构：对不同访问频率的数据采用不同
的存储技术（如SRAM+MRAM混合设计）。
````

## slide_1262

PDF 第 631 页下半页 · `resources/lecture/slides/slide_1262.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V分层寄存器架构（HierarchicalRegisterFile）
√关键概念
V主寄存器（Main Register File，MRF）：大
容量、高延迟、高功耗的SRAM结构，负责
存储所有活跃线程的执行状态。
V寄存器文件缓存（RegisterFileCache，
RFC），小容量、低延迟、低功耗的高速存储
单元，位置更靠近计算单元（CU），可视为
寄存器文件的“L1缓存”。
````

## slide_1263

PDF 第 632 页上半页 · `resources/lecture/slides/slide_1263.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
√分层寄存器架构（Hierarchical RegisterFile）
√痛点：
√传统GPU中，无论数据生命周期长短，计算结果
都会被写入MRF
√浪费动态功耗：主寄存器容量大，每次访问的充放
电功耗高，而70%的短期数据仅被读一次，却占用
了主寄存器的带宽与功耗。
V空间效率低下：大量短期数据占用主寄存器空间，
导致长期数据的存储压力增大，甚至引发频繁的寄
存器溢出（Spill）到片外内存，进一步降低性能。
````

## slide_1264

PDF 第 632 页下半页 · `resources/lecture/slides/slide_1264.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V分层寄存器架构（HierarchicalRegisterFile）
√解决方案：引I入RFC，GPU寄存器文件从“扁平化”存储变成
了两层层次结构（RFC→MRF），类似CPU的L1-L2缓存体
系：
√短期数据驻留RFC：计算单元产生的短期数据（如仅被读一次
的值）直接写入RFC，后续读取也从 RFC获取，完全不访问
MRF。
√长期数据晋升到MRF：若数据被访问超过1次，则被标记为
“长期数据”，并从RFC晋升到MRF，供后续多次访问。
√动态替换与回收：当RFC容量不足时，会通过替换策略（如
LRU）回收空间；短期数据可直接丢弃，长期数据则回写到
MRF。
````

## slide_1265

PDF 第 633 页上半页 · `resources/lecture/slides/slide_1265.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
√分层寄存器架构（HierarchicalRegisterFile）
√收益
√功耗大幅降低：MRF的访问频率可减少50%~70%（因大部分短
期数据在RFC中处理），而MRF的动态功耗与访问次数成正比，
因此总功耗显著下降。
√访问延迟降低：RFC更靠近计算单元，延迟比MRF低2~3倍，
短期数据的读写速度更快，提升了计算单元的吞吐量。
V泄漏功耗优化：MRF容量大，泄漏功耗（静态功耗）占比高；减
少MRF的活跃访问后，可动态关闭部分闲置单元，进一步降低泄
漏功耗。
√存储效率提升：MRF不再被短期数据占用，空间仅用于存储长期
数据，减少了寄存器溢出到片外内存的概率，提升了整体性能。
````

## slide_1266

PDF 第 633 页下半页 · `resources/lecture/slides/slide_1266.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
√分层寄存器架构（HierarchicalRegister File）
√技术挑战
√生命周期识别：硬件预测机制或编译器静态分析，精准判
断数据是短期还是长期，否则会导致RFC命中率低、优
化效果打折。
V容量与策略平衡：RFC容量太小会频繁触发替换，容量
太大则失去低功耗优势；替换策略（如LRU、FIFO）需
适配GPU多线程的访问模式。
V线程调度协同：GPU是多线程并行架构，每个线程的寄
存器状态需与RFC协同管理，避免线程切换时的数据一
致性问题。
````

## slide_1267

PDF 第 634 页上半页 · `resources/lecture/slides/slide_1267.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V分层寄存器架构（HierarchicalRegisterFile）
√后续研究
V增加更多层级的缓存，例如：L2RFC
V用非易失性存储器，例如MRAM，替代部分
层级以降低泄漏功耗
V编译器与硬件协同优化数据分配策略：编译时
管理的寄存器文件分层架构（Compile-Time
Managed Register File Hierarchy)
````

## slide_1268

PDF 第 634 页下半页 · `resources/lecture/slides/slide_1268.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-Time
Managed Register File Hierarchy)
√2011年，Gebhart等提出
V核心思路：
√既然大部分GPU数据的生命周期极短（仅被读取
一次），那么可以通过编译时静态分析+硬件细粒
度分层的协同设计，实现更极致的能效优化。
````

## slide_1269

PDF 第 635 页上半页 · `resources/lecture/slides/slide_1269.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManaged
Register File Hierarchy)
√核心技术：
V最后结果文件（LastResultFile，LRF）
√设计目标：
√缓存每个活跃warp的最后一条指令所产生的寄存器值。
√为什么是“最后一条指令”？
√结合寄存器文件的访问模式特征：70%的值仅被
读取一次，warp的“最后一条指令结果”往往就是
下一条指令的直接操作数，且仅被读取一次。这类
数据的生命周期最短（仅跨两条指令），完全没必
要写入RFC或MRF。
````

## slide_1270

PDF 第 635 页下半页 · `resources/lecture/slides/slide_1270.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-Time
Managed Register File Hierarchy)
√核心技术：
V最后结果文件（LastResultFile，LRF）
√工作流程
√编译阶段：静态标记
√编译器分析代码时，会识别出哪些指令的结
果属于warp最后一条指令的输出，且只会
被下一条指令读取一次。这些数据会被标记
为LRF候选数据。
````

## slide_1271

PDF 第 636 页上半页 · `resources/lecture/slides/slide_1271.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManaged
Register File Hierarchy)
√核心技术：
√最后结果文件（LastResultFile，LRF）
√工作流程
√运行阶段：硬件执行
√写入LRF：当一个warp执行指令时，若结果被编
译器标记为LRF候选，计算单元会直接将结果写
入LRF，而非 RFC 或MRF。
√直接读取：下一条指令需要该结果时，直接从
LRF中获取，完全跳过RFC和MRF的访问路径。
````

## slide_1272

PDF 第 636 页下半页 · `resources/lecture/slides/slide_1272.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManaged
Register File Hierarchy)
√核心技术：
√最后结果文件（LastResultFile，LRF）
√工作流程
√运行阶段：硬件执行
√晋升机制：若该结果被后续指令读取超过一次，即生
命周期变长，则从LRF晋升到RFC，再根据访问次
数决定是否进入MRF。
√上下文切换处理：因是短期数据，当warp被调度切
换时，LRF中的数据会被快速丢弃，无需保存到
MRF，进一步降低切换开销。
````

## slide_1273

PDF 第 637 页上半页 · `resources/lecture/slides/slide_1273.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManaged
Register File Hierarchy)
√核心技术：
√最后结果文件（LastResult File，LRF）
√收益
√功耗优化
√LRF是极小型、极靠近计算单元的缓冲区，访问
功耗比RFC低30%~50%，比MRF低一个数量级，
VLRF分流了最短期的数据，让MRF和RFC的访
问频率进一步降低，整体功耗可再降10%~20%。
````

## slide_1274

PDF 第 637 页下半页 · `resources/lecture/slides/slide_1274.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManaged
Register File Hierarchy)
√核心技术：
√最后结果文件（LastResultFile，LRF)
√收益
√延迟降低：LRF的访问延迟比RFC更短（通常仅
1~2个周期），比MRF短5~10倍，指令间数据传递
更快，直接提升计算单元的吞吐量。
V存储效率：LRF承担了最细粒度的短期数据存储，
减轻了RFC和MRF的压力，减少了寄存器溢出
（Spill）到片外内存的概率，提升了整体性能。
````

## slide_1275

PDF 第 638 页上半页 · `resources/lecture/slides/slide_1275.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-Time
Managed Register File Hierarchy)
√核心技术：
最后结果文件（LastResult File，LRF)
√收益
√协同效率：编译时静态分析让数据分配更精准
避免了硬件动态预测的开销和错误率，优化效
果更稳定。
````

## slide_1276

PDF 第 638 页下半页 · `resources/lecture/slides/slide_1276.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
√编译时管理的寄存器文件分层架构（Compile-Time Managed
Register File Hierarchy)
√与纯硬件动态管理的RFC不同，编译时管理的寄存器文件分层
架构 （Compile-Time Managed Register File Hierarchy） 让编
译器在编译阶段就深度参与数据分配决策。编译器可以通过分析
代码的指令流、数据依赖和访问模式，提前判断数据的生命周期
长短，从而精准指导硬件将不同数据分配到不同层级的存储单元
最后结果文件（Last Result File，LRF）、RFC、MRF。
√因为编译器拥有全局代码信息，能避免硬件预测的开销和误判，
这种静态分析+硬件执行的协同方式，比纯硬件动态预测更高
效。
````

## slide_1277

PDF 第 639 页上半页 · `resources/lecture/slides/slide_1277.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-Time
Managed Register File Hierarchy)
√引I入LRF后，GPU寄存器文件形成了三层完整的分
层存储体系
VLRF（最上层）：生命周期最短（仅跨1~2条指令，
warp级最后指令结果）
VRFC（中间层）：生命周期中等（1~2次访问，短
期数据）
√MRF（最下层）：生命周期最长（多次访问，长期
数据）
````

## slide_1278

PDF 第 639 页下半页 · `resources/lecture/slides/slide_1278.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-Time
Managed Register File Hierarchy)
√意义
√通过更细粒度的分层，可以进一步挖掘能效潜力。
√编译时与硬件的协同优化，比纯硬件动态管理更高
效。
√后续大量研究都基于此思路，引入更多层级缓存或
编译器优化技术，持续推动GPU能效提升。
````

## slide_1279

PDF 第 640 页上半页 · `resources/lecture/slides/slide_1279.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManaged
Register File Hierarchy)
√编译时管理的操作数寄存器文件（Compile-timemanaged
operand register file, ORF)
√硬件动态管理的寄存器文件缓存（RFC）的缺陷：
√硬件需要额外电路跟踪访问模式，增加了功耗和面积开销。
V在GPU多线程（Warp 级）场景下，线程切换频繁，硬件
预测的命中率会下降，导致不必要的数据移动，反而降低
效率。
√硬件只能看到局部运行时信息，无法利用全局代码的依赖
关系做更精准的决策。
````

## slide_1280

PDF 第 640 页下半页 · `resources/lecture/slides/slide_1280.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-
Time Managed Register File Hierarchy)
√编译时管理的操作数寄存器文件（Compile-
time managed Operand Register File, ORF)
VORF定义：专门缓存指令操作数的存储单元，
其数据的加载、存储和替换完全由编译器在编
译阶段显式控制，而非硬件动态决策。
````

## slide_1281

PDF 第 641 页上半页 · `resources/lecture/slides/slide_1281.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManaged
Register File Hierarchy)
√编译时管理的操作数寄存器文件（Compile-timemanaged
Operand Register File, ORF)
√ORF核心：用编译时静态管理的操作数寄存器文件（ORF)
替代硬件动态管理的寄存器文件缓存（RFC）
√让编译器深度参与存储决策，以解决硬件动态管理的固有
缺陷。
√GPU指令的操作数通常是短期数据（如仅被后续1~2条指
令使用），编译器可以通过分析代码的指令流和数据依赖，
精准识别这些操作数，将其分配到ORF中，避免流入功耗
更高的MRF。
````

## slide_1282

PDF 第 641 页下半页 · `resources/lecture/slides/slide_1282.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManagedRegister
File Hierarchy)
√编译时管理的操作数寄存器文件（Compile-timemanagedOperand
Register File, ORF)
VRFC与ORF对比
维度
硬件管理RFC
编译时管理ORF
决策依据
局部运行时信息 (硬件预测)
全局代码依赖与访问模式（编译器静态分
析)
运行时开销硬件电路跟踪访问模式，有功耗/延迟开销
无运行时开销，仅编译时分析成本
精准度
依赖硬件预测，多线程场景下命中率下降
基于全局信息，数据分配更精准
线程适配性
多线程切换时硬件预测效率降低
编译器显式考虑线程并行性，优化更稳定
能效比
硬件动态管理的额外功耗较高
消除硬件跟踪开销，能效比显著提升
````

## slide_1283

PDF 第 642 页上半页 · `resources/lecture/slides/slide_1283.png`

````text
Research Directions on Register File Architecture
Hierarchical Register File
V编译时管理的寄存器文件分层架构（Compile-TimeManagedRegister
File Hierarchy)
√编译时管理的操作数寄存器文件（Compile-time managedOperand
Register File, ORF)
√核心机制：编译器的显式管理
√编译阶段：静态分析与分配。编译器通过全局代码分析，识别
出哪些数据是短期操作数（如仅被读1~2次的值），并显式将
其分配到ORF中。同时生成专门的指令，控制这些数据从
MRF加载到ORF，以及从ORF回写到MRF的时机。
√运行阶段：硬件直接执行。硬件不需要动态跟踪访问模式，只
需严格执行编译器生成的指令，完成ORF与MRF之间的数据
移动。ORF完全消除了硬件动态管理的开销和误判风险。
````

## slide_1284

PDF 第 642 页下半页 · `resources/lecture/slides/slide_1284.png`

````text
讲授内容：TheSIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
>Intra-Warp Divergent Path Management
>AddingMIMDCapability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform or AffineVariables
> Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
>Drowsy State RegisterFile
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1285

PDF 第 643 页上半页 · `resources/lecture/slides/slide_1285.png`

````text
Research Directions on Register File Architecture
Drowsy State Register File
V休眠状态寄存器文件（DrowsyStateRegisterFile）
V2013 年，Abdel-Majeed 和 Annavaram 提出
V痛点：GPU的寄存器文件通常非常庞大，会产生巨
大的泄漏功耗（leakage power）。即使在不被使用时，
这些晶体管也会持续消耗能量。
V解决方案：设计一种能有效降低大型GPU寄存器文
件泄漏功耗的方法：三模式寄存器文件（Tri-modal
Register File) 。
````

## slide_1286

PDF 第 643 页下半页 · `resources/lecture/slides/slide_1286.png`

````text
Research Directions on Register File Architecture
Drowsy State Register File
√三模式寄存器文件（Tri-modalRegisterFile）：让寄存器文件中的每
一个条目（entry）都能在三种工作模式之间动态切换
模式
说明
ON（激活模式）
寄存器处于完全工作状态，可以正常读写数据，性能
最佳，但功耗也最高。
OFF（关闭模式）
寄存器完全断电，数据不再保留，功耗最低，但重新
激活时需要时间和额外开销。
Drowsy（休眠模式）这是一种中间状态。寄存器处于低电压供电状态，数
据得以保留，但无法进行读写操作。休眠模式在保持
数据的同时，大幅降低了泄漏功耗。
````

## slide_1287

PDF 第 644 页上半页 · `resources/lecture/slides/slide_1287.png`

````text
Research Directions on Register File Architecture
Drowsy State Register File
V三模式寄存器文件（Tri-modalRegisterFile）
√设计优势
√动态适配：根据寄存器的使用情况，硬件可以智能地将其切
换到最合适的模式。例如，暂时不用但之后还会用到的寄存
器可以进入休眠模式，长期不用的则可以直接关闭。
√能效优化：通过将大部分不活跃的寄存器置于休眠或关闭状
态，整个寄存器文件的泄漏功耗可以被显著降低，而对性能
的影响却微乎其微。
VGPU场景适配：这种设计特别适合GPU的工作负载特性。
GPU会同时运行成千上万个线程，这些线程对寄存器的需求
是动态变化的，三模式设计可以完美匹配这种动态性。
````

## slide_1288

PDF 第 644 页下半页 · `resources/lecture/slides/slide_1288.png`

````text
Research Directions on Register File Architecture
Drowsy State Register File
V三模式寄存器文件（Tri-modalRegisterFile）
√研究意义
√代表了在处理器微架构层面进行能效优化的重要探
索。
V随着GPU越来越多地应用于高性能计算和人工智
能等领域，如何在提升性能的同时控制功耗，已成
为关键挑战。三模式寄存器文件（Tri-modal
RegisterFile）正是应对这一挑战的有效方案之一。
````

## slide_1289

PDF 第 645 页上半页 · `resources/lecture/slides/slide_1289.png`

````text
Research Directions on Register File Architecture
Drowsy State Register File
V三模式寄存器文件（Tri-modalRegisterFile）
√关键挑战
√模式切换的智能调度：硬件需精准跟踪寄存器的使
用状态（例如：指令依赖、生命周期），动态决定
何时切换模式，避免唤醒延迟影响流水线效率。
V唤醒延迟优化：需通过硬件设计最小化
Drowsy→ON模式的唤醒时间，通常结合预测机制
（例如：提前唤醒即将被访问的寄存器）来隐藏延
迟。
````

## slide_1290

PDF 第 645 页下半页 · `resources/lecture/slides/slide_1290.png`

````text
讲授内容：TheSIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
> Intra-Warp Divergent Path Management
>AddingMIMDCapability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform or AffineVariables
> Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
>DrowsyStateRegisterFile
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1291

PDF 第 646 页上半页 · `resources/lecture/slides/slide_1291.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
√2011年，Tarjan & Skadron提出
√痛点
√GPU是大规模多线程并行架构，每个线程（甚至每个
线程束Warp）都需要独立的寄存器来存储临时计算数
据。这导致现代GPU的寄存器文件规模极其庞大（往
往包含数万个物理寄存器），但存在严重的资源浪费
问题：
√当线程等待内存操作时，该线程的大部分寄存器会
暂时闲置；
√闲置的寄存器仍会消耗静态功耗，同时占用大量硬
件面积，增加芯片成本。
````

## slide_1292

PDF 第 646 页下半页 · `resources/lecture/slides/slide_1292.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V2011年，Tarjan&Skadron提出
√解决方案
√既然大量寄存器长期闲置，虚拟化技术的目标是让多个线
程动态共享有限的物理寄存器资源，从而减少所需的物理
寄存器总数，降低硬件成本与功耗。
√类比CPU的虚拟内存机制：
√CPU通过虚拟地址映射到物理内存，让多个进程共享
有限的物理内存；
√寄存器文件虚拟化（Register FileVirtualization）则
是让多个GPU线程共享有限的物理寄存器，通过硬件
映射表将线程的虚拟寄存器映射到物理寄存器。
````

## slide_1293

PDF 第 647 页上半页 · `resources/lecture/slides/slide_1293.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V2011年，Tarjan&Skadron提出
√技术方案
√虚拟→物理寄存器映射：硬件维护一个映射表，记录每个线程的
虚拟寄存器对应的物理寄存器位置。当线程暂停时，硬件可以回
收其占用的物理寄存器，分配给其他活跃线程。
√溢出与回填（Spill&Fill）：如果物理寄存器资源不足，部分虚
拟寄存器的数据会被“溢出”到片上缓存（例如L1缓存）或全局
内存暂存；当线程恢复活跃时，再将数据回填到物理寄存器中。
这一过程由硬件自动处理，以最小化对性能的影响。
V结合GPU线程调度优化：GPU的线程束（Warp）调度特性使得
寄存器虚拟化更高效：当一个Warp等待内存时，其寄存器可以
被其他活跃Warp立即复用，无需复杂的上下文切换开销。
````

## slide_1294

PDF 第 647 页下半页 · `resources/lecture/slides/slide_1294.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V2011年，Tarjan&Skadron提出
V技术价值
√降低硬件成本：减少物理寄存器的数量，从而
缩小寄存器文件的面积，降低芯片制造成本。
√降低功耗：闲置寄存器的减少直接降低了静态
功耗，尤其适合移动GPU等功耗敏感场景。
/提高资源利用率：让有限的物理寄存器被更充
分地利用，提升GPU的整体计算效率。
````

## slide_1295

PDF 第 648 页上半页 · `resources/lecture/slides/slide_1295.png`

````text
Research Directions on Register File Architecture
VRegister File Virtualization
VTarjan and Skadron [2011]
observe that
while waiting for memory operations the
number of live registers in a GPU thread
tends to be small.
VFor some GPU applications they claim
up to 60% of registers go unused.
````

## slide_1296

PDF 第 648 页下半页 · `resources/lecture/slides/slide_1296.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V2011年，Tarjan&Skadron提出
√关键挑战
√溢出延迟优化：若溢出到全局内存，会引入较高延迟，因
此硬件需通过优先溢出到L1缓存、预测性回填等策略，
隐藏溢出/回填的性能开销。
V映射表开销：映射表需要快速访问以支持低延迟的寄存器
读写，因此硬件通常采用类似TLB的高速缓存结构存储
映射关系，这会带来额外的硬件面积开销。
√编译器协同设计：寄存器虚拟化需要编译器的配合，例如
更精准地分析寄存器的生命周期，以减少不必要的溢出/
回填操作。
````

## slide_1297

PDF 第 649 页上半页 · `resources/lecture/slides/slide_1297.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V收益：二选一的显著收益
√收益1：减少物理寄存器文件
√传统GPU为每个线程分配固定数量的物理寄存器，
导致物理寄存器文件规模庞大。
√寄存器重命名通过动态共享物理寄存器，让多个线
程复用同一组物理寄存器，因此无需为每个线程预
留固定空间。
√这一机制将减少物理寄存器文件的总容量，从而显
著降低芯片面积和静态功耗。
````

## slide_1298

PDF 第 649 页下半页 · `resources/lecture/slides/slide_1298.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V收益：二选一的显著收益
√收益2：并发执行的线程数翻倍
√在物理寄存器文件容量不变的情况下，每个线程实
际占用的物理寄存器数量会因动态共享而减少。
√因为总容量=线程数×每个线程占用的寄存器数，
这意味着GPU可以支持数倍数量的并发线程。
√更多的并发线程可大幅提升GPU隐藏延迟的能力：
当部分线程因等待内存而暂停时，更多的活跃线程
可被调度执行，从而提高硬件利用率和整体性能。
````

## slide_1299

PDF 第 650 页上半页 · `resources/lecture/slides/slide_1299.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
√技术方案
√与GPU线程调度的深度协同
√GPU的线程束（Warp）调度机制天然适合寄存器
重命名：
√当一个Warp因内存访问暂停时，调度器会立即
切换到其他活跃Warp执行。
√因为重命名表的更新是硬件级别的，延迟极低，
暂停Warp的物理寄存器可被新Warp直接复用，
无需复杂的上下文切换开销。
````

## slide_1300

PDF 第 650 页下半页 · `resources/lecture/slides/slide_1300.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V技术方案
√溢出与回填的优化
√当物理寄存器池耗尽时，硬件会自动将部
分虚拟寄存器的数据溢出到片上缓存（如
L1缓存）或全局内存暂存；当线程需要访
问这些数据时，再将数据回填到物理寄存
器中。
````

## slide_1301

PDF 第 651 页上半页 · `resources/lecture/slides/slide_1301.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V技术方案
√寄存器重命名需要编译器的配合：
写入、何时不再被访问），以指导硬件更高效地分
配和回收物理寄存器。
√编译器可标记出仅在计算阶段使用的寄存器，当
线程进入内存等待阶段时，这些寄存器可被优先回
收。
````

## slide_1302

PDF 第 651 页下半页 · `resources/lecture/slides/slide_1302.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
/学术影响：开创了GPU寄存器文件虚拟化的研究
方向，后续学术工作
√结合DrowsyState等低功耗技术，进一步降低寄
存器文件的动态功耗。
V针对特定GPU应用优化寄存器重命名策略，提
升资源利用率。
````

## slide_1303

PDF 第 652 页上半页 · `resources/lecture/slides/slide_1303.png`

````text
Research Directions on Register File Architecture
Register File Virtualization
V工业界影响：广泛应用于现代GPU架构中
VNVIDIA从Turing架构开始引l入Register
FileVirtualization技术。
VAMDRDNA架构中的寄存器动态共享机制，
````

## slide_1304

PDF 第 652 页下半页 · `resources/lecture/slides/slide_1304.png`

````text
讲授内容：TheSIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
>Intra-Warp Divergent Path Management
>AddingMIMDCapability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform or AffineVariables
> Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
>DrowsyStateRegisterFile
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1305

PDF 第 653 页上半页 · `resources/lecture/slides/slide_1305.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
V分区寄存器文件（PartitionedRegisterFile）和先导寄存器文件
(Pilot Register File)
√技术背景
√痛点：现代GPU的寄存器文件规模庞大（数万个物理寄存器），
且采用常规SRAM实现，面临GPU寄存器的功耗困境：
√性能与功耗的冲突：常规SRAM速度快，能满足GPU高频访
问的需求，但功耗极高（静态功耗占GPU总功耗的占比高）；
√访问局部性的浪费：GPU寄存器的访问具有明显“局部性”
√大部分访问集中在少数“活跃寄存器”（LiveRegisters）上，
而大量“非活跃寄存器”（暂时不被访问的寄存器）长期闲
置，却仍在消耗高额功耗。
√解决方案：因为传统单一寄存器文件的功耗问题，采用分区寄存
器文件的思路。
````

## slide_1306

PDF 第 653 页下半页 · `resources/lecture/slides/slide_1306.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
√分区寄存器文件（PartitionedRegisterFile）和先导寄存器文件
(Pilot Register File)
√先导寄存器文件（PilotRegisterFile）
√2017年，Abdel-Majeed等提出
√核心：将GPU寄存器文件划分为两个性能/功耗特性不同的子模块
分区
全称
实现技术
核心特性
存储内容
FRF
Fast Register File
常规SRAM（Standard
速度快、
活跃寄存器（当前线程频
(快寄存器文件)
SRAM)
功耗高
繁访问的寄存器）
SRF
Slow Register File
近阈值电压SRAM
速度慢、
非活跃寄存器（当前线程
(慢寄存器文件)
(Near-Threshold
功耗极低、暂时不访问，但未来可能
Voltage, NTV SRAM)
易出错
需要的寄存器)
````

## slide_1307

PDF 第 654 页上半页 · `resources/lecture/slides/slide_1307.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
V分区寄存器文件（PartitionedRegisterFile）和先导寄存器文
件(Pilot Register File)
√先导寄存器文件（PilotRegisterFile）
√关键技术细节
VFRF（常规SRAM)
√性能保障：与传统GPU寄存器文件完全兼容，访问
速度快（满足GPU流水线的高频访问需求），确保关
键路径的性能不受影响。
V存储策略：仅存储“活跃寄存器”（即当前线程正在
使用、后续指令会依赖的寄存器），这些寄存器的访
问延迟直接决定GPU的执行效率。
````

## slide_1308

PDF 第 654 页下半页 · `resources/lecture/slides/slide_1308.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
√分区寄存器文件（PartitionedRegisterFile）和先导寄存器文件（Pilot
Register File)
√先导寄存器文件（PilotRegisterFile）
√关键技术细节
VSRF (NTV SRAM)
√近阀值电压技术：NTV是指晶体管工作在接近其阀值电压（Vth）
的低电压下，此时SRAM的静态功耗和动态功耗可降低10-100倍，
但访问速度会显著下降（仅为常规SRAM的小部分），且对噪声、
电压波动更敏感，容易出现软错误（SoftErrors）。
√存储策略：存储“非活跃寄存器”（即当前线程暂时不访问，但未来
可能需要的寄存器），这些寄存器的访问频率低，即使延迟高也不
会显著影响整体性能。
V可靠性保障：由于NTVSRAM易出错，SRF需集成错误检测与校
正（EDC/ECC）电路，通过冗余编码来纠正数据错误，确保可靠
性。
````

## slide_1309

PDF 第 655 页上半页 · `resources/lecture/slides/slide_1309.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
V分区寄存器文件（PartitionedRegisterFile）和先导寄存器文
件(Pilot Register File)
√先导寄存器文件（PilotRegisterFile）
√关键技术细节
√动态迁移机制
√硬件会动态跟踪每个寄存器的访问频率，自动将高频
访问的寄存器从SRF迁移到FRF，将低频访问的寄存
器从FRF迁移到SRF。
/迁移过程由硬件控制，通常通过缓冲机制隐藏延迟，
例如：迁移时将寄存器数据暂存到片上缓存，避免阻
塞流水线。
````

## slide_1310

PDF 第 655 页下半页 · `resources/lecture/slides/slide_1310.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
V分区寄存器文件（PartitionedRegister File）和先导寄存器文件
(Pilot Register File)
√先导寄存器文件（PilotRegisterFile）
√技术价值
√显著降低功耗：SRF的功耗仅为FRF功耗的小部分，而大部分
寄存器（非活跃）可驻留在SRF，因此整体寄存器文件的功耗
大幅降低，尤其适合移动GPU等功耗敏感场景。
√保持性能无损：高频访问的活跃寄存器始终在FRF中，保证了
关键路径的性能，不会因分区导致整体性能下降。
√硬件可实现性高：分区设计基于成熟的SRAM技术，只需增加
迁移控制和ECC电路，无需彻底改变现有GPU寄存器的架构，
易于集成到工业界的GPU产品中。
````

## slide_1311

PDF 第 656 页上半页 · `resources/lecture/slides/slide_1311.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
V分区寄存器文件（PartitionedRegisterFile）和先导寄存器文件
(Pilot Register File)
√先导寄存器文件（PilotRegisterFile）
√局限性
√动态迁移的开销：寄存器在FRF与SRF之间的迁移需要额外的
硬件逻辑和延迟，若迁移策略不当（例如：频繁迁移），可能
引入性能开销。
VNTVSRAM的可靠性：NTVSRAM对电压、温度和噪声敏感，
需要复杂的ECC和电压调节机制来保证数据正确性，增加了硬
件复杂度。
√译器协同优化：需要编译器分析寄存器的访问模式，辅助硬件
更精准地决定寄存器的分区，否则可能导致错误分区或频繁迁
移。
````

## slide_1312

PDF 第 656 页下半页 · `resources/lecture/slides/slide_1312.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
√分区寄存器文件（Partitioned RegisterFile）和先导寄
存器文件（PilotRegisterFile）
√先导寄存器文件（PilotRegisterFile）
√工业界影响
√分区思想已被融入现代GPU的寄存器文件架构，
例如通过分层缓存和动态电源管理实现类似的
功耗-性能平衡。
````

## slide_1313

PDF 第 657 页上半页 · `resources/lecture/slides/slide_1313.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
V分区寄存器文件（PartitionedRegisterFile）和先导寄存器文件（Pilot
Register File)
√分区寄存器文件（Partitioned Register File）
√核心技术：近阀值电压SRAM（NTVSRAM）
√痛点：
VGPGPU中，传统寄存器文件（RF）是一个单体大结构，为支持多
发射、多线程的并行访问，需要提供多个读写端口。
V功耗爆炸：多端口RF的动态功耗（与电容负载和电压平方成正
比）和静态泄漏功耗（与晶体管数量成正比）随端口数呈超线性
增长。
√面积膨胀：多端口RF的晶体管数量和布线复杂度急剧增加，占
用大量芯片面积，甚至占处理器面积的主要部分。
V延迟恶化：大单体RF的金属线负载大，信号传播延迟增加，限
制了处理器的时钟频率提升。
````

## slide_1314

PDF 第 657 页下半页 · `resources/lecture/slides/slide_1314.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
V分区寄存器文件（PartitionedRegisterFile）和先导寄
存器文件（PilotRegisterFile）
√分区寄存器文件（PartitionedRegisterFile）
√核心思想：
√将一个大的单体寄存器文件划分为多个独立的子
模块（Partition/Bank），每个子模块包含一部
分寄存器，并拥有独立的读写端口。
√例如，一个64端口的单体RF可划分为8个8端口的
分区，每个分区仅处理部分线程/指令的访问请求。
````

## slide_1315

PDF 第 658 页上半页 · `resources/lecture/slides/slide_1315.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
V分区寄存器文件（PartitionedRegisterFile）和先导寄存器文件
(Pilot Register File)
√分区寄存器文件（Partitioned Register File）
V技术优势：
√功耗显著降低：每个分区的端口数减少，电容负载降低，动态
功耗下降；同时，闲置分区可独立断电，进一步降低静态泄漏
功耗。
√面积大幅优化：多端口RF的面积随端口数呈超线性增长，分区
后每个分区的端口数少，总面积可显著降低。
√延迟更可控：分区后的布线更短，单分区内的访问延迟降低；
跨分区访问虽需额外周期，但可通过指令调度隐藏延迟。
√扩展性提升：新增发射宽度时，只需增加分区数量而非单个分
区的端口数，架构更易扩展。
````

## slide_1316

PDF 第 658 页下半页 · `resources/lecture/slides/slide_1316.png`

````text
Research Directions on Register File Architecture
Partitioned Register File
√分区寄存器文件（PartitionedRegisterFile）和先导寄存器文件（Pilot
Register File)
√分区寄存器文件（PartitionedRegisterFile）
√关键挑战：
√跨分区访问延迟：若指令的操作数分布在不同分区，需额外周期跨区
获取，依赖调度器优化指令发射顺序以减少跨区冲突。
√冲突仲裁复杂度：多分区并发访问时，需硬件仲裁机制管理冲突，增
加了设计复杂度。
√寄存器分配策略：编译器或硬件需智能分配寄存器到不同分区，以平
衡负载、减少跨区访问。
√结论：
√分区寄存器文件是解决传统RF多端口瓶颈的核心架构方向，而NTV
SRAM为其提供了低功耗的底层存储技术。分区寄存器文件和NTV
SRAM的结合可在寄存器文件中实现功耗与性能的深度平衡，尤其在
GPU等高能效需求场景中具有重要的应用潜力。
````

## slide_1317

PDF 第 659 页上半页 · `resources/lecture/slides/slide_1317.png`

````text
讲授内容：The SIMTCore（二）
>Research Directions on Branch Divergence
>Warp Compaction
>Intra-Warp Divergent Path Management
>Adding MIMD Capability
> Complexity-Effective Divergence Management
>Research Directions on Scalarization and Affine Execution
>Detection of Uniform orAffineVariables
> Exploiting Uniform or Affine Variables in GPU
>Research Directions on Register File Architecture
>Hierarchical Register File
> Drowsy State Register File
>Register File Virtualization
>Partitioned Register File
>RegLess
````

## slide_1318

PDF 第 659 页下半页 · `resources/lecture/slides/slide_1318.png`

````text
Research Directions on Register File Architecture
RegLess
V2017年，Kloosterman等
V痛点：直接指向了传统GPU寄存器文件的低效性
√静态分配的端：传统GPU为了支持线程的快速上下文切
换，会给每个线程块（ThreadBlock）静态分配一整组寄存
器，并且在整个线程块的生命周期内都持有这些寄存器。
√闲置浪费严重：但线程块中的线程并不是时刻都在使用所有
分配到的寄存器，大部分寄存器在多数时间里都是闲置的，
这就造成了巨大的空间浪费和能耗浪费。
VSRAM的高成本：寄存器文件使用的是高速SRAM，面积
和功耗都非常高。维持一个“大而全”但利用率极低的静态
寄存器文件，是GPU能效的主要瓶颈之一。
````

## slide_1319

PDF 第 660 页上半页 · `resources/lecture/slides/slide_1319.png`

````text
Research Directions on Register File Architecture
RegLess
V2017年，Kloosterman等
V关键意义：传统静态大寄存器文件的设计是
不合理的
√如果大部分寄存器在大部分时间里都没有被
访问，那么完全不需要一直把所有寄存器都
保存在昂贵的SRAM中。
````

## slide_1320

PDF 第 660 页下半页 · `resources/lecture/slides/slide_1320.png`

````text
Research Directions on Register File Architecture
RegLess
√最终目标：消除传统的大容量寄存器文件。用一个更小、
更高效的操作数暂存缓冲（Operand StagingBuffer,
OSB）来替代。
√技术原理：编译器分析→动态按需加载→用完释放
√编译器注解：编译器会分析GPU程序的数据流图，
将其划分为多个计算区域，并为每个区域标注操作数
的生命周期（即哪些操作数在什么时候会被用到）。
这些注解相当于给硬件提供了预告。
````

## slide_1321

PDF 第 661 页上半页 · `resources/lecture/slides/slide_1321.png`

````text
Research Directions on Register File Architecture
RegLess
V硬件动态调度：
√硬件根据编译器的注解，在运行时提前将即将用到的
操作数加载到小容量的OSB中，而不是像传统RF那
样一次性存储所有线程的所有寄存器。
/当一个计算区域执行完毕，硬件就会释放OSB中对
应的空间，为下一个区域的操作数腾出位置。
````

## slide_1322

PDF 第 661 页下半页 · `resources/lecture/slides/slide_1322.png`

````text
Research Directions on Register File Architecture
RegLess
√收益：
√尺寸大幅缩小：OSB的大小仅为传统RF的小部分。
√能耗显著降低
√性能零损失：通过“Just-in-Time”的精准加载，操作数总能
在需要时准备就绪，因此不会带来任何性能开销。
√总结：
VRegLess代表了GPU寄存器架构的一个重要研究方向：从
静态大存储转向动态按需存储；通过软硬件协同的方式，
在不牺牲性能的前提下，大幅提升了GPU的能效。
````

## slide_1323

PDF 第 662 页上半页 · `resources/lecture/slides/slide_1323.png`

````text
DOAODS
````
