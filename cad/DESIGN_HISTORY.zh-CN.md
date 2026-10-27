# 机械设计过程与版本索引

[English canonical](DESIGN_HISTORY.md) · **2026-10-26** 根据已保存文件重建。下面是可核实的修订顺序，不虚构云端版本号或每版发生时间。

## 当前应使用哪一版

**R26 是整机评审基线；R29 是符合整机尺寸的独立锁止试件；S01 是 R29 的 P1S／PLA／0.4 mm 条件切片版。** S01 修改打印朝向与工艺，不改变装配几何。尚无实物验收通过的原型。R27、R28 是研究支线，不能因为编号较大就替换整机。

最初 AD-MRS-001／AD-MDD-001 Rev 0.1 Word/PDF 和已发布的 HTML 属于历史概念输入，后续 CAD 与修订说明已改变其中部分几何。原网站不能当成最新制造图。当前入口是[设计细节地图](DESIGN_MAP.zh-CN.md)、[R29 装配说明](prototypes/R29-integrable/README.zh-CN.md)和[S01 打印说明](prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.zh-CN.md)。

## 关键方向为什么改变

1. **必须有完整翻页机构。** 用户否定了初版两片显示占位。MakerWorld 文件未取得后，明确改用保留来源的 iz2k/flip-clock，包含转鼓、翻片、轴、电机与传动；它是替代来源的派生设计，并非 MakerWorld 908946 原文件。
2. **提高显示面积占比，同时保持整体紧凑。** R03 先加宽，R04 同时放大鼓和高度导致过高；R05 保留 82×30 mm 翻片，恢复紧凑鼓并将惰轮后移，正面翻片距上盖目标 4 mm，NFC 卡露出 12 mm。
3. **Hall 必须贴近每个鼓的侧面。** 竖直 PCB、90° 弯脚和埋入式载架节省横向空间。取得真实封装、完成固定结构和验证拆装是不同步骤。
4. **电子状态要能区分“锁住”和“只按住”。** R27 发现旧的滑块高度斜坡会在首次按住时误触发。B3 改为由凸轮锁止分支驱动 NKK 检测开关；自动选路及真实通断仍需实测。
5. **试件要能进入整机。** R28 的 112×86 mm 按钮试验台过大。R29 恢复真实 24 mm 按钮帽、8 mm 行程、卡片大小与安装接口。NFC 改为顶部拨片主动释放，不再靠直接拔出越过卡扣。

## 各版修改与限制

各行链接进入原始详细修订说明，其内继续链接原生模型、来源与核验。下述电子器件“替换”均指机械模型表示，不代表修改电气 BOM。

