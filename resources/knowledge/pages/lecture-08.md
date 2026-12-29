# 第八、九课 · GPU架构简介（二）

[章节索引](../README.md#章节索引) · [主题导航](../../study/extracted_usage.md)

以下是讲义的逐页 OCR 记录。代码和公式可能存在识别偏差。原图路径以仓库根目录为起点，准备方法见[原件说明](../README.md#讲义原件)。

## slide_0786

PDF 第 393 页下半页 · `resources/lecture/slides/slide_0786.png`

````text
中国科学院大学计算机学院专业选修课
GPU架构与编程
第八、九课：GPU架构简介（二）
赵地
中科院计算所
2026年秋季学期
````

## slide_0787

PDF 第 394 页上半页 · `resources/lecture/slides/slide_0787.png`

````text
讲授内容：TheSIMTCore
>One-Loop Approximation
>Two-Loop Approximation
>Introduction
>Scoreboard
>SIMT Stack: SIMT
Execution Mask
>Three-Loop Approximation
>SIMT Deadlock and
Stackless SIMT
>Operand Collector
Architectures
>Instruction Replay:
>Warp Scheduling
Handling Structural
Hazards
````

## slide_0788

PDF 第 394 页下半页 · `resources/lecture/slides/slide_0788.png`

````text
单指令顺序核CPU流水线
2)
3)
5)
数据
背景
流线
EX
MEM
WB
核心
线据
顺序
````

## slide_0789

PDF 第 395 页上半页 · `resources/lecture/slides/slide_0789.png`

````text
One-Loop Approximation: Introduction
V指令获取：warp的“程序计数器”会访问指令存储器，找
到该warp接下来要执行的指令。
V指令解码与操作数读取：获取指令后，先对指令进行解码，
V并行处理：确定SIMT执行掩码确定，在读取源操作数的
同时，会同步确定SIMT的执行掩码值；这个掩码用于控制
warp中哪些线程实际执行当前指令。
````

## slide_0790

PDF 第 395 页下半页 · `resources/lecture/slides/slide_0790.png`

````text
One-Loop Approximation: Introduction
V执行方式：当“执行掩码”和“源寄存器”都准备
就绪后，指令会以“单指令多数据（SIMID）”的方
式推进执行。
V线程的执行条件：每个线程会在与“通道（lane）
关联的功能单元（硬件运算模块）上运行，但只有
于有效状态）时，该线程才会实际执行当前指令。
 , Wilson Wai Lun Fung , T
````

## slide_0791

PDF 第 396 页上半页 · `resources/lecture/slides/slide_0791.png`

````text
One-Loop Approximation: Introduction
√功能单元的异构性
√与现代CPU架构类似，GPU的功能单元通常是“异构”：即每个功能单元仅
支持特定子集的指令，而非通用所有指令。这种设计的目的是让不同类型的运
算（如计算、存储、特殊数学运算）匹配专用硬件单元，提升执行效率。
VNVIDIAGPU的功能单元：
√特殊功能单元（SFU）：处理三角函数、对数等特殊数学运算；
√加载／存储单元：负责内存数据的读写操作；
√浮点功能单元：执行浮点运算；
√整数功能单元：处理整数运算；
V张量核心（TensorCore）：自Volta架构起引l入，专门加速矩阵运算，支撑深
度学习等场景的高效计算。
````

## slide_0792

PDF 第 396 页下半页 · `resources/lecture/slides/slide_0792.png`

````text
One-Loop Approximation: Control Flow
√控制流图（CFG）的构建基础
√基本块（Basicblock）：“连续指令的最大序列”，需满足两个控制流约束：
√控制流只能从块的第一个指令进入（不能跳转到块的中间位置）；
√控制流只能从块的最后一个指令退出。
√（注：“三地址指令”是编译器常用的中间代码形式，每条指令通常包含一
个操作、两个操作数和一个结果）
VLeader：基本块的起始指令。在给定完整指令序列的前提下，先找到所有基本
块的起始指令（即Leader），包含三类：
√整个指令序列的第一个指令；
√任何条件／无条件跳转指令的目标指令；
√紧跟在条件/无条件跳转指令之后的指令。
````

## slide_0793

PDF 第 397 页上半页 · `resources/lecture/slides/slide_0793.png` · [查看配图](../../study/figures/slide_0793.png)

````text
One-Loop Approximation: Control Flow
√基本块的划分规则：在确定所有“Leader（基本块起始指令）”后，每个
Leader对应的基本块包含：
√该Leader 自身；
Firstinstruction
√从该Leader开始，到下一个Leader之前（但不包含下一个Leader）的
2.
j=1
Targetof11
3.
t1=10*j
Targetof9
所有指令。
4.t2=t1+j
5.
t3=8*t2
√示例解析：左侧展示了一段指令序列，结合Leader标注与功能说明：
6.t4=t3-88
7.a[t4]=0.0
√Leader标注：指令1（第一个指令）、2（指令11的跳转目标）、3（指
8.j=j+1
令9的跳转目标）、10（紧跟指令9之后）、12（紧跟指令11之后）、
9.if(j<=10）goto（3）
10.i=i+1
Follows9
13（指令17的跳转目标）均为Leader。
11.if（i<=10）goto(2）
12.i=1
Follows11
√示例功能：这段指令实现两个逻辑：
13.t5=i-1
Targetof17
14.t6=88*t5
√将数组a[i]j]（满足1≤ij≤10）的元素设为0.0（对应指令1-11）；
15.a[t6]=1.0
16.i=i+1
√将数组a[]i]（满足1≤i≤10）的元素设为1.0（对应指令12-17）。
17.if（i<=10）goto（13)
√数组访问说明：指令7、15的数组访问，是按“行主序、元素占8字节、
数组索引从1开始”的规则计算偏移量的。
````

## slide_0794

PDF 第 397 页下半页 · `resources/lecture/slides/slide_0794.png` · [查看配图](../../study/figures/slide_0794.png)

````text
One-Loop Approximation: Control Flow
ENTRY
B1
i=1
B5
i=1
B2
j=1
t5=i-1
t6=88*t5
B6
a[t6]= 1.0
t1=10*1
i=i+ 1
t2=t1+j
if(i<=10)gotoB6
t3=8*t2
B3
t4=t3-88
a[t4]= 0.0
EXIT
j=j+1
if(j<=10)goto B3
Artificial ENTRYand EXITnodesareoften
addedforconvenience.
i=i+1
B4
if(i<=10)goto B2
There is an edge from B,to Bqif it is possible
forthefirstinstruction ofBtobe executed
immediatelyafterthelastinstructionofB,
This is conservative:e.g.,if (3.14>2.78)still
generatestwoedges.
````

## slide_0795

PDF 第 398 页上半页 · `resources/lecture/slides/slide_0795.png`

````text
One-Loop Approximation: Control Flow
/CFG的结构组成
√节点：以之前划分的基本块（如B1-B6）作为CFG的节点，同时补充了
人工的ENTRY（入口）和EXIT（出口）节点；这是为了统一表示程序的
开始与结束，提升CFG的规范性。
√控制流边：通过有向边连接不同基本块，体现指令执行的跳转关系（例
如B3执行后，会跳回B3或进入B4；B6执行后会跳回B6或进入EXIT）。
CFG中“边”的定义规则
√若基本块Bp的最后一条指令执行后，基本块Bg的第一条指令能立即执行，
则在Bp与Bq之间建立一条边。
√该规则是“保守性”的：即使是恒成立／恒不成立的条件判断（比如f
(3.14>2.78)），也会生成两条边（对应条件成立、不成立的分支），以
覆盖所有理论上的执行路径。
````

## slide_0796

PDF 第 398 页下半页 · `resources/lecture/slides/slide_0796.png`

````text
One-Loop Approximation: Control Flow
VCFG的图数据结构选择
√由于CFG属于稀疏图（边的数量相对较少），通常采用邻接表来表示；
√边数的上限为“节点数的2倍”（因为每个基本块最多对应条件分支的2
条出边），这也符合稀疏图的特征。
VCFG的节点与边的管理规则
√节点与边的层级：CFG的节点是“基本块”，边连接的是基本块（而非单
个指令）；
√节点内部的指令存储：每个基本块节点内部，需用额外数据结构（如
“指令链表"）管理块内的指令序列；
应的块）”和“前驱列表（入边对应的块）”，便于快速查询控制流的上
下游关系。
````

## slide_0797

PDF 第 399 页上半页 · `resources/lecture/slides/slide_0797.png`

````text
One-Loop Approximation: Control Flow
√支配节点（DominatingNode）的定义
√CFG中的节点d支配节点n（记为ddomn），当且仅当“从ENTRY节点到n的所有路
径，都必须经过d”。相关特性：
√隐含假设：每个节点都能从ENTRY到达（无死代码）；
√支配关系是自反的：任何节点d都支配自身（d dom d）。
/直接支配节点（ImmediateDominator）
√定义：节点m是n的直接支配节点，需满足3个条件：
√ m≠n;
V m dom n;
√对于任意支配n且不等于n的节点d，d都支配m。（即：直接支配节点是“离n最近
的、非自身的支配节点")
√直接支配节点的唯一性
√每个节点都有唯一的直接支配节点，仅ENTRY节点例外；ENTRY节点仅被自身
支配，无其他直接支配节点。
````

## slide_0798

PDF 第 399 页下半页 · `resources/lecture/slides/slide_0798.png`

````text
One-Loop Approximation: Control Flow
√示例CFG：
ENTRY
√无EXIT节点；
√节点4、8的出边数量超过2条（通常CFG节点出边最多2条，对应条
件分支的“是／否”路径）。
√支配关系（dom）说明
√各节点的支配范围：
√ENTRY支配所有节点n；
3
√节点1支配除ENTRY外的所有节点n；
√节点2不支配任何其他节点；
√节点3支配节点3、4、5、6、7、8、9、10；
√节点4支配节点4、5、6、7、8、9、10；
√节点5、6、9、10不支配任何其他节点；
√节点7支配节点7、8、9、10；
√节点8支配节点8、9、10。
7
直接支配节点对应关系
√每个节点的唯一直接支配节点：
8
√节点1→ENTRY，节点2→节点1，节点3→节点1，节点4→节点
3，节点5→节点4，节点6→节点4，节点7→节点4，节点8→节
9
10
点7，节点9→节点8，节点10→节点8
````

## slide_0799

PDF 第 400 页上半页 · `resources/lecture/slides/slide_0799.png`

````text
One-Loop Approximation: Control Flow
支配关系的核心特性总结：
√支配者在无环路径中的出现规律
V对于从ENTRY到节点n的任意无环路径，n的所有支配者都会出现在
这条路径上，且在所有这类路径中，支配者的出现顺序完全一致。
√支配关系的传递性
√支配关系是传递关系：若节点a支配b，且b支配c，则a必然支配c。
√支配关系的反对称性与偏序属性
√支配关系是反对称关系：若a支配b且b支配a，则a与b是同一个节点。
结合支配关系的“自反性”（节点支配自身），支配关系满足“自反、
反对称、传递”三大性质，因此是一种偏序关系。
/同一节点支配者的互斥性
√若a和b都是某节点n的支配者，则a与b之间必然存在支配关系：要么
a支配b，要么b支配a。
````

## slide_0800

PDF 第 400 页下半页 · `resources/lecture/slides/slide_0800.png` · [查看配图](../../study/figures/slide_0800.png)

````text
One-Loop Approximation: Control Flow
ENTRY
√支配树（DominatorTree）的结构规则
√支配树中，节点n的父节点就是它的直接支配节点，树
的根节点为ENTRY（对应之前示例的节点关系：如节
1
点1的父节点是ENTRY，节点2/3的父节点是1，节点
4的父节点是3等）。
3
√支配树的核心特性
√从任意节点n到根节点（ENTRY）的路径，包含且仅包
含n的所有支配者：这让支配关系可以通过树的路径直
4
观体现。
√支配树的构造算法
√经典算法：由T.Lengauer 和R.E.Tarjan 于1979 年提
5
6
7
出，发 表于《ACM Transactions on Programming
Languages and Systems》。
8
√其他算法：例如K.D.Cooper等人2001年提出的“简
单快速支配算法”，发表于《Software－Practice and
Experience》。
9
10
````

## slide_0801

PDF 第 401 页上半页 · `resources/lecture/slides/slide_0801.png`

````text
One-Loop Approximation: Control Flow
（后支配（Post-Dominance）的定义
√CFG中的节点d后支配节点n（记为dpdpmn），当且仅当“从n到EXIT的所有路径，都必须
经过d”。相关特性：
√隐含假设：每个节点都能到达EXIT；
√后支配关系是自反的：任意节点d都后支配自身（dpdpmd）。
√直接后支配（Immediatepost-dominators）的定义
√节点m是n的直接后支配节点，需满足：
√m≠n;
√m后支配n；
√对于任意后支配n且不等于n的节点d，d都后支配m。
√每个节点都有唯一的直接后支配节点。
/后支配与支配的关系
√CFG上的后支配关系，等价于反转CFG（所有边反向）”上的支配关系：即把控制流图的边
方向颠倒后，后支配就对应原CFG的支配。
/后支配树的结构规则：
√节点n的父节点是它的直接后支配节点；
√树的根节点是EXIT（对应支配树的根是ENTRY）。
````

## slide_0802

PDF 第 401 页下半页 · `resources/lecture/slides/slide_0802.png` · [查看配图](../../study/figures/slide_0802.png)

