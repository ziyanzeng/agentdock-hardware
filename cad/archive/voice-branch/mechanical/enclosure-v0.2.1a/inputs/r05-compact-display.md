# AD-MDD-001 / R05 — Compact display, low NFC card

**2026-10-25 · Review addendum · English canonical / 中文对照**

The user's latest direction supersedes R04's overall height. The goal is a larger display-area fraction within a compact mechanism, with the front reading leaf only **3–5 mm above the lid**, rather than a tall frame. R05 retains the accepted 82 mm width, 30 mm individual leaf height and recessed vertical Hall arrangement. Existing R03/R04 archives remain historical evidence. This addendum does not change the electrical BOM or reissue the Rev 0.1 Word/PDF requirements.

## Measured native geometry

Dimensions are nominal millimetres, measured from the plastic base underside (Z=0). Feet extend to Z=−2; desk heights are 2 mm greater. The lid is Z=71.

| Parameter | R04 | R05 |
|---|---:|---:|
| Leaf width × height × thickness | 82 × 30 × 0.5 | 82 × 30 × 0.5 |
| Hinge circle radius / drum endplate diameter | 14 / 33 | **6.5 / 16** |
| Front reading-leaf lower edge | 121.630 | **75.000** |
| Front reading-leaf to lid gap | 50.630 | **4.000**, all three slots |
| Drum axis Z | 155.003 | **106.432** |
| Motor axis Z | 55.003 | **55.003** |
| Idler axis Y / Z | 127 / 95.003 | **144.547 / 68.273** |
| Bridge maximum Z | 206.003 | **146.000** |
| Structure above lid | 135.003 | **75.000** |
| Complete desk-to-top height | 208.003 | **148.000** |
| Stationary card width × height × thickness | 42 × 70 × 4 | **42 × 45 × 4** |
| Card top / exposed height above lid | 108 / 37 | **83 / 12** |
| Label recess width × height | 34 × 17 | **34 × 8** |

The smaller hinge circle restores the source mechanism's pin spacing; leaf height itself remains enlarged. The nominal two-leaf face height is 60 mm in a 75 mm exposed structural height. Rounded corners, central overlap, the stop and the NFC card reduce usable printed area; this ratio is not a measured optical aperture.

The Hall PCB, formed leads, sensor pod, fixed shelf, cover, index carrier and magnet move down **48.571 mm** together with the drum. Their nominal 1.7 mm face-to-magnet gap, lead shape and side orientation remain unchanged. The frame is shortened around the bearing and rebuilt around the buried motor and rear-offset idler. The top bridge is lowered independently to remove unused headroom.

## Transmission and clearance calculation

The installed Autodesk SpurGear generator supplies module 1, 20° involute gears with 2 mm faces and a 0.15 mm generator backlash input. Teeth are **20 / 24 / 60**; pitch diameters are 20 / 24 / 60 and outside diameters 22 / 26 / 62. The motor and drum remain at Y=127. The idler moves rearward instead of extending the vertical stack.

Let d=106.432323803−55.003038133=51.429285670. Required center distances are a=(20+24)/2=22 and b=(24+60)/2=42. Then:

- Idler height above motor = (d²+a²−b²)/(2d) = 13.270371217.
- Rear offset = √(a²−13.270371217²) = 17.547001104.
- Idler center is (Y,Z)=(144.547001104,68.273409350).
- Reduction = (24/20)×(60/24) = **3:1**, same direction after two external meshes.
- Each of 24 leaf stations advances the drum 15° and motor gearbox output **45°**. If the measured motor output revolution is S steps, each page uses S/8; actual internal gearbox ratio remains to be measured.

Mesh phases were recomputed for the two inclined center lines. A 37-position sample over one 18° motor-tooth cycle found no gear-solid overlap. This is a geometric sampling check, not proof of continuous loaded operation, available torque, backlash or printed fit.

**The front edge and the rear leaf sweep are separate datums.** The front reading leaf is at Z=75; the conservative free-leaf reach is 6.5+29.75=36.25, giving a rear low point Z=70.182. An 84 × 22 mm lid passage centered on each module at Y=127 allows that rear stack below the top surface. The idler shoulder head/tail also has a separate 16 × 10 mm lid relief centered at X=module center−44.5, Y=144.547. Both lid halves are cut where their permanent lap overlaps these passages. The first assembly check found four shoulder/lid overlaps; the corrected re-export has none in the checked interface scope.

The card is shortened at its upper end, keeping its bottom at Z=38, tag center at Z=62 and existing retention-notch locations. Its label recess moves to Z=72–80. The exposed 12 mm permits a grip trial but is not an ergonomic acceptance result. In a straight front projection its top can mask approximately 8 mm of the central lower leaf over the card's 42 mm width. The free-leaf envelope begins at Y=90.75, whereas the stationary card ends at Y=84: nominal fore-aft separation is 6.75 mm. This does not prove the insertion/removal sweep or RF reliability.

## Evidence and remaining work

