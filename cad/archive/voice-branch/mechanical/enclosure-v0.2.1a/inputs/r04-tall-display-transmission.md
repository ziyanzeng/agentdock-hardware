# AD-MDD-001 / R04 — Taller flip display and transmission

> Superseded for overall height and transmission by [R05 compact correction](r05-compact-display.md). R04 is retained as historical evidence. / 整体高度及传动已被 [R05 紧凑修正](r05-compact-display.md) 替代，本文件保留为历史记录。

**2026-10-25 · Design review addendum · English canonical, Chinese counterpart below**

Authority: the user requested taller flip leaves while retaining the accepted width, with corresponding changes to drum, Hall mounting and gear transmission. This addendum supersedes the R03 height and transmission targets. It does not release manufacturing dimensions or revise the electrical BOM. The Rev 0.1 Word/PDF requirements are historical review documents; they have not been reissued by this CAD change.

## Geometry and design intent

| Parameter | R03 | R04 review value |
|---|---:|---:|
| Individual leaf width × height × thickness | 82 × 14.5 × 0.5 mm | **82 × 30 × 0.5 mm** |
| Leaves per module / total | 24 / 72 | 24 / 72 |
| Hinge pitch-circle radius | 6.5 mm | 14 mm |
| Drum endplate outer diameter | 16 mm | 33 mm |
| Drum axis Z | 127.003 mm | **155.003 mm** |
| Motor output axis Z | 55.003 mm | **55.003 mm** |
| Idler axis Z | 91.003 mm | **95.003 mm** |
| Hall assembly translation | — | **+28 mm Z** |
| Bridge and top stop translation | — | +51 mm Z |
| Top of structural bridge | 155.003 mm | 206.003 mm |
| Module center spacing | 120 mm | 120 mm |
| Hall-to-magnet nominal surface gap | 1.7 mm | 1.7 mm |

All axes in this table have Y = 127 mm. The CAD Z origin is the **plastic base underside**, not the desk contact plane: the current 2 mm feet extend to Z = −2 mm. The bridge is therefore approximately 208 mm above the desk. This 2 mm datum offset must be carried into later formal drawings.

The source hinges and 0.5 mm thickness are retained. Only the central 10 mm strip of each leaf is extended by 15.5 mm; the hinge-end and opposite-edge details are not globally scaled. Drum hinge holes move radially from 6.5 to 14 mm while retaining their nominal bore size. Two 30 mm leaves provide 60 mm nominal face height; usable printed/color area remains subject to masking, overlap and actual stop/release geometry.

The Hall PCB, formed sensor, embedded pod, adjustment shelf, side index carrier and magnet all move together by 28 mm. The PCB remains vertical and the 90-degree lead shape is retained. The sensor face-to-magnet distance and pole direction are unchanged. Lead forming, board retention and magnetic response remain physical qualification items.

## Gear calculation

The new three-gear train uses the installed **Autodesk SpurGear** involute generator:

- Module m = 1 mm; pressure angle = 20°; gear face width = 2 mm.
- Motor / idler / drum teeth = **20 / 60 / 60**.
- Pitch diameters = 20 / 60 / 60 mm; outside diameters = 22 / 62 / 62 mm.
- Generator backlash input = 0.15 mm; this is a design input, not measured printed backlash.
- Root geometry follows the installed generator's dedendum, 1.157 m; do not substitute a 1.25 m root calculation when checking the generated files.

For unshifted external spur gears, a = m(z₁ + z₂)/2:

- Motor → idler: a₁ = (20 + 60)/2 = **40 mm**.
- Idler → drum: a₂ = (60 + 60)/2 = **60 mm**.
- Total vertical separation = **100 mm**, so 55.003 + 40 + 60 = **155.003 mm**.
- Reduction = (60/20)(60/60) = **3:1**. The drum turns in the same direction as the motor output shaft because there are two external meshes.
- With 24 leaf stations, each drum advance is 15°; motor output travel is **45° per leaf**.
- If S is the *measured* step count per motor gearbox-output revolution, one drum revolution requires 3S steps and one leaf requires S/8 steps. Preserve fractional-step accumulation; do not assume an exact 64:1 internal gearbox or hard-code 4096 without measurement.

The motor gear top is Z = 66.003 mm, below the nominal base rim Z = 68 mm. The idler begins at Z = 64.003 mm and crosses the lid. Lid passages are therefore recomputed from the new gears, including the center-seam overlap on both lid halves. The source shaft interface is adapted with a 4% radial clearance scaling (~0.056 mm at a 1.4 mm shaft radius); printed fit and torque transfer are unverified.

A 3:1 ratio ideally multiplies motor-output torque by three before losses. It does **not** establish a torque margin: taller leaves increase weight, inertia, bending and release load. Verify loaded advance, holding temperature, lost steps, gear/shaft retention and homing with the actual motor batch.

## Space budget and verification boundary

A conservative free-leaf reach about the drum axis is 14 + 29.75 = **43.75 mm**. Its lowest Z is 155.003 − 43.75 = **111.253 mm**, 3.253 mm above the current stationary NFC-card top at Z = 108 mm. This is nominal geometric separation, not a worst-case tolerance clearance or proof of flip dynamics. The conservative Y range is 83.25–170.75 mm. The bridge top and retained Hall side package must be assessed separately.

