# R03 — Wide display and recessed Hall design direction

Status: user-authorized direction; dimensions and fabrication remain under review. Date: 2026-10-25.

## Controlled requirements

- **AD-MR-FLIP-04**: Maximize usable flip-display width within each slot. Adapt the downloaded drum, axle, bridge and flaps as a system; preserve bearing bores, gear geometry and flap-pivot end details. Report the width occupied by transmission, sensing and assembly clearance separately. A wider stationary NFC card is not implied by this change.
- **AD-MR-HALL-03**: Install the existing 12 × 18 mm Hall probe PCB vertically in a recessed side carrier. Expose only the sensing head through the drum-facing aperture. Place the wiring connector toward the rear, clear of the moving flaps.
- **AD-MR-HALL-04**: Model the exact BOM DRV5023AJELPGMQ1 LPG package with three individually formed 90° leads. Preserve pad order and 1.27 mm pitch. Support the package and PCB mechanically; the leads shall not carry mounting or adjustment loads. Qualify bend tooling, radius, straight length, insulation and soldering sequence before fabrication release.
- **AD-MR-HALL-05**: Put one retained magnet on the rotating drum-side carrier. Orient its south pole toward the sensor's marked face at home. Set and lock the gap by translating the complete PCB/head carrier; do not repeatedly bend the leads to adjust it. Validate worst-case triggering and release over a full revolution.

## R03 implemented study

The 24-flap iz2k source is widened axially from 30 to 82 mm. The central span is extended; the outer 5 mm at each original end is translated without scaling, preserving pivot-end details. Bearings, holder disks and drive gears retain their radial dimensions. This is a source derivative, not the original MakerWorld model and not an accepted manufacturing design.

The Hall board is in the YZ plane, with its 18 mm dimension extending toward the rear. The device is rotated in that plane so the three pin positions match the unchanged board pads after 90° forming. The lead centerline bend radius is a **1.0 mm design target**, with **5.175 mm straight length before the bend** and about **10.686 mm modeled lead length**. These are design choices, not a TI-approved forming specification. The official LPG package drawing provides nominal package geometry; it does not approve this custom assembly process.

The sensor face remains normal to X, beside the drum. The nominal nearest-surface magnet gap is **1.7 mm**, not a verified sensing distance. The fixed shelf and slotted carriage are distinct components. The rear cover, PCB retention, screw stack and connector mating envelope still require completion and verification. The complete module includes the motor below the lid and a three-gear transmission; motor and drive gear are rephased together by 5° to remove the modeled tooth overlap.

**82 mm is a first review width, not a proven optimum or frozen limit.** Continue reducing side hardware and checking printable stiffness before freezing it. Original flap height is retained in this revision; the earlier 80 × 60 mm display-envelope target has not been satisfied by this derivative. The overall width, visible active area and total enclosure height remain open design-review items.

Verification evidence: native Fusion archive, STEP review export, three orthographic views, Hall cutaway, and `cad/reference/iz2k-flip-clock/derived/r03-static-qa.json`. A static check does not validate flap-release dynamics, magnetic operation, wear or printed fit.

Official input: https://www.ti.com/lit/ds/symlink/drv5023-q1.pdf (LPG0003A package drawing). Author source: https://github.com/iz2k/flip-clock at commit 02f817494826135370f09070afe1a68fa1b2915c.

## 中文对应

用户新增的原则是优先扩大每槽翻片显示的有效宽度，同时缩减两侧传动、支撑、检测与装配占宽。本次修改对象是翻页显示机构；可插拔的 NFC 定制卡片保持独立。

- **AD-MR-FLIP-04**：成套加宽转鼓、轴、横梁和全部翻片；轴承孔、齿形及翻片端部铰接结构不能按比例放大。分别记录显示与两侧机构的宽度预算。
- **AD-MR-HALL-03**：现有 12 × 18 mm 探头板在侧面凹腔中竖直安装；朝转鼓的一侧只露出传感器头。长边沿前后方向展开，插接端放在后方，避开翻片。
- **AD-MR-HALL-04**：按 BOM 的 DRV5023AJELPGMQ1 建模三根 90° 折弯引脚，保持引脚顺序与 1.27 mm 间距。PCB 和封装各有机械支撑，引脚不承担安装或调节载荷。折弯工装、半径、直段、绝缘与先成形后焊接工序须验证。
- **AD-MR-HALL-05**：磁铁固定并防脱于随转鼓旋转的侧盘，归零时南极朝传感器标记面。间隙调节应整体移动并锁紧探头组件，不靠反复弯脚。验证完整一圈的触发、释放及最差间隙。

R03 将下载机构的 24 张翻片从 30 mm 加宽到 82 mm；只延长中央跨距，原两端各 5 mm 的铰接细节保持尺寸。Hall 小板转入 YZ 平面，18 mm 长边向后延伸；传感器头在板平面内转向以匹配原孔位，三根引脚再折向 PCB。目标折弯中心半径为 1.0 mm，折弯前直段 5.175 mm，总引脚路径约 10.686 mm。这些是设计目标，不是 TI 对本安装方式的批准值。

磁铁到传感器表面的标称最近距离为 1.7 mm，尚未完成磁场或实物验证。固定托架与滑动载架已分开；后盖、PCB 保持方式、完整螺钉组合和插头配对空间仍须完成。电机保持在底座内部，三级齿轮形成两级啮合，电机与主动齿轮共同转过 5° 来修正当前静态模型的齿顶干涉。

82 mm 是首轮审阅尺寸，不是已证明的最大值或冻结尺寸。翻片高度暂沿用下载模型，因此尚未满足此前 80 × 60 mm 的显示包络目标。最终有效显示面积、整机高度、刚度和翻片释放仍需继续核验。原生文件与静态三视图只能证明本次 CAD 结构已建立，不能证明打印或实物验收通过。
