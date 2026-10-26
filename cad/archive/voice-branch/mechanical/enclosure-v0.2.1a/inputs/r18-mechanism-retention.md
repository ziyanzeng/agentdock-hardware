# R18 — Motor and bridge fastening / 电机与顶部桥架紧固

Status: reopened-archive scoped geometry checks passed; no physical acceptance. R17 is the retained prior review archive. Electrical CAD and BOM are unchanged. The current findings do not close AD-ICD-FFC-001 or AD-ICD-SW-001.

状态：归档重开的本轮几何检查通过，未获得实物验收。保留 R17 归档；电气 CAD 与 BOM 不变。本轮不关闭 AD-ICD-FFC-001 或 AD-ICD-SW-001。

## Configuration / 配置

All dimensions below are millimetres. Slot-local X offsets are 56.55, 176.55 and 296.55. Y/Z remain assembly coordinates. The sourced public motor is a reference; it has not been authenticated against the purchased ELEGOO lot.

下述尺寸均为毫米。三个槽位的局部 X 偏移为 56.55、176.55、296.55；Y/Z 与总装一致。公共电机模型仍是参考，未与已购 ELEGOO 批次实物核对。

| Interface / 接口 | Nominal target / 标称目标 | Source/status / 来源与状态 |
|---|---|---|
| Motor ear holes / 电机耳孔 | Ø4.2; Y/Z 108.419589/50.001155 and 142.939585/44.224489 | Native reference geometry / 原生参考模型 |
| Ear thickness / 安装耳厚 | 0.8 | Native reference / 原生参考 |
| Ear support pads / 耳下承压垫台 | Ø6.6; local X −41.70 to −41.0000008345 | Proposed printed frame / 拟定打印结构 |
| Frame motor holes / 机架电机孔 | Ø3.4 | Proposed clearance / 拟定配合 |
| Motor bolts / 电机螺钉 | 6 × Wurth 00973 10, ISO4762 M3×10, head Ø5.5 × 3, hex 2.5 | Unmodified supplier STEP; not purchased / 厂家原始 STEP，未采购 |
| Motor bolt orientation / 电机螺钉方向 | Bearing face local X −40.2000008345, axis −X | Head on outer ear face / 螺钉头贴安装耳外面 |
| Motor nuts / 电机螺母 | 6 × candidate Wurth 030093; AF5.5 × 2.4, local X −47.4..−45.0 | Supplier dimensions, simplified bore Ø3.2 / 厂家尺寸建模，孔简化 |
| Bridge screw locations / 桥架螺钉孔位 | local X ±45.3, Y125.5 | Proposed / 拟定 |
| Bridge tabs / 桥架连接台 | X −49..−41.2 and 41.2..49; Y121..129.5; Z143..146 | Source bridge derivative / 参考桥架衍生结构 |
| Frame shelves / 机架托台 | Same X; Y120.5..129.5; Z138..143 | Original locating clips cleared locally / 局部避让原有定位卡口 |
| Bridge bolts / 桥架螺钉 | 6 × Wurth 40243 8, ISO14581 M3×8, head Ø5.5, TX10 | Unmodified supplier STEP; not purchased / 厂家原始 STEP，未采购 |
| Bridge head and tip / 桥架螺钉头面及尾端 | Z145.85 and 137.85 | Maximum mechanism height stays Z146 / 机构最高点仍为 Z146 |
| Bridge nut pockets / 桥架螺母槽 | AF5.8, Z138.6..141.25; load from +Y | Clearance target / 配合目标 |
| Bridge nut position / 桥架螺母位置 | AF5.5 × 2.4, Z138.85..141.25 | Nut upper face bears on pocket roof / 螺母上面承压于槽顶壁 |

The motor case and ear pitch give a nominal 0.75 mm radial gap to the Ø5.5 screw head and 0.2 mm to the Ø6.6 pad. The existing Ø4.2 ear hole leaves only a 0.65 mm radial head-bearing annulus. Verify actual ear geometry and plastic compression before specifying tightening torque; no metal-joint torque is adopted.

电机圆壳与耳孔距给螺钉头留下标称 0.75 mm 径向间隙，给承压垫台留下 0.2 mm。Ø4.2 耳孔与 Ø5.5 头部之间只有 0.65 mm 径向承压环宽。必须实测安装耳、验证塑料压缩后再定拧紧力矩，不套用金属接头力矩。

## Assembly and service / 装配与维护