````text
One-Loop Approximation: Control Flow
√左侧：控制流图（CFG)
√矩形代表基本块（编号1-10），箭头是控制流的转移方向：
ENTRY
√入口是ENTRY，指向基本块1；
√块1的控制流分向块2、块3；
√块2→块3；块3→块4;
√块4分向块5、块6；块5、6→块7；
√块7→块8；块8分向块9、10；
√块9回跳至块1（形成循环）；块10→EXIT（出口）；
√还有其他回边（如块3、4、7、8的跳转），体现循环结构。
√右侧：后支配（Post-dominance）分析
则A后支配B。
√各节点的后支配集：比如“3pdomENTRY，1,2,3,9”，表示节点3后支配
ENTRY、1、2、3、9（这些节点的所有路径都经过3）；最终EXIT后支配
所有节点（所有路径的终点都是EXIT）。
8
√直接后支配（Immediatepost-dominators）：是后支配集中最接近该节点的节
点（相当于“直接后支配者"），比如：ENTRY的直接后支配是1；1的直接后
10
EXIT支配是3；9的直接后支配是1（因为9的路径会回到1）；10的直接后支配
是EXIT。
````

## slide_0803

PDF 第 402 页上半页 · `resources/lecture/slides/slide_0803.png` · [查看配图](../../study/figures/slide_0803.png)

````text
One-Loop Approximation: Control Flow
√后支配树（Post-DominatorTree）的结构与含义
EXIT
√后支配树的根节点是EXIT（因为EXIT后支配所有节点），
父子节点对应“直接后支配”关系（子节点的直接后支配者
是父节点）：
10
√10的父节点是EXIT（10的直接后支配是EXIT）；
√8的父节点是10（8的直接后支配是10）；
8
√7的父节点是8（7的直接后支配是8）；
√4、5、6的父节点是7（这三个的直接后支配是7）；
7
√3的父节点是4（3的直接后支配是4）；
√1、2的父节点是3（1、2的直接后支配是3）；
√ENTRY、9的父节点是1（ENTRY、9的直接后支配是
4
5
6
1）。
（后支配树的核心作用：“从节点n到根（EXIT）的路径，包含且
3
仅包含n的所有后支配者”。例如，节点ENTRY的路径是
ENTRY→1→3→4→7→8→10→EXIT，这正好是ENTRY的后支
1
配集（和之前控制流图的后支配分析结果一致）。
（后支配树的构建方法：复用支配树的构建算法，只需把原控制流
ENTRY
9
的边“反向”即可。
````

## slide_0804

PDF 第 402 页下半页 · `resources/lecture/slides/slide_0804.png`

````text
讲授内容：TheSIMTCore
>One-Loop Approximation
>Two-Loop Approximation
>Introduction
>Scoreboard
>SIMT Stack: SIMT
Execution Mask
>Three-Loop Approximation
>SIMT Deadlock and
Stackless SIMT
>Operand Collector
Architectures
>Instruction Replay:
>Warp Scheduling
Handling Structural
Hazards
````

## slide_0805

PDF 第 403 页上半页 · `resources/lecture/slides/slide_0805.png`

````text
SIMT Execution Mask
VSIMTStack的核心价值：
√能高效处理“线程独立执行”时的两个关键问题：
√问题1、嵌套控制流指控制流的分支之间存在依赖关系
（一个分支的执行由另一个分支决定），SIMTStack可应
对这种复杂的控制流逻辑。
√问题 2、当warp里的所有线程都不执行某条控制流路径时
SIMTStack会直接跳过该路径的计算。
√实际优势：对于复杂控制流场景，能大幅节省计算资源。
````

## slide_0806

PDF 第 403 页下半页 · `resources/lecture/slides/slide_0806.png` · [查看配图](../../study/figures/slide_0806.png)

````text
SIMT Execution Mask
VCUDA C code that contains two branches nested within a
do-while loop:
do{
tl=tid*N;
//A
t2=t1+i;
t3=datal[t2];
t4=0;
if（t3!=t4）{
t5=data2[t2];//B
if（t5!=t4）{
x+=1;
//c|
10
}else{
11
[y+=2;
//D
12
[}
13
}else{
14
z+=3;
//F
15
16
i++;
//G
17
}while（i<N）;
````

## slide_0807

PDF 第 404 页上半页 · `resources/lecture/slides/slide_0807.png`

````text
SIMT Execution Mask
VPTX assembly code for illustrating SlMT stack operation:
代码操作
逻辑说明
A
mul.lo.u32 t1,tid,N<br> add.u32 t2,t1,i<br>
计算内存地址：t1=线程ID×N→t2=t1+i（i是循环变量），再从全局内存加载
ld.global.u32 t3, [t2]
t3=[t2]
mov.u32 t4,0 <br> setp.eq.u32 p1, t3,t4
初始化t4=0，设置谓词p1：若t3==0，p1=真；否则p1=假
@p1 bra F
执行掩码控制分支：p1为真的线程跳转到F；p1为假的线程继续执行B
B
ld.global.u32 t5,[t2] <br> setp.eq.u32 p2,t5, t4
再加载内存t5=[t2]，设置谓词p2：若t5==0，p2=真
@p2 bra D
掩码分支：p2为真的线程跳转到D；p2为假的线程执行C
C
add.u32 x, x, 1 <br> bra E
x自增1，然后跳转到E
D
add.u32 y, y, 2
y自增2（跳转到此处的线程执行）
E
bra G
跳转到G，收敛分支
F
add.u32 z,z,3
z自增3（跳转到此处的线程执行)
G
add.u32 i, i, 1 <br> setp.le.u32 p3, i, N
i自增1，设置谓词p3：若iN，p3=真
@p3 bra A
掩码循环：p3为真的线程跳回A继续循环；p3为假的线程退出
````

## slide_0808

PDF 第 404 页下半页 · `resources/lecture/slides/slide_0808.png` · [查看配图](../../study/figures/slide_0808.png)

````text
SIMT Execution Mask
/Example of SIMT stack
Ret./Reconv.PC
NextPC
ActiveMask
G
1111
A/1111
G
F
0001
operation
(based
on
TOS-
G
B
1110
B/1110
(c)Initial State
Ret./Reconv.PC
NextPC
ActiveMask
Figure 5 from Fung et al.
C/1000
D/0110
F/0001
G
G
F
1111
0001
G
E
1110
(i)
D
0110
[2007]), illustrates how
E/1110
TOS
1000
(ii)
(d)After DivergentBranch
G/1111
Ret./Reconv.PC
NextPC
ActiveMask
this code interacts with
G
1111
(a)Example Program
G
F
0001
TOS-
G
E
1110
(e)After Reconvergence
the
SIMT
stack
A
B
C
D
E
F
G
A
assuming
a
GPU
that
Time
has
four
threads
per
(b)Re-convergence at Immediate Post-Dominator of B
warp.
````

## slide_0809

PDF 第 405 页上半页 · `resources/lecture/slides/slide_0809.png`

````text
SIMT Execution Mask
/“线程重汇聚”的规则：
V重汇聚点（reconvergencepoint）：程序里的一个位
置：当warp里的线程因分支（比如if-else）出现执行
路径发散时，能在这里被强制回到锁步（lock-step）
执行（即所有线程同步执行同一条指令）。
/重汇聚点的选择原则：通常优先选最近的重汇聚点
（这样能让线程尽早恢复同步，减少执行效率损耗）。
````

## slide_0810

PDF 第 405 页下半页 · `resources/lecture/slides/slide_0810.png`

````text
SIMT Execution Mask
√“线程重汇聚”的规则：
V重汇聚点的确定方式：在编译阶段就能确定；导致线
程分支发散的那个分支的直接后支配点（immediate
post-dominator），就是线程能再次锁步执行的“最早
位置”。
√GPU处理warp内部分支发散”的机制：通过“重汇聚
点（通常是分支的直接后支配点）”让发散的线程重
新同步，保证SIMT的执行效率。
````

## slide_0811

PDF 第 406 页上半页 · `resources/lecture/slides/slide_0811.png`

````text
讲授内容：TheSIMTCore
>One-Loop Approximation
>Two-Loop Approximation
>Introduction
>Scoreboard
>SIMT Stack: SIMT
Execution Mask
>Three-Loop Approximation
>SIMT Deadlock and
Stackless SIMT
>Operand Collector
Architectures
>Instruction Replay:
>Warp Scheduling
Handling Structural
Hazards
````

## slide_0812

PDF 第 406 页下半页 · `resources/lecture/slides/slide_0812.png`

````text
SIMT Deadlock and Stackless SIMT Architectures:
SIMT deadlock example
A
Synchronization
Thread
A:*mutex=0
Threads
B:while(!atomicCAS（mutex，0,l));
B
diverged to C
diverged to B
C:// criticalsection
(blocked)
atomicExch(mutex，θ）;
Reconvergence
VSIMT deadlock example (based on Figure 1 from
ElTantawy and Aamodt [2016]).
````

## slide_0813

PDF 第 407 页上半页 · `resources/lecture/slides/slide_0813.png`

````text
SIMT Deadlock and Stackless SIMT Architectures:
SIMT deadlock example
V互斥锁（mutex）的初始化（LineA)
√将共享变量mutex初始化为0，以此标识“锁处于空闲状态”，
可供线程尝试获取。
VatomicCAS操作（LineB)
√warp中的每个线程，都会对mutex所在的内存地址执行
atomicCAS（比较并交换）操作；
V这是一种原子操作：能保证多线程环境下，对共享变量的读
写不会被其他线程打断，避免数据竞争。
````

## slide_0814

PDF 第 407 页下半页 · `resources/lecture/slides/slide_0814.png`

````text
SIMT Deadlock and Stackless SIMT Architectures:
SIMT deadlock example
/atomicCAS的编译映射
VatomicCAS是编译器内建函数，最终会被翻译为GPU汇编
指令（PTX）中的atom.global.cas指令，由GPU硬件直接
支持。
VSIMT死锁场景：线程通过atomicCAS竞争互斥锁，但由于
SIMT的“warp锁步执行”特性，若多个线程同时抢锁，可能
导致warp内部分线程持续等待（无法推进执行），最终引发死
锁。
````

## slide_0815

PDF 第 408 页上半页 · `resources/lecture/slides/slide_0815.png`

````text
SIMT Deadlock and Stackless SIMT Architectures:
SIMT deadlock example
VatomicCAS的逻辑执行步骤，atomicCAS是一个原子操作（不可被中
断），其逻辑流程为：
√首先读取共享变量mutex（互斥锁）的当前内容；
/比较后的更新逻辑，atomicCAS的第三个输入参数是1，对应互斥锁的
“占用态”：
√若mutex当前值等于第二个输入（即o，代表锁处于空闲态），则将
mutex的值更新为第三个输入（即1，代表锁被占用）。
````

## slide_0816

PDF 第 408 页下半页 · `resources/lecture/slides/slide_0816.png`

````text
SIMT Deadlock and Stackless SIMT Architectures:
SIMT deadlock example
VatomicCAS的返回值规则：atomicCAS的返回结果是
mutex的原始值（即操作执行前mutex的状态）：
V若返回值为0：说明操作前锁是空闲态，当前线程
成功将锁设为占用态（加锁成功）；
V若返回值为1：说明操作前锁已被占用，当前线程
加锁失败（需进入自旋等待）。
````

## slide_0817

PDF 第 409 页上半页 · `resources/lecture/slides/slide_0817.png`

````text
SIMT Deadlock and Stackless SIMT Architectures:
SIMT deadlock example
V该操作与SIMT死锁的关联，在GPU的SIMT架构中，
warp内的32个线程会锁步执行atomicCAS：
√只有1个线程能成功获取锁（返回0），其余线程会
返回1并进入自旋循环；
√由于SIMT的“锁步执行”特性，整个warp会同步执
行自旋逻辑，持续占用计算资源且无法推进，最终可
能引发死锁。
````

## slide_0818

PDF 第 409 页下半页 · `resources/lecture/slides/slide_0818.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
/基于无栈收敛屏障
BarrierParticipationMask
(stack-less convergence
425
BarrierState
barrier)
的SIMTwarp的
430
分支发散处理机制
Thread State
ThreadState
440-0
440-31
V核心思想：用“warp收敛
ThreadrPC
Thread rPC
445-0
445-31
屏障”替代传统栈结构来
Thread
Thread
Active
Active
460-0
460-31
管理分支发散后的线程同
Figure 3.6
步。
````

## slide_0819

PDF 第 410 页上半页 · `resources/lecture/slides/slide_0819.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
V字段的存储与使用者
√这些字段（BPM、屏障状态、线程上下文信息、等）存储在寄存器
中，由GPU硬件warp调度器直接使用。
VBPM的作用
√每个屏障参与掩码（BarrierParticipation Mask，BPM）的核心功
能是：跟踪当前warp中，哪些线程需要参与某个特定的收敛屏障
（即哪些线程因分支发散，需要在该屏障处同步重汇聚）。
Vwarp的多掩码设计
√一个warp可能对应多个BPM。
````

## slide_0820

