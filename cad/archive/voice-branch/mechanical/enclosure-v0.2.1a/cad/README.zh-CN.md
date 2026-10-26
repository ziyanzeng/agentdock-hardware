# AgentDock R26 CAD 审阅

[English](README.md) · [需求包](../README.md)

**R28 独立机械试件：**[操作图解与试印说明](../prototypes/R28-spring-free/START-HERE.html)。两种 NFC 保持机构及两种打印弹臂按钮对照，提供 F3D/STEP/STL/3MF。B1/B2 是 112 × 86 mm 的大尺寸原理试验台，尚非装机按钮；实物循环及整机配合未验证。整机基线仍为 R26。

**当前版本：R26，三个槽位增加弧形磁铁压盖、防转螺母和带键槽胶固空间。** [结构与核验说明](../inputs/r26-magnet-retention.md)。静态、旋转及维护抽样通过，Hall间距保持1.7 mm、翻牌下缘间距4 mm。胶接/磁极验证、剩余BOM来源、完整翻片动作、语音锁止和全部走线继续开放。

## 打开这些文件

| 文件 | 用途 |
|---|---|
| [R26 Fusion 原生档案](fusion/AgentDock_R26_Magnet_Retention_Review.f3d) | 三槽紧凑机构、72 片、内埋电机、后偏中间齿轮、Hall、低外露 NFC 卡、实际 PCB 实体与四个外壳主件 |
| [R26 STEP](fusion/AgentDock_R26_Magnet_Retention_Review.step.gz) | 交换几何 |
| [正视](fusion/R26_front.png) · [顶视](fusion/R26_top.png) · [右视](fusion/R26_right.png) · [轴测](fusion/R26_iso.png) · [R20单槽](fusion/R20_single_module.png) · [惰轮组合局部](fusion/R20_idler_stack.png) · [传动侧视](fusion/R20_drive_side.png) | Fusion 原生图像 |
| [R05 中英文设计补充件](../inputs/r05-compact-display.md) | 尺寸、计算、净空及证据边界 |
| [单槽紧凑机构](reference/iz2k-flip-clock/derived/module24_compact82x30_hall_r05.f3d) | 独立机构评审 |
| [参数化齿轮组](reference/iz2k-flip-clock/derived/R05_gearset_parametric.f3d) | Autodesk 原生齿轮特征 |

总装采用直接 B-Rep 组件，并非完全参数化产品。可复现脚本为 [r26_magnet_retention.py](../tools/AgentDockR01/r26_magnet_retention.py)，由已注册的 AgentDockR01 启动。[保存状态](fusion/r26-active-document.json)记录当前云文件身份；本地档案为明确的评审文件。

## 尺寸与核验范围

塑料底座外底面为 Z=0，脚垫最低 −2。上盖顶面 Z=71，正面阅读翻片下缘 Z=75，横梁最高 Z=146。因此外露机构高 **75 mm**、桌面至最高处 **148 mm**，比 R04 低约 60 mm。每片仍为 **82×30×0.5 mm**，每槽 24 片；铰接节圆 Ø13、端盘 Ø16。Hall 随鼓轴下降，标称磁铁间隙仍为 1.7 mm。

电机与鼓轴均位于 Y=127，Z 分别为 55.003/106.432。中间轴后移到 Y=144.547、Z=68.273。模数 1 齿轮为 **20/24/60 齿**，轴距 **22/42 mm**，保持 **3:1** 减速。上盖增加后排翻片及中间轴肩螺钉通道；跨永久搭接时同时处理左右盖件。

NFC 卡片缩为 **42×45×4 mm**，露出 **12 mm**；插入底面、标签中心和锁止缺口位置不变，纸标签凹位改为 **34×8 mm**。正面投影中央仍可能遮住下翻片约 8 mm 高。握持、标签可读性、卡片锁止和 RF 仍须实物验证。

