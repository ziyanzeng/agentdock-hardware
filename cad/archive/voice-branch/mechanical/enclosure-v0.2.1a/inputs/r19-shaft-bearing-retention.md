# R19 — Shaft and bearing retention / 转鼓轴与轴承固定

Status: review geometry; scoped nominal checks passed (2026-10-25). Whole-device service and physical qualification remain open. This addendum supplements R18. It does not release manufacturing or change electrical CAD/BOM. All new hardware is proposed, not purchased.

## English — design definition

R19 keeps the 82 × 30 × 0.5 mm leaves, 24 per slot, Ø16 drum plates and Ø13 hinge circle. The drum axis remains Y127, Z106.432323803 mm. The exposed mechanism top remains Z146, and the front reading leaf remains 4 mm above the Z71 lid. Coordinates below are slot-local X; the three slot offsets are 56.55, 176.55 and 296.55 mm.

| Interface | Nominal review geometry (mm) | Qualification still required |
|---|---|---|
| Shaft | Machined-metal target Ø2.98, D flat at Y126, X−55..53 | Material, straightness, stiffness, flat tolerance, finish and torque |
| D bores | Ø3.08 with flat at Y125.95 | Machining/printing fit and wear; 0.10 diametral and 0.05 flat clearance are nominal targets |
| Bearings | Existing 3×10×4 envelope; left X−45.5..−41.5, right X41.5..45.5 | Exact 623-2RS procurement source, tolerances, shields/seals and fit |
| Outer-race retention | Inner shoulder faces X±41.44; cap faces X±45.56; Ø9.1 clearance | Nominal 0.12 axial float is not a closed worst-case stack; measure and shim/fit |
| Caps | Left X−47..−45.56; right X45.56..46.7; two M2 screws each at Y127, Zaxis±9.5 | Print strength, countersink and nut capture |
| Cap fasteners | Wurth 40242 6 M2×6 ISO14581 source STEP; 030092 AF4×1.6 nuts dimension-derived | Thread engagement, torque and procurement |
| Gear plane | All three gears move −1.9 mm in X to X−49.425104..−47.425104 | Source motor shaft fit and idler axial stack remain open |
| Gear ratio | 20/24/60 teeth, module1, 20° pressure angle, centers22/42; 3:1 reduction unchanged | Actual backlash, tooth printing and motor load |
| Inner-race necks | Ø3.8; left tip X−45.55, right tip X45.55 | Nominal 0.05 gap each, plus bearing float; physical preload/end play unqualified |
| Gear hub | Ø14, X−55..−47.425104; radial clamp center X−52 | Strength and axial holding force |
| Index hub | Ø14, X47..52.6; radial clamp center X49.8 | Magnet pocket/retainer qualification remains open |
| Hub clamps | Wurth 00972 6 M2×6, axis+Y; head undersideY120, tipY126; captive nutY122.15..123.75 | D flat transfers torque; screw supplies axial attachment. Head intentionally clears pocket floor |
| Lid clearance | Expanded idler rotation and shoulder-head envelope by 0.6 mm nominal | Minimum residual wall, lid removal and print tolerance |

The original keyed shaft could not pass through the nominal Ø3 bearing bore. The new D shaft passes axially through the bore and matching drum holes without a protruding key. Only the drum centers are filled and recut; hinge interfaces and leaves are retained. Both bearings move outward 0.5 mm. Independent caps retain the outer races; narrow hub necks face the inner races. The original R18 bodies are hidden in R19 and remain unchanged in the R18 archive.

The clamp nuts load through +Z pockets; cap nuts load from +Y. Bearing service is scoped to a removed slot module after removing the outboard gears/index assembly and Hall module where needed. The widened neighboring hub prevents some Hall probe extractions with all slots installed; retain the full-assembly failure in QA. This is not yet a demonstrated complete enclosure disassembly sequence. The provisional idler shoulder is translated with the gears and remains explicitly unfinished.

The Hall sensor and index magnet remain at their prior locations. Their nominal axial sensing gap remains 1.7 mm. The shaft material and clamp loads can influence magnetic/mechanical behavior and require physical validation.

## Evidence and acceptance boundary

