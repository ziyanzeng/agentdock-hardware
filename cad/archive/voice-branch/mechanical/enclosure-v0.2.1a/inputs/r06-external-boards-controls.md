# AD-MDD-001 — R06 external boards and selector interfaces

Date: 2026-10-25. Status: initial CAD review; physical verification open. R05 compact flip geometry remains governing for display height. This addendum changes external driver boards and voice-selector detector interfaces. It does not release the assembly for printing.

## English

### Driver boards

Three old box placeholders are hidden and replaced by the public mgesteiro ULN2003 assembly. Each contains 16 imported solids: PCB, ULN2003/socket, resistors, LEDs, connectors and jumper. Conversion retains stored B-Rep geometry without executing FreeCAD macros. Generated solder arrays lack cached geometry and are omitted; terminal pins remain.

This is a public reference, **not authenticated CAD for the purchased ELEGOO lot**. PCB size is 31.7 × 34.5 × 1.6 mm. Total reference-module envelope is 31.7 × 34.5 × 11.94 mm. Board-top origins are (60,159,14), (180,159,14), (300,159,14) mm. Mounting holes were read from the PCB cylinders; they are not assumed symmetric. Relative XY centers are (−13.3,−14.7), (13.1,−14.7), (13.3,15.0), (−13.6,14.7), all nominal Ø3 mm.

AD-MP-086 carriers support the board underside at Z=12.4 mm. Corner bosses have Ø2.1 mm pilot holes for a proposed M2.5 fastening process. Four Ø3.4 mm carrier attachment holes align with floor pilot holes. Bridge undersides are at Z=7 mm, 1 mm above the adjacent flip-frame foot. Fastener selection, screw length, material-dependent pilot sizing and as-built board matching remain open.

### Selector detector

Three NKK FB15ANEP4 detector assemblies are derived from the official FB-family drawing, page C41. Each has five solids: housing/bushing, bare plunger, two terminals and nut. They are **nominal drawing derivatives, not downloaded factory CAD**. The conservative Ø7 housing envelope, nominal M5 × 0.5 bushing and 7 mm across-flats nut support interface review. Threads, detailed terminal form and internal switch construction are not represented.

AD-MP-087 brackets provide a 2 mm panel with Ø5.3 mm mounting hole. Switch axes are horizontal at Y=40, Z=51 mm. Each bracket hangs from the lid; two Ø2.7 mm holes reserve its attachment. Wiring and access for the nut/fasteners require subsequent service-envelope work.

The selector has a 24 mm cap and a 24.8 mm lid opening. The guide cavity now accepts 8 mm total travel, leaving a nominal 0.5 mm gap between the slider bottom and cavity floor at full stroke. A side ramp applies at most 1.3 mm detector depression and maintains that depression from the proposed 6 mm latched position to the 8 mm full stroke. This is a **detector interface only**: the heart cam, follower, return spring and positive travel stops are not completed. The detector must not serve as the travel stop.

### Verification and preserved geometry

- Reopened native R06: 69 new board/detector/carrier/bracket bodies checked against 1359 other visible bodies; no intersections above 0.005 mm³ or Boolean errors in the checked scope.
- Separate carrier-to-board and bracket-to-detector checks: zero reported intersections/errors.
- Three selectors, 17 poses each at 0.5 mm intervals over 0–8 mm: 51 poses, zero reported intersections/errors after correcting the ramp extrusion direction. The first failed result is retained under `cad/evidence/superseded-progress/`.
- All 72 flip leaves remain. Three front reading edges remain 4 mm above the Z=71 mm lid. Exposed flip structure remains 75 mm; NFC exposure remains 12 mm. Motor/drum/Hall positions and 20/24/60-tooth transmission are unchanged from R05.

These tests cover nominal geometry at sampled positions. They do not establish printed clearances, switch tolerances, friction, successful latching, dynamic flip release, strength or physical assembly acceptance.

### Sources and continuation

Source models and qualification records: `cad/reference/module-models/ULN2003-driver-board.FCStd`, `ULN2003-conversion.json`, `cad/vendor/NKK_FB_series.pdf`, and `cad/library/FB15ANEP4_DATASHEET_NOMINAL.source.json`. Native assembly, STEP, views and checks are listed in `cad/README.md`.

The mechanical annex now cites the current iz2k source's 623-2RS bearing reference. Exact vendor, final quantity and procurement remain unresolved; no electrical BOM is changed. The exact TL1105AF100Q manufacturer drawing is saved for later REC/reset interface work. Its CAD request form requires contact details; GCT USB4085's CAD generator leads to sign-in. Neither route produced an exact CAD download in this revision.

