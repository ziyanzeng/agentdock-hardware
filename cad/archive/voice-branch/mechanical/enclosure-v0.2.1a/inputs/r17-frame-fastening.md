# R17 — continuous module frames and base fastening

Status: **intermediate assembly review; not a manufacturing release**. Base: R16. Current archive: `cad/fusion/AgentDock_R17_Frame_Base_Fastening.f3d`. Requirement links: AD-MR-MOT-02, AD-MR-MOT-03, AD-MR-MFG-01. No electrical CAD or electrical BOM change.

## English

Each slot now has one continuous printed frame joining the former R05 motor/idler frame, left support and R13 right support with integral Hall shelf. Two internal splice volumes cross the former Z=78.4323 mm contact plane; all three frames reopen as one solid with one connected lump each. Bearing, drum, gear, leaf and Hall datums are retained. The frame bounds are **112 × 53 × 143 mm**, from Z=3 to 146. This fits within the nominal P1S cube, but orientation, supports, material, brim and print strength remain unqualified.

Twelve bottom-access M3×10 screws now clamp the three frames to the base. Each frame has four side-loaded M3 nut pockets with roofs; screws remain accessible from below. The left/right permanent base and lid joints remain separate from these removable module joints. There are still four main shell pieces forming two final shell assemblies; the three internal frames are additional parts.

| Joint parameter, mm | R17 value / status |
|---|---|
| Slot X offsets | 56.55 / 176.55 / 296.55 |
| Fastener pattern relative to each offset | X=−36 / +50; Y=103 / 142 |
| Global X columns, each used at both Y positions | 20.55, 106.55, 140.55, 226.55, 260.55, 346.55 |
| Base floor / frame foot thickness | 3 / 3; nominal clamp stack 6 |
| Through holes | Ø3.4 |
| Screw candidate | Würth 40243 10; ISO 14581; M3×10; TX10; A2/070 |
| Source head | Ø5.5, height 1.65; 0.4 rim then 90° cone |
| Screw head-face / tip Z | 0.15 / 10.15; recessed face |
| Counterbore rim / cone | Ø5.8 to Z=0.55; source-matched cone to Z=1.8, intersected by through hole |
| Nut candidate | Würth 030093; ISO 4032; brass; AF5.5 × 2.4 |
| Nut position | Z=6..8.4; nominal 1.75 screw projection beyond nut |
| Boss / pocket | Boss Ø10, Z=6..10; pocket AF5.8, Z=6..8.65 |
| Nut loading | From −Y; roof gives 0.25 nominal upper clearance |
| Nut thread representation | Simplified Ø3.2 bore; engagement not simulated |
| Hardware count | 12 screws, 12 nuts; proposed, not purchased |

The original local X=−50/+55 holes are filled in the new frame copies. The new pattern avoids drilling the permanent lap. In the middle slot, the left countersink's nearest X edge is 137.65 mm, leaving 3.35 mm to the lap/recess boundary at X=134.3 mm. The left nut column was moved to X=−36 to clear the motor flange during loading. These are nominal CAD margins, not a manufacturing tolerance analysis.

