# R12 Hall package and formed leads / Hall 封装与折弯引脚

R12 replaces all three nominal Hall heads with the exact BOM DRV5023AJELPGMQ1 package obtained through [TI's linked Ultra Librarian page](https://vendor.ultralibrarian.com/TI/embedded/?gpn=DRV5023-Q1&package=LPG&pin=3). Five of the authorized eleven TI sources have now been downloaded; six remain. The original ZIP, STEP and provenance are retained under `cad/vendor/ti-ultralibrarian/DRV5023AJELPGMQ1/`.

The plastic package body is unchanged source geometry. The first straight section of each source lead, including its widened root, is retained. The remaining lead is explicitly a project derivative: a 90-degree bend with a 1 mm neutral radius and a trimmed tail. It is not a purchased factory-formed variant. R11's assembly and electrical BOM remain unchanged.

The [TI datasheet](https://www.ti.com/lit/ds/symlink/drv5023-q1.pdf), pages 4, 10 and 30, supplies the pin convention, marked-face field direction and LPG0003A package drawing. The downloaded model has a 4 × 3.15 × 1.52 mm body and 15.3 mm nominal straight leads. Its chamfered marked face is oriented toward −X, facing the drum-side magnet. Pin 1 is VCC, pin 2 GND, pin 3 OUT; this order follows the unchanged probe PCB holes.

| Integration parameter | R12 value | Status |
|---|---:|---|
| Hall body to magnet minimum distance | 1.7 mm, all three slots | Native Fusion measured distance, nominal home pose |
| Straight lead before bend | 5.175 mm | Design target |
| Bend neutral radius / angle | 1 mm / 90° | Forming process unqualified |
| Formed neutral length | 10.4683 mm | Model-derived cut target |
| Tail beyond PCB back face | 1.9 mm | Nominal assembly target |
| Model lead section / native hole | 0.415 × 0.435 mm / Ø0.75 mm | Nominal geometry |
| Model corner to hole radial margin | 0.0744 mm | Excludes hole and forming tolerances |

The source model's offset lead plane required shifting the bend centerline by 0.2175 mm compared with the earlier equal-width lead illustration. The PCB, head envelope, reading-leaf width/height and Hall-to-magnet gap did not move. The actual lead-to-hole check uses a cut section through the PCB thickness after archive reopening, rather than relying on declared coordinates alone.

Reopening evidence in `cad/fusion/r12-reopen-qa.json` confirms:

- 12 new bodies against 2226 others, with no intersections above 0.005 mm³ or geometry-check errors.
- Nine formed lead centers coincide with their assigned native PCB holes to numerical tolerance below 0.000001 mm.
- All three package body volumes match the rigidly transformed source within 0.000001 mm³.
- Three measured 1.7 mm magnet gaps, 72 leaves, three 4 mm reading gaps and three 12 mm NFC exposures.

These are nominal CAD checks. The maximum drawing lead section leaves only 0.0248 mm radial margin against a nominal Ø0.75 mm hole, before finished-hole variation and forming error. Hole fit therefore remains unqualified; use a forming jig and inspect actual solderability, root stress and hole clearance. Do not bend against the package body or use solder joints as the only structural support. Hall head retention, carriage fastening, magnet polarity/field margin and homing performance still need completion or physical validation. No full-assembly or manufacturing acceptance is claimed.

Review files: `cad/fusion/AgentDock_R12_Compact_TI_Hall.f3d`, matching STEP, `R12_hall_detail.png`, `R12_hall_top.png`, `R12_module_cutaway.png`, and the overall front/top/right/isometric views. Native cloud identity is in `r12-active-document.json`. Earlier Word/PDF requirements have not been reissued.

## 中文

R12 将三个名义 Hall 头部替换为 BOM 准确型号 DRV5023AJELPGMQ1 的 TI 关联 Ultra Librarian 模型。已批准的 11 种 TI 来源中，实际取得 5 种，另 6 种尚未取得。原始 ZIP、STEP 与来源记录保存在上述目录。

塑封体保持原厂几何；引脚保留根部加宽段和第一段直线。之后的 90° 折弯、1 mm 中性层半径及裁短端为项目派生设计，不代表采购的是原厂折弯型号。R11 总体布局、电气 BOM 和 PCB 均不变。

TI 数据手册第 4、10、30 页提供引脚顺序、标记面磁场方向及 LPG0003A 封装图。下载模型的塑封体为 4 × 3.15 × 1.52 mm，名义直引脚长 15.3 mm。带倒角的标记面朝 −X、面向滚轮侧磁铁；1 脚 VCC、2 脚 GND、3 脚 OUT，与原生探头 PCB 的孔序对应。上表尺寸及状态适用于中英文两版。

原厂引脚平面存在偏置，因此折弯中心线相对旧等宽示意调整了 0.2175 mm；PCB、传感器头部包络、翻牌宽高及磁铁间距未移动。重开归档后，在 PCB 厚度内切取真实引脚截面检查孔位，避免仅用声明坐标自证。

验证结果：12 个新实体对 2226 个其余实体，无超过 0.005 mm³ 的相交或计算错误；9 根引脚中心与对应 PCB 孔中心的数值误差小于 0.000001 mm；3 个塑封体体积与原始模型的误差小于 0.000001 mm³；3 处最短磁铁间隙为 1.7 mm。72 片翻片、3 处 4 mm 阅读下缘间隙、3 处 12 mm NFC 外露均保持。

这些是名义 CAD 核验。按封装图最大引脚截面计算，相对名义 Ø0.75 mm 孔的径向余量仅约 0.0248 mm，尚未计入成品孔径及折弯误差，不能宣称实际可装。后续用折弯夹具检查孔配合、根部应力及焊接；不直接在塑封根部施加折弯力，也不只依赖焊点承担结构载荷。头部固定、滑座紧固、磁铁极性/磁场裕量及归零表现仍需补齐或实测。本轮不代表整机完整或制造验收。旧版 Word/PDF 尚未重发。
