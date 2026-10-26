# R20 — Idler support and retention / 惰轮支撑与保持

Status: nominal CAD review, not a fabrication or physical release. Parent: R19. Requirements: AD-MR-MOT-02/03/05, AD-MR-VER-01, AD-MR-JNT-04. Electrical CAD and versioned BOM are unchanged; all new hardware is proposed, not ordered.

## English canonical record

The old M5 shoulder-shaped placeholder is replaced with a clamped sleeve stack. Three unmodified Wurth009801310 ISO7380-1 M3×10 screws, six unmodified Wurth464381603 ISO7089 washers and three unmodified Wurth032293 M3 nuts are integrated. Three HarwinR30-6010302 sleeves are explicitly drawing-derived. The nut CAD was rotated from its source Z-axis into the assembly X-axis. See [source hashes and classifications](../cad/evidence/r20-hardware-sources.json).

The nominal sleeve is Ø4.76 outside, Ø3.30 inside, length3.00±0.10 mm. Harwin's product page gives a different ID3.2; the controlled dimension drawing governs this review. The gear has a Ø5.00 finished-bore target and a2.50 mm hub, giving0.50 mm total nominal axial float and0.12 mm nominal radial clearance. These are design targets; the tolerance chain, sleeve concentricity, screw clearance, friction, wear, clamp force and vibration locking are not qualified. No thread-locking system has been selected.

Slot-local X values (slot offsets56.55/176.55/296.55 mm):

| Feature | X start | X end | Meaning |
|---|---:|---:|---|
| Screw head bearing face | −50.425104 | −50.425104 | Head extends1.65 mm outward;10 mm under-head length |
| Front washer | −50.425104 | −49.925104 | Ø3.2 ID / Ø7 OD /0.5 thickness |
| Sleeve | −49.925104 | −46.925104 | Carries clamp load independently of gear |
| Gear hub | −49.675104 | −47.175104 |2.5 thickness;0.25 nominal end clearance each side |
| Gear teeth | −49.425104 | −47.425104 | Existing2 mm face retained |
| Rear washer | −46.925104 | −46.425104 | Reacts against new frame boss |
| Captive nut | −43.700000 | −41.300000 | AF5.5; side-loading pocket AF5.8 |
| Screw tip | −40.425104 | −40.425104 | Nominal0.874896 mm beyond nut |

The screw clamps the front washer, sleeve, rear washer and frame against the captive nut. The gear turns around the sleeve and is axially retained by the washers. Nut loading is from +Y; screw, front washer, sleeve, gear and rear washer can be removed toward−X on a module removed from the enclosure. A cylindrical Ø3 tool shank represents access to the screw's HS2 socket; actual driver and hand clearance still require review.

All20/24/60 module1 gears,22/42 mm centers, their phases, the3:1 reduction and Y/Z axes remain unchanged. The three72-leaf total arrangement and4 mm lower reading gaps remain. No R20 lid relief was necessary. Four shell main pieces/two permanent pairs and all R19 shell geometry are retained.

### Verification and limits

The exported native archive was reopened.27 new/modified bodies were checked against2609 other visible bodies: no new-to-rest intersection above0.005 mm³ and no Boolean errors. All six new printed frame/gear parts are connected. Twelve source groups have zero bidirectional Boolean residual, confirming unchanged source bodies.

Unmodified supplier thread models use tilted annular representations instead of mating helices. Raw screw/nut overlaps of approximately0.712169 mm³ per slot are retained and reported. The exception is limited to the exact M3 pair, inside the2.4 mm nut threaded span and a1.56 mm radius; it is not a general collision waiver. The original screw also has internal source-body overlap. This geometric representation does not validate real threads or tightening.

155 removed-module service/tool samples, seven clamp/axial-stop contact checks and111 gear poses pass. Gear poses sample0..18° motor angle in0.5° increments at idler axial displacements−0.25/0/+0.25 mm; minimum nominal face overlap is1.75 mm. These are discrete nominal checks, not continuous motion or complete flip-page dynamics.