- Source: [Wurth 40242 6](https://cad.wuerth.com/?mandant=1401&cul=de_DE&artnr=PR01_40242__6); [source manifest](../cad/evidence/r19-hardware-sources.json). All three source bodies are retained, including internal source overlap. No vendor fastener is trimmed.
- Reproduction: [Fusion script](../tools/AgentDockR01/r19_shaft.py).
- Current numerical evidence: [reopened-archive QA](../cad/fusion/r19-reopen-qa.json). Check the actual pass fields; a model export alone is not acceptance.
- Source preservation compares transformed source and placed bodies using bidirectional Boolean difference in the same coordinate frame.
- Nominal interference threshold remains 0.005 mm³. Connected printed-body checks and compact invariants are repeated.
- Service tests use explicit discrete translation samples. Output-assembly rotation is sampled every5° against stationary supports/Hall hardware; freely pivoting leaves and meshing companion gears are excluded. This does not verify continuous flap release, gear dynamics or every assembly path.
- AD-ICD-FFC-001 and AD-ICD-SW-001 remain unresolved. No cable procurement substitution or PCB edit is made here.

The initial R19 report is retained under `cad/evidence/superseded-progress/r19-first-pass-*`: moved idler geometry intersected old lid openings, and right countersink cones touched the frame. Geometry was corrected rather than relaxing thresholds.

## 中文 — 设计定义

本轮保持翻片82×30×0.5 mm、每槽24片、转鼓端板Ø16、铰孔分布圆Ø13。转鼓轴心仍为Y127、Z106.432323803，顶部Z146，正面阅读翻片下缘距Z71上盖4 mm。上表X为单槽局部坐标，三槽X偏移分别为56.55、176.55、296.55 mm。

原长凸键轴无法穿过标称Ø3轴承孔，因此改为目标Ø2.98的加工金属D形轴，平面Y126，长度范围X−55..53。配合孔Ø3.08、平面Y125.95；这些是目标间隙，加工/打印误差、强度和磨损仍待验证。转鼓仅填补并重切中心孔，翻片和铰接接口保持。

两轴承向外各移0.5 mm，仍使用3×10×4包络。左轴承X−45.5..−41.5，右轴承X41.5..45.5。机架内挡肩和独立压盖只限制外圈，Ø9.1通孔避开内圈。名义轴向游隙0.12 mm，需要实测和垫片/配合处理；不能认为最坏公差链已闭合。

左压盖X−47..−45.56，右压盖X45.56..46.7，各用两颗M2×6沉头螺钉，中心位于Y127、Z轴心±9.5。螺钉采用Wurth40242 6原始STEP；M2螺母按030092厂家AF4、高1.6尺寸生成。螺母从+Y装入；沉头锥面必要处延伸到机架让位。新增零件均为拟选，未采购。

三只齿轮整体向−X移1.9 mm，新齿轮平面X−49.425104..−47.425104；20/24/60齿、模数1、20°压力角、22/42中心距和3:1减速比保持。为惰轮转动包络和肩轴头部加0.6 mm目标间隙，调整对应上盖开口。惰轮肩轴暂随齿轮移动，完整紧固堆叠尚未完成。

齿轮和索引轮毂使用Ø14中心加强及Ø3.8内圈推力细颈，细颈到轴承内圈各留0.05 mm名义间隙，另需计入轴承游隙。径向M2×6夹紧螺钉沿+Y，头部承面Y120、尾端Y126贴合D轴平面；夹紧力由嵌入金属螺母传递，螺钉头与凹槽底保持间隙。D形配合负责传递转矩，夹紧螺钉负责轴向固定；力矩和保持力需实测。

磁铁、Hall探头位置以及1.7 mm名义检测间隙保持。索引轮毂加厚后重新切出原磁铁孔，不移动感应位置。磁铁盖固定及材料对磁场的影响仍待验证。

轴承维护核验以取出的单槽为范围，拆去外侧齿轮、索引轮和必要的Hall组件后，检查压盖、轴承和D轴拆装路径。加宽后的相邻轮毂会阻碍部分整机状态的Hall抽出路径，QA保留该失败。本范围不等于整机上盖/模块拆卸顺序已验证。原R18几何在新文件中隐藏，R18归档保留。

核验采用0.005 mm³干涉阈值、原厂模型双向布尔差比对、打印件连通性和紧凑尺寸检查。输出轴组件每5°采样一次旋转净空，排除自由铰接翻片与啮合的其他齿轮；不据此宣称完整翻页运动或连续运动通过。查看QA中的实际通过字段。首轮干涉报告已保留，修正几何而未放宽标准。FFC接线顺序冲突AD-ICD-FFC-001和按键插脚配合AD-ICD-SW-001仍待关闭。

## Recorded result / 记录结果

125 new/modified bodies vs2493 other bodies: no new intersection above0.005 mm³. All29 printed bodies connected. All18 source screw groups preserved;402 removed-module service/tool/contact records,10 retention-contact checks and72 output-rotation samples pass. Full-assembly Hall probe extraction fails in slots1/2 at8 mm due to next-slot hubs; removed-module extraction passes. See QA for exact scope and samples.

125个新增/修改实体对其余2493个实体无超阈值新干涉；29个打印件连通，18组原厂螺钉保真。402条单槽拆装/工具/接触记录、10项承压接触及72个输出旋转姿态通过。整机第1/2槽Hall抽出8 mm时碰到相邻轮毂，取出模块后通过；该回归未被隐藏，完整拆盖/模块维护仍待验证。