[单槽静态证据](reference/iz2k-flip-clock/derived/r05-static-qa.json)检查 77 个可见实体，未发现超过 0.005 mm³ 的交叠。[齿轮证据](reference/iz2k-flip-clock/derived/r05-gear-cycle-qa.json)检查一齿周期 37 个位置，报告交叠为零。[重开总装证据](fusion/r05-reopen-qa.json)确认 72 片及 3 处 4 mm 间距；234 个新增机构/卡片实体对其余 1131 个可见实体未报告交叠。范围不含所有其他零件互相之间，也不证明动态释放。首次肩螺钉/上盖冲突及修正记录保存在 `evidence/superseded-progress/`。

## 来源与未完成项

[原 HTML 示意图](../visualization/agentdock-enclosure-review.html)保持字节一致、保留 CSP 和沙盒，SHA-256 为 `14a33021cd38f9640c4ed3906098e44858f14a9c1226767ef6e80d16e3674203`。

当前 KiCad 导入实体数为主板 704、Voice A 349、MIC-A 36；这是几何数量，不是器件数量。[覆盖证据](evidence/fitted-cad-coverage.json)记录 182 个应装实例、51 个 MPN，使用 27 个原生封装模型，不能称为 51 个独立核实的厂家 CAD。

完整机构来自 [iz2k/flip-clock](https://github.com/iz2k/flip-clock)，提交 `02f817494826135370f09070afe1a68fa1b2915c`，源文件和依据保存在 `reference/iz2k-flip-clock/`。它是无法取得的 MakerWorld 908946 文件的明确替代参考；R05 进行了显著改造，电机参考仍未与已购 ELEGOO 批次核实。

四个准确型号 Hirose 厂家 STEP 已替换原通用连接器几何。[R07 重开核验](fusion/r07-reopen-qa.json)确认三处 4 mm 间隙、72 片翻片及零报告连接器对其余实体交叠。现选 Type A 排线存在未闭合的引脚反序问题，见 [R07](../inputs/r07-exact-connectors.md)。R06 已导入三块公开 ULN2003 参考（每块 16 个实体）及每组五个实体的 NKK 标称推导件。驱动板未与已购 ELEGOO 批次对应；NKK 推导件不是厂家 CAD。RC522 候选仍只有草图。[R06 检查记录](fusion/r06-reopen-qa.json)中，新增接口、载架及支架无报告交叠，按钮 51 个姿态无报告碰撞；实物与锁止功能尚未验收。[驱动板局部](fusion/R06_driver_detail.png) · [按钮局部](fusion/R06_selector_detail.png)。

完整翻页释放/止挡、扭矩与温升、打印配合、轴向防脱、轴承/紧固件堆叠、电机与桥架夹紧效果验证、打印机架强度、Hall 成形与固定、语音 push-push、卡片锁止寿命、麦克风密封、导光和完整线束/插接/维修空间仍未完成或未经实物核实。静态导出不等于实物验收。

Rev 0.1 Word/PDF 仍为历史稿，可编辑追踪表现为 53 条需求。R03/R04 补充件保留，当前高度及传动以 [R05](../inputs/r05-compact-display.md) 为准。旧入口文档及哈希保存在 R05 笔记和 superseded-progress 目录。

R08 在 17 个应装器件实例中新增 91 个厂家实体。[重开证据](fusion/r08-reopen-qa.json)中新增件对其余总成无报告交叠；电容内部两处交叠与未修改的源模型一致。4 mm 下缘及 12 mm NFC 外露保持。[PCB 局部](fusion/R08_pcb_detail.png) · [完整需求审计](evidence/r08-completion-audit.json)。准确厂家 CAD 覆盖和完整首轮总成目标仍未完成。

R09 原生档案重开核验：9 个麦克风实体对 1492 个其余可见实体，无超过 0.005 mm³ 的相交；声孔中心对齐，6 个焊盘每轴最大差异 0.005 mm，72 片翻片、3 个 4 mm 阅读间隙及 3 个 12 mm NFC 外露量保留。[核验](fusion/r09-reopen-qa.json) · [采购证据](evidence/mic-digikey-availability-2026-10-25.json)。

R10 重开核验：774 个新增电阻实体对 1415 个其余可见实体，无超过 0.005 mm³ 的相交或检查错误。86 个实例的坐标、方向及贴板高度均与原生 PCB 对应；72 片翻片、3 个 4 mm 间隙及 3 个 12 mm NFC 外露量保留。[核验](fusion/r10-reopen-qa.json) · [主板](fusion/R10_main_detail.png) · [Voice A](fusion/R10_voice_detail.png) · [来源记录](evidence/r10-passive-downloads.json)。

R11 原生档案重开核验：56 个新增实体对 2182 个其余实体，七处原生位置及 48 个引脚底部投影均通过；未报告超过 0.005 mm³ 的相交或计算错误。投影检查不等于焊接验收。[核验](fusion/r11-reopen-qa.json) · [主板](fusion/R11_main_detail.png) · [Voice A](fusion/R11_voice_detail.png) · [TI 批次状态](evidence/r11-ti-batch-status.json)。

R12 用准确 TI 关联塑封体和派生折弯引脚替换三个名义 Hall。重开检查 12 个新实体对 2226 个其余实体，无超过 0.005 mm³ 的相交；9 处真实引脚截面对准原生孔，3 处实测模型磁铁间隙均为 1.7 mm。公差、折弯、固定和磁场验证仍未闭合。[核验](fusion/r12-reopen-qa.json) · [Hall 局部](fusion/R12_hall_detail.png) · [Hall 顶视](fusion/R12_hall_top.png) · [单槽剖开视图](fusion/R12_module_cutaway.png) · [TI 批次状态](evidence/r12-ti-batch-status.json)。

R13 重开检查 57 个新增实体与其余 2226 个实体，未报告超过 0.005 mm³ 的跨组件干涉。9 个打印件均为单一连续实体。三槽后盖与应装探头组件均按 0.5 mm 步长抽出 8 mm 检查；取出单槽后 12 个工具包络通过。整机装配状态下，侧向工具会碰到相邻槽位。保留源螺钉内部交叠，与源文件比较的数值容差为 0.001 mm³。引脚成形、调整行程、夹紧载荷、打印配合及磁检测仍未验收。[QA](fusion/r13-reopen-qa.json) · [Hall 开盖](fusion/R13_hall_open.png) · [Hall 合盖](fusion/R13_hall_closed.png) · [单槽](fusion/R13_single_module.png) · [R13 完成度核查](evidence/r13-completion-audit.json)。

R14 重开检查 68 个新增厂家实体与其余 2277 个实体；六处位置及 60 个引脚底部投影全部通过，未报告超过 0.005 mm³ 的相交或计算错误，源模型内部交叠核对通过。这不代表焊接或最大封装公差已验收。[核验](fusion/r14-reopen-qa.json) · [主板](fusion/R14_main_detail.png) · [Voice A](fusion/R14_voice_detail.png) · [TI 批次](evidence/r14-ti-batch-status.json) · [R14 完成度核查](evidence/r14-completion-audit.json)。

R15 重开检查 124 个 KEMET 源实体与其余 2314 个实体；31 处位置、源交叠比较和紧凑尺寸检查全部通过。重复执行的 Hall 抽出、限位及工具检查通过。此批使用最大封装尺寸，与其他来源的标称几何明确区分。[核验](fusion/r15-reopen-qa.json) · [主板](fusion/R15_main_detail.png) · [Voice A](fusion/R15_voice_detail.png) · [Voice A](fusion/R16_voice_detail.png) · [按钮剖面](fusion/R16_SW4_hole_section.png) · [当前完成度核查](evidence/r15-completion-audit.json)。

R16 保留厂家原几何。重开后检查两份新增实体与其余 2436 个实体：位置、高度、源体积及紧凑布局通过；八根引脚的完整板厚贯穿检查未通过。报告的 18 对相交均定位于下侧孔壁问题（两对板基材、十六对铜实体），未报告其他新增相交或运算错误。自由状态弯脚插装时是否变形仍待验证，未修改 PCB、采购或宣称装配合格。[QA](fusion/r16-reopen-qa.json) · [接口问题及关闭方法](../inputs/r16-tactile-switches.md) · [R16 完成度审计](evidence/r16-completion-audit.json)。

R17 重开检查 65 个新增/修改实体对其余 2427 个实体，无超过 0.005 mm³ 的相交或布尔错误。三套机架及两块底座各为一个连通体；十二条工具杆通道、204 个螺母装入位置及十二处沉头坐落检查均通过，Hall 拆出复核通过 102 个采样位置。螺钉源文件内部交叠保留。这些标称几何检查不代表打印配合、夹紧力、螺纹啮合或整套模块拆出验收。[核验](fusion/r17-reopen-qa.json) · [增补](../inputs/r17-frame-fastening.md) · [当前完成度审计](evidence/r17-completion-audit.json)。

R18 归档重开检查 60 个新增/修改实体与 2486 个其他可见实体，未报告 >0.005 mm³ 的新增跨零件干涉或布尔计算错误。六个机架/桥架打印实体均连通；十二组厂家螺钉双向差集均为零，300 个螺钉退出位置、204 个螺母退出位置、十二个工具杆与十二个头部承压检查通过。电机可达性仅针对取出的单槽模块，桥架针对完整装配。紧凑显示尺寸和 Hall 维护/捕获检查保持通过。实物预紧力、公差、强度及整模块/上盖拆装仍未验证。[QA](fusion/r18-reopen-qa.json) · [增补](../inputs/r18-mechanism-retention.md) · [当前完成度审计](evidence/r18-completion-audit.json)。

R19 归档重开核验 125 个新增/修改实体对其余 2493 个实体，未报告超过 0.005 mm³ 的新交叠或布尔错误。29 个打印件均为单一连通体，18 组原厂螺钉双向布尔差残余为零。单槽 402 个拆装/工具/接触测试记录、10 个承压接触检查及 72 个输出轴旋转角采样通过。旋转检查排除自由铰接翻片及配对啮合齿轮，不代表完整动力学。整机 Hall 抽出失败已保留；取出单槽后通过。轴承真实公差、材料、夹紧力及整机装配仍待闭合。[QA](fusion/r19-reopen-qa.json) · [增补](../inputs/r19-shaft-bearing-retention.md) · [当前完成度](evidence/r19-completion-audit.json)。


R20核验27个新增/修改实体对2609个其余实体、12组未修改来源、6个连通打印件、155个拆装/工具采样、7个受力/止挡接触及111个联动齿轮姿态。3处厂家螺纹表达重叠明确保留，无未解释的新干涉。隔套为厂家尺寸图推导；实物公差、定心、磨损、防松和整机维护仍未验证。 [QA](fusion/r20-reopen-qa.json) · [Addendum / 补充](../inputs/r20-idler-support.md) · [Audit / 审计](evidence/r20-completion-audit.json).


R21重开后16个当前USB来源焊脚对2620个其余实体无报告干涉或错误。16个原始焊脚均保持不变，并在完整1.6 mm板厚内符合原生Ø0.40 mm钻孔。当前保留原壳体与内部参考；修复来源壳体因首次混合整合发生内部干涉，只作为隐藏对照导入。 [QA](fusion/r21-reopen-qa.json) · [Addendum / 补充](../inputs/r21-usb-source-review.md) · [Audit / 审计](evidence/r21-completion-audit.json).


R26：21个新增/修改实体对其余2719个实体，跨组件无超过0.005 mm³的交叠；六件打印件连通、九个螺钉来源实体不变、72个旋转抽样、285项维护/工具抽样和12项挡止探测通过。[QA](fusion/r26-reopen-qa.json) · [磁铁盖合拢](fusion/R26_magnet_closed.png) · [拆盖](fusion/R26_magnet_open.png) · [当前需求审计](evidence/r26-completion-audit.json)。整机完整建模与实物验收仍未完成。


R27 为独立的[语音按键源机构研究](../inputs/r27-selector-source-study.md)，已取得六个零件并保存四个原生姿态。**整机仍以 R26 为基线。** AD-ICD-VOC-001 记录现有 R06 斜坡可能在尚未锁住时误报选中；取得源模型不代表锁止状态检测已完成。[更新审计](evidence/r27-source-study-audit.json)。