PDF 第 410 页下半页 · `resources/lecture/slides/slide_0820.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
/收敛屏障的常规工作场景：在常见情况下，被同一个屏
障参与掩码（BPM）跟踪的线程，会在分支发散之后互
相等待，直到所有线程都到达程序中的某个“公共点”
（即重汇聚点），最终实现线程的重新同步执行（重汇
聚)。
/屏障状态字段的核心功能：为了支撑“线程互相等待、
同步重汇聚”的过程，屏障状态（BarrierState）字段
会用来跟踪哪些线程已经到达了当前的收敛屏障。
````

## slide_0821

PDF 第 411 页上半页 · `resources/lecture/slides/slide_0821.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
id=warpID
//BBABasicBlock"A"
if（id%2==0){
//BBB
}else{
//BBC
if（id==1）{
//BBD
Jelse{
10
//BBE
11
}
12
//
BBF
13
14
//
BBG
Figure 3.7
VNested control flow example (based on Figure 6(a) from
ElTantaway et al. [2014]).
````

## slide_0822

PDF 第 411 页下半页 · `resources/lecture/slides/slide_0822.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
510
ADD BO，LABELO
@POBRA
LAB_ELSE
512
/基于收敛屏障
IF_OUTER
ADD B1，LABEL1
@!P2BRA LAB_ELSE1
511
LAB_ELSE1://0uterelse
MOV R6,R1
//Fall-throughtoLABELo
convergence
514
515
LAB_ELSEl://Innerelse
//InnerIF
MOVR6,R0
//Instructions
//Instructions
BRA Label1
//Fall-through toLABEL1
barrier）的分支
516
LABl://Innerif/elsejoin
WAIT B1
BRA LABELO
发散处理机制
518
LAB1://0uterif/elsejoin
WAITB0;
MULR7,R6，R6
Figure 3.8
````

## slide_0823

PDF 第 412 页上半页 · `resources/lecture/slides/slide_0823.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VSIMT收敛屏障中屏障参与掩码（BPM）的格式、含义
VBPM的位数
√warp默认包含32个线程，因此BPM的宽度为32位，
与warp的线程数一一对应，保证每个线程都有专属的标
识位。
VBPM的位含义
√掩码的每一位对应warp中的一个线程：若某一位被置
为“1”，则表示该位对应的线程需要参与当前收敛屏障
的同步重汇聚。
````

## slide_0824

PDF 第 412 页下半页 · `resources/lecture/slides/slide_0824.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
/线程发散的触发条件
Vwarp内的线程会在执行分支指令时发生发散，需要收
敛屏障进行重汇聚管理。
````

## slide_0825

PDF 第 413 页上半页 · `resources/lecture/slides/slide_0825.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
/屏障参与掩码（BPM）的作用场景，以及嵌套控制流对多掩码的需求
VBPM的核心作用：BPM由warp调度器使用，用于让线程在特定的收
敛屏障位置暂停，这个位置通常是分支的“直接后支配点”（即之前
提到的重汇聚点），也可以是其他需要同步的位置，以此实现线程的
重汇聚。
√多掩码适配嵌套控制流：同一warp在同一时间可能需要多个BPM，
核心是为了支持嵌套控制流结构（例如，嵌套if语句），嵌套分支会
产生多层发散，每层发散都需要独立的BPM来跟踪对应线程，因此
单个warp需要同时维护多个掩码，实现分层的同步与重汇聚。
````

## slide_0826

PDF 第 413 页下半页 · `resources/lecture/slides/slide_0826.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VSIMT无栈架构中屏障相关寄存器的实现方式
√屏障参与掩码（BPM）的存储余问题
√由于BPM仅32位宽（对应32线程的warp），若采
用“每个线程都存储一份掩码”的方式（比如直接用
通用寄存器文件存储），会造成存储余（因为掩
码是warp级的全局信息，无需每个线程单独保存），
因此实际不会采用这种朴素的存储方式。
````

## slide_0827

PDF 第 414 页上半页 · `resources/lecture/slides/slide_0827.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VSIMT架构中控制流嵌套对BPM管理方式的影响
√控制流的嵌套特性：SIMT程序的控制流（如嵌套的条件分
支、循环等）可以达到任意深度，不存在层数限制。
√对BPM的需求：由于控制流嵌套深度无上限，单个warp需
要的BPM数量也会是任意的；每一层嵌套的分支都会对应一
个独立的掩码，以实现分层重汇聚。
√掩码的管理方式：硬件难以预分配“无限数量”的存储资源
来承载这些掩码，因此通过软件管理BPM成为更合理的选择，
能适配任意嵌套深度的控制流需求。
````

## slide_0828

PDF 第 414 页下半页 · `resources/lecture/slides/slide_0828.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
/SIMT收敛屏障参与掩码（Thebarrier participation mask，BPM）的
初始化，分支后线程发散的表现
VBPM的初始化指令：BPM的初始化，需通过一条特殊的“ADD”指
令来完成。
√ADD指令的作用逻辑：当warp执行该ADD指令时，当前处于活跃
状态的所有线程，其对应的位会被置位到该ADD指令所指定的BPM
中，这意味着这些活跃线程需要参与该收敛屏障的同步重汇聚。
V分支后的线程发散表现：执行分支指令后，部分线程会进入发散状
态；具体表现为不同线程下一条要执行的指令地址（即程序计数器
PC）出现差异，warp的执行路径从此分流。
````

## slide_0829

PDF 第 415 页上半页 · `resources/lecture/slides/slide_0829.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
/SIMTwarp发散后的调度处理逻辑
√线程发散后的调度操作
√当warp内线程因分支执行出现PC（程序计数器）不一致（发散）
时，调度器会：
√筛选出PC相同的线程子集；
V更新该子集线程对应的“ThreadActive”字段，激活这些线程，
使硬件能以锁步方式执行这部分PC一致的线程。
V学术界将这种“因分支发散而拆分出的、PC相同的线程子集”称为：
warp拆分（warp split）。
````

## slide_0830

PDF 第 415 页下半页 · `resources/lecture/slides/slide_0830.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
V基于收敛屏障的SIMT架构与传统栈式SIMT架构
的调度差异
V调度灵活性的对比：与传统基于栈的SIMT实现
不同，在基于收敛屏障的实现中，调度器可以自
由切换不同的发散线程组（即之前提到的“warp
split”），而栈式实现通常受栈的顺序限制，调
度灵活性较低。
````

## slide_0831

PDF 第 416 页上半页 · `resources/lecture/slides/slide_0831.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
V基于收敛屏障的SIMT架构与传统栈式SIMT架构的调度
差异
V基于收敛屏障的SIMT架构的核心优势：这种调度灵
活性，能让warp在“部分线程已获取锁、部分未获取
锁”的场景下，依然实现线程的向前推进（forward
progress），调度器可切换处理已获取锁的线程组，
避免因部分线程等待锁而导致整个warp停滞，从而缓
解SIMT架构中常见的锁竞争导致的执行阻塞问题。
````

## slide_0832

PDF 第 416 页下半页 · `resources/lecture/slides/slide_0832.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VSIMT收敛屏障机制中“WAIT指令”的功能、设计与执行效果
√WAIT指令的核心用途：当warp拆分（warp split），即分
支发散后形成的PC一致线程子集，到达收敛屏障时，通过
“WAIT”指令让该warp拆分暂停执行，进入同步等待状态。
VWAIT指令的操作数设计：根据NVIDIA的专利申请，
WAIT指令包含一个操作数，其作用是指定当前需要同步的
“收敛屏障标识”：以此明确该warp拆分对应的是哪一个收敛
屏障，避免与其他屏障混淆。
````

## slide_0833

PDF 第 417 页上半页 · `resources/lecture/slides/slide_0833.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VSIMT收敛屏障机制中“WAIT指令”的功能、设计与执行效
果
√WAIT指令的执行效果：执行WAIT指令后，会完成两个关
键操作
V将当前warp split中的线程，添加到对应收敛屏障的
BarrierState寄存器中（用于跟踪已到达该屏障的线程）
V将这些线程的状态修改为阻塞（blocked），直到该收敛
屏障的所有参与线程都到达后，才会解除阻塞并恢复执行。
````

## slide_0834

PDF 第 417 页下半页 · `resources/lecture/slides/slide_0834.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
X; Y;
if(threadIdx.x < 4){
A;
B;
}else{
diverge
X;
Y;
{
Z;
A;B;
Z;
>Time
Figure 3.9
/Example showing behavior of stack-based reconvergence (based
on Figure 20 from Nvidia [2017]).
````

## slide_0835

PDF 第 418 页上半页 · `resources/lecture/slides/slide_0835.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VSIMT栈的作用
√SIMT栈用于记录分支的重汇聚点、线程活跃掩码，实现
“先执行一个分支，再切换到另一个分支”的串行化执行，并
保证所有线程最终在重汇聚点同步。
V这个机制是早期GPU（如NVIDIAKepler/Pascal）处理分
支分歧的经典方式，但存在栈开销、嵌套分支深度限制等问
题（后续架构如Volta引入了独立线程调度来优化）。
````

## slide_0836

PDF 第 418 页下半页 · `resources/lecture/slides/slide_0836.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
X;
Y
Z;
if （threadIdx.x< 4）{
A;
B;
}else{
diverge
X;
sync
Y;
{
A;
B;
Z;
syncwarp()
Time
Figure 3.10
VExample showing behavior of Volta reconvergence (based
on Figure 23 from Nvidia [2017]).
````

## slide_0837

PDF 第 419 页上半页 · `resources/lecture/slides/slide_0837.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VNVIDIAVoIta架构下的SIMT分支重汇聚机制（对比之
前的栈式重汇聚）
V核心：基于独立线程调度（IndependentThread
Scheduling，ITS）的分支处理方式：
V在原if-else后增加了__syncwarpO：这是Volta引l
入的warp显式同步指令，用于强制warp内的线程同
步。
````

## slide_0838

PDF 第 419 页下半页 · `resources/lecture/slides/slide_0838.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VNVIDIAVoIta架构下的SIMT分支重汇聚机制（对比之前的栈式重汇
聚）
√执行逻辑（Volta重汇聚）
V分支分歧（diverge），遇到if-else分支时，Volta的线程不再依
赖“栈”来串行化分支，而是线程独立执行：
√走if分支（threadIdx.x<4）的线程，独立执行A;B;;
√走else分支的线程，独立执行X；Y；；
√（对比之前的栈式：栈式是先全线程执行完一个分支，再切换到
另一个分支；而Volta中不同分支的指令可以并行推进）。
````

## slide_0839

PDF 第 420 页上半页 · `resources/lecture/slides/slide_0839.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VNVIDIAVoIta架构下的SIMT分支重汇聚机制（对比之前的栈式重汇聚）
√执行逻辑（Volta重汇聚）
√同步与重汇聚：
√当线程执行到Z或__syncwarpO时，会触发显式同步（sync）：所
有线程需等待分支内的指令执行完毕，在同步点（Z/__syncwarpO）
重新对齐，之后再继续锁步执行后续逻辑。
V核心优势（Voltavs栈式重汇聚）
√摆脱了“栈记录重汇聚点”的限制，分支可以并行执行，减少了分
支串行化的性能开销；
√支持更灵活的同步（通过__syncwarp(显式控制），适配复杂分支、
嵌套分支的场景。
````

## slide_0840

PDF 第 420 页下半页 · `resources/lecture/slides/slide_0840.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
对比维度
栈式SIMT重汇聚（早期架构：
Volta重汇聚（独立线程调度）
Kepler/Pascal)
调度核心
warp锁步执行+SIMT栈串行化分支
独立线程调度（ITS）
分支执行模式
先全warp执行一个分支，再切换执行另
不同分支的线程独立并行推进
一个分支 (串行)
(并行)
同步方式
隐式同步（分支结束后自动在重汇聚点
隐式同步+显式同步
对齐)
(_syncwarpO指令）
依赖组件
需SIMT栈记录重汇聚点、线程活跃掩码无需SIMT栈，靠线程状态追踪
分支性能开销
分支串行化导致开销较高
分支并行执行，开销显著降低
嵌套分支支持受SIMIT栈深度限制，复杂嵌套易受限
无栈深度限制，支持灵活嵌套
````

## slide_0841

PDF 第 421 页上半页 · `resources/lecture/slides/slide_0841.png`

````text
Warp Scheduling
VExample showing
behavior
A
of  an
academic
 mechanism
0111
BlockO
1111
similar
to
convergence
1000
C
barrier
on
spin
lock code
unlock()
C
from
Figure 3.5
(based
on
B
Figure 6(a)
）from ElTantawy
and Aamodt [2016]).
Figure 3.11
````

## slide_0842

PDF 第 421 页下半页 · `resources/lecture/slides/slide_0842.png`

````text
Warp Scheduling
√基于收敛屏障（convergence
A
barrier）和自旋锁（spinlock）的
warp调度机制（Figure 6(a) from
0111
BlockO
1111
ElTantawy and Aamodt [2016]]
1000
C
√核心思想：warp被调度器多次调
unlockO
C
度（比如忙等时重试lock阶段）；
R
同时通过同步机制保证锁操作的
正确性；
Figure 3.11
````

## slide_0843

PDF 第 422 页上半页 · `resources/lecture/slides/slide_0843.png`

````text
Warp Scheduling
V核心概念
VWarp
√自旋锁（spinlock）：一种“忙等”锁机制（线程循
环检查锁是否可用，不挂起）。
/收敛屏障（convergencebarrier）：让warp内的线程
同步、收敛到同一执行路径的机制（避免线程分支导
致的效率损失）。
````

## slide_0844

PDF 第 422 页下半页 · `resources/lecture/slides/slide_0844.png`

````text
Warp Scheduling
V流程图
VA→B→C：warp的执行阶段
VB阶段：执行lock）（加锁），此时锁的状态标记为1111
（可理解为“全锁定”，对应warp内多个线程的锁状态）。
VC阶段：执行unlock(）（解锁），标记1代表解锁后的状
态；同时存在循环箭头（0111/1000），表示自旋锁的“忙
等”行为（若锁未获取成功，warp会重新调度到B阶段重
试1ock）。
````

## slide_0845

PDF 第 423 页上半页 · `resources/lecture/slides/slide_0845.png`

````text
Warp Scheduling
V调度时序图
√先调度包含「A→B→C」的warp（前几行）。
V步骤4：再次调度B阶段（对应自旋锁的“忙等
重试”，重新尝试加锁）。
V步骤5：调度C'阶段（解锁后的后续执行阶段）
````

## slide_0846

PDF 第 423 页下半页 · `resources/lecture/slides/slide_0846.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
√基于栈的重收敛的时序（Volta架构之前的GPU调度方式）：warp
内的线程分支后，会通过“栈”保存执行状态，等分支结束后统一
“重收敛”（恢复warp的同步执行）。
VNVIDIAVolta架构的“独立线程调度”（来自Volta白皮书）：
Volta让warp内的每个线程可独立调度，不再严格绑定成束的同步
收敛。
/两种调度方式的核心行为差异：Volta的调度会让“语句A、B”与
“语句X、Y"交错执行；基于栈的重收敛中，这些语句是按warp的
同步逻辑顺序执行的。
````

## slide_0847

PDF 第 424 页上半页 · `resources/lecture/slides/slide_0847.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
V无栈架构的作用
V无栈SIMT架构的执行逻辑：通过特定调度方式，执
行自旋锁代码，以此避免SIMT死锁。
V无栈架构不需要依赖“栈”保存warp的执行状态，因
此在处理自旋锁这类“忙等”代码时，能更灵活地调度
warp，规避线程同步导致的死锁风险。
````

## slide_0848

PDF 第 424 页下半页 · `resources/lecture/slides/slide_0848.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
V经过SMIIT调度机制的解释，各位同学理解了：
基于warp同步和SIMT栈的机制、Volta架构的
独立线程调度（ITS）机制
√请问：Volta架构的独立线程调度（ITS）机
制会不会造成传统的SIMTDeadlock问题呢？
````

## slide_0849

PDF 第 425 页上半页 · `resources/lecture/slides/slide_0849.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
V答案：Volta架构的独立线程调度（ITS）机制不会造成
传统的SIMTDeadlock问题，原因是：
V每个线程拥有独立的PC、寄存器和执行状态，可独立
调度（不再严格绑定warp的同步）；
用“汇合屏障（convergencebarriers）”替代了
SIMIT栈，允许线程在分支后灵活切换执行路径，打破
了之前导致死锁的调度约束。
````

## slide_0850

PDF 第 425 页下半页 · `resources/lecture/slides/slide_0850.png`

````text
讲授内容：TheSIMTCore
>One-Loop Approximation
>Two-Loop Approximation
>Introduction
>Scoreboard
>SIMT Stack: SIMT
Execution Mask
>Three-Loop Approximation
>SIMT Deadlock and
Stackless SIMT
>Operand Collector
Architectures
>Instruction Replay:
>Warp Scheduling
Handling Structural
Hazards
````

## slide_0851

PDF 第 426 页上半页 · `resources/lecture/slides/slide_0851.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
√流处理器上的warp：每个流处理器SM包含大量warp，
多个warp会在SM中等待分配资源。
√核心问题：warpscheduler如何为warp分配计算资源？
√讨论假设：
√每个warp被调度时，只发射一条指令；
√这条指令执行完成前，该warp不能发射下一条指令
````

## slide_0852

PDF 第 426 页下半页 · `resources/lecture/slides/slide_0852.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
V理想的内存系统下warp调度
V理想内存系统与延迟隐藏：假设内存系统是“理想的
（即内存请求的延迟固定、可预测），理论上可以通
过细粒度多线程来设计GPU核心
√让核心支持足够多的warp，当某个warp等待内存
请求完成时，立即调度另一个warp执行；
的计算上）。
````

## slide_0853

PDF 第 427 页上半页 · `resources/lecture/slides/slide_0853.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
√理想的内存系统下warp调度
V轮询调度的硬件优势：在这种理想场景下，用轮询
（roundrobin）顺序调度warp
√保证目标吞吐量（因为warp切换足够频繁，内存延
迟被有效隐藏）；
/简化调度逻辑（轮询是简单的循环调度方式），从
而减少芯片的硬件面积（不需要复杂的调度决策模
块）。
````

## slide_0854

PDF 第 427 页下半页 · `resources/lecture/slides/slide_0854.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
√轮询（roundrobin）warp调度
V轮询调度的定义：轮询调度会给warp设定固定的顺序
（比如按线程ID递增排序），调度器会严格按照这个
预设顺序来选择下一个要执行的warp。
V比如把warp按ID从1到N排好队，调度器会循环依次
选 1→2→...→N→1→2...的顺序分配资源。
````

## slide_0855

PDF 第 428 页上半页 · `resources/lecture/slides/slide_0855.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
√轮询（roundrobin）warp调度
V轮询调度的核心特性
/关键特点：能让每个已发射的指令都获得大致均
等的时间来完成执行。不会出现某个warp的指令
被长期搁置的情况，时间资源在各warp间的分配
相对公平。
````

## slide_0856

PDF 第 428 页下半页 · `resources/lecture/slides/slide_0856.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VGPU核心中warp数量与吞吐量的关联
V执行单元持续忙碌的条件：
V若“核心内的warp数量×每个warp的发射时间”超过了
内存延迟，核心的执行单元就会始终保持忙碌。
√原理：内存延迟是warp等待内存请求的时间；当warp
数量足够多，在一个warp等待内存的时段内，调度器能
依次发射足够多的其他warp，让执行单元不会出现空闲
````

## slide_0857

PDF 第 429 页上半页 · `resources/lecture/slides/slide_0857.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
VGPU核心中warp数量与吞吐量的关联
V执行单元持续忙碌的条件：
Vwarp数量对吞吐量的提升作用：将warp数量增加
到满足上述条件的临界点，理论上可以提升每个核
心的吞吐量；
√原因：执行单元被持续利用、无空闲时间，单位
时间内处理的任务/指令会更多。
````

## slide_0858

PDF 第 429 页下半页 · `resources/lecture/slides/slide_0858.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
√“增加GPU核心内warp数量”的权衡代价
√warp高效切换的前提：独立寄存器
V要实现每个周期都让不同warp发射指令，必须让每
个线程拥有独立的寄存器；
√这样warp切换时，不用在寄存器和内存之间拷贝/
恢复状态，能直接切换执行，保证调度效率。
````

## slide_0859

PDF 第 430 页上半页 · `resources/lecture/slides/slide_0859.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
√“增加GPU核心内warp数量”的权衡代价
√warp数量增加的面积代价
√增加每个核心的warp数量，会让芯片面积中寄存器文件
（存储寄存器的硬件模块）的占比上升，相对地，执行单
元（负责计算的硬件）的面积占比会减少。
√原因：每个线程都需要独立寄存器，warp越多→线程总
数越多一所需寄存器总量越大一寄存器文件的硬件面积就
得扩大。
````

## slide_0860

PDF 第 430 页下半页 · `resources/lecture/slides/slide_0860.png`

````text
SIMT Deadlock and Stackless SIMT Architectures
√“增加GPU核心内warp数量”的权衡代价
Vwarp数量与核心总数的冲突
√若芯片总面积固定，每个核心的warp数量增加（导致单
个核心面积变大），那么芯片上能容纳的核心总数会减少。
V总结：增加warp数量虽能提升单个核心的吞吐量，但会带
来寄存器面积占比升高、核心总数减少的代价，这是GPU硬
件设计中需要平衡的关键取舍。
````

## slide_0861

PDF 第 431 页上半页 · `resources/lecture/slides/slide_0861.png`

````text
讲授内容：TheSIMTCore
>One-Loop Approximation
>Two-Loop Approximation
>Introduction
>Scoreboard
>SIMT Stack: SIMT
Execution Mask
>Three-Loop Approximation
>SIMT Deadlock and
Stackless SIMT
>Operand Collector
Architectures
>Instruction Replay:
>Warp Scheduling
Handling Structural
Hazards
````

## slide_0862

PDF 第 431 页下半页 · `resources/lecture/slides/slide_0862.png`

````text
Two-Loop Approximation: Motivations
V双循环近似（Two-LoopApproximation）
√核心需求：减少warp数量的同时隐藏长延迟
√为了降低每个核心需要支持的warp数量（避免之前提到
的“warp过多导致寄存器面积占比过高”的问题），理想
的方式是：让同一个warp的后续指令，能在其早期指令还
未完成时就发射执行（即指令级并行）。
√不用依赖大量warp切换来填充延迟，少量warp也能隐藏
长执行延迟。
````

## slide_0863

PDF 第 432 页上半页 · `resources/lecture/slides/slide_0863.png`

````text
Two-Loop Approximation: Motivations
/双循环近似（Two-LoopApproximation）
√单循环微架构的局限：因为单循环微架构的调度逻辑只能获
取线程ID和下一条要发射的指令地址，缺少跟踪同一个
warp内未完成指令的能力，必须等一个warp的指令执行完
成后，才能调度它的下一条指令（或切换到其他warp），所
以“单循环微架构”做不到这种指令重叠执行；
√解决方案：突破单循环架构的调度限制，实现warp内的指
令重叠执行，从而减少核心所需的warp数量，同时高效隐藏
延迟。
````

## slide_0864

PDF 第 432 页下半页 · `resources/lecture/slides/slide_0864.png`

````text
Two-Loop Approximation: Motivations
/单循环微架构缺陷：缺乏指令依赖感知能力
/单循环微架构的调度逻辑，不仅只能获取线程
ID和下一条指令地址（上一张提到的局限），
单循环微架构无法判断“warp的下一条待发射指
令”，是否依赖于该warp中还未执行完成的早期指
````

## slide_0865

PDF 第 433 页上半页 · `resources/lecture/slides/slide_0865.png`

````text
Two-Loop Approximation: Motivations
√单循环微架构缺陷：缺乏指令依赖感知能力
/因为调度器不知道指令间的依赖关系，为了避免执行
错误（比如后续指令用到未完成指令的结果），调度
器必须等早期指令执行完毕后，才能发射该warp的下
一条指令
V彻底阻止了“同一个warp内指令重叠执行”的可能，
只能依赖多warp切换来隐藏延迟（进而带来warp过多
寄存器面积占比过高的问题）。
````

## slide_0866

PDF 第 433 页下半页 · `resources/lecture/slides/slide_0866.png`

````text
Two-Loop Approximation: Motivations
/单循环微架构缺陷：缺乏指令依赖感知能力
/双循环近似的关键原因：双循环架构需要增加“指令依
赖跟踪”的能力，从而安全的实现warp内的指令并行，
减少核心所需的warp数量。
````

## slide_0867

PDF 第 434 页上半页 · `resources/lecture/slides/slide_0867.png`

````text
Two-Loop Approximation: Motivations
“双循环近似”实现“指令依赖感知”的具体技术方案
V获取依赖信息的前提：先取指令
V先从内存中取出指令：只有拿到指令本身，才能分
析其操作数、资源需求，进而识别依赖关系。
√识别指令间的数据冒险（数据依赖，比如后续指令
用到前序指令的结果）或结构冒险（硬件资源冲突，
比如多条指令争抢同一执行单元）
````

## slide_0868

PDF 第 434 页下半页 · `resources/lecture/slides/slide_0868.png`

````text
Two-Loop Approximation: Motivations
VGPU的硬件支撑：指令缓冲区
√指令缓冲区（instructionbuffer）：为了暂存已取出的指令
（方便后续分析依赖），指令经过缓存访问后，会被暂存到这
个缓冲区中，而非直接发射到执行流水线。
√调度逻辑的升级：独立调度器
√专门设计一个独立的调度器，负责分析指令缓冲区中各指令
的依赖状态、资源可用性，最终决定“哪条指令可以安全发射
到后续流水线”（比如无依赖冲突、资源充足的指令）。
````

## slide_0869

PDF 第 435 页上半页 · `resources/lecture/slides/slide_0869.png`

````text
Two-Loop Approximation: Motivations
“双循环近似”实现“指令依赖感知”的具体技术方案
/双循环近似的核心目标：通过“先取指令一缓冲缓存
→独立调度器分析依赖”的机制，让GPU能感知指令
间的约束，从而实现warp内的指令并行。
````

## slide_0870

PDF 第 435 页下半页 · `resources/lecture/slides/slide_0870.png`

````text
Two-Loop Approximation: Motivations
指令缓冲区的延迟隐藏能力：
V指令缓存（instructionbuffer）的架构设计：指令内存采用
“多级缓存层级”实现
√最前端是一级指令缓存，直接为GPU核心提供指令；
√一级缓存的后端，由“一级或多级二级缓存”提供支撑，
这类二级缓存通常是统一缓存（即同时存储指令与数据）
√该设计可提升缓存资源的复用率，适配GPU指令、数
据访问频繁的场景。
````

## slide_0871

PDF 第 436 页上半页 · `resources/lecture/slides/slide_0871.png`

````text
Two-Loop Approximation: Motivations
√指令内存的实现方式
√指令缓冲区的额外作用：隐藏缓存缺失延迟；
√指令缓冲区不仅能暂存指令、辅助分析依赖，还能结
合指令缺失状态保持寄存器（MSHR），MSHR是
1981年Kr0ft提出的技术；
````

## slide_0872

PDF 第 436 页下半页 · `resources/lecture/slides/slide_0872.png`

````text
Two-Loop Approximation: Motivations
/“双循环近似”指令缓冲区的工作流程与组织形式
V指令缓冲区的组织形式
√指令缓冲区的设计没有固定模式，可采用多种组织方式；
√其中一种简单直接的方案是：为每个warp分配能存储1
条或多条指令的空间。
√这种设计契合GPU按warp调度的核心逻辑，方便管理
单个warp的待执行指令，也便于后续调度器针对warp
内的指令做依赖分析与并行发射。
````

## slide_0873

PDF 第 437 页上半页 · `resources/lecture/slides/slide_0873.png`

````text
Two-Loop Approximation: Motivations
/“双循环近似”指令缓冲区的工作流程与组织形式
V指令进入缓冲区的时机
√当指令发生缓存命中（直接从指令缓存拿到指令），
或缓存缺失后的填充完成（从后端缓存/内存取到
指令）后，指令信息会被存入指令缓冲区：这是指
令从“存储层”进入“调度层”的关键步骤，为后续
的依赖分析、并行调度做准备。
````

## slide_0874

PDF 第 437 页下半页 · `resources/lecture/slides/slide_0874.png`

````text
Two-Loop Approximation: Motivations
V指令内存的实现方式
VMSHR隐藏指令缓存缺失的延迟：
V当指令缓存缺失（需要从更后端的缓存／内存取指
令）时，MSHR会记录这个缺失请求的状态；
/此时指令缓冲区可以继续调度已缓存的其他指令，
避免整个执行流水线因缓存缺失而停滞，从而“隐
藏”缓存缺失的等待时间。
````

## slide_0875

PDF 第 438 页上半页 · `resources/lecture/slides/slide_0875.png`

````text
Two-Loop Approximation: Motivations
VCPU的两种依赖检测方法
√保留站（Reservation Station）
读后写冲突）；
√缺点：需要复杂的关联逻辑，硬件面积与能耗成本较高。
V记分板（Scoreboard)
√特点：设计灵活性强，既支持按序执行，也可适配乱序执
行，是更通用的依赖检测方案。
````

## slide_0876

PDF 第 438 页下半页 · `resources/lecture/slides/slide_0876.png`

````text
Two-Loop Approximation: Scoreboard
√单线程顺序CPU的记分板结构
√记分板以“寄存器”为单位，为每个寄存器分配1个标记位：
当某条指令要写这个寄存器时，记分板会把该寄存器对应的
位置为“已占用”状态（置位）。
√记分板的调度规则（暂停机制）：若后续指令想要读／写这
个寄存器，会先检查记分板中对应的位
√如果位是“置位（已占用）”状态，这条指令会被暂停
（stalled）；直到之前写该寄存器的指令执行完成，把这
个位清除（置为空闲），后续指令才能继续执行。
````

## slide_0877

PDF 第 439 页上半页 · `resources/lecture/slides/slide_0877.png`

````text
Two-Loop Approximation: Scoreboard
V单线程顺序CPU的记分板结构
√核心作用：防止数据冒险，避免两种经典的数据冒险（指令
执行时因数据依赖导致的错误）
√写后读（RAW）冒险：指令B要读寄存器X，但指令A还
没写完X，此时记分板会让B暂停，等A写完（位清除）再
执行；
V写后写（WAW）冒险：指令B要写寄存器X，但指令A还
没写完X，此时记分板会让B暂停，避免A、B的写操作顺
序混乱。
````

## slide_0878

PDF 第 439 页下半页 · `resources/lecture/slides/slide_0878.png`

````text
Two-Loop Approximation: Scoreboard
/“双循环近似"记分板（Scoreboard）
V防数据冒险的作用：当它和“按序指令发射”结合时，能避
免“写后读（WAR）冒险”（一种指令间的数据冲突）
前提是寄存器文件的读取也按顺序进行，这在按序
CPU设计里是常规操作。
V采用原因：这个设计是最简单的，因此占用的硬件面积和
能耗最少，刚好匹配GPU需要大量并行单元、控制逻辑尽
量简化的需求，所以GPU会用“按序记分板”。
````

## slide_0879

PDF 第 440 页上半页 · `resources/lecture/slides/slide_0879.png`

````text
Two-Loop Approximation: Scoreboard
V按序记分板的两个核心问题
√硬件开销大：
√现代GPU的寄存器数量极多：每warp最多有128个寄存
器，每个核心最多支持64个warp，因此单个核心的记分板
需要占用128×64=8192位的硬件资源，对面积／存储的
消耗较高。
√依赖查询效率低：当指令遇到数据依赖时，必须反复去记分
板中查询其操作数的状态，直到它所依赖的前序指令把结果
写入寄存器文件，这个过程会产生重复查询的额外开销。
````

## slide_0880

PDF 第 440 页下半页 · `resources/lecture/slides/slide_0880.png`

````text
Two-Loop Approximation: Scoreboard
/按序记分板的优化设计（解决之前硬件开销大的问题）
V优化思路：不再采用“每个warp的每个寄存器都分配1位”
的旧方式（旧方式硬件开销大），而是给每个warp只设置少
量条目（近年研究显示约3-4个）。
V条目的作用：已经发射、但还没完成执行的指令，其要写入
的寄存器的标识（ID），即跟踪这些“待写”的寄存器状态。
√通过只跟踪当前未完成指令的目标寄存器，大幅减少了记分
板的硬件资源占用。
````

## slide_0881

PDF 第 441 页上半页 · `resources/lecture/slides/slide_0881.png`

````text
Two-Loop Approximation: Scoreboard
√常规按序记分板的访问时机
√在两个阶段被访问：
√“指令发射”阶段
√“指令写回”阶段
VCoon等人设计的记分板的访问时机
√目的：更高效的管理指令与寄存器的状态交互
√在这两个阶段：
√“指令被放入指令缓冲区”阶段
√“指令将结果写入寄存器文件”阶段。
````

## slide_0882

PDF 第 441 页下半页 · `resources/lecture/slides/slide_0882.png`

````text
Two-Loop Approximation: Scoreboard
VCoon记分板的具体操作流程（指令入缓冲区阶段）
V记分板条目与寄存器的对比：
V当指令从指令缓存被取出、放入指令缓冲区时，会把“该
指令对应的warp”的记分板条目，和这条指令的源寄存器、
目的寄存器做匹配对比。
V生成短位向量：
√对比后会得到一个短位向量：向量里的每个位，对应这个
warp记分板中的一个条目（因为每个warp的记分板只有
3-4个条目，所以位向量通常只有3或4位）。
````

## slide_0883

PDF 第 442 页上半页 · `resources/lecture/slides/slide_0883.png`

````text
Two-Loop Approximation: Scoreboard
/短位向量的规则与后续处理
V位向量的置位规则：如果记分板中对应的条目，与当前指令
的任意一个操作数（源／目的寄存器）匹配，那么位向量里
对应的位就会被“置位”（设为1）。
/位向量的后续处理：这个记录了依赖关系的位向量，会和对
应的指令一起，被复制到指令缓冲区中（跟着指令流转）。
/位向量的目的：让指令在后续阶段，能快速通过这个位向量
判断自己与未完成指令的依赖状态，提升处理效率。
````

## slide_0884

PDF 第 442 页下半页 · `resources/lecture/slides/slide_0884.png`

````text
Two-Loop Approximation: Scoreboard
双循环近似（Two-LoopApproximation）”记分板
（Scoreboard）机制的3个规则：
√指令的调度条件：指令要被调度器处理，必须等其对
应的“标志位全部清零”
√通过将标志位向量的每一位输入或非门（NORgate
来判断是否全部清零：
√没清零的指令不具备调度资格。
````

## slide_0885

PDF 第 443 页上半页 · `resources/lecture/slides/slide_0885.png`

````text
Two-Loop Approximation: Scoreboard
双循环近似（Two-LoopApproximation）”记分板
（Scoreboard）机制的3个规则：
V依赖位的清除时机：指令缓冲中的依赖位
（Dependencybits），会在指令将结果写入寄存器文
件（register file）时被清除。
````

## slide_0886

PDF 第 443 页下半页 · `resources/lecture/slides/slide_0886.png`

````text
Two-Loop Approximation: Scoreboard
双循环近似（Two-LoopApproximation）”记分板
（Scoreboard）机制的3个规则：
V资源耗尽的处理：若某个warp的所有条目都被用完，
要么所有warp的取指操作暂停，要么该指令被丢弃、
之后需要重新取指。
````

## slide_0887

PDF 第 444 页上半页 · `resources/lecture/slides/slide_0887.png`

````text
Two-Loop Approximation: Scoreboard
（Scoreboard）机制的3个规则：
VGPU指令调度中记分板的工作逻辑：通过标志位控制
指令调度、随结果写回清除依赖、资源不足时暂停取
指或重取指令。
````

## slide_0888

PDF 第 444 页下半页 · `resources/lecture/slides/slide_0888.png`

````text
Two-Loop Approximation: Scoreboard
写回寄存器文件时的操作规则”，核心逻辑是：
√当已完成执行的指令准备向寄存器文件写入结果时，会执行两个操
作：
√清除该指令在记分板中被分配的对应条目；
√清除同一warp中、暂存于指令缓冲里的其他指令的对应的依赖位。
√对之前“依赖位在写回时清除”的细化：不仅要清理自身在记分板的
资源，还要同步解除同warp内待调度指令的对应依赖，保证后续指
令能正确判断调度资格。
````

## slide_0889

PDF 第 445 页上半页 · `resources/lecture/slides/slide_0889.png`

````text
Two-Loop Approximation: Scoreboard
√第一个循环（FirstLoop）：负责取指
√选择“指令缓冲有空闲空间”的warp，读取该warp的程序计数器，再
通过访问指令缓存，获取该warp的下一条指令。
V第二个循环（SecondLoop）：负责指令调度
√从指令缓冲中，挑选“没有未解决依赖”的指令，将其发送到执行单元
执行。
√总得来说，双循环的分工是：第一个循环管“从指令缓存取指令到缓冲”；第
二个循环管“把缓冲里无依赖的指令发去执行”，二者配合完成指令的流转。
````

## slide_0890

PDF 第 445 页下半页 · `resources/lecture/slides/slide_0890.png`

````text
讲授内容：TheSIMTCore
>One-Loop Approximation
>Two-Loop Approximation
>Introduction
>Scoreboard
>SIMT Stack: SIMT
Execution Mask
>Three-Loop Approximation
>SIMT Deadlock and
Stackless SIMT
>Operand Collector
Architectures
>Instruction Replay:
>Warp Scheduling
Handling Structural
Hazards
````

## slide_0891

PDF 第 446 页上半页 · `resources/lecture/slides/slide_0891.png`

````text
Three-Loop Approximation
√三循环近似（Three-LoopApproximation）架构
中“隐藏长内存延迟”的设计要求与硬件支撑
√为了掩盖长内存延迟，需要满足两个运行特性：
V每个核心支持大量warp（manywarpsper
core);
√支持warp之间的逐周期切换（cyclebycycle
switching between warps) 。
````