The screw STEP is an unmodified four-solid supplier file from [Würth CAD](https://cad.wuerth.com/?mandant=1401&cul=de_DE&artnr=PR01_40243__10). Its internal overlaps are retained and compared against each placed copy. The nut is derived from the [Würth 030093 dimension table](https://eshop.wuerth.de/Sechskantmutter-ISO-4032-Messing-blank-MU-6KT-ISO4032-MS-SW55-M3/030093.sku/de/DE/EUR/), not downloaded nut CAD. Supplier metal-joint torque values are not adopted for printed plastic. Actual hardware, material tolerances and torque must be qualified before fabrication release.

### Reopened-archive checks

The exported F3D was reopened. **65 changed/new visible solids versus 2427 others** report no intersections above 0.005 mm³ and no Boolean errors. Cross-component pairs among the new solids are also clear; source-internal screw overlaps match within 0.001 mm³. Three frames and two modified base pieces are each one connected solid.

All twelve Ø4 mm tool-shank envelopes from Z=−25 to 0.05 are clear; the actual TX10 tip/handle is not modeled. Nuts are sampled every 0.5 mm over 8 mm of −Y extraction after removing their screws: **204 sampled positions pass**, establishing a reversible nominal loading path. Each head contacts the base cone when advanced +0.03 mm, while nominal placement has no reported penetration. This is a geometric seating check, not clamp-load analysis. Hall cover/probe extraction is rechecked at **102 sampled positions** against the updated assembly; head capture criteria also remain satisfied. Whole-module extraction and the lid-removal sequence are not yet closed.

The 72 leaves, three 4 mm front reading gaps, three 12 mm NFC exposures and prior transmission remain unchanged. AD-ICD-FFC-001 and AD-ICD-SW-001 stay open. Motor-ear fasteners, bearing and shaft axial retention, bridge attachment, full leaf release/stop motion, voice push-push mechanism, NFC latch, optics, acoustic sealing and complete harnesses remain to be completed or qualified. This revision does not complete the overall first-assembly goal.

### Assembly sequence for this joint

1. Glue and cure the base halves using the permanent-joint process, still to be qualified. Keep the removable joints free of adhesive.
2. Load four nuts from the −Y side of each frame's pockets before fastening; the pockets restrain vertical escape and rotation nominally, but lateral retention before screw insertion is not positive.
3. Place the frame feet on the base, align the four through holes and start the M3×10 screws from below. Support the assembly during inversion. Do not apply a supplier metal-joint torque to the printed seat.
4. Confirm head seating, full nut engagement and no local cracking with actual parts. Set final torque only after printed-joint testing.
5. Removing these twelve screws releases the modeled base joints. It does not, by itself, establish that complete modules can be extracted through the current lid/openings.

Evidence: [sources](../cad/evidence/r17-hardware-sources.json), [inspection](../cad/fusion/r17-inspection.json), [integration](../cad/fusion/r17-integration.json), [reopen QA](../cad/fusion/r17-reopen-qa.json), [module view](../cad/fusion/R17_single_module.png), [frame/base view](../cad/fusion/R17_frame_base.png), [joint section](../cad/fusion/R17_fastener_section.png). In the diagnostic section, blue is the frame, light gray is the base, orange is the screw and dark gray is the nut. The section uses temporary copies, excluded from the product archive.

## 中文

本轮把每槽原 R05 下机架、左支柱和 R13 带 Hall 固定台的右支柱连成一个打印件。两处内部连接跨过原先 Z=78.4323 mm 的接触面；重新打开归档后，三套机架均为一个实体、一个连通体。轴承、鼓轴、齿轮、翻片及 Hall 基准保持不变。每套机架包络为 **112×53×143 mm**，Z=3..146；在 P1S 标称空间内，但打印朝向、支撑、材料、裙边和强度仍未验证。

新增十二颗从底面操作的 M3×10 螺钉，每槽四颗，将机架夹紧在底座上。螺母从侧面装入带顶壁的防转口袋。模块螺钉连接与左右壳体的永久胶接分开；仍为四个外壳主件、胶接后两个总成，三套内部机架另计。上表为中英文共用参数及采购状态。

新机架副本填平原局部 X=−50/+55 孔，改为 X=−36/+50、Y=103/142。中间槽位左沉孔最近边缘为 X=137.65 mm，与永久搭接/凹槽边界 X=134.3 mm 相距 3.35 mm。左螺母列进一步右移至 X=−36，给电机法兰旁的装入路径留出空间；这些为标称 CAD 净空，尚未完成制造公差分析。

螺钉使用未修改的四实体原厂 STEP，保留源文件内部交叠并逐份比较。螺母按 Würth 030093 厂家尺寸表建立，**不是下载的厂家螺母 CAD**；螺纹用 Ø3.2 简化内孔表示，没有模拟啮合。十二颗螺钉及十二颗螺母均为候选，未采购。厂家针对金属连接的拧紧力矩不能直接用于打印塑料，须通过实际材料和连接试验确定。

### 归档重开核验

重开 F3D 后，**65 个新增/修改可见实体对其余 2427 个实体**，无超过 0.005 mm³ 的相交、无布尔检查错误；新增件之间的跨组件检查也通过。螺钉源模型内部交叠在 0.001 mm³ 数值容差内保持一致。三套机架和两块修改底座各为单一连通实体。

十二条 Ø4 mm 工具杆包络（Z=−25..0.05）均可到达底面；没有建模实际 TX10 批头及手柄。去除对应螺钉后，螺母沿 −Y 每 0.5 mm 采样、共 8 mm 行程，**204 个位置均通过**，表明标称装入/退出路径可用。各螺钉名义位置无报告穿透，向内推进 0.03 mm 时均接触底座锥面；这验证几何坐落，不验证夹紧力。对更新总成重复 **102 个 Hall 后盖/探头拆出位置**检查及探头包覆约束，结果通过。整套模块拆出和上盖移除顺序仍未闭合。

保持 72 片翻片、三处 4 mm 下缘间隙、三处 12 mm NFC 外露及原传动方案。排线问题 AD-ICD-FFC-001 和按钮引脚问题 AD-ICD-SW-001 继续开放。电机安装耳紧固、轴承/轴系轴向限位、顶部桥架固定、完整翻片释放/止挡、语音 push-push、NFC 锁止、导光、声学密封及完整线束仍需完成或验证，整体初版建模目标未完成。

### 这处连接的装配顺序

1. 按待验证的永久胶接工艺把底座左右件胶合、固化，避免胶进入可拆连接。
2. 每槽四颗螺母先从 −Y 侧装入口袋。顶部和侧壁提供标称竖向限位及防转，未装螺钉前仍可能从侧向滑出。
3. 机架底脚放到基座上、对准四孔，从下方装入 M3×10；翻转操作时支撑总成，不能套用金属连接力矩。
4. 用实物确认沉头坐落、螺母有效啮合和局部无裂纹，经打印连接试验后才定最终力矩。
5. 拆除十二颗螺钉可解除本轮建模的底座连接，但不等于已证明完整模块可穿过现有上盖开口取出。

证据链接与英文共用。诊断剖面中蓝色为机架、浅灰为底座、橙色为螺钉、深灰为螺母；剖面使用临时副本，不加入整机归档。正式 Word/PDF 需求文件和带尺寸工程图尚未重发，本页是当前审阅版的设计增补。