R19's full-assembly Hall issue is retained: at8 mm extraction, probes in slots1/2 conflict with the neighboring drum hub. Removed-module service is the intended dependency; full module/lid removal remains unfinished. AD-ICD-FFC-001 and AD-ICD-SW-001 remain open. Complete BOM sourcing, magnet retention, flip release, controls, optics/acoustics, harnesses and formal drawing/documents remain goal work.

Evidence: [reopened QA](../cad/fusion/r20-reopen-qa.json), [integration](../cad/fusion/r20-integration.json), [Fusion archive](../cad/fusion/AgentDock_R20_Idler_Support.f3d), [STEP](../cad/fusion/AgentDock_R20_Idler_Support.step.gz), [current cloud identity](../cad/fusion/r20-active-document.json).

## 中文对应记录

本版属于名义几何审阅，不是制造放行或实物验收。继承R19，电路CAD及版本化BOM不变；新增紧固件均为拟选，未采购。

临时M5肩轴占位已替换为可夹紧的隔套组合：3颗Wurth009801310 M3×10低圆头螺钉、6片464381603垫圈、3颗032293 M3螺母均使用未修改的厂家STEP。3个HarwinR30-6010302隔套按厂家尺寸图建立，明确不是下载的厂家CAD。螺母原始轴向为Z，装配时已旋转到X。

隔套图纸外径4.76、内径3.30、长度3.00±0.10 mm；产品网页写内径3.2，保留差异并按图纸建模。齿轮孔目标Ø5.00，轮毂厚2.50，名义轴向总游隙0.50、径向间隙0.12 mm。实际公差链、定心、螺钉间隙、摩擦磨损、夹紧力和振动防松尚未验证，也未选定螺纹防松方案。

上表X值是各槽局部坐标，全局偏移为56.55/176.55/296.55 mm。螺钉承压面−50.425104，前垫圈到−49.925104，隔套到−46.925104，后垫圈到−46.425104。轮毂范围−49.675104..−47.175104，齿面保持−49.425104..−47.425104。螺母范围−43.7..−41.3，螺钉末端−40.425104，名义伸出螺母0.874896 mm。

夹紧力经过前垫圈、隔套、后垫圈和框架，最终由嵌入螺母承受；齿轮绕隔套旋转，垫圈限制轴向。模块取出后，螺母从+Y装入；螺钉、前垫圈、隔套、齿轮和后垫圈依次向−X拆出。Ø3圆柱表示HS2螺丝刀杆通道；真实工具和手部操作仍需验证。

20/24/60齿、模数1、22/42 mm中心距、相位、3:1传动比和轴心Y/Z均保持不变。共72片翻牌及三个4 mm下缘间隙保留。本版不需要增加上盖避让，四个外壳打印主件及永久胶合成两个总成的结构不变。

原生归档重新打开后，27个新增或修改实体对2609个其余可见实体无超过0.005 mm³的新干涉和布尔错误；6个打印框架/齿轮均连通。12组厂家模型双向布尔差体积为零，来源实体未修改。

厂家螺纹采用倾斜环形简化表达，并非真实可配对螺旋。每槽约0.712169 mm³的螺钉/螺母重叠完整保留；例外仅限指定M3配对、2.4 mm螺母螺纹长度及1.56 mm半径内。螺钉源文件本身也有内部实体重叠。这不等于实际螺纹或拧紧效果验收。

155个拆装/工具采样、7个夹紧与轴向止挡接触检查及111个齿轮姿态通过。齿轮检查覆盖惰轮轴向−0.25/0/+0.25 mm，每种位置采样电机0..18°、步进0.5°；名义最小齿面重合宽1.75 mm。离散名义检查不代表连续运动或完整翻页运动已验证。

继续保留R19整机Hall维护问题：槽1/2的探头外移8 mm时与邻槽轮毂相撞，需先取出模块；完整模块和上盖拆装仍未闭合。AD-ICD-FFC-001、AD-ICD-SW-001继续未决。完整BOM来源、磁铁保持、翻页释放、按钮机构、光学声学、线束及正式图纸文档仍需继续完成。