## slide_0892

PDF 第 446 页下半页 · `resources/lecture/slides/slide_0892.png`

````text
Three-Loop Approximation
√三循环近似（Three-LoopApproximation）架构中“隐
藏长内存延迟”的设计要求与硬件支撑
√要实现这两个特性，硬件上的必要条件是：配备一个
大寄存器文件（large register file），且这个寄存器文
件要为每个正在执行的warp，分配独立的物理寄存器。
√简单说，“多warp+逐周期切换”是隐藏内存延迟的
策略，而“大寄存器文件+warp独立物理寄存器”是
实现该策略的硬件基础。
````

## slide_0893

PDF 第 447 页上半页 · `resources/lecture/slides/slide_0893.png`

````text
Three-Loop Approximation
√三循环近似架构中“寄存器文件的硬件实现成本逻辑”，核心
包含两个关键关联：
VSRAM面积与端口的关系：SRAM存储器的芯片占用面积，
和SRAM存储器的端口数量成正比（端口越多，SRAM需要
的面积就越大）。
V寄存器文件的朴素实现端口需求：如果用简单（naive）方
案实现寄存器文件，需要的端口数是每个周期内、每条被发
射的指令，其每个操作数都对应一个独立端口。
````

## slide_0894

PDF 第 447 页下半页 · `resources/lecture/slides/slide_0894.png`

