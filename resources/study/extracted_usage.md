# 《GPU 架构与编程》讲义文件使用指南

**先用结构化文本找页，再用原图核实技术细节。** 本报告按课件顺序整理了 73 个主题段，页码链接可查看逐页转写或已收录的配图。以 `slide_XXXX` 为主键，同一页的图像、识别框、汇总文字都用这个编号关联。编号从 1 开始。

## 适合当前实验的用法

1. **确定范围。** 先以样题所在的第三至第五课为试点。这部分有 377 张幻灯片，按下文的规则筛出 320 张正文候选。试点范围不代表已确认的考试范围。先看 [0153](../knowledge/pages/lecture-03.md#slide_0153)、[0154](figures/slide_0154.png)、[0158](../knowledge/pages/lecture-03.md#slide_0158)，可以分别定位设备内存分配、主机与设备之间的传输和实际调用中的错误检查。
2. **建立可追溯的知识记录。** 把同一个概念的定义、例子和限制串起来。保留原始文字，另存校对结果。建议字段为 `topic`、`slide_ids`、`pdf_pages`、`raw_text`、`verified_text`、`assumptions`、`review_status`。一个主题段只是导航范围，段内仍可按单个机制或例子拆分。
3. **先试检索质量。** 用一小批已经核实来源的知识点，比较原始 OCR 和校订文本的检索结果。记录前 3 条是否命中支持结论的页，单独看代码符号、图表、英文术语。只统计相关页首次命中，重复页不重复计分。保留 API 的原始拼写，给专业术语加中英文别名。
4. **分开评估资料和模型。** 拿到真实题目后，先按年份或同源题分组留出测试集。检索库允许包含通用课程知识，但需隔离对应试题、答案、解析与近重复内容。只用开发集比较“原模型”“原模型加原始检索”“原模型加校订检索”。固定模型、推理设置、题目文字和检索预算，记录答对数及具体错因。检查召回与识别环节后，再决定是否做 LoRA。最后才用保留的测试集评估选定配置。
5. **训练数据单独制作。** 以后用经过核实的知识记录约束事实，用真实训练题判断风格。课件页没有指令和答案标签。原始 OCR 可用于搜索和定位，不能直接充当有监督微调的标准答案。课件 PNG 也不能代表纸质试题的拍摄条件。

## 从哪里读取

| 入口 | 提供的信息 | 实际用法 |
|---|---|---|
| [slides_structured.jsonl](../knowledge/slides_structured.jsonl) | 每行一页，含课件区块、来源位置、质量指标和全文 | 首选入口。按 `lecture_idx` 粗筛，再按主题与页码组织。区块编号 8、9、10 分别对应第八至九、第十至十一、第十三至十四课，不能直接当周次。 |
| [slides_ocr.jsonl](../knowledge/slides_ocr.jsonl) | 同一份正文和页码，另有 `n_boxes` | 检查 OCR 密度及重算图注规则。不要把两份 JSONL 作为两套语料拼接。 |
| [slides_index.json](../knowledge/slides_index.json) | PDF 页、上下半页、切分线、图像尺寸以及文件相对路径 | 通过 `file` 相对于 `resources/lecture` 定位图片。`clip` 是 PDF 纵向裁剪范围，不能直接作为 PNG 像素坐标。 |
| [完整原图](../knowledge/README.md#讲义原件) | 每页一张灰度 PNG | 校对代码、上下标、箭头、双栏与表格。若颜色承载含义，再对照原始讲义。 |
| [slide_boxes.jsonl](../knowledge/slide_boxes.jsonl) | 每行一页，内含 `boxes` 和 `ordered` | `bbox` 为图片上的左、上、右、下坐标。`ordered` 是同一批框按行排序后的视图。遇到双栏先按版面分区，再读每一栏。 |
| [problem_slides.json](../knowledge/problem_slides.json) | 五组可能需要复核的页码 | 先对各组求并集。部分条目是字符串，部分是含 `slide_id` 的对象。表中标记只做初筛。 |
| [extract_report.md](../knowledge/extract_report.md) | 提取摘要、章节边界及已知局限 | 快速了解提取范围。对照 [原大纲](outline.md) 和下面的主题导航使用。 |


**校订方式。** 原始识别框已按页合并。按 `slide_id` 检索识别框，单独记录校订结果。更换讲义版本时请重新检查章节边界。

## 哪些地方会影响准确率

| 核对对象 | 发现 | 使用建议 |
|---|---|---|
| [0164 转写](../knowledge/pages/lecture-03.md#slide_0164) · [识别框](../knowledge/slide_boxes.jsonl) | 标题框得分 0.997，`blockIdx` 和 `threadIdx` 里的大写 I 被识别成小写 l。 | 检索阶段允许拼写别名，涉及代码答案时保留校订后的准确大小写。 |
| [0179 转写](../knowledge/pages/lecture-03.md#slide_0179) · [识别框](../knowledge/slide_boxes.jsonl) | 页均分 0.954，`__global__` 变成 `global`，还出现了全角标点。 | 单独校对修饰符、括号和运算符。 |
| [0250 转写](../knowledge/pages/lecture-03.md#slide_0250) · [识别框](../knowledge/slide_boxes.jsonl) | 左栏为框架，右栏展开循环。默认排序把两段交错。 | 保留两栏的解释关系，避免把它们逐行拼成完整可执行程序。 |
| [0421 转写](../knowledge/pages/lecture-05.md#slide_0421) · [识别框](../knowledge/slide_boxes.jsonl) | `cudaStream_t` 变成 `cudaStream t`，`stream1` 变成 `streaml`，本页低置信框数为零。 | 对照相邻页检查同一个变量的声明和使用。 |
| [0198 图像模糊](../knowledge/pages/lecture-03.md#slide_0198) · [0948 时序图](figures/slide_0948.png) | 前者只识别到标题，后者的寄存器下标和周期依赖表格位置。 | 图少字不等于信息少。与相邻解释页一起看，时序表按行列重建。 |

**资料边界。** [0035](../knowledge/pages/lecture-02.md#slide_0035) 与 [0138](../knowledge/pages/lecture-03.md#slide_0138) 分别给出 GPU 架构和 CUDA 编程的参考书线索。讲义中有教材目录，无法据此认定目录中的每章都有课程正文。检索到的六处“23年期中考试讲解”都在讲授提纲中，其中 [0667](../knowledge/pages/lecture-06.md#slide_0667) 后紧跟 [结束页](../knowledge/pages/lecture-06.md#slide_0668)。此目录未发现可直接用作该次考试题库的独立题目与答案文件。

## 检查结果与筛选依据

整理时在原始工作目录共核对 2,850 个文件，包括 1,422 张逐页图片、1,422 份逐页 OCR 和 6 个顶层文件。所有 PNG 均通过格式检查与解码。逐页 JSON 的框集合、坐标范围、排序后拼接的文字、字符数和汇总质量指标一致。索引、两份 JSONL 的编号与 PDF 上下半页映射一致，共对应 711 个 PDF 页码。图文语义采用抽查，未逐页人工校订。

- 共 454,352 个字符（不计换行），20,990 个识别框，596 个框低于 0.85，涉及 233 页。各页均分的平均值为 0.974，此值不能解释为逐字符准确率。
- 既有五组标记分别包含 10、18、29、18、23 页，去重后为 66 页。其中 46 页属于下文的正文候选。另有 183 页虽有低于 0.85 的框，却没有进入原清单。
- 比较整页 OCR 字符串，发现 38 组重复，涉及 110 页。比较解码后的图像像素数据，发现 6 组完全重复，涉及 14 页。相同 OCR 文本可能对应不同的图例或强调位置，合并时保留全部来源编号。
- 本次将 10 张封面、10 张结束页、128 张讲授提纲和 13 张参考资料或书目页归作导航页。提纲包括 122 张以“讲授内容”开头的页面及 6 张 SIMT 核结构导航页。剩余 1,261 张为正文候选，合计 412,904 字符。这个分类用于安排阅读，未改动或删除任何原始记录。

| 课件区块 | 幻灯片范围 | 总页数 | 正文候选 | 优先复核 |
|---|---|---:|---:|---:|
| 第一课 · 课程介绍、GPU简介 | 0001–0032 | 32 | 26 | 9 |
| 第二课 · GPU架构简介 | 0033–0136 | 104 | 88 | 21 |
| 第三课 · CUDA编程（一） | 0137–0270 | 134 | 108 | 56 |
| 第四课 · CUDA编程（二） | 0271–0359 | 89 | 76 | 39 |
| 第五课 · CUDA编程（三） | 0360–0513 | 154 | 136 | 39 |
| 第六课 · CUDA编程（四） | 0514–0668 | 155 | 130 | 49 |
| 第七课 · 大模型的GPU编程 | 0669–0785 | 117 | 97 | 25 |
| 第八、九课 · GPU架构简介（二） | 0786–0976 | 191 | 181 | 19 |
| 第十、十一课 · GPU架构简介（三） | 0977–1323 | 347 | 331 | 17 |
| 第十三、十四课 · GPU架构简介（四） | 1324–1422 | 99 | 88 | 2 |
| **总计** | 0001–1422 | **1,422** | **1,261** | **276** |

## 主题导航与优先复核清单

下方按讲义的实际标题与连续内容划分 73 段。点击区间端点或标记旁的编号，可查看配图或含原图路径的逐页转写。区间内部的导航页已从正文计数中排除。所有正文候选都只归入一个主题段，主题名为本次阅读归纳。

优先复核表示建议提前核对，不等于已证实有错。共 276 页，第三至第五课占 134 页。按实际考试范围选择相关主题即可。

- **疑** 表示出现在原问题清单。
- **低** 表示至少一个框的得分低于 0.85。
- **码** 表示 OCR 命中 CUDA 相关标识符，如以 cuda 开头的函数调用、线程与块索引、Kernel 启动符、全局函数修饰符和线程同步标识。包含部分常见误拼。该规则仅作 CUDA 筛查，不能识别所有代码、公式、Triton 或架构图。

第三至第五课命中“码”的 65 张正文候选均未列入原问题清单。优先核对直接支持样题的 0153–0158，再扩展到一维索引、分块同步与 Stream 等主题。

### 第一课 · 课程介绍、GPU简介

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0003](../knowledge/pages/lecture-01.md#slide_0003)–[0011](figures/slide_0011.png) | GPGPU 与 GPU 演进 | 9 | [0006](../knowledge/pages/lecture-01.md#slide_0006)低 · [0007](../knowledge/pages/lecture-01.md#slide_0007)疑 · [0011](figures/slide_0011.png)低 |
| [0013](../knowledge/pages/lecture-01.md#slide_0013)–[0019](../knowledge/pages/lecture-01.md#slide_0019) | 图形流水线与光栅化 | 7 | — |
| [0021](../knowledge/pages/lecture-01.md#slide_0021)–[0025](../knowledge/pages/lecture-01.md#slide_0025) | 编程语言与 CUDA 模型 | 5 | [0021](../knowledge/pages/lecture-01.md#slide_0021)低 · [0022](../knowledge/pages/lecture-01.md#slide_0022)疑低 · [0025](../knowledge/pages/lecture-01.md#slide_0025)低 |
| [0027](../knowledge/pages/lecture-01.md#slide_0027)–[0031](../knowledge/pages/lecture-01.md#slide_0031) | 模拟器与硬件厂商 | 5 | [0027](../knowledge/pages/lecture-01.md#slide_0027)低 · [0028](../knowledge/pages/lecture-01.md#slide_0028)疑低 · [0029](../knowledge/pages/lecture-01.md#slide_0029)疑低 |

### 第二课 · GPU架构简介

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0036](../knowledge/pages/lecture-02.md#slide_0036)–[0043](../knowledge/pages/lecture-02.md#slide_0043) | GPU 架构、性能与能耗 | 8 | [0036](../knowledge/pages/lecture-02.md#slide_0036)疑 · [0040](../knowledge/pages/lecture-02.md#slide_0040)疑 · [0041](../knowledge/pages/lecture-02.md#slide_0041)低 · [0043](../knowledge/pages/lecture-02.md#slide_0043)疑 |
| [0045](../knowledge/pages/lecture-02.md#slide_0045)–[0063](../knowledge/pages/lecture-02.md#slide_0063) | NVCC、PTX、SASS 与 SAXPY | 19 | [0051](../knowledge/pages/lecture-02.md#slide_0051)低 · [0052](../knowledge/pages/lecture-02.md#slide_0052)低 · [0056](../knowledge/pages/lecture-02.md#slide_0056)码 · [0058](../knowledge/pages/lecture-02.md#slide_0058)疑低 · [0059](../knowledge/pages/lecture-02.md#slide_0059)疑低 · [0061](../knowledge/pages/lecture-02.md#slide_0061)低 · [0062](../knowledge/pages/lecture-02.md#slide_0062)低 |
| [0066](../knowledge/pages/lecture-02.md#slide_0066)–[0083](../knowledge/pages/lecture-02.md#slide_0083) | SIMT 前端、发射、堆栈与记分板 | 13 | [0069](figures/slide_0069.png)疑 · [0076](../knowledge/pages/lecture-02.md#slide_0076)低 · [0078](../knowledge/pages/lecture-02.md#slide_0078)低 |
| [0085](../knowledge/pages/lecture-02.md#slide_0085)–[0091](../knowledge/pages/lecture-02.md#slide_0091) | 操作数收集器与执行单元 | 6 | [0086](../knowledge/pages/lecture-02.md#slide_0086)疑低 · [0087](../knowledge/pages/lecture-02.md#slide_0087)低 · [0090](../knowledge/pages/lecture-02.md#slide_0090)疑 |
| [0092](../knowledge/pages/lecture-02.md#slide_0092)–[0124](../knowledge/pages/lecture-02.md#slide_0124) | Tensor Core、WMMA 与数值格式 | 33 | [0097](../knowledge/pages/lecture-02.md#slide_0097)低 · [0114](../knowledge/pages/lecture-02.md#slide_0114)低 |
| [0126](../knowledge/pages/lecture-02.md#slide_0126)–[0135](../knowledge/pages/lecture-02.md#slide_0135) | 寄存器、缓存、共享内存与 CTA 调度 | 9 | [0130](../knowledge/pages/lecture-02.md#slide_0130)低 · [0132](../knowledge/pages/lecture-02.md#slide_0132)低 |

### 第三课 · CUDA编程（一）

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0145](../knowledge/pages/lecture-03.md#slide_0145)–[0147](../knowledge/pages/lecture-03.md#slide_0147) | 库、编译指令与编程语言 | 3 | [0147](../knowledge/pages/lecture-03.md#slide_0147)低 |
| [0149](../knowledge/pages/lecture-03.md#slide_0149)–[0158](../knowledge/pages/lecture-03.md#slide_0158) | 向量加法、内存分配、数据搬运与错误检查 | 10 | [0153](../knowledge/pages/lecture-03.md#slide_0153)码 · [0154](figures/slide_0154.png)码 · [0155](../knowledge/pages/lecture-03.md#slide_0155)低码 · [0156](../knowledge/pages/lecture-03.md#slide_0156)码 · [0157](../knowledge/pages/lecture-03.md#slide_0157)低码 · [0158](../knowledge/pages/lecture-03.md#slide_0158)码 |
| [0160](../knowledge/pages/lecture-03.md#slide_0160)–[0164](../knowledge/pages/lecture-03.md#slide_0164) | 线程块与线程索引 | 5 | [0160](../knowledge/pages/lecture-03.md#slide_0160)低 · [0161](../knowledge/pages/lecture-03.md#slide_0161)码 · [0162](../knowledge/pages/lecture-03.md#slide_0162)码 · [0163](../knowledge/pages/lecture-03.md#slide_0163)码 · [0164](../knowledge/pages/lecture-03.md#slide_0164)码 |
| [0166](../knowledge/pages/lecture-03.md#slide_0166)–[0176](../knowledge/pages/lecture-03.md#slide_0176) | 编译、性能工具与统一内存 | 9 | [0173](../knowledge/pages/lecture-03.md#slide_0173)码 · [0174](../knowledge/pages/lecture-03.md#slide_0174)码 · [0175](figures/slide_0175.png)低码 |
| [0179](../knowledge/pages/lecture-03.md#slide_0179)–[0182](../knowledge/pages/lecture-03.md#slide_0182) | 一维 Kernel、启动配置与函数声明 | 4 | [0179](../knowledge/pages/lecture-03.md#slide_0179)码 · [0180](../knowledge/pages/lecture-03.md#slide_0180)码 · [0181](../knowledge/pages/lecture-03.md#slide_0181)码 |
| [0184](../knowledge/pages/lecture-03.md#slide_0184)–[0189](figures/slide_0189.png) | 二维索引、行主序与边界 | 6 | [0184](../knowledge/pages/lecture-03.md#slide_0184)低 · [0186](../knowledge/pages/lecture-03.md#slide_0186)疑低 · [0187](../knowledge/pages/lecture-03.md#slide_0187)码 · [0188](../knowledge/pages/lecture-03.md#slide_0188)码 |
| [0191](../knowledge/pages/lecture-03.md#slide_0191)–[0201](figures/slide_0201.png) | RGB、图像灰度化与模糊 | 10 | [0194](figures/slide_0194.png)低码 · [0195](../knowledge/pages/lecture-03.md#slide_0195)码 · [0196](../knowledge/pages/lecture-03.md#slide_0196)低码 · [0198](../knowledge/pages/lecture-03.md#slide_0198)疑 · [0199](../knowledge/pages/lecture-03.md#slide_0199)疑 · [0200](../knowledge/pages/lecture-03.md#slide_0200)码 · [0201](figures/slide_0201.png)码 |
| [0203](../knowledge/pages/lecture-03.md#slide_0203)–[0208](../knowledge/pages/lecture-03.md#slide_0208) | 线程调度、Warp 与驻留限制 | 6 | — |
| [0211](../knowledge/pages/lecture-03.md#slide_0211)–[0222](../knowledge/pages/lecture-03.md#slide_0222) | 基础矩阵乘法与内存层次 | 12 | [0211](../knowledge/pages/lecture-03.md#slide_0211)低 · [0213](../knowledge/pages/lecture-03.md#slide_0213)低 · [0214](../knowledge/pages/lecture-03.md#slide_0214)低码 · [0215](../knowledge/pages/lecture-03.md#slide_0215)低码 · [0216](../knowledge/pages/lecture-03.md#slide_0216)低 · [0217](../knowledge/pages/lecture-03.md#slide_0217)疑低 |
| [0224](../knowledge/pages/lecture-03.md#slide_0224)–[0243](../knowledge/pages/lecture-03.md#slide_0243) | 数据重用与矩阵分块示意 | 19 | [0232](../knowledge/pages/lecture-03.md#slide_0232)低 · [0235](../knowledge/pages/lecture-03.md#slide_0235)疑低 · [0236](../knowledge/pages/lecture-03.md#slide_0236)低 · [0237](../knowledge/pages/lecture-03.md#slide_0237)低 · [0238](../knowledge/pages/lecture-03.md#slide_0238)疑低 · [0239](../knowledge/pages/lecture-03.md#slide_0239)疑低 · [0240](../knowledge/pages/lecture-03.md#slide_0240)疑低 · [0241](figures/slide_0241.png)疑低 · [0242](../knowledge/pages/lecture-03.md#slide_0242)疑低 · [0243](../knowledge/pages/lecture-03.md#slide_0243)码 |
| [0245](../knowledge/pages/lecture-03.md#slide_0245)–[0254](../knowledge/pages/lecture-03.md#slide_0254) | 分块加载、同步与资源开销 | 10 | [0247](../knowledge/pages/lecture-03.md#slide_0247)低 · [0250](../knowledge/pages/lecture-03.md#slide_0250)低码 · [0251](../knowledge/pages/lecture-03.md#slide_0251)低码 · [0252](../knowledge/pages/lecture-03.md#slide_0252)低码 |
| [0256](../knowledge/pages/lecture-03.md#slide_0256)–[0269](../knowledge/pages/lecture-03.md#slide_0269) | 非整除尺寸、补零与矩形矩阵 | 14 | [0257](../knowledge/pages/lecture-03.md#slide_0257)低 · [0258](../knowledge/pages/lecture-03.md#slide_0258)疑低 · [0259](../knowledge/pages/lecture-03.md#slide_0259)低 · [0260](../knowledge/pages/lecture-03.md#slide_0260)低 · [0263](../knowledge/pages/lecture-03.md#slide_0263)疑低 · [0266](../knowledge/pages/lecture-03.md#slide_0266)低码 · [0267](../knowledge/pages/lecture-03.md#slide_0267)低码 |

### 第四课 · CUDA编程（二）

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0274](../knowledge/pages/lecture-04.md#slide_0274)–[0282](../knowledge/pages/lecture-04.md#slide_0282) | Warp 划分与控制发散 | 9 | [0275](../knowledge/pages/lecture-04.md#slide_0275)疑低 · [0276](../knowledge/pages/lecture-04.md#slide_0276)码 · [0277](../knowledge/pages/lecture-04.md#slide_0277)低 · [0280](../knowledge/pages/lecture-04.md#slide_0280)码 · [0281](../knowledge/pages/lecture-04.md#slide_0281)低码 |
| [0284](../knowledge/pages/lecture-04.md#slide_0284)–[0290](../knowledge/pages/lecture-04.md#slide_0290) | 分块边界与发散代价 | 7 | [0284](../knowledge/pages/lecture-04.md#slide_0284)低 |
| [0293](../knowledge/pages/lecture-04.md#slide_0293)–[0300](../knowledge/pages/lecture-04.md#slide_0300) | DRAM、突发访问与 Bank | 8 | [0294](../knowledge/pages/lecture-04.md#slide_0294)低 |
| [0302](../knowledge/pages/lecture-04.md#slide_0302)–[0311](../knowledge/pages/lecture-04.md#slide_0311) | 访存合并、步长与矩阵访问模式 | 10 | [0303](../knowledge/pages/lecture-04.md#slide_0303)低 · [0304](figures/slide_0304.png)低 · [0305](figures/slide_0305.png)低码 · [0306](../knowledge/pages/lecture-04.md#slide_0306)疑低 · [0307](../knowledge/pages/lecture-04.md#slide_0307)码 · [0308](../knowledge/pages/lecture-04.md#slide_0308)低 · [0309](../knowledge/pages/lecture-04.md#slide_0309)低 · [0310](../knowledge/pages/lecture-04.md#slide_0310)低码 |
| [0314](../knowledge/pages/lecture-04.md#slide_0314)–[0324](../knowledge/pages/lecture-04.md#slide_0324) | 卷积、边界和零填充 | 11 | [0316](figures/slide_0316.png)低 · [0317](figures/slide_0317.png)低 · [0318](../knowledge/pages/lecture-04.md#slide_0318)低 · [0319](../knowledge/pages/lecture-04.md#slide_0319)低码 · [0320](../knowledge/pages/lecture-04.md#slide_0320)低码 · [0321](../knowledge/pages/lecture-04.md#slide_0321)疑 · [0322](../knowledge/pages/lecture-04.md#slide_0322)低 · [0323](../knowledge/pages/lecture-04.md#slide_0323)低码 · [0324](../knowledge/pages/lecture-04.md#slide_0324)低码 |
| [0326](../knowledge/pages/lecture-04.md#slide_0326)–[0336](../knowledge/pages/lecture-04.md#slide_0336) | 卷积分块与共享内存复用 | 11 | [0326](../knowledge/pages/lecture-04.md#slide_0326)疑低 · [0327](../knowledge/pages/lecture-04.md#slide_0327)低 · [0329](figures/slide_0329.png)疑 · [0331](../knowledge/pages/lecture-04.md#slide_0331)疑低 · [0332](../knowledge/pages/lecture-04.md#slide_0332)低 · [0333](../knowledge/pages/lecture-04.md#slide_0333)低码 · [0336](../knowledge/pages/lecture-04.md#slide_0336)疑低 |
| [0338](../knowledge/pages/lecture-04.md#slide_0338)–[0347](../knowledge/pages/lecture-04.md#slide_0347) | 二维分块、常量内存与输出边界 | 10 | [0339](../knowledge/pages/lecture-04.md#slide_0339)疑低 · [0343](../knowledge/pages/lecture-04.md#slide_0343)低 · [0344](../knowledge/pages/lecture-04.md#slide_0344)码 · [0346](../knowledge/pages/lecture-04.md#slide_0346)低 |
| [0349](../knowledge/pages/lecture-04.md#slide_0349)–[0358](../knowledge/pages/lecture-04.md#slide_0358) | 数据复用与带宽估算 | 10 | [0349](../knowledge/pages/lecture-04.md#slide_0349)疑低 · [0352](../knowledge/pages/lecture-04.md#slide_0352)低 · [0353](../knowledge/pages/lecture-04.md#slide_0353)低 · [0355](../knowledge/pages/lecture-04.md#slide_0355)低 |

### 第五课 · CUDA编程（三）

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0363](../knowledge/pages/lecture-05.md#slide_0363)–[0385](../knowledge/pages/lecture-05.md#slide_0385) | 浮点格式、舍入和数值稳定性 | 22 | [0368](../knowledge/pages/lecture-05.md#slide_0368)疑低 · [0370](../knowledge/pages/lecture-05.md#slide_0370)疑低 · [0373](../knowledge/pages/lecture-05.md#slide_0373)疑低 · [0375](../knowledge/pages/lecture-05.md#slide_0375)低 |
| [0387](../knowledge/pages/lecture-05.md#slide_0387)–[0411](../knowledge/pages/lecture-05.md#slide_0411) | PCIe、DMA、虚拟内存与页锁定内存 | 23 | [0387](../knowledge/pages/lecture-05.md#slide_0387)低码 · [0395](../knowledge/pages/lecture-05.md#slide_0395)低 · [0398](../knowledge/pages/lecture-05.md#slide_0398)码 · [0399](../knowledge/pages/lecture-05.md#slide_0399)码 · [0404](../knowledge/pages/lecture-05.md#slide_0404)码 · [0406](../knowledge/pages/lecture-05.md#slide_0406)码 · [0408](../knowledge/pages/lecture-05.md#slide_0408)码 · [0409](../knowledge/pages/lecture-05.md#slide_0409)码 · [0410](../knowledge/pages/lecture-05.md#slide_0410)码 · [0411](../knowledge/pages/lecture-05.md#slide_0411)码 |
| [0413](../knowledge/pages/lecture-05.md#slide_0413)–[0430](../knowledge/pages/lecture-05.md#slide_0430) | Stream、Event 与传输计算重叠 | 17 | [0414](../knowledge/pages/lecture-05.md#slide_0414)码 · [0416](../knowledge/pages/lecture-05.md#slide_0416)码 · [0417](../knowledge/pages/lecture-05.md#slide_0417)码 · [0419](../knowledge/pages/lecture-05.md#slide_0419)码 · [0421](../knowledge/pages/lecture-05.md#slide_0421)码 · [0422](../knowledge/pages/lecture-05.md#slide_0422)低码 · [0423](../knowledge/pages/lecture-05.md#slide_0423)码 · [0425](../knowledge/pages/lecture-05.md#slide_0425)码 · [0429](../knowledge/pages/lecture-05.md#slide_0429)低 · [0430](../knowledge/pages/lecture-05.md#slide_0430)码 |
| [0432](../knowledge/pages/lecture-05.md#slide_0432)–[0439](../knowledge/pages/lecture-05.md#slide_0439) | 统一内存、预取与访问提示 | 8 | [0434](../knowledge/pages/lecture-05.md#slide_0434)码 · [0436](../knowledge/pages/lecture-05.md#slide_0436)码 · [0437](../knowledge/pages/lecture-05.md#slide_0437)码 · [0439](../knowledge/pages/lecture-05.md#slide_0439)低码 |
| [0441](../knowledge/pages/lecture-05.md#slide_0441)–[0460](../knowledge/pages/lecture-05.md#slide_0460) | 并行程序组织与动态并行 | 19 | [0460](../knowledge/pages/lecture-05.md#slide_0460)低 |
| [0463](../knowledge/pages/lecture-05.md#slide_0463)–[0472](../knowledge/pages/lecture-05.md#slide_0472) | cuBLAS 与矩阵布局 | 10 | [0465](../knowledge/pages/lecture-05.md#slide_0465)低 · [0470](../knowledge/pages/lecture-05.md#slide_0470)低 · [0471](../knowledge/pages/lecture-05.md#slide_0471)低 |
| [0474](../knowledge/pages/lecture-05.md#slide_0474)–[0484](../knowledge/pages/lecture-05.md#slide_0484) | cuSOLVER | 11 | [0475](../knowledge/pages/lecture-05.md#slide_0475)低 · [0481](../knowledge/pages/lecture-05.md#slide_0481)低 |
| [0486](../knowledge/pages/lecture-05.md#slide_0486)–[0499](../knowledge/pages/lecture-05.md#slide_0499) | DFT 与 cuFFT | 14 | — |
| [0501](../knowledge/pages/lecture-05.md#slide_0501)–[0512](../knowledge/pages/lecture-05.md#slide_0512) | STL 与 Thrust | 12 | [0506](../knowledge/pages/lecture-05.md#slide_0506)低 · [0508](../knowledge/pages/lecture-05.md#slide_0508)低 · [0509](../knowledge/pages/lecture-05.md#slide_0509)低 · [0510](../knowledge/pages/lecture-05.md#slide_0510)低 · [0511](../knowledge/pages/lecture-05.md#slide_0511)低 |

### 第六课 · CUDA编程（四）

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0517](../knowledge/pages/lecture-06.md#slide_0517)–[0545](../knowledge/pages/lecture-06.md#slide_0545) | OpenCL 工作项、内存与主机接口 | 27 | [0524](../knowledge/pages/lecture-06.md#slide_0524)码 · [0526](../knowledge/pages/lecture-06.md#slide_0526)低 · [0531](../knowledge/pages/lecture-06.md#slide_0531)低 · [0534](../knowledge/pages/lecture-06.md#slide_0534)低 · [0542](../knowledge/pages/lecture-06.md#slide_0542)低 · [0545](../knowledge/pages/lecture-06.md#slide_0545)低 |
| [0548](../knowledge/pages/lecture-06.md#slide_0548)–[0570](../knowledge/pages/lecture-06.md#slide_0570) | OpenACC 指令与数据区域 | 22 | [0550](../knowledge/pages/lecture-06.md#slide_0550)低 · [0553](../knowledge/pages/lecture-06.md#slide_0553)低 · [0554](../knowledge/pages/lecture-06.md#slide_0554)低 · [0559](../knowledge/pages/lecture-06.md#slide_0559)疑低 · [0561](../knowledge/pages/lecture-06.md#slide_0561)低 · [0570](../knowledge/pages/lecture-06.md#slide_0570)低 |
| [0573](../knowledge/pages/lecture-06.md#slide_0573)–[0590](../knowledge/pages/lecture-06.md#slide_0590) | OpenMP 与多 GPU 主机管理 | 17 | [0575](../knowledge/pages/lecture-06.md#slide_0575)低 · [0576](../knowledge/pages/lecture-06.md#slide_0576)低 · [0578](../knowledge/pages/lecture-06.md#slide_0578)低码 · [0581](../knowledge/pages/lecture-06.md#slide_0581)低 · [0584](../knowledge/pages/lecture-06.md#slide_0584)低 · [0585](../knowledge/pages/lecture-06.md#slide_0585)码 · [0586](../knowledge/pages/lecture-06.md#slide_0586)码 · [0587](../knowledge/pages/lecture-06.md#slide_0587)码 · [0589](../knowledge/pages/lecture-06.md#slide_0589)码 · [0590](../knowledge/pages/lecture-06.md#slide_0590)码 |
| [0592](../knowledge/pages/lecture-06.md#slide_0592)–[0612](../knowledge/pages/lecture-06.md#slide_0612) | 设备间传输、NVLink 与协作组 | 20 | [0592](../knowledge/pages/lecture-06.md#slide_0592)低 · [0593](../knowledge/pages/lecture-06.md#slide_0593)码 · [0594](figures/slide_0594.png)码 · [0595](../knowledge/pages/lecture-06.md#slide_0595)码 · [0596](../knowledge/pages/lecture-06.md#slide_0596)码 · [0598](../knowledge/pages/lecture-06.md#slide_0598)低 · [0599](../knowledge/pages/lecture-06.md#slide_0599)码 · [0605](../knowledge/pages/lecture-06.md#slide_0605)低码 · [0608](../knowledge/pages/lecture-06.md#slide_0608)码 · [0612](../knowledge/pages/lecture-06.md#slide_0612)码 |
| [0615](../knowledge/pages/lecture-06.md#slide_0615)–[0630](../knowledge/pages/lecture-06.md#slide_0630) | MPI 消息传递与向量加法 | 16 | [0615](../knowledge/pages/lecture-06.md#slide_0615)低 · [0623](../knowledge/pages/lecture-06.md#slide_0623)低 · [0624](../knowledge/pages/lecture-06.md#slide_0624)低 · [0626](../knowledge/pages/lecture-06.md#slide_0626)低 |
| [0632](../knowledge/pages/lecture-06.md#slide_0632)–[0660](../knowledge/pages/lecture-06.md#slide_0660) | Stencil 域分解与通信重叠 | 28 | [0633](../knowledge/pages/lecture-06.md#slide_0633)低 · [0634](../knowledge/pages/lecture-06.md#slide_0634)码 · [0635](../knowledge/pages/lecture-06.md#slide_0635)低 · [0643](../knowledge/pages/lecture-06.md#slide_0643)低 · [0646](../knowledge/pages/lecture-06.md#slide_0646)码 · [0648](../knowledge/pages/lecture-06.md#slide_0648)低 · [0649](../knowledge/pages/lecture-06.md#slide_0649)低码 · [0650](../knowledge/pages/lecture-06.md#slide_0650)码 · [0652](../knowledge/pages/lecture-06.md#slide_0652)码 · [0654](../knowledge/pages/lecture-06.md#slide_0654)低 · [0655](../knowledge/pages/lecture-06.md#slide_0655)码 · [0657](../knowledge/pages/lecture-06.md#slide_0657)码 · [0658](../knowledge/pages/lecture-06.md#slide_0658)码 |

### 第七课 · 大模型的GPU编程

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0674](../knowledge/pages/lecture-07.md#slide_0674)–[0689](../knowledge/pages/lecture-07.md#slide_0689) | Triton 向量加法与融合 Softmax | 15 | [0674](../knowledge/pages/lecture-07.md#slide_0674)低 · [0677](../knowledge/pages/lecture-07.md#slide_0677)低 · [0680](../knowledge/pages/lecture-07.md#slide_0680)低 · [0684](../knowledge/pages/lecture-07.md#slide_0684)低 · [0685](../knowledge/pages/lecture-07.md#slide_0685)低 · [0686](../knowledge/pages/lecture-07.md#slide_0686)低 · [0688](../knowledge/pages/lecture-07.md#slide_0688)低 |
| [0691](../knowledge/pages/lecture-07.md#slide_0691)–[0701](../knowledge/pages/lecture-07.md#slide_0701) | Triton 矩阵乘法与调优 | 11 | [0696](../knowledge/pages/lecture-07.md#slide_0696)低 · [0697](../knowledge/pages/lecture-07.md#slide_0697)低 · [0699](../knowledge/pages/lecture-07.md#slide_0699)低 |
| [0703](../knowledge/pages/lecture-07.md#slide_0703)–[0719](../knowledge/pages/lecture-07.md#slide_0719) | Dropout、LayerNorm 与融合注意力 | 15 | [0712](../knowledge/pages/lecture-07.md#slide_0712)疑低 · [0713](../knowledge/pages/lecture-07.md#slide_0713)低 · [0716](../knowledge/pages/lecture-07.md#slide_0716)低 · [0718](../knowledge/pages/lecture-07.md#slide_0718)低 |
| [0721](../knowledge/pages/lecture-07.md#slide_0721)–[0736](../knowledge/pages/lecture-07.md#slide_0736) | Libdevice、分组 GEMM 与持久化矩阵乘法 | 14 | [0731](../knowledge/pages/lecture-07.md#slide_0731)低 · [0732](../knowledge/pages/lecture-07.md#slide_0732)低 · [0733](../knowledge/pages/lecture-07.md#slide_0733)低 · [0734](../knowledge/pages/lecture-07.md#slide_0734)低 |
| [0739](../knowledge/pages/lecture-07.md#slide_0739)–[0771](../knowledge/pages/lecture-07.md#slide_0771) | Triton Python API、MLIR 与调试 | 31 | [0739](../knowledge/pages/lecture-07.md#slide_0739)低 · [0746](../knowledge/pages/lecture-07.md#slide_0746)低 · [0747](../knowledge/pages/lecture-07.md#slide_0747)低 · [0749](../knowledge/pages/lecture-07.md#slide_0749)低 · [0766](../knowledge/pages/lecture-07.md#slide_0766)低 |
| [0773](../knowledge/pages/lecture-07.md#slide_0773)–[0784](../knowledge/pages/lecture-07.md#slide_0784) | TileLang、cuTile 与 TileGym | 11 | [0775](../knowledge/pages/lecture-07.md#slide_0775)低 · [0781](../knowledge/pages/lecture-07.md#slide_0781)低 |

### 第八、九课 · GPU架构简介（二）

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0788](../knowledge/pages/lecture-08.md#slide_0788)–[0810](../knowledge/pages/lecture-08.md#slide_0810) | 单循环近似与 SIMT 掩码 | 22 | [0788](../knowledge/pages/lecture-08.md#slide_0788)疑 · [0797](../knowledge/pages/lecture-08.md#slide_0797)低 · [0798](../knowledge/pages/lecture-08.md#slide_0798)低 · [0801](../knowledge/pages/lecture-08.md#slide_0801)低 · [0806](figures/slide_0806.png)疑低 · [0808](figures/slide_0808.png)疑低 |
| [0812](../knowledge/pages/lecture-08.md#slide_0812)–[0860](../knowledge/pages/lecture-08.md#slide_0860) | SIMT 死锁、无栈架构与汇合 | 48 | [0821](../knowledge/pages/lecture-08.md#slide_0821)低 · [0834](../knowledge/pages/lecture-08.md#slide_0834)低码 · [0836](../knowledge/pages/lecture-08.md#slide_0836)疑低码 · [0838](../knowledge/pages/lecture-08.md#slide_0838)低码 · [0840](../knowledge/pages/lecture-08.md#slide_0840)低 · [0842](../knowledge/pages/lecture-08.md#slide_0842)低 |
| [0862](../knowledge/pages/lecture-08.md#slide_0862)–[0889](../knowledge/pages/lecture-08.md#slide_0889) | 双循环近似与记分板 | 28 | — |
| [0891](../knowledge/pages/lecture-08.md#slide_0891)–[0924](../knowledge/pages/lecture-08.md#slide_0924) | 三循环近似、寄存器分 Bank 与时序 | 34 | [0899](../knowledge/pages/lecture-08.md#slide_0899)低 · [0904](../knowledge/pages/lecture-08.md#slide_0904)低 · [0905](../knowledge/pages/lecture-08.md#slide_0905)疑 · [0909](../knowledge/pages/lecture-08.md#slide_0909)疑低 |
| [0926](../knowledge/pages/lecture-08.md#slide_0926)–[0965](../knowledge/pages/lecture-08.md#slide_0965) | 操作数收集器与重排寄存器布局 | 40 | [0926](../knowledge/pages/lecture-08.md#slide_0926)低 · [0938](../knowledge/pages/lecture-08.md#slide_0938)疑 · [0948](figures/slide_0948.png)疑低 |
| [0967](../knowledge/pages/lecture-08.md#slide_0967)–[0975](../knowledge/pages/lecture-08.md#slide_0975) | 结构冒险与指令重放 | 9 | — |

### 第十、十一课 · GPU架构简介（三）

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [0979](../knowledge/pages/lecture-09.md#slide_0979)–[1053](../knowledge/pages/lecture-09.md#slide_1053) | 分支发散与 Warp Compaction | 74 | [1028](../knowledge/pages/lecture-09.md#slide_1028)低 · [1049](../knowledge/pages/lecture-09.md#slide_1049)低 · [1051](../knowledge/pages/lecture-09.md#slide_1051)低 |
| [1055](../knowledge/pages/lecture-09.md#slide_1055)–[1103](../knowledge/pages/lecture-09.md#slide_1103) | Warp 内多路径管理 | 49 | [1060](../knowledge/pages/lecture-09.md#slide_1060)低 · [1068](../knowledge/pages/lecture-09.md#slide_1068)低 · [1071](../knowledge/pages/lecture-09.md#slide_1071)低 |
| [1105](../knowledge/pages/lecture-09.md#slide_1105)–[1130](../knowledge/pages/lecture-09.md#slide_1130) | MIMD 执行 | 26 | [1128](../knowledge/pages/lecture-09.md#slide_1128)低 |
| [1132](../knowledge/pages/lecture-09.md#slide_1132)–[1166](../knowledge/pages/lecture-09.md#slide_1166) | 分支发散管理的复杂度与代价 | 35 | — |
| [1168](../knowledge/pages/lecture-09.md#slide_1168)–[1215](../knowledge/pages/lecture-09.md#slide_1215) | 标量化、统一变量与仿射变量检测 | 47 | [1172](../knowledge/pages/lecture-09.md#slide_1172)码 · [1182](../knowledge/pages/lecture-09.md#slide_1182)码 · [1183](../knowledge/pages/lecture-09.md#slide_1183)码 · [1184](../knowledge/pages/lecture-09.md#slide_1184)码 · [1190](../knowledge/pages/lecture-09.md#slide_1190)码 · [1191](../knowledge/pages/lecture-09.md#slide_1191)码 · [1193](../knowledge/pages/lecture-09.md#slide_1193)码 · [1195](../knowledge/pages/lecture-09.md#slide_1195)低 · [1197](../knowledge/pages/lecture-09.md#slide_1197)低 |
| [1217](../knowledge/pages/lecture-09.md#slide_1217)–[1252](../knowledge/pages/lecture-09.md#slide_1252) | 统一与仿射变量的利用 | 36 | [1240](../knowledge/pages/lecture-09.md#slide_1240)低 |
| [1254](../knowledge/pages/lecture-09.md#slide_1254)–[1283](../knowledge/pages/lecture-09.md#slide_1283) | 寄存器文件层次 | 29 | — |
| [1285](../knowledge/pages/lecture-09.md#slide_1285)–[1303](../knowledge/pages/lecture-09.md#slide_1303) | 寄存器低功耗管理与虚拟化 | 18 | — |
| [1305](../knowledge/pages/lecture-09.md#slide_1305)–[1322](../knowledge/pages/lecture-09.md#slide_1322) | 分区寄存器文件与 RegLess | 17 | — |

### 第十三、十四课 · GPU架构简介（四）

| 原图范围 | 主题 | 正文页数 | 先核对这些页 |
|---|---|---:|---|
| [1326](../knowledge/pages/lecture-10.md#slide_1326)–[1338](../knowledge/pages/lecture-10.md#slide_1338) | Scratchpad 与 L1 数据缓存 | 13 | — |
| [1339](../knowledge/pages/lecture-10.md#slide_1339)–[1359](../knowledge/pages/lecture-10.md#slide_1359) | 共享内存访问与重放 | 21 | — |
| [1360](../knowledge/pages/lecture-10.md#slide_1360)–[1382](../knowledge/pages/lecture-10.md#slide_1382) | 缓存读操作与缺失处理 | 23 | — |
| [1383](../knowledge/pages/lecture-10.md#slide_1383)–[1390](../knowledge/pages/lecture-10.md#slide_1390) | 缓存写操作 | 8 | [1385](../knowledge/pages/lecture-10.md#slide_1385)低 |
| [1392](../knowledge/pages/lecture-10.md#slide_1392)–[1401](../knowledge/pages/lecture-10.md#slide_1401) | 纹理缓存、片上互连与内存分区 | 7 | — |
| [1403](../knowledge/pages/lecture-10.md#slide_1403)–[1409](../knowledge/pages/lecture-10.md#slide_1409) | L2 与原子操作 | 6 | [1404](../knowledge/pages/lecture-10.md#slide_1404)低 |
| [1411](../knowledge/pages/lecture-10.md#slide_1411)–[1420](../knowledge/pages/lecture-10.md#slide_1420) | 内存访问调度与 DRAM 行缓冲 | 10 | — |