1. Fit the motor to the continuous frame before attaching the module to the base. Seat both ears on the pads; insert bolts from +X, fit nuts on the −X side and tighten while supporting the nut. Inspect ear deformation and motor alignment.
2. Load the bridge nuts from the rear (+Y), fit the bridge and then insert its countersunk screws from above. The nut must seat against the pocket roof. Existing clips locate the bridge; the new screws provide positive attachment.
3. Motor tool and fastener-removal checks are scoped to a removed single-slot module. They do not establish access with the shell and adjacent modules installed. Bridge access is checked against the complete assembly.
4. Shaft inspection establishes that the long key cannot pass through a fitted Ø3 bearing. Pass the keyed shaft through empty Ø10.2 frame seats first, then install bearings over the round ends, before outboard gear/index hardware. This is a necessary condition; a complete drum/leaf/shaft insertion sequence still requires verification.

1. 在单槽模块安装到底座之前固定电机。两耳落在垫台上，螺钉从 +X 插入、螺母在 −X 侧，夹持螺母后拧紧，检查安装耳变形和电机轴对准。
2. 桥架螺母从后方（+Y）装入，桥架就位后从上方装沉头螺钉。螺母必须贴紧槽顶壁。原卡口负责定位，新螺钉负责固定。
3. 电机工具与紧固件拆卸检查只针对已取出的单槽模块，不代表装壳状态可达。桥架检查针对完整装配。
4. 长键不能穿过已装入的 Ø3 轴承内孔。必须先让带键轴穿过空的 Ø10.2 机架轴承座，再从圆轴端装轴承，最后装外侧齿轮/归零盘。这只是必要条件，完整转鼓、翻片与轴的装入顺序仍须核验。

## Verification scope and open work / 核验范围与待办

Reopen the native archive before acceptance of this revision. Check connected printed bodies, new-to-existing and new-to-new intersections above 0.005 mm³, preservation of all supplier screw solids and source-internal overlaps, driver shanks, screw/nut extraction at 0.5 mm increments, head seating, compact display dimensions and Hall service paths. Sampled geometry is not continuous collision proof. Thread engagement, torque, load, material, manufacturing tolerances and strength remain unqualified.

本修订须重新打开原生归档后检查：打印实体连通性、新增件与现有件及新增件之间 >0.005 mm³ 的干涉、厂家螺钉所有实体及源内重叠的保留、工具杆、每 0.5 mm 的紧固件退出位置、头部承压接触、紧凑显示尺寸与 Hall 维护路径。离散位置检查不等于连续无碰撞证明。螺纹啮合、力矩、载荷、材料、制造公差和强度尚未验证。

Still open: shaft/bearing axial stops, idler fastening, index carrier clamp and magnet retention, full leaf release and motion, module/lid removal, selector/card latch internals, optical/acoustic details and complete wiring. A 0.418 mm nominal vertical separation from the bridge screw tip to the 60T gear's maximum radius is a design target with little tolerance margin; inspect the exact clearance and qualify it before fabrication.

仍未完成：轴与轴承轴向限位、惰轮固定、归零盘夹紧与磁铁防脱、完整翻片释放与运动、模块/上盖拆装、选择键及 NFC 卡片锁止内部结构、光学声学细节及完整布线。桥架螺钉尾端到 60T 齿轮最大半径顶部的标称垂直间隔约 0.418 mm，公差余量较小，制造前必须核查实际空间并验证。

## Recorded result / 记录结果

`cad/fusion/r18-reopen-qa.json`: 60 new/modified bodies against 2486 other visible bodies, zero new cross-component overlaps above 0.005 mm³, no Boolean errors, six connected printed bodies, twelve preserved source screw groups with zero symmetric-difference residuals, 300 screw and 204 nut extraction samples, twelve Ø4 driver shanks and twelve seating checks passed. Hall extraction/capture and 72 leaves / 4 mm gaps / 12 mm NFC exposures passed. The failed first pass is retained under `cad/evidence/superseded-progress/r18-first-pass-*`.

记录结果：60 个新增/修改实体对 2486 个其他可见实体，无 >0.005 mm³ 新增跨零件干涉或计算错误；六个打印实体连通，十二组厂家螺钉双向几何差集为零；300 个螺钉与 204 个螺母退出位置、十二个 Ø4 工具杆及十二个承压检查通过。Hall 维护/捕获、72 片翻牌、4 mm 下缘间隙及 12 mm NFC 外露均保持通过。首轮失败报告保留在 `cad/evidence/superseded-progress/r18-first-pass-*`。