| 版本 | 修改与原因 | 状态／未闭合事项 |
|---|---|---|
| [R01](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r01-review-corrections-2026-10-25.md) | 初版外壳评审；用户要求完整鼓、内埋电机、传动、鼓侧 Hall。 | 机构占位被否定；保留两份带时间后缀的原生档案。 |
| R02 | 导入的原生台账未发现独立命名的 R02 发行版。 | 不补造版本或批准记录。 |
| [R03](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r03-wide-display-recessed-hall.md) | 每槽 24 片加宽至 82 mm；Hall 板竖直埋入、引脚弯折 90°。 | 1.7 mm 磁间隙为标称目标，折弯及检测未实测。 |
| [R04](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r04-tall-display-transmission.md) | 30 mm 高翻片、大鼓、20/60/60 齿轮、3:1 减速。 | 整体过高被否定；高度与传动由 R05 替代。 |
| [R05](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r05-compact-display.md) | 正面下缘距盖 4 mm，露出机构高 75 mm；卡片 42×45×4、露出 12；20/24/60 后偏惰轮。 | 当前紧凑几何方向；完整翻片释放动态尚未验证。 |
| [R06](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r06-external-boards-controls.md) | 公共 ULN2003 板模型、NKK 检测器与支架；24 mm 帽、8 mm 行程。 | 板型和检测器仍为参考；只看滑块高度的检测后来发现不足。 |
| [R07](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r07-exact-connectors.md) | 准确 Hirose 30／10 芯 FFC 接头替换通用体。 | 取得接头不等于完成 FFC 引脚、弯折和维护核验。 |
| [R08](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r08-vendor-pcb-parts.md) | 厂家排针与 Panasonic 大电容模型。 | 按原生 PCB 刚性放置，不代表到货测量。 |
| [R09](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r09-microphone-procurement.md) | PUI 数字麦克风准确型号模型；增加 DigiKey 快速采购约束。 | 库存为当时记录，不代表当前有货或已收到。 |
| [R10](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r10-vendor-resistors.md) | 86 个已装电阻使用厂家关联 RC0805 模型。 | 共享封装来源，不是 86 种实测零件。 |
| [R11](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r11-ti-packages.md) | 第一批四种 TI 关联模型用于七处器件。 | 区分准确型号和系列封装来源。 |
| [R12](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r12-ti-hall.md) | DRV5023 原封装与引脚根部保留，派生自定义弯脚。 | 弯折工序不是厂家认证。 |
| [R13](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r13-hall-retention.md) | 连通 Hall 载架、后盖、托架、螺钉螺母和抽出通道。 | 拟选紧固件、打印配合和磁性能待验。 |
| [R14](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r14-ti-completion.md) | 再取得六种来源，完成十一种 TI 批次。 | 继续标明包装载体等价与系列封装参考。 |
| [R15](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r15-kemet-capacitors.md) | 七种 KEMET 最大尺寸模型用于 31 处。 | 同为 0805 的准确型号高度不同。 |
| [R16](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r16-tactile-switches.md) | 录音／复位 E-Switch 模型及穿板检查。 | 引脚与板孔配合未闭合；整体实体无法表达独立按压行程。 |
| [R17](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r17-frame-fastening.md) | 每槽机架连为一个实体；底部 M3 紧固到底座。 | 完整机架的打印朝向和强度未验。 |
| [R18](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r18-mechanism-retention.md) | 电机耳座与螺栓、上桥架固定。 | 电机到货批次及实际装配待验。 |
| [R19](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r19-shaft-bearing-retention.md) | D 轴目标、轴承止肩／盖及轴向保持。 | 轴加工、准确轴承来源及最差公差待验。 |
| [R20](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r20-idler-support.md) | 惰轮肩轴占位改为螺钉、垫片、套管、螺母组合。 | 套管配合、摩擦与防松待验。 |
| [R21](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r21-usb-source-review.md) | USB 公共来源比较；保留 KiCad 完整主体，只用来源引脚尾。 | 混合外壳交叠方案被否定，公共金属壳只作参考。 |
| [R22](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r22-card-retention.md) | 卡导轨、悬臂卡扣、底止挡、M3 安装脚。 | 试件中直接拔出的保持方式由 R29 主动释放替代。 |
| [R23](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r23-st-package-review.md) | ST 关联 MCU 模型，比较封装与焊盘。 | 高度和脚宽偏差保留为未决项，不默认为合格。 |
| [R24](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r24-reader-envelope.md) | 读卡板预留由 40×47 修正为 40×60。 | 4 mm 厚度、真实天线／孔位／插接件未量测。 |
| [R25](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r25-magnet-source.md) | 9098 原厂生成磁铁，Ø3×2.5，径向磁化。 | 磁极定向固定及 N35／N35SH 来源差异待验。 |
| [R26](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r26-magnet-retention.md) | 可拆弧形磁铁盖、捕获螺母、胶体防转键；维护姿态检查。 | 当前整机评审基线；胶／材料／磁场／完整运动未验。 |
| [R27](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r27-selector-source-study.md) | 研究 JoelG 心形凸轮，识别首次按住误报选择问题。 | 仅研究；原机构过大，直接缩小会破坏可打印特征。 |
| [R28](archive/voice-branch/mechanical/enclosure-v0.2.1a/prototypes/R28-spring-free/START-HERE.html) | 两种卡保持与两种打印回位按钮台架。 | 112×86 按钮台架过大，只保留作历史。 |
| [R29](prototypes/R29-integrable/README.zh-CN.md) | N3 开放正面、顶部释放；B3 主体宽 35、帽 24、行程 8，锁止分支联动 NKK；1.0／1.2／1.4 弹簧。 | 数字检查通过；自动机构、电气阈值与寿命待实测。 |
| [R29/S01](prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.zh-CN.md) | 官方 Bambu Studio 条件切片；N3 弹臂翻面贴床、必要支撑、降低小特征速度。 | 已切片候选；实际料卷、喷嘴及纹理 PEI 板必须匹配。 |