The original complete-model objective remains active. Required remaining CAD work includes actual selector latch components, full FFC/connector and wire routes, service loops, optical channels, microphone acoustic route, actual RC522 envelope, fastener stacks and comprehensive assembly checks. Exact manufacturer-model coverage remains incomplete and must not be inferred from populated KiCad package geometry.

## 中文

### 驱动板

隐藏三块旧方盒占位，改为导入 mgesteiro 的公开 ULN2003 总成，每块 16 个实体，包含 PCB、芯片与底座、电阻、LED、连接器和跳帽。转换读取缓存 B-Rep，没有执行 FreeCAD 宏。自动生成的焊锡阵列没有缓存实体，未导入；接线引脚保留。

该模型是公开参考，**尚未与已购 ELEGOO 批次对应**。PCB 为 31.7×34.5×1.6 mm，总包络 31.7×34.5×11.94 mm。三块板顶面原点为 (60,159,14)、(180,159,14)、(300,159,14) mm。四个标称 Ø3 mm 安装孔的相对 XY 坐标为 (−13.3,−14.7)、(13.1,−14.7)、(13.3,15.0)、(−13.6,14.7)，从原实体读取，未假设对称。

AD-MP-086 载架在 Z=12.4 mm 支撑板底；板角凸台有 Ø2.1 mm 试用底孔，拟采用 M2.5 紧固。四个 Ø3.4 mm 载架安装孔对应底座底孔。桥接底面 Z=7 mm，比相邻翻页框架底脚高 1 mm。螺钉型号与长度、材料对应的底孔尺寸及实物板卡匹配仍待闭合。

### 语音选择键检测器

三组 NKK FB15ANEP4 按官方 FB 系列 C41 页尺寸图建立，每组五个实体：壳体与螺套、裸柱塞、两个端子、螺母。它们是**尺寸图推导的标称几何，不是下载到的厂家 CAD**。采用保守 Ø7 mm 壳体包络、标称 M5×0.5 螺套和对边 7 mm 螺母；未建立真实螺纹、详细端子和内部机构。

AD-MP-087 支架提供 2 mm 厚面板、Ø5.3 mm 开孔，检测器轴线水平，Y=40、Z=51 mm。支架挂在上盖下方，以两个 Ø2.7 mm 孔预留连接。接线、螺母及螺钉的工具空间仍需后续完整核验。

按钮帽宽 24 mm，上盖开口改为 24.8 mm。导向腔容纳完整 8 mm 行程，下压到底时滑块底面距腔底标称 0.5 mm。侧向斜坡把检测器压缩量限制为 1.3 mm，在拟定的 6 mm 锁止位置至 8 mm 全行程内保持压缩量。这一轮只完成**检测器接口**；心形凸轮、随动件、回位弹簧和正向硬限位尚未完成，检测器不能承担硬限位。

### 核验及保留的布局

- 重开 R06 原生档案：69 个新增板卡、检测器及支架实体，对其余 1359 个可见实体检查，指定范围内未发现超过 0.005 mm³ 的交叠或布尔计算错误。
- 另行检查载架对板卡、支架对检测器，均无报告交叠或错误。
- 三组按钮各检查 17 个位置，以 0.5 mm 间隔覆盖 0–8 mm，共 51 个姿态；修正侧斜坡挤出方向后均无报告交叠或错误。首次失败记录已留档。
- 保留全部 72 片翻片；三个正面阅读下缘仍距 Z=71 mm 上盖 4 mm。外露机构高 75 mm、NFC 外露 12 mm；电机、转鼓、Hall 和 20/24/60 齿传动的位置不变。

以上为标称几何与离散姿态核验，不证明打印配合、开关公差、摩擦、锁止成功率、动态翻页释放、结构强度或实物装配验收。

### 来源与剩余工作

模型与限定记录见公开 ULN2003 源文件及转换记录、NKK 官方 PDF、NKK 推导模型来源记录，以及 `cad/README.zh-CN.md` 所列原生档案、STEP、图像和核验文件。

机械附件表已改为当前 iz2k 来源使用的 623-2RS 轴承参考；准确厂家、最终数量和采购状态仍未确认，未改电气 BOM。另保存了准确 TL1105AF100Q 原厂图纸，供后续 REC/复位接口设计。其 CAD 表单要求联系信息，GCT USB4085 的模型生成器进入登录页；本轮均未取得厂家 CAD 下载。

完整模型目标仍未完成：实际按钮锁止零件、FFC/连接器和全部线束、开盖维修余量、导光、麦克风声道、准确 RC522 包络、紧固堆叠及全面装配核验仍需继续。已导入 KiCad 封装几何不能等同于全部准确型号的厂家 CAD 已齐备。