Evidence is saved beside the native module and in the assembly directory:

- `cad/reference/iz2k-flip-clock/derived/r04-module.json`: dimensions and native body bounds.
- `r04-static-qa.json`: one-pose visible-solid intersections; does not prove leaf release or full travel.
- `r04-gear-cycle-qa.json`: 37 rigid gear poses over one tooth engagement cycle (motor 0–18°, 0.5° increments); does not prove continuous contact, print tolerance, strength or durability.
- `cad/fusion/r04-integration.json` and `r04-reopen-qa.json`: exported archive contents, placement and module-to-rest checks.

Outstanding interfaces include real motor-lot fit, bearing and shoulder-fastener stacks, axial gear retention, frame fastening, Hall cover/PCB retention, stop spring and actual flip release, push-push mechanisms, card-latch qualification, acoustic seal, routed optics and complete connector/cable/service envelopes. These must not be hidden behind a successful CAD export.

References: [Autodesk official SpurGear source](https://github.com/AutodeskFusion360/SpurGear), [KHK spur-gear technical catalog](https://khkgears.net/pdf/2023/spur-gears.pdf), [downloaded mechanism](https://github.com/iz2k/flip-clock). Source hashes remain in the CAD evidence package.

---

# AD-MDD-001 / R04 — 增高翻片与传动调整

**2026-10-25 · 设计评审补充件 · 与英文对应**

依据用户要求，保持已认可的翻片宽度，增高翻片，并同步调整转鼓、Hall 安装和传动。本补充件替代 R03 的高度与齿轮目标，不修改电气 BOM，不作为制造发布。Rev 0.1 Word/PDF 仍为历史需求评审稿，本次 CAD 修改不表示已重新生成或批准这些文件。

每片由 **82×14.5×0.5 mm 改为 82×30×0.5 mm**；每槽 24 片，三槽 72 片。铰接孔节圆半径由 6.5 改为 14 mm，转鼓端盘外径由 16 改为 33 mm。轴线均位于 Y=127 mm：电机轴保持 **Z=55.003 mm**，中间齿轮轴改为 **95.003 mm**，转鼓轴改为 **155.003 mm**。槽距仍为 120 mm。

Hall 板、90° 折弯探头、内埋仓、调整支架、侧面索引盘与磁铁整体上移 **28 mm**；标称磁铁表面到探头感应面的间隙保持 **1.7 mm**，极性方向保持。顶部横梁和止挡上移 51 mm，顶部达到 Z=206.003 mm。当前 CAD 的 Z=0 是塑料底座外底面，脚垫底面为 Z=−2 mm，因此桌面至最高处约 **208 mm**；后续正式图纸必须带入这个 2 mm 基准偏移。

翻片仅延长中间 10 mm 区域，增加 15.5 mm；保留铰接端、另一端细节和 0.5 mm 厚度。转鼓孔径保留，仅扩大孔中心节圆。两片的名义总面高为 60 mm，实际可视印刷区域还受遮挡、重叠和止挡动作影响。引脚成形、板卡固定及磁场响应均待实物验证。

齿轮采用 Autodesk 官方示例生成的渐开线，**模数 1 mm、压力角 20°、齿宽 2 mm、20→60→60 齿**。节圆直径分别为 20/60/60 mm，外径 22/62/62 mm，生成器侧隙输入为 0.15 mm。生成器齿根高采用 1.157m，检查原生文件时不能替换为 1.25m 的齿根尺寸。

轴距公式 a=m(z₁+z₂)/2，得到 **40 mm 和 60 mm**；55.003+40+60=155.003 mm。总减速比为 **3:1**，经过两次外啮合，转鼓与电机输出轴同向。每片对应转鼓 15°、电机输出轴 **45°**。若实测电机减速箱输出一周为 S 步，转鼓一周需 3S 步，每片需 S/8 步；应保留小数步累积，不能未经测量直接假定内部减速比为精确 64:1 或固定 4096 步。

电机齿轮最高 Z=66.003 mm，低于底座边缘 68 mm；中间齿轮最低 Z=64.003 mm，会穿过上盖，必须重算开口，并覆盖中间拼缝两侧的搭接区域。轴接口采用实际源轴形，并增加 4% 径向间隙（在半径 1.4 mm 处约 0.056 mm）；打印配合和传力仍未验证。3:1 仅表示理想扭矩放大三倍，不能证明有足够扭矩余量；增高后的重量、惯量、弯曲和释放阻力都需测试。

保守翻片转动半径为 14+29.75=**43.75 mm**，最低 Z=**111.253 mm**，比当前 NFC 卡顶 Z=108 mm 高 **3.253 mm**；保守 Y 范围为 83.25–170.75 mm。这是名义几何预算，不是最坏公差净空，也不是翻页动作验证。顶部横梁及 Hall 侧仓另行检查。

核验记录与英文所列文件完全相同：单槽静态交叠、37 个齿轮啮合采样位置、三槽总装导出及重开后检查各有独立证据。静态和离散采样不代表连续运动、打印误差、强度或寿命验收。实际电机批次、轴承/肩螺钉堆叠、齿轮轴向防脱、框架紧固、Hall 仓与 PCB 固定、止挡弹片及翻片释放、按键锁止、卡片锁止、声道密封、导光、完整线束与维修空间仍需闭合。