## R29 内部失败与修正记录

[第一轮](archive/r29-first-review/)、[第二轮](archive/r29-second-review/STATUS.md)、[第三轮](archive/r29-third-review/STATUS.md)、[网格失败样本](archive/r29-mesh-review/STATUS.md)全部保留，不能选择这些文件打印。

- 早期总装核验发现紧固与间隙问题。第二轮的安装脚空腔被后续布尔并集填回，按钮安装翼与压条相交。
- 下一轮仍有螺母角和螺钉尖端交叠；将六角槽旋转 30°、增加孔深，安装基准保持不变。
- 1.0 mm 弹簧根部与安装凸台相切造成非流形网格；为三种厚度统一增加固定端连接腹板，自由弯曲段不变。
- 最终 R29 检查了 81 个滑块位置、105 个规定随动位置和 91 个抽卡位置。自由弹簧与挂钩的 9 mm³ 交叠表示装配预压，不是弹簧变形仿真。
- S01 首轮切片发现 N3 弹臂底面高出根部 0.3 mm；打印输入绕 X 翻转 180°，让根部与长弹臂一起落床，不改零件形状。卡槽导向边需要可拆支撑；切片证据与 CAD 几何检查分开保留。

## 历史保存与后续更新

2026-10-26 卡死恢复阶段保存了 210 份自动恢复文件和 36 份原生缓存。Fusion 恢复后，将当时 153 个打开的文档分别导出并关闭，另有后续 5 份工作文档同样保存关闭。因此[会话索引](archive/live-session-2026-10-26/index.html)有 158 个导出，[磁盘恢复台账](archive/2026-10-26-fusion-recovery/registry.json)有 246 个文件，不能把两类共 404 个文件说成 404 个合格设计。哈希／ZIP 校验只证明文件完整性。

机构几何修改新建 `Rxx`；只改打印朝向、材料、喷嘴或工艺则在对应版本的 `slicing/` 新建 `Sxx`。记录父版、修改原因、接口影响、来源哈希、核验与未决实测。失败试件留存并注明否定原因，不覆盖已接受试件，不按数字大小自动升级。原生 Fusion 保存核验后立即关闭，用时再开。二进制由 Git LFS 跟踪，本地提交不等于远程备份或推送。

## R30 A01–A04 — 独立盖板与底座控制支架

2026-10-27，A01 暴露后侧翻片/底座碰撞（34/132 个采样）。A02 开放避让区并增加固定展示承台；A03 集成 R29 控制件及底座支架；A04 将后缝移出薄碎片、加肋、增加后盖抬升并修改按钮固定通孔。524 个拆盖位置及 546 个控制件周边位置无干涉；原有自由弹簧/预压重叠继续明确保留。原生档案重新打开后的 2,778 实体摘要一致。[版本记录](assemblies/R30-serviceable/README.zh-CN.md)保留失败版及源码快照。整机简化、剩余悬空控制件、线束和制造检查未完成，没有 R30 打印发布。

## 2026-10-27 — 长期 CAD 分支与双端存储

用户要求普通迭代使用同一个分支，通过 commit 追踪版本。CAD 分支更名为 `cad/mechanical-design`，仅重大设计分歧另开分支。第一次成功远端推送保留了截至 `926cc69` 的原有历史；中断的旧名称推送没有创建带版本号的远端分支。

用户同时要求原生模型在 Git 与 Fusion 云端保存。[双端保存流程](SYNC_POLICY.zh-CN.md)、[云端索引](CLOUD_INDEX.zh-CN.md)及输入哈希/云端 ID 对应表明确这一要求。复用现有 AgentDock 项目，保留根目录旧设计。存储同步没有改变整机几何或物理验收状态。[REC/MIC 输入研究](assemblies/R30-serviceable/CONTROL_INTERFACE_STUDY.zh-CN.md)记录后续机械工作，A04 仍是最新原生候选。