````text
Three-Loop Approximation
V三循环近似架构中“寄存器文件的硬件实现成本逻辑”，核心
包含两个关键关联：
√“大寄存器文件”的硬件代价：朴素实现的端口需求会让
SRAM面积急剧增加，这也是三循环近似架构需要优化寄存
器文件设计的原因之一。
````

## slide_0895

PDF 第 448 页上半页 · `resources/lecture/slides/slide_0895.png`

````text
Three-Loop Approximation
/三循环近似架构中寄存器文件的面积优化方
案：
√寄存器文件的面积优化方法：为了缩小寄存
器文件的面积，采用“多个单端口存储器
bank”来模拟多端口功能（替代面积过大的
多端口SRAM）。
````

## slide_0896

PDF 第 448 页下半页 · `resources/lecture/slides/slide_0896.png`

````text
Three-Loop Approximation
/三循环近似架构中寄存器文件的面积优化方案：
/操作数收集器的角色：虽然可以将这些bank暴
露给指令集架构来实现效果，但部分GPU设计
会用“操作数收集器（operandcollector）”来更
透明地完成该功能（无需指令集感知bank，对上
层逻辑更友好）。
````

## slide_0897

PDF 第 449 页上半页 · `resources/lecture/slides/slide_0897.png`

````text
Three-Loop Approximation
/三循环近似架构中寄存器文件的面积优化方案：
/第三循环的来源：这个操作数收集器，实际上构
成了三循环近似中的第三个调度循环。
````

## slide_0898

PDF 第 449 页下半页 · `resources/lecture/slides/slide_0898.png`

````text
Three-Loop Approximation
/操作数收集器的核心作用：
V支撑寄存器文件面积优化：配合“多个单端口存储器bank”
模拟多端口功能，从而减少寄存器文件的SRAM面积开销；
√提升实现透明性：无需将存储器bank暴露给指令集架构，对
上层逻辑（如指令调度）更友好，无需让指令感知底层存储
结构；
√构成第三调度循环：是三循环近似架构中“第三个调度循环”
的载体，承担对应的调度职责。
````

## slide_0899

PDF 第 450 页上半页 · `resources/lecture/slides/slide_0899.png`

````text
Naive banked register file microarchitecture
ID/RRPipelineRegister
RR/EX Pipeline
w0 addr51r50r10--
Register
Bank0
02....
Bank
Arbitrator
Bank
2
Bank
Single-Ported
Crossbar
SIMD
RegisteredFileBanks
ExecutionUnit
Figure 3.12
````

## slide_0900

PDF 第 450 页下半页 · `resources/lecture/slides/slide_0900.png`

````text
Three-Loop Approximation
V朴素分Bank寄存器文件（NaiveBankedRegisterFile，
NBRF）微架构：
√输入：ID/RR流水线寄存器
√存储warp（如w0）的指令信息（如add指令）及对应的
寄存器操作数标识，是指令从“译码／读寄存器”阶段传
递来的信息。
√仲裁器（Arbiter）
√接收ID/RR阶段的指令请求，将寄存器访问请求分配到
对应的单端口寄存器bank（Bank0~3）。
````

## slide_0901

PDF 第 451 页上半页 · `resources/lecture/slides/slide_0901.png`

````text
Three-Loop Approximation
V朴素分Bank寄存器文件（NaiveBankedRegisterFile，
NBRF）微架构：
√单端口寄存器Bank（Single-Ported Registered File Banks）
V由多个单端口寄存器bank组成（图中是Bank0~3），替
代面积较大的多端口SRAM，以此缩小寄存器文件的硬件
面积。
V锁存+交叉开关（Crossbar）
√每个bank的输出会先锁存，再通过交叉开关完成数据路
由：将不同bank的操作数，对应到指令所需的位置。
````