- `cad/reference/iz2k-flip-clock/derived/r05-module.json`: actual body bounds and 4 mm measured front gap.
- `r05-static-qa.json`: 77 visible module bodies, no intersections above 0.005 mm³, no check errors.
- `r05-gear-cycle-qa.json`: 37 sampled phases, maximum reported overlap 0, no check errors.
- `cad/fusion/r05-reopen-qa.json`: 72 leaves; three measured 4 mm gaps; 234 new module/card bodies versus 1131 other visible bodies, no reported intersections or errors.
- `cad/fusion/r05-integration.json` and `r05-active-document.json`: native/STEP export and saved Fusion document identity.

The combined file is a direct B-Rep review assembly, not a fully parametric product. A separate native parametric gear set is retained. Full leaf release, dynamic swing, tolerance/sag within the 3–5 mm range, stop-spring action, shaft/gear retention, real motor torque, Hall qualification, card grip/latch life and broader assembly interfaces remain open. No physical or printing acceptance is implied. External board references, push-push mechanisms, optical paths and full cable routing remain part of the larger unfinished iteration.

---

# AD-MDD-001 / R05 — 紧凑翻牌与低外露 NFC 卡片

**本次方向替代 R04 的整体高度。** 用户要在紧凑机构中提高翻牌面积占比，正面阅读翻片的下缘距上盖 **3–5 mm**；不是继续增加总高。R05 保留 82 mm 宽、每片 30 mm 高、0.5 mm 厚及竖直内埋 Hall 结构。R03/R04 文件保留为历史记录，不改电气 BOM，也不代表重新发布 Rev 0.1 Word/PDF。

上表数值与英文共用，单位均为 mm。当前 CAD 的 Z=0 为塑料底座外底面，脚垫最低 Z=−2；桌面高度需加 2 mm。上盖顶面 Z=71。

- 三槽正面阅读翻片下缘均为 **Z=75，距盖板 4 mm**。
- 鼓轴由 155.003 降至 **106.432 mm**；Hall 全套组件随鼓轴下降 **48.571 mm**，感应面标称间隙保持 1.7 mm。
- 铰接节圆半径恢复为 **6.5 mm**，端盘外径 **16 mm**，保留已增高的翻片；每槽仍为 24 片。
- 顶部横梁由 206.003 降至 **146 mm**；机构露出上盖 **75 mm**，与约 71 mm 的底座/上盖高度接近。含脚垫整机高约 **148 mm**，比 R04 低约 60 mm。
- 两张翻片名义面高 60 mm，位于 75 mm 的外露机构内；圆角、重叠、止挡和 NFC 卡片会减少实际可见印刷面积，不能把名义比例当成光学窗口验收。

电机保持内埋，轴高 **55.003 mm**。齿轮为模数 1、压力角 20°、齿宽 2 mm、侧隙生成输入 0.15 mm，齿数 **20→24→60**。中间轮改小并后移至 **Y=144.547、Z=68.273 mm**，不再竖直堆叠。轴距为 **22/42 mm**，由上列三角形公式求得；总减速比仍为 **3:1**、同向，每翻一页鼓轴转 15°、电机输出转 45°。实测输出一圈若为 S 步，则每页 S/8；不预设内部减速比。两段斜向啮合已重算相位，37 个一齿周期采样位置未发现交叠，但这不证明连续带载动作、扭矩或打印配合。

**正面阅读下缘与后排翻片运动最低点分别控制。** 保守自由翻片半径为 36.25 mm，后排最低点为 Z=70.182；上盖在每槽 Y=127 附近留 **84×22 mm** 通道，让后排翻片通过，不再为避让后排而抬高整个机构。中间轴肩螺钉另留 **16×10 mm** 避让，中心 X=槽中心−44.5、Y=144.547；跨左右搭接处时同时处理两个盖件。首次总装发现的 4 处肩螺钉/盖板交叠已修正，重新导出核验后所检接口无交叠。

NFC 卡片由 42×70×4 缩为 **42×45×4 mm**，上端缩短，底面仍为 Z=38，NFC 中心仍为 Z=62，锁止缺口位置保留。卡片顶面 Z=83，即露出 **12 mm**；标签凹位改为 **34×8 mm**，位于 Z=72–80。正投影中，42 mm 宽的卡片仍可能遮住中央下翻片约 8 mm 高，已经明确记录；12 mm 握持高度需实物试用。翻片保守前缘 Y=90.75，卡片后面 Y=84，名义前后净空 6.75 mm；不等于插拔扫掠和 NFC 可靠性已验收。

英文列出的证据文件同时适用：单槽 77 个实体、三槽 72 片、3 处实测 4 mm 间距；重开原生文件后，234 个新增机构/卡片实体对其余 1131 个可见实体未发现超过 0.005 mm³ 的交叠，检查无错误。此范围不涵盖所有其他零件互相之间，也不证明连续翻页。

总装仍为直接实体评审模型，单独齿轮文件保留参数化特征。完整释放动作、动态摆动、3–5 mm 范围内的公差/下垂、止挡弹片、轴齿轮防脱、电机扭矩、Hall、卡片握持及锁止寿命仍需验证。外部模块型号配合、语音 push-push、导光和全线束属于尚未完成的整轮迭代。本次没有制造或打印放行。