## 2026-10-27 — A05–A08 麦克风与外壳评审

A05 下移数字麦克风并建模到底板的短声道。轴向探针通过，但左压片工具空间、底面打印朝向、声学和 FFC 问题仍开放。用户随后要求后盖覆盖翻页机构下方、榫卯防止胶层高度差、加厚壁/盖板、前盖侧面卡扣和圆角。该要求替代相冲突的 A04 外壳决定，记录为 M30-U01–U05。

A06 建立阶梯后盖和机械拼缝，发现三对静态冲突及 23/132 个拆盖碰撞位置；A07 静态通过，但后侧长卡扣仍在 8/132 个位置扫到惰轮螺钉。A08 将后卡扣改为传动机构后方的折返弹性臂，填实底座历史胶缝空隙并恢复两处安装孔，改动外壳静态和 132 个规定拆卸位置均通过。183 个左右榫槽插入位置也通过。各轮原生文件、实际源码、原始碰撞结果及截图均保留。

[A08 当前说明](assemblies/R30-serviceable/README.zh-CN.md)列出最终接口检查和制造边界。R29/S01 独立试印包未改变；整机安装审查、切片及实物验收仍未完成。所有版本继续沿用同一个 `cad/mechanical-design` 分支，并同步到既有私有 Fusion 项目。

## 最新用户修正：可修整的无销连接与简化翻页框架

M30-U06 取代 A08 的接缝实现：取消独立圆孔锁销、带孔锁定凸台及连续封闭长槽。接缝首尾各设短配合段，中间留空，增加入口导向，配合面可用锉刀和砂纸修整，并保留可选滴胶空间。可选燕尾榫、龙凤榫或一体弹性锁止；尺寸与装配路径仍需核验。A08 保留为已保存、已做几何检查的历史候选，不代表连接方案已获认可。

M30-U07 记录用户转述的 TA 评审：简化翻页机构顶部挡片、侧面叠层支架及长孔调节板，减少异形打印件、独立结构片、紧固件及装配接口。保留必要运动件、显示面积与高度、侧置埋入式 Hall、传动功能和上盖独立拆卸。合并框架后仍须有转鼓与翻片的装入路径，轴孔与配合面须方便手工修整。

## A09–A15 后续：无销接缝、简化翻页支撑、前壁麦克风

M30-U08 增加后盖左右/后三面支撑及外侧 Z72 齐平边。A09–A11 保留失败的燕尾/拆盖试案；A12 静态及拆盖通过，但底座/后盖释放后的榫缝插接失败。重开原生时多出四个可见历史电子实体，共同几何一致、额外实体核验通过，显示差异原因未确定。A13 将底座前榫位移至 Y23、后盖接缝移至 X112.5、后锁肩移至 Y145，榫缝弹臂下方开放 2.6 mm 清理空间，并将 Hall 托架并入框架；每槽三类实际干涉在 A14 修正。

A14 每缝两段开放短燕尾，共五个一体锁肩，独立外壳锁销为零。每槽框架/托架/压片从三个打印件降为两个，Hall 紧固件从八件降为两件；三槽共减少三个打印件和十八个紧固件。平直顶梁保留原翻片接触舌，保存执行源码、原生及复制厂家螺钉内部相交原始记录。183 个接缝插接位置、60 个释放形态、132 个拆盖位置和 546 个实际 N3/B3 位置按记录范围通过；本地/云端摘要一致。实物配合、弹臂寿命、完整翻页运动、Hall 工具及磁间隙仍开放。

M30-U09 在工作中被用户修改：撤回顶板麦克风方案，改为底座前壁固定，没有生成顶板原生版。A15 将 MIC 电子实体刚体旋转，朝向 X241.8/Z21.5 的 Ø2.5 前孔，封回原底孔/定位坑。建立 3.8 mm 密封声道、前壁导向、一个平底压框、边缘软垫和两组 M3 螺钉/螺母；拆盖不需要断开麦克风。四阶段维护共 164 个位置、工具空间、132 个拆盖位置及对新支架的 546 个控制件位置通过。首次压框不连通和粗略维护/声道探针失败均保留；Ø0.4 PCB 声路探针和 Ø0.2 封装探针分别核验，解释源模型 Ø0.25 封装声孔。