## slide_0902

PDF 第 451 页下半页 · `resources/lecture/slides/slide_0902.png`

````text
Three-Loop Approximation
VNBRF微架构：
√输出：RR/EX流水线寄存器+SIMD执行单元
√交叉开关的输出存入“读寄存器→执行”阶段的流
水线寄存器，最终将操作数送到SIMD执行单元完成
指令执行。
VNBRF微架构的核心逻辑是：用“仲裁器+多单端口
bank+交叉开关”的组合，实现寄存器文件的多端口
访问能力，同时控制硬件面积开销。
````

## slide_0903

PDF 第 452 页上半页 · `resources/lecture/slides/slide_0903.png`

````text
Naive banked register file microarchitecture
VNBRF微架构
V架构定位：NBRF微架构是为了提升寄存器文件的带宽，同
时也是理解“操作数收集器解决了什么问题”的前置背景。
V对应流水线阶段：NBRF微架构属于GPU指令流水线的“寄
存器读阶段”，寄存器文件由4个单端口的逻辑bank组成。
V实际扩展方式：由于寄存器文件的规模通常很大，实际中每
个逻辑bank还会进一步分解为更多物理bank。
````

## slide_0904

PDF 第 452 页下半页 · `resources/lecture/slides/slide_0904.png`

````text
Naive banked register file microarchitecture
NBRF微架构的交叉开关与仲裁器的作用：
√逻辑bank与暂存寄存器的连接方式
V逻辑bank通过交叉开关，连接到“暂存寄存器（即流水线寄存
器）”；
V这些暂存寄存器会先缓存源操作数，再将其传递给SIMD执行单
元。
√仲裁器的核心职责
√仲裁器要完成两件事：
√一是控制对各个bank的访问权限，
√二是通过交叉开关将结果路由到对应的暂存寄存器。
````

## slide_0905

PDF 第 453 页上半页 · `resources/lecture/slides/slide_0905.png`

````text
Naive banked register layout
Bank 0
Bank 1
Bank 2
Bank 3
wl:r4
w1:r5
wl:r6
wl:r7
w1:r0
wl:rl
wl:r2
wl:r3
w0:r4
w0:r5
w0:r6
w0:r7
w0:r0
w0:r1
w0:r2
w0:r3
Figure 3.13
````

## slide_0906

PDF 第 453 页下半页 · `resources/lecture/slides/slide_0906.png`

````text
Naive banked register file microarchitecture
NBRF微架构的布局：
√布局规则：
√每个warp（如w0、w1）的寄存器，会按寄存器编号的“模bank数"分
配到不同逻辑bank：
V以4个bank为例：寄存器r0→Bank0、r1→Bank1、r2→Bank2、
r3→Bank3；r4（4mod4=0）→Bank0、r5→Bank1，以此循环分配。
√图中w0的r0/r4在Bank0，r1/r5在Bank1；w1的r0/r4也遵循同
样的分配规律。
V布局的作用：把不同寄存器分散到多个bank，避免单个bank被集中访问导
致的冲突，从而提升寄存器文件的带宽利用率。
````

## slide_0907

PDF 第 454 页上半页 · `resources/lecture/slides/slide_0907.png`

````text
Naive banked register layout
VNBRF布局
VNBRF布局定位：这是“每个warp的寄存器分配到逻
辑bank”的简单布局。
V分配示例：以warpwO为例，NBRF的r0寄存器存在
Bank0的第一个位置，r1寄存器存在Bank1的第一个
位置，后续寄存器会按“寄存器编号对应bank序号”
的规律，依次分配到不同bank的对应位置。
````

## slide_0908

PDF 第 454 页下半页 · `resources/lecture/slides/slide_0908.png`

````text
Naive banked register layout
VNBRF的环绕分配规则
V当计算所需的寄存器数量超过逻辑bank的数量时，寄存器的分
配会“环绕复用”之前的bank（不会新增bank，而是重复使用
已有的bank）。
V示例验证：以4个逻辑bank为例：w0的r0-r3已分到Bank0-
Bank3的第一个位置；r4（寄存器数≥bank数）会“环绕”分配
到Bank0的第二个位置。
√价值：环绕分配规则让有限数量的bank，能支撑更多寄存器的
存储，同时保持分bank的布局逻辑。
````

## slide_0909

PDF 第 455 页上半页 · `resources/lecture/slides/slide_0909.png`

````text
Timing of naive banked register file
il:
mad
r22,r51,r4o，r62
i2:
add
r51r51,rl1
Decode
Cycle
Warp
Instruction
0
W3
il:
mad
r2，r5，r4，r6
1
wO
i2:
add
r5，r5，rl
4
W1
i2:
add
r5，r5，r1
Cycle
1
2
3
4
5
6
0w3:i1:r4
w3:i1:r5w0:i2:r1w0:i2:r5w1:i2:r1w0:i2:r5w1:i2:r5
Bank
2
w3:i1:r6
w3:i1:r2
3
EU
W3
WO
Figure 3.14
````

## slide_0910

PDF 第 455 页下半页 · `resources/lecture/slides/slide_0910.png`

````text
Timing of naive banked register file
VNBRF的时序
V核心：呈现不同warp的指令，在分bank架构下对寄
存器bank的访问节奏，以及执行单元的调度流程
√涉及的指令与warp
√指令：i1（mad操作，涉及寄存器r2/r5/r4/r6），
i2（add操作，涉及寄存器r5/r5/r1）
Vwarp: w3、 w0、w1
````

## slide_0911

PDF 第 456 页上半页 · `resources/lecture/slides/slide_0911.png`

````text
Timing of naive banked register file
VNBRF的时序
V核心：呈现不同warp的指令，在分bank架构下对寄
存器bank的访问节奏，以及执行单元的调度流程
√译码阶段的周期分配：不同warp的指令在不同周期
完成译码
√Cycle0：w3的i1完成译码
√Cycle1：w0的i2完成译码
VCycle4：w1的i2完成译码
````

## slide_0912

PDF 第 456 页下半页 · `resources/lecture/slides/slide_0912.png`

````text
Timing of naive banked register file
VNBRF的时序
√核心：呈现不同warp的指令，在分bank架构下对寄存器bank的访问节奏，以及执行
单元的调度流程
√各Bank的访问时序（按Cycle）
√每个单端口Bank同一周期只能处理一个访问，时序：
VCycle 1:Bank0（w3:i1→r4 ）、Bank1（w3:i1→r5）、Bank2
（w3:i1→r6）被访问
VCycle 2：Bank1（w0:i2→r1）被访问
√Cycle 3：Bank1（w0:i2→r5）、Bank2（w3:i1→r2，结果写回）被访问
VCycle4：Bank1（w1:i2→r1）被访问
VCycle 5：Bank1（w0:i2→r5）被访问
√Cycle6：Bank1（w1:i2→r5）被访问
````

## slide_0913

PDF 第 457 页上半页 · `resources/lecture/slides/slide_0913.png`

````text
Timing of naive banked register file
VNBRF的时序
V核心：呈现不同warp的指令，在分bank架构下
对寄存器bank的访问节奏，以及执行单元的调度
流程
√执行单元（EU）的调度
VCycle2：EU执行w3的指令
VCycle4：EU执行w0的指令
````

## slide_0914

PDF 第 457 页下半页 · `resources/lecture/slides/slide_0914.png`

````text
Timing of naive banked register file
NBRF的补充说明
/NBRF微架构可能会对性能造成负面影响。
V涉及的指令范围：案例包含图片顶部展示的两条指令。
V指令i1的寄存器分布：i1是乘加操作，其读取的寄存
器r5、r4、r6，分别被分配在Bank1、Bank0、
Bank2
````

## slide_0915

PDF 第 458 页上半页 · `resources/lecture/slides/slide_0915.png`

````text
Timing of naive banked register file
NBRF的补充说明
V指令i2的寄存器分布
Vi2 是加法指令，其读取的两个寄存器（r5、r1)
均被分配在Bank1中。
/由于该架构的bank是单端口设计，同一bank
在同一周期仅能处理一次访问，因此i2的两个寄
存器同属一个bank，会引发访问冲突，这也是该
微架构性能受损的原因之一。
````

## slide_0916

PDF 第 458 页下半页 · `resources/lecture/slides/slide_0916.png`

````text
Timing of naive banked register file
NBRF的细节补充
√指令发射的周期与延迟
√cycle0：warp3发射指令i1;
√cycle1：warp0发射指令i2;
√cycle4：warp1的i2发射出现延迟，延迟原因是后
续会说明的bank冲突。
VNBRF架构下bank冲突会直接导致指令发射的滞后，
是性能损耗的直接表现。
````

## slide_0917

PDF 第 459 页上半页 · `resources/lecture/slides/slide_0917.png`

````text
Timing of naive banked register file
NBRF的时序的细节补充
Vcycle1中i1的无冲突访问
Vcycle1时，warp3的i1能一次性读取所有3
个源寄存器；因为这些寄存器对应不同的
逻辑bank，单端口bank之间无访问冲突，
因此可并行完成读取。
````

## slide_0918

PDF 第 459 页下半页 · `resources/lecture/slides/slide_0918.png`

````text
Timing of naive banked register file
√NBRF中bank冲突导致的指令访问延迟，核心时序与
逻辑如下：
Vcycle2的i2访问限制
Vwarp0的i2指令有2个源寄存器，但两者均映射到
Bank1（单端口设计），因此cycle2仅能读取其中1
个寄存器；这是bank冲突直接限制了寄存器访问
效率。
````

## slide_0919

PDF 第 460 页上半页 · `resources/lecture/slides/slide_0919.png`

````text
Timing of naive banked register file
VNBRF中bank冲突导致的指令访问延迟，核心时序与
逻辑如下：
Vcycle3的延迟读取与并行操作
V该i2的第二个源寄存器延迟到cycle3才被读取，同
时该周期还与warp3的i1指令的结果写回操作并行执
行（体现bank在部分操作类型下的并行能力，但
未解决冲突导致的延迟）。
````

## slide_0920

PDF 第 460 页下半页 · `resources/lecture/slides/slide_0920.png`

````text
Timing of naive banked register file
NBRF中bank冲突导致的指令访问延迟，核心时序与逻辑如
下：
Vcycle4的重复冲突
Vwarp1的i2指令再次出现相同问题：两个源寄存器同属
Bank1，因此cycle4仅能读取第一个源操作数，第二个操
作数的读取被bank冲突阻塞。
V“单端口分bank架构”的核心缺陷：寄存器映射到同一bank
会引发访问冲突，直接导致指令执行延迟、性能下降。
````

## slide_0921

PDF 第 461 页上半页 · `resources/lecture/slides/slide_0921.png`

````text
Timing of naive banked register file
Vcycle5时NBRF架构下的bank冲突升级场景，核
心逻辑如下：
√在cycle5，warp1的i2指令的第二个源操作数无
法从寄存器文件读取
V原因：对应的Bank1已被“warp0更早发射的
i2指令的写回操作”占用，且该写回操作具有
更高优先级，因此warp1的读取请求被阻塞。
````

## slide_0922

PDF 第 461 页下半页 · `resources/lecture/slides/slide_0922.png`

````text
Timing of naive banked register file
Vcycle6的最终读取：
√warp1的i2指令的第二个源操作数，经过多周期
的bank冲突阻塞后，终于在cycle6完成了寄存器
文件的读取。
````

## slide_0923

PDF 第 462 页上半页 · `resources/lecture/slides/slide_0923.png`

````text
Timing of naive banked register file
V不仅“同指令的多个寄存器映射到同一bank”会引
发冲突，不同warp的不同操作（读操作与写回操
作）也会因共享同一bank产生冲突；
/同时操作的优先级机制会加剧读取延迟，导致指
令执行的性能损耗进一步扩大。
````

## slide_0924

PDF 第 462 页下半页 · `resources/lecture/slides/slide_0924.png`

````text
Timing of naive banked register file
/NBRF架构性能缺陷总结：
√仅3条指令完成源寄存器读取，就消耗了6个周期；同时
这段时间内多数bank处于未被访问的空闲状态。
/NBRF架构的双重低效：
√延迟高：少量指令的寄存器访问需要多周期完成；
√资源利用率低：bank资源未被充分利用，却因冲突导
致指令阻塞。
√结论：引入高性能的寄存器文件方案“操作数收集器”
````

## slide_0925

PDF 第 463 页上半页 · `resources/lecture/slides/slide_0925.png`

````text
讲授内容：TheSIMTCore
>One-Loop Approximation
>Two-Loop Approximation
>Introduction
>Scoreboard
>SIMT Stack: SIMT
Execution Mask
>Three-Loop Approximation
>SIMT Deadlock and
Stackless SIMT
>Operand Collector
Architectures
>Instruction Replay:
>Warp Scheduling
Handling Structural
Hazards
````

## slide_0926

PDF 第 463 页下半页 · `resources/lecture/slides/slide_0926.png`

````text
Operand collector microarchitecture (based on Figure
6 from Tor M. Aamodt et al.)
(frominstructiondecodestage)
issue
mad
1r30
Bank 0
1r70
1r10
W3
add
Bank 1
1r218,3,.,0
1r50
Arbitrator
W1
add
Bank 2
1r210,0,.
0
W2
add
Bank3
6
1r51
4
Single-Ported
Crossbar
CollectorUnits
SIMD
Register File Banks
Execution Unit
Figure 3.15
````

## slide_0927

PDF 第 464 页上半页 · `resources/lecture/slides/slide_0927.png`

````text
Operand collector microarchitecture
/针对NBRF缺陷，操作数收集器：
√核心组件
√仲裁器（Arbitrator）：控制对4个单端口寄存器
Bank（Bank0~3）的访问请求分配；
V单端口寄存器Bank：存储寄存器数据，通过单端
口提供访问（维持面积优势）；
V交叉开关（Crossbar）：将不同Bank的输出路由到
对应的收集器单元；
````

