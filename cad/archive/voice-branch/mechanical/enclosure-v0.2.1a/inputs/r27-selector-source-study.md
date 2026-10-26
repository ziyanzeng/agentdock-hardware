# R27 selector source study / 语音选择键源机构研究

Status: research input; **R26 remains the assembly review baseline**. Requirements: AD-MR-CTL-01/02/03. New open interface: **AD-ICD-VOC-001**. No electrical, BOM, procurement or fabrication state changed.

## English

### Finding that prevents promotion

The R06 detector ramp follows slider displacement only. A first press held down at the nominal selected height can depress FB15ANEP4 before a mechanical latch has engaged. The existing geometry therefore does not satisfy the explicit unlatched-held-down acceptance case in [external controls](../../../docs/prototype2/enclosure-controls.md). R26 still contains that provisional ramp; it has not been represented as a corrected interface.

A replacement must sense the latch member or combine latch-path position with slider position. It must keep switch depression within its allowable travel independently of button overrun. A transfer follower actuated only on the latch branch is a design direction, **not implemented or verified** in this study. Electrical logic and detector MPN stay unchanged.

### Obtained source

[Push-Push Latch Cardioid Up Down Button](https://www.printables.com/model/1484621-push-push-latch-cardioid-up-down-button), **3DPrintM.D. / @JoelG**, updated 2025-11-17, retrieved 2026-10-26. The author identifies the work as original and licenses it under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Preserve author/title/source/license with derivatives. The source page reports PETG and 0.20 mm layers; those settings are not validated for AgentDock.

The normal website download produced six STL files and a description PDF in a ZIP. The untouched archive, extracted STL files, hashes and provenance are in [source.json](../cad/reference/joelg-push-push/source.json). A different MakerWorld STEP source was not obtained after two download attempts and is not counted as downloaded.

### Native artifacts and checks

- [Six-part unscaled Fusion source](../cad/reference/joelg-push-push/JoelG_source_unscaled.f3d) and [STEP](../cad/reference/joelg-push-push/JoelG_source_unscaled.step.gz).
- [Four-state Fusion study](../cad/reference/joelg-push-push/JoelG_source_cycle_study.f3d) and [STEP](../cad/reference/joelg-push-push/JoelG_source_cycle_study.step.gz).
- [Four-state image](../cad/fusion/R27_source_cycle.png), shown left to right in the order below.
- [Conversion fidelity](../cad/reference/joelg-push-push/source-fidelity-qa.json), [prescribed-pose checks](../cad/reference/joelg-push-push/source-cycle-qa.json), [reopen/save evidence](../cad/reference/joelg-push-push/reopen-and-save.json).

All six converted parts are solid, each with one connected lump. Maximum STL-to-B-Rep bound difference is 0.000005723 mm; maximum volume difference is 0.002181 mm³. These compare the downloaded tessellation with Fusion's faceted conversion; they do not establish analytic surface accuracy.

| Candidate pose | Cam upward translation from downloaded pose, mm | Follower angle from vertical, degrees |
|---|---:|---:|
| Released candidate | 28.00 | −1.95 |
| First press held | 0.00 | −3.359367 |
| Latch-seat candidate | 4.75 | 0.39 |
| Second press held | 0.00 | 6.70 |

Each pose contains five rigid source parts. All 40 within-pose body-pair comparisons report no volume intersection above 0.005 mm³ and no Boolean errors. The free spring is omitted from these poses because no deformation model has been established; it remains in the complete six-part source archive. The four-state archive reopens with 20 components and 20 bodies.

### Dimensions and adaptation implications

The source housing measures 12.2 × 41.087 × 76.221 mm (X/Y/Z); the free planar spring measures 4.5 × 33.640 × 137.768 mm. The source cannot directly occupy the existing selector envelope. The source-scale candidates imply 28 mm total displacement and 23.25 mm stable height difference. Uniform scaling to 8 mm total would give approximately 6.64 mm stable difference, outside the current 5–6 mm design target. Scaling to 6 mm stable difference would give approximately 7.23 mm total, within the required 6–10 mm range but below the current 8 mm target. Neither alternative is selected.

Simple uniform shrinking would also reduce the 0.6 mm source clip to about 0.15–0.17 mm and change spring stiffness and printed clearances. Thin retention parts, spring and follower/guide fits need redesign. The current school filament polymer and nozzle remain unconfirmed.

The sampled configuration-space calculation uses the X=−1 mm cam section, a 1.51 mm circular follower clearance radius, 0.05 mm translation spacing and 0.02° angle spacing. It locates collision-free candidates; **it does not choose a mechanically deterministic route through the junctions**. The sampled groove floor is approximately X=−3.1 mm across the main route. No one-way floor-step guarantee is inferred from this source. A directional follower/track scheme and spring/preload model remain required.

### Closure work

Resolve branch selection and actual latch-state sensing; establish hard stops, switch overtravel protection, return/follower spring MPNs or qualified fabrication specifications, retention and assembly method. Then adapt one slot, sweep both press/release routes including interrupted strokes and held presses, perform the assembly/tool checks and extend to three slots. Physical force, printed fit, wear and the 100-cycle initial screen remain separate acceptance tasks. No requirement is promoted to complete by this source study.

## 中文

### 尚不能替换整机的原因

R06 的检测斜坡只跟随滑块位移。第一次按住按钮、尚未机械锁止时，只要达到相应高度就可能压下 FB15ANEP4。这不满足[外置按钮约束](../../../docs/prototype2/enclosure-controls.md)中的“未锁住时按住也不能误报选中”。R26 仍包含该暂定斜坡；本次没有把它标为已经修复。

替代结构必须检测锁止件，或结合锁止路径位置与滑块位置；开关压入量必须由独立结构限制，不受按钮过行程影响。只在锁止分支被驱动的传递从动件是待设计方向，本次尚未实现或验证。电路逻辑和检测开关型号不变。

### 已取得的来源与文件

作者为 **3DPrintM.D. / @JoelG**，作品为上方链接的 Push-Push Latch Cardioid Up Down Button，页面更新日期 2025-11-17，本次取得日期 2026-10-26。作者标为原创，许可为 CC BY-SA 4.0；后续派生必须保留署名、作品名、来源和许可。作者报告使用 PETG、0.20 mm 层高，不能据此认定适合 AgentDock。

正常网页下载取得含六个 STL 和说明 PDF 的 ZIP。原始 ZIP、STL、哈希和来源记录均保留。另一个 MakerWorld STEP 来源两次下载未产生文件，不计入已下载模型。

上方原生文件包含完整六件源模型，以及四个指定姿态的独立研究文件。六件均成功转成单连通实体；相对原 STL 的最大边界差为 0.000005723 mm，最大体积差为 0.002181 mm³。检查对象是源网格与 Fusion 面片转换，不代表解析曲面精度认证。

四姿态图片从左到右依次是：释放候选、第一次按住、锁止座候选、第二次按住；各自的凸轮位移与摆臂角度见上表。每姿态五个刚性零件，共 40 个内部实体对比较，没有超过 0.005 mm³ 的体积相交，也没有布尔运算错误。自由弹簧没有建立变形模型，因此不放入姿态检查，但完整源文件仍保留弹簧。四姿态原生文件重新打开后有 20 个组件、20 个实体。

### 尺寸与适配结论

源外框为 12.2 × 41.087 × 76.221 mm；自由平面弹簧为 4.5 × 33.640 × 137.768 mm，无法直接放入现有按钮空间。源模型候选姿态对应总位移 28 mm、稳定高度差 23.25 mm。等比例缩放至总行程 8 mm，会得到约 6.64 mm 稳定高度差，超过当前 5–6 mm 目标；缩放至稳定高度差 6 mm，则总行程约 7.23 mm，符合必须满足的 6–10 mm，但低于当前 8 mm 目标。这两种方案均未选定。

同时缩放还会把源模型 0.6 mm 卡扣缩到约 0.15–0.17 mm，并改变弹簧刚度和打印间隙。因此卡扣、弹簧和从动件/导向配合需要单独设计。学校实际耗材聚合物与喷嘴仍未确认。

构型空间采样使用凸轮 X=−1 mm 截面、1.51 mm 圆形从动销净空半径、0.05 mm 位移步长和 0.02° 角度步长。它只定位无干涉候选姿态，不能证明在分叉处必然沿正确路径运动。主路径采样槽底约为 X=−3.1 mm；不能据此宣称存在保证单向通过的深度台阶。方向控制、弹簧与预紧仍待设计。

### 关闭条件

完成路径方向控制和真实锁止状态检测；明确硬限位、开关过行程保护、回位/从动件弹簧准确型号或经过验证的制造规格、零件防脱与装配方法。先适配一个槽位，再检查完整两次按压/释放路径、中断行程和按住状态，核对装配与工具空间后扩展三槽。实物操作力、打印配合、磨损及 100 次初筛独立验收。本次源模型研究不把任何未决需求标为完成。