原 30 mm FFC 不可达。10 芯 76±3 mm 候选预留约 51.43 mm 通道、暂定合计 8 mm 插入预算，最短线长条件剩约 13.57 mm，并另留余线空间。线型/触点映射、扭转、插接、应力释放及加长后的 I²S 仍按 AD-ICD-FFC-001 未验收。未修改 BOM、网络含义、试印包或实物验收。A15 原生及双语当前记录保存在 cad/，同一 CAD 分支/私有 Fusion 项目继续进行正常 Git/LFS 和云端同步。

## A16 后续——Hall 螺母维护与 REC 空间研究

对 A15 原生的保守 9 mm 扳手头检查发现三处 Hall 螺母工具冲突。A16 在现有框架加入短后开防转槽（净高 5.9 mm、厚 3.1 mm），在现有压板加入挡边，原 M3 螺母旋转 30°，不增加打印件或紧固件。不移动电路、传感器/磁铁、前壁麦克风及外壳基准。

改动件静态、369 个螺丝/压板/螺母抽出位置、183 个 Hall 组件抽出位置、六个螺丝刀包络及 132 个盖板位置通过。拆压板并拔线后，每组 33 个 Hall 实体可整体平移抽出，检查前提是单槽模块已独立。螺母在采样 ±9° 首次接触槽壁，轴线被螺丝保持时不能连续转到下一个六角位置；这是几何防转，不是扭矩强度验收。继承对比确认 2,742 个 A15 实体未变；本地重开共 2,751 个实体，摘要一致。

REC 尚未实现。临时原生探测显示斜向杠杆带和输入/输出柱候选通道畅通，但首个支架横梁碰三根 J6/J7 排针。更新研究区分了候选 0.2 理想位移比与安全开关行程，并保留坐落高度、导向、复位、限位及插头空间问题。CONTROL_INTERFACE_STUDY 原 A04 麦克风方向被 A15 实际前壁方案替代。

A16 原生、源码、图片及原始证据存入 cad/ 并同步私有 Fusion；正常 Git/LFS push 沿用 cad/mechanical-design 持续授权。本次未进行 R30 切片、打印、实物力/配合测试、采购或电路源文件修改。R29/S01 仍为条件打印交付，整机装配目标仍未关闭。

## 2026-10-27 — A17–A19 远程 REC，保留前壁 MIC

板上原有选装 J8 与 SW4 并联。A19 在原圆帽下增加同型号 TL1105AF100Q，保留板载 SW4，支座并入已有 B3 支桥，新增可拆导向压框及两组独立 M3 可调止挡。没有修改电路、BOM 或采购；最终两线线束、断开点、绝缘和应力释放仍开放。B3 仍是独立长行程锁止选择键。

A17 螺母向内抽出 3.3 mm 即撞支柱；A18 修正抽出方向，但 6.4 mm 槽允许螺母转动。A19 使用向外开放的 5.9×2.8 mm 槽，六角转 30°；标称固定轴心 ±9° 采样碰壁。开关释放检查也改为保持打印弹臂根部不动。前版原生、构建失败和原始检查全部保留。

A19 静态、五阶段各 41 个维护位置、546 个操作件位置、132 个盖板位置、两个 D6×40 工具包络及 MIC 余线区通过。标称 0.25 mm 行程中，帽接触融合的厂家执行器参考；原始侵入仍保留，不作为执行器运动模拟验收。0.30 mm 时法兰被两颗独立止挡头阻挡。止挡标定/防松、回弹、打印力/配合/寿命及电气通断仍未验收。2,749 个继承实体几何摘要未变，含前壁 MIC 和 A16 Hall 固定；本地与私有云重开均匹配 2,757 个可见实体，未证明精确拓扑等价。

工作前单独归档了用户修改中的 A15 审阅文档，保留打开且未覆盖其云端模型；本次构建/核验文档逐个关闭。A17/A18 为历史，A19 为当前审阅候选，三者均由 Git/LFS 和私有 AgentDock/CAD Review 保存。未进行 R30 切片/打印放行，R29/S01 仍为独立原型条件试印包。