## slide_0928

PDF 第 464 页下半页 · `resources/lecture/slides/slide_0928.png`

````text
Operand collector microarchitecture
/针对NBRF缺陷，操作数收集器：
V核心组件
√收集器单元（CollectorUnits）：按warp（如wO、
w3、w1、w2）分类，汇聚对应warp指令所需的所
有源操作数；
VSIMD执行单元：接收收集器单元输出的完整操作
数集，执行指令。
````

## slide_0929

PDF 第 465 页上半页 · `resources/lecture/slides/slide_0929.png`

````text
Operand collector microarchitecture
/针对NBRF缺陷，操作数收集器：
√数据流
√仲裁器将寄存器访问请求分配到对应Bank；
VBank的输出通过交叉开关，被路由到对应warp的
收集器单元；
√收集器单元持续汇聚该warp指令所需的所有操作数
待操作数齐全后，由issue信号触发；
V完整的操作数集被发送到SIMD执行单元执行指令。
````

## slide_0930

PDF 第 465 页下半页 · `resources/lecture/slides/slide_0930.png`

````text
Operand collector microarchitecture
V针对NBRF缺陷，操作数收集器：
V核心优化作用：解决了NBRF架构的冲突与延迟问题。
V通过收集器单元汇聚操作数，让指令无需因bank
冲突分周期读取操作数，而是等所有操作数从不同
Bank读取并汇聚后再执行，既保留了单端口Bank
的面积优势，提升了指令执行的效率与资源利用率。
````

## slide_0931

PDF 第 466 页上半页 · `resources/lecture/slides/slide_0931.png`

````text
Timing of naive banked register file
操作数收集器微架构的核心说明
V核心架构变化
VNBRF架构相比，关键修改是将“暂存寄存器”
替换为“收集器单元”
V解决此前bank冲突、操作数读取延迟问题的
核心设计调整。
````

## slide_0932

PDF 第 466 页下半页 · `resources/lecture/slides/slide_0932.png`

````text
Timing of naive banked register file
“操作数收集器微架构”的核心说明
√收集器单元的分配逻辑
V每个指令在进入“寄存器读阶段”时，会被分
配一个独立的收集器单元，确保该指令的所有
源操作数能被单独汇聚，避免不同指令的操作
数访问相互干扰。
````

## slide_0933

PDF 第 467 页上半页 · `resources/lecture/slides/slide_0933.png`

````text
Timing of naive banked register file
/操作数收集器微架构中“多收集器单元”的设计价
值
V多收集器单元的设计
√架构中配备了多个收集器单元，支持多个指令
的源操作数读取过程重叠执行。
````

## slide_0934

PDF 第 467 页下半页 · `resources/lecture/slides/slide_0934.png`

````text
Timing of naive banked register file
/操作数收集器微架构中“多收集器单元”的设计价
值
V对吞吐量的提升作用
/即使单个指令的源操作数之间存在bank冲突，
多收集器单元也能让不同指令的操作数读取并
行推进，从而在冲突场景下仍能提升整体的处
理吞吐量。
````

## slide_0935

PDF 第 468 页上半页 · `resources/lecture/slides/slide_0935.png`

````text
Timing of naive banked register file
√操作数收集器微架构中“多收集器单元”的设计价
值
√“操作数收集器"弥补了NBRF架构的低效性：通
过“并行重叠执行”的方式，在保留单端口bank
面积优势的同时，缓解了bank冲突对整体性能
的拖累。
````

## slide_0936

PDF 第 468 页下半页 · `resources/lecture/slides/slide_0936.png`

````text
Timing of naive banked register file
/操作数收集器的优点：
√收集器单元的缓存能力，优化了指令执行延迟
√每个收集器单元内置缓存空间，可容纳一条指
令执行所需的全部源操作数
/这让指令无需分周期读取操作数，而是等所有
操作数从对应bank读取并缓存后，再传递给
执行单元，避免了NBRF架构中的分周期延迟。
````

## slide_0937

PDF 第 469 页上半页 · `resources/lecture/slides/slide_0937.png`

````text
Timing of naive banked register file
V操作数收集器的优点：
Vbank级并行性的提升，提高硬件资源利用率
√由于多个指令的源操作数总量较多，仲裁器更易
调度这些操作数对应的不同bank，从而实现更高
的“bank级并行性”，支持同时访问多个寄存器
bank
√解决了NBRF中bank空闲率高的问题，大幅提升
了bank资源的利用率。
````

## slide_0938

PDF 第 469 页下半页 · `resources/lecture/slides/slide_0938.png`

````text
Swizzled banked register layout
Bank 0
Bank 1
Bank 2
Bank 3
w1:r7
wl:r4
wl:r5
w1:r6
wl:r3
wl:r0
wl:rl
wl:r2
w0:r4
w0:r5
w0:r6
w0:r7
w0:r0
w0:r1
w0:r2
w0:r3
Figure 3.16
````

## slide_0939

PDF 第 470 页上半页 · `resources/lecture/slides/slide_0939.png`

````text
Swizzled banked register layout
VSBR（Swizzled banked register）的核心内容:
√布局规则
V与NBRF的“所有warp共用同一寄存器"不同，bank映射
规则”不同，SBR对不同warp采用差异化的bank映射规
则：
√warpw0：寄存器按“r编号mod4”分配bank（如
r0—→Bank0、 r1—→Bank1、r4—→Bank0);
√warpw1：寄存器按“(r编号+1）mod4”分配bank
(如 r0—→Bank1、r1—→Bank2、r3→→Bank0）
````

## slide_0940

PDF 第 470 页下半页 · `resources/lecture/slides/slide_0940.png`

````text
Swizzled banked register layout
VSBR（Swizzledbanked register）的核心内容:
V设计目的
√通过差异化的映射规则，让不同warp的同编号寄存
器（如w0:r0与w1:r0）分散到不同bank，避免
NBRF布局中“多warp同编号寄存器集中在同一
bank”导致的冲突，从而降低跨warp的bank冲突概
率，提升寄存器访问的并行性与资源利用率。
````

## slide_0941

PDF 第 471 页上半页 · `resources/lecture/slides/slide_0941.png`

````text
Swizzled banked register layout
VSBR的研究背景：
V操作数收集器的局限
V操作数收集器仅通过调度机制“容忍”已发生的
bank冲突，而非从根源上减少冲突的发生。
√待解决的核心问题
√这一局限引出了新的需求：如何从设计层面减少
bank冲突的数量。
````

## slide_0942

PDF 第 471 页下半页 · `resources/lecture/slides/slide_0942.png`

````text
Swizzled banked register layout
VSBR设计核心思路
/将不同warp的等价寄存器（即不同warp中编号相
同的寄存器）分配到不同的bank，从寄存器映射层面
分散访问压力。
VSBR示例
√warpo的ro被分配到Bank0;
√warp1的r0被分配到Bankl。
````

## slide_0943

PDF 第 472 页上半页 · `resources/lecture/slides/slide_0943.png`

````text
Swizzled banked register layout
VSBR的作用
V通过让不同warp的同编号寄存器分散在不
同bank，避免了多warp同时访问同一bank
的同编号寄存器的场景，从而降低跨warp的
bank冲突概率，提升寄存器文件的访问并行
性与资源利用率。
````

## slide_0944

PDF 第 472 页下半页 · `resources/lecture/slides/slide_0944.png`

````text
Swizzled banked register layout
/SBR适用范围：
V存在的局限性：该布局无法解决单
条指令内部寄存器操作数之间的
bank冲突（即同一条指令的多个源
寄存器仍可能映射到同一bank）。
````

## slide_0945

PDF 第 473 页上半页 · `resources/lecture/slides/slide_0945.png`

````text
Swizzled banked register layout
VSBR适用范围：
V核心优化作用
V有效减少不同warp的指令之间的bank冲突
V通过将不同warp的等价寄存器分配到不同
bank，避免了多warp指令同时访问同一bank
的场景，提升了跨warp指令的寄存器访问并行
性。
````

## slide_0946

PDF 第 473 页下半页 · `resources/lecture/slides/slide_0946.png`

````text
Swizzled banked register layout
VSBR优势场景：所有warp进度相对均匀；
VSBR优势场景下的调度策略
V轮询调度（roundrobin scheduling）
/两级调度（two-levelscheduling，参考
Narasiman et al.2011 的研究）：取指组内
的单个warp会按轮询顺序被调度。
````

## slide_0947

PDF 第 474 页上半页 · `resources/lecture/slides/slide_0947.png`

````text
Swizzled banked register layout
VSBR的收益：让不同warp的指令更大概率同
时发起寄存器访问，此时SBR“将不同
warp
的等价寄存器分配到不同bank”的设计，能有
效减少跨warp指令之间的bank冲突，最大化
寄存器访问的并行性。
````

## slide_0948

PDF 第 474 页下半页 · `resources/lecture/slides/slide_0948.png` · [查看配图](../../study/figures/slide_0948.png)

````text
Timing of operand collector
il:
add
rl，r2，r5
i2:
mad
r4，
r3，r7，rl
Cycle
Warp
Instruction
0
W1
il:
add
rl2,r23,r52
1
W2
il:
add
rl3
r2o,r53
2
W3
il:
add
rlo,
r21,r5o
3
wO
i2:
mad
r4o,r33,r73;rl1
Cycle
1
2
3
4
5
6
0
w2:r2
w3:r5
w3:r1
1
w3:r2
an
B
2
w1:r5
wl:r1
3
w1:r2
w2:r5w0:r3w2:r1w0:r7
EU
w1
W2
W3
Figure 3.17
````

## slide_0949

PDF 第 475 页上半页 · `resources/lecture/slides/slide_0949.png`

````text
Swizzled banked register layout
/操作数收集器的时序图：指令、寄存器bank访问与执行单元调度的节
奏
√涉及的指令与译码周期分配
√指令：i1（add操作，r1=r2+r5）、i2（mad操作，r4=r3*r7+r1)
√译码周期：不同warp的指令在不同周期完成译码
VCycle 0: w1的i1
VCycle 1: w2的i1
VCycle 2: w3的i1
VCycle 3: w0的i2
````

## slide_0950

PDF 第 475 页下半页 · `resources/lecture/slides/slide_0950.png`

````text
Swizzled banked register layout
/操作数收集器时序图：指令、寄存器bank访问与执行单元调度的节奏
√寄存器bank的访问时序（Cycle1~6）：各单端口bank在不同周期
被不同warp的指令访问，实现了多warp操作数访问的重叠执行
VCycle 1: Bank3 (w1→r2)
VCycle 2: Bank2 (w1→r5）、Bank3 (w2→r5)
VCycle 3: Bank1 (w3→r2） 、Bank3 (w0→r3)
VCycle 4:Bank0（w3→r5）、Bank2（w1→r1）、Bank3
(w2-→r1)
VCycle 5: Bank3 (w0→r7)
VCycle 6: Bank0 (w3-r1)
````

## slide_0951

PDF 第 476 页上半页 · `resources/lecture/slides/slide_0951.png`

````text
Swizzled banked register layout
V操作数收集器时序图：指令、寄存器bank访问与
执行单元调度的节奏
V执行单元（EU）的调度：执行单元按周期调度
已完成操作数收集的指令，节奏紧凑
VCycle2：执行w1的i1
VCycle3：执行w2的i1
VCycle4：执行w3的i1
````

## slide_0952

PDF 第 476 页下半页 · `resources/lecture/slides/slide_0952.png`

````text
Swizzled banked register layout
V架构优化的体现：对比NBRF架构，该时
序体现了操作数收集器的核心优势
V多warp的操作数访问可重叠执行，提升
了bank资源利用率
/指令执行的周期更紧凑，避免了大量空
闲等待，有效提升了整体吞吐量
````

## slide_0953

PDF 第 477 页上半页 · `resources/lecture/slides/slide_0953.png`

````text
Swizzled banked register layout
VSBR指令与寄存器分配的补充说明
V指令发射信息：warp0的i2指令在cycle3完成发射。
V寄存器的bank分配特点：add指令（il）的目标寄存器
rl，与该指令的源寄存器r5，对于任意一个warp而言，
都会被分配到同一个bank。
VSBR的局限性：仅解决不同warp之间的bank冲突，而单
条指令内部的寄存器（如i1的r1与r5）仍可能处于同一
bank，因此无法避免单指令内部的bank冲突。
````

## slide_0954

PDF 第 477 页下半页 · `resources/lecture/slides/slide_0954.png`

````text
Swizzled banked register layout
VNBRF与SBR的区别
核心设计差异：在SBR中，不同warp（warps）
会访问不同的bank；
V冲突优化效果：这一设计能有效减少“某一
warp的写回操作”与“其他warp的源操作数读取
操作”之间的bank冲突，提升了跨warp操作的并
行
性
````

## slide_0955

PDF 第 478 页上半页 · `resources/lecture/slides/slide_0955.png`

````text
Swizzled banked register layout
VSBR+操作数收集器架构下bank访问时序的细节
说明
V时序区域的功能：展示了操作数收集器作用下的
bank级访问时序，体现该架构对寄存器访问节奏
的优化。
Vcyclel的具体访问：在cyclel，warp1的寄存器
r2完成对Bank3的读取操作。
````

## slide_0956

PDF 第 478 页下半页 · `resources/lecture/slides/slide_0956.png`

````text
Swizzled banked register layout
VSBR+操作数收集器架构下bank访问时序的细节说明
Vcycle4的并行操作（核心优化体现）：cycle4时，
warp1的寄存器r1写回操作，与warp3的r5读取操作、
warp0的r3读取操作并行执行
/这是SBR（分散不同warp的寄存器到不同bank）与
操作数收集器（调度多操作重叠）结合的效果，既避
免了bank冲突，又提升了bank资源的利用率。
````

## slide_0957

PDF 第 479 页上半页 · `resources/lecture/slides/slide_0957.png`

````text
Swizzled banked register layout
/当前设计的操作数收集器没有对不同指令的“就绪发射
顺序”做约束，这可能导致读后写（WAR）冒险（一种
指令间的数据冲突）
V操作数收集器的作用是为指令准备所需的操作数，但如
果操作数收集器不控制指令发射的顺序，可能出现“后
一条指令先写寄存器，而前一条指令后读同一寄存器
的情况（读后写WAR冒险），破坏指令执行的正确性。
````

## slide_0958

PDF 第 479 页下半页 · `resources/lecture/slides/slide_0958.png`

````text
Swizzled banked register layout
VSBR下读后写WAR冒险具体触发场景：
V当同一warp的两条指令同时存在于操作数收集器中时，如果第
一条指令要读取某个寄存器，而第二条指令要写入同一个寄存器
由于操作数收集器不约束指令的发射顺序，第二条指令可能先完
成写操作，导致第一条指令读到被提前修改的寄存器值，最终触
发“读后写（WAR）冒险”。
同时在操作数收集器里，顺序乱了就会出WAR问题（这是
GPU架构中寄存器冲突的典型场景之一）。
````

## slide_0959

PDF 第 480 页上半页 · `resources/lecture/slides/slide_0959.png`

````text
Swizzled banked register layout
/SBR的Bank冲突加剧WAR冒险
√寄存器是按bank存储的，若第一条指令的源操作数访问重复命中同
一bank（即出现bank冲突），会导致这条指令的读操作被延迟；
√此时，第二条要写同一寄存器的指令，可能在第一条指令还没读到
“原本该读的旧值”之前，就完成了写操作；
√最终第一条指令读到的是被第二条指令提前修改的新值，触发“读后
写（WAR）冒险”。
/简单说：bank冲突让“读寄存器”的指令变慢，给“写同个寄存器”的
指令留出了抢先执行的时间，最终导致数据读错。
````

## slide_0960

PDF 第 480 页下半页 · `resources/lecture/slides/slide_0960.png`

````text
Swizzled banked register layout
VSBR下WAR冒险的预防策略：
√基础预防方法：要求同一warp的指令，从操作数收集器发
送到执行单元时，必须遵循“程序编写的原始顺序”；通过强
制指令按逻辑顺序发射，避免“后写指令抢先执行”的情况，
从根源减少WAR冒险。
V相关研究：Mishkin等人在2016年探索了三种硬件复杂度
较低的解决方案，同时评估了这些方案对性能的影响（既控
制硬件成本，又兼顾执行效率）。
````

## slide_0961

PDF 第 481 页上半页 · `resources/lecture/slides/slide_0961.png`

````text
Swizzled banked register layout
VSBR下WAR冒险的预防策略：Mishkin等人提出的第一个
低硬件复杂度解决方案（release-on-commitwarpboard）
V方案规则：“提交后释放的warp板”要求每个warp同一
时间最多只能有一条指令在执行；必须等当前指令执行完
成并提交后，才会释放下一条指令执行。
/性能影响：这个方案虽然硬件复杂度低，但会严重限制
指令并行度，在部分场景下性能几乎下降一半，负面影响
很明显。
````

## slide_0962

PDF 第 481 页下半页 · `resources/lecture/slides/slide_0962.png`

````text
Swizzled banked register layout
VSBR下WAR冒险的预防策略：Mishkin等人提出的第二
个解决方案（release-on-readwarpboard)
√方案规则：“读操作后释放的warp板”要求每个warp
同一时间，仅允许一条指令在操作数收集器中执行操
作数收集；等这条指令完成读操作后，再释放下一条
指令进入收集阶段。
√性能影响：相比第一个方案，这个策略的性能损失小
得多，在研究的工作负载中，性能下降较多。
````

## slide_0963

PDF 第 482 页上半页 · `resources/lecture/slides/slide_0963.png`

````text
Swizzled banked register layout
VSBR下WAR冒险的预防策略：Mishkin等人提出的第三个解决
方案（bloomboard机制）
√方案设计：为了在操作数收集器中保留指令级并行性（避免
前两个方案限制并行的问题），这个机制使用bloom过滤器
（bloomfilter）来跟踪“未完成的寄存器读操作"；通过监测
读操作状态，既防止WAR冒险，又不阻碍指令并行执行。
√性能影响：相比“放任WAR冒险（错误执行）”的情况，这
个方案的性能损失很小，是三个方案中性能影响最小的。
````

## slide_0964

PDF 第 482 页下半页 · `resources/lecture/slides/slide_0964.png`

````text
Swizzled banked register layout
方案名称
核心规则
硬件复性能损失情况
杂度
release-on-
每个warp同一时间最多仅1条
低
部分场景性能几
commit
指令执行
乎下降一半
warpboard
release-on-read
每个warp同一时间仅1条指令
低
最多仅10%的性
warpboard
在操作数收集器中收集操作数
能下降
bloomboard机用小型bloom过滤器（bloom
低
仅不到几个百分
制
filter）跟踪未完成的寄存器读
点的性能损失
操作，保留指令级并行
````

## slide_0965

PDF 第 483 页上半页 · `resources/lecture/slides/slide_0965.png`

````text
Swizzled banked register layout
VSBR下WAR冒险的解决方法：MaxWeIlGPU“读依赖屏障
VNVIDIA的Maxwell架构GPU引I入了
“read
dependencybarrier（读依赖屏障）”：由特殊的“控制
指令”管理，作用是避免WAR冒险（Write-After-Read，
写后读冒险）；WAR冒险这是指令执行乱序时可能出现
的冲突（比如指令B要读寄存器X，但指令A还没写完X，
就会导致错误）。
````

## slide_0966

PDF 第 483 页下半页 · `resources/lecture/slides/slide_0966.png`

````text
讲授内容：TheSIMTCore
>One-Loop Approximation
>Two-Loop Approximation
>Introduction
>Scoreboard
>SIMT Stack: SIMT
Execution Mask
>Three-Loop Approximation
>SIMT Deadlock and
Stackless SIMT
>Operand Collector
Architectures
>Instruction Replay:
>Warp Scheduling
Handling Structural
Hazards
````

## slide_0967

PDF 第 484 页上半页 · `resources/lecture/slides/slide_0967.png`

````text
Instruction Replay: Handling Structural Hazards
/“结构冒险”是处理器流水线的典型问题之一（因硬件资源不足导
致指令执行冲突），而“指令重放”是GPU解决流水线冲突的一种
策略；。
√GPU流水线存在多种结构冒险的潜在原因
√结构冒险：硬件资源（如功能单元、寄存器相关组件等）不
足，导致指令无法按流水线流程执行的冲突。
√寄存器读取阶段可能会耗尽“操作数收集器单元”
√操作数收集器是负责从寄存器中提取指令所需操作数的硬件
模块，若该单元数量不足，后续指令就会因抢不到资源而阻塞
触发结构冒险。
````

## slide_0968

PDF 第 484 页下半页 · `resources/lecture/slides/slide_0968.png`

````text
Instruction Replay: Handling Structural Hazards
/单条内存指令需拆分执行
V当一个warp执行单条内存指令时，这条指令通常需要被拆分成
多个独立的子操作（原因：内存访问的粒度、硬件资源限制等；
比如内存指令对应的地址可能分布在不同内存块，需分步骤完成
访问）。
V拆分后的子操作高效利用流水线
√每个拆分出的独立子操作，能在某个时钟周期内充分利用流水
线的一部分资源（作用：通过拆分操作，避免硬件资源“不够用”
的结构冒险，同时提升流水线资源的利用率）。
````

## slide_0969

PDF 第 485 页上半页 · `resources/lecture/slides/slide_0969.png`

````text
Instruction Replay: Handling Structural Hazards
V核心问题：GPU流水线中，当指令遇到结构冒险时，会如何处理？
V单线程顺序CPU的解决方案：在单线程、按顺序执行的CPU流
水线中，处理结构冒险的标准方式是：暂停后续（“更年轻的”）
指令的执行，直到遇到冒险的指令能获取足够资源、继续推进。
√这种“暂停后续指令”的思路，对GPU（高线程吞吐量架构）来
说“不太理想”：因为GPU的设计目标是同时处理大量线程，这
种暂停会严重影响整体吞吐量，具体原因会后续说明。
“高线程吞吐量架构”是指GPU通过同时调度大量线程来提升计
算效率。
````

## slide_0970

PDF 第 485 页下半页 · `resources/lecture/slides/slide_0970.png`

````text
Instruction Replay: Handling Structural Hazards
VCPU与GPU处理结构冒险的策略对比
对比维度
单线程顺序CPU架构
高线程吞吐量GPU架构
架构类型
单线程、按指令顺序执行的流水线
多线程并行、大规模吞吐的并行架构
核心目标
降低单线程的执行延迟
提升海量线程的整体计算吞吐量
结构冒险处
暂停后续（“更年轻的”）指令，
不采用“暂停后续指令”（该方案会
理策略
等待冲突指令获取资源后再推进
严重降低吞吐量），后续采用“指令
重放”等适配高线程的策略
策略适配性适配单线程场景，保证单线程执行
“暂停”策略完全不适配：会阻塞大
连贯性
量线程，违背GPU的高吞吐设计目标
````

## slide_0971

PDF 第 486 页上半页 · `resources/lecture/slides/slide_0971.png`

````text
Instruction Replay: Handling Structural Hazards
/“指令重放”解决GPU的结构冒险时，会遇到“影响关键路径”“增加芯片面积”这
两个实际问题。
√“首先，由于寄存器堆（registerfile）规模较大，且完整图形流水线需要很多
流水线阶段；此时传递“暂停信号（stallsignal）”，可能会影响关键路径（处
理器中延迟最长的电路路径，决定时钟周期快慢）。”
√简单说：图形流水线的寄存器堆大、阶段多，传递暂停信号的路径太长，会
拖慢处理器的核心运行节奏。
√对“暂停周期分配”做流水线化处理后，需要引入额外的缓冲（buffering），
这会增加芯片的面积开销。
√简单说：为了协调流水线里的暂停周期，得加更多缓冲存储数据，代价是芯
片要占用更大物理空间。
````

## slide_0972

PDF 第 486 页下半页 · `resources/lecture/slides/slide_0972.png`

````text
Instruction Replay: Handling Structural Hazards
/用指令重放处理结构冒险时，会出现“线程束暂停的连锁反应”，引发不必要
的执行停滞，进而降低GPU的运行效率。
√暂停某一个warp中的指令，可能会导致其他线程束的指令也跟着被暂停。
√当一个warp的指令因资源冲突（结构冒险）被暂停时，可能会连带其
他warp的指令一起停滞（比如受流水线调度机制的影响）。
V如果这些被连带暂停的指令，并不需要“导致暂停的那条指令”所占用的
资源，那么（处理器的）吞吐量就会受损。
了，相当于浪费了执行资源，最终导致处理器的整体处理效率（吞吐
量）下降。
````

## slide_0973

PDF 第 487 页上半页 · `resources/lecture/slides/slide_0973.png`

````text
Instruction Replay: Handling Structural Hazards
V指令重放是GPU解决结构冒险的方案，同时也是CPU应对“投机调度+可变延迟
指令”的恢复机制，是跨处理器架构的一种技术。
√为了规避之前提到的那些问题，GPU采用了一种“指令重放”的方案。
连锁暂停降低吞吐量”等问题；GPU用“指令重放”来解决这些问题。
√指令重放在部分CPU设计中也存在，它被用作一种?恢复机制'：当CPU投机调
度（提前安排）某个‘依赖指令’时，若这个指令所依赖的‘更早指令’具有可变延
迟（执行耗时不确定），此时就用指令重放来处理潜在的执行问题。
√简单说：CPU提前调度指令时，若依赖的指令延迟不稳定，可能导致调度出
错，这时候指令重放就是“兜底恢复”的手段。
````

## slide_0974

PDF 第 487 页下半页 · `resources/lecture/slides/slide_0974.png`

````text
Instruction Replay: Handling Structural Hazards
/CPU的缓存访问为例，解释指令重放适用场景中“可变延迟”
√加载指令（loads，从存储设备取数据到寄存器）执行时，数据可能
‘命中一级缓存’（数据在缓存里，执行快），也可能‘未命中一级缓
存’（数据不在缓存，得去更慢的存储层级取，执行慢）；而高时钟
频率的CPU，会把‘一级缓存访问'的过程流水线化，拆分到多达4个
时钟周期里完成。
VCPU中“加载指令”的延迟是可变的（命中／未命中缓存的耗时差异
大），再加上高频CPU把缓存访问拆成多流水线阶段（这里是4个
周期），进一步让指令延迟变得不确定。这种“可变延迟”，正是
CPU需要用“指令重放”做恢复机制的场景之一。
````

## slide_0975

PDF 第 488 页上半页 · `resources/lecture/slides/slide_0975.png`

````text
Instruction Replay: Handling Structural Hazards
VCPU与GPU在“投机调度”和“指令重放”上的设计取舍
√关于CPU的操作
√有些CPU会“投机唤醒”依赖加载指令的后续指令；也就是提前调度这些依赖指
令，目的是提升单线程性能（让单个线程的执行节奏更快）。
V关于GPU的选择
√相比之下，GPU会避免投机操作：因为投机对GPU（主打大规模多线程并行）来
说，既会浪费能量，又会降低整体吞吐量（反而拖累并行效率）。
VGPU用指令重放的作用
√GPU转而使用指令重放，是为了避免流水线堵塞，同时规避“暂停操作带来的电路
面积/时序开销”（对应之前提到的暂停导致的芯片面积增加、关键路径延迟等问
题）。
V总得来说，CPU靠“投机调度”优化单线程速度，GPU则放弃投机、用“指令重放”来优
化流水线和降低暂停代价；这是两者（单线程VS多线程并行）差异带来的设计选择。
````

## slide_0976

PDF 第 488 页下半页 · `resources/lecture/slides/slide_0976.png`

````text
DOANNS
````
