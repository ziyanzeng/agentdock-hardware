# R15 — KEMET maximum-size capacitor packages

Status: CAD review; no manufacturing or physical acceptance. Base: R14. Review archive: `cad/fusion/AgentDock_R15_KEMET_Capacitors.f3d`.

## English

Seven KEMET factory STEP files replace all 31 fitted instances of their exact BOM MPNs: 24 on the mainboard, three on Voice A, one on MIC-A and one on each Hall probe. Electrical CAD, BOM and procurement state are unchanged. Original R14 files remain available.

| Exact BOM MPN | Instances | Datasheet nominal height ± tolerance (mm) | Factory model height (mm) |
|---|---:|---:|---:|
| C0805C104K3RACTU | 16 | 0.78 ± 0.10 | 0.88 |
| C0805C475J3RACTU | 1 | 1.25 ± 0.20 | 1.45 |
| C0805C105K3RACTU | 6 | 1.25 ± 0.20 | 1.45 |
| C0805C224K3RACTU | 1 | 0.78 ± 0.10 | 0.88 |
| C0805C472J5GACTU | 1 | 1.00 ± 0.10 | 1.10 |
| C0805C102J5GACTU | 2 | 0.78 ± 0.10 | 0.88 |
| C0805C104K5RAC7210 | 4 | 0.78 ± 0.10 | 0.88 |

All seven specification sheets give nominal length 2.00 ± 0.20 mm and width 1.25 ± 0.20 mm. The downloaded models measure 2.20 × 1.45 mm and the maximum heights above. This closes a meaningful gap in the earlier generic 0805 representation: one package size does not imply one fitted height. The manufacturer files are shared package geometry, not a separate uniquely marked model for each capacitance. Their decorative KEMET lettering is retained without being treated as a feature of the purchased parts; the specification sheets state that the parts are unmarked.

Source acquisition follows the public KEMET STEP service. The C104K3, C475J3 and C224K3 links were directly observed under the distributor's Manufacturer Provided section. For C105K3, C472J5 and C102J5 the service was queried with the explicit `7800` alias printed in each exact-part manufacturer sheet. C104K5RAC7210 was queried by its exact MPN. All returned valid STEP and matched the corresponding maximum dimensions. No source geometry was resized. The redirected SamacSys page was a model-request form and was not submitted. Links, source sheets, hashes and retrieval classification are retained in `cad/evidence/r15-kemet-downloads.json`.

Each package was normalized from the manufacturer's coordinate system and placed at the native PCB center, rotation and mounting face. Hall-probe placements use the original board coordinate transform with the source PCB hash checked. The 31 native part matches were unambiguous. Reopening the exported F3D checks 124 new source solids against 2314 other visible solids. All placement and source-instance checks pass; maximum numerical center/seating error is below 0.000001 mm. No new-to-rest or new cross-component intersection above 0.005 mm³, or boolean-check error, was reported. Source-internal overlap comparison passes.

Because three replacements are on vertical Hall boards, R13 service checks were repeated against the updated assembly: 102 cover/probe extraction samples, 18 head-capture displacement checks and 12 removed-module tool envelopes all pass their geometric criteria. Whole-device side tool access still conflicts with neighboring modules; this remains a removed-module service operation. These are sampled geometric checks, not a continuous-motion, force, solder or lifetime qualification.

The compact design remains at 72 flip leaves, three 4 mm reading-leaf gaps and three 12 mm NFC card exposures. No new collision implies only the stated check scope. Solder standoff, electrode tolerances, electrical operation, full harness routes, complete module removal, flip release/stops, latches, optics and microphone sealing remain unqualified or incomplete. `AD-ICD-FFC-001` remains open. The full assembly requirement audit still contains 13 represented, 26 partial and 14 open requirements.

Evidence: `cad/fusion/r15-inspection.json`, `r15-integration.json`, `r15-reopen-qa.json`, `r15-active-document.json`; source views `R15_source_iso.png`; updated board details `R15_main_detail.png`, `R15_voice_detail.png`, `R15_mic_detail.png`. Published Word/PDF drafts are historical; this addendum and the current CAD index govern R15 review status.

## 中文

本版以 R14 为基线，将七种 KEMET 厂家 STEP 放入全部 31 处对应 BOM 的应装位置：主板 24 处、Voice A 三处、MIC-A 一处、三块 Hall 探头各一处。电气 CAD、BOM 和采购状态保留，R14 原文件不被覆盖。

上表为中英文共用的准确型号、数量和厚度数据。七份厂家规格页均规定标称长 2.00 ± 0.20 mm、宽 1.25 ± 0.20 mm；下载模型实际为最大长宽 2.20 × 1.45 mm，厚度分别为 0.88、1.10、1.45 mm。这样避免把所有 0805 电容按同一高度处理。来源是厂家共用封装几何，不是逐种电容量独立刻字的实物模型；源文件里的 KEMET 字样保留并标注为库示意，厂家规格页明确实物无标记。

C104K3、C475J3、C224K3 的官方 STEP 链接直接取自分销商“厂家提供”区域；C105K3、C472J5、C102J5 使用准确型号厂家规格页明确列出的 `7800` 别名访问同一公开 STEP 服务；C104K5RAC7210 使用准确料号。七项均返回有效 STEP，模型尺寸与对应规格上限一致，未缩放源几何。此前跳转的 SamacSys 页面是模型申请表，未提交。来源、规格书、哈希和取得方式保存在 `cad/evidence/r15-kemet-downloads.json`。

31 处模型均按原生 PCB 中心、方向和安装面放置，Hall 探头使用原有板坐标变换并检查源 PCB 哈希。原生位置匹配均唯一。导出的 F3D 重开后，124 个新增源实体与其余 2314 个可见实体之间未报告超过 0.005 mm³ 的干涉或布尔计算错误；新增跨组件检查、来源内部交叠比较、实例数与位置检查均通过。最大中心及安装面数值误差小于 0.000001 mm。

由于三颗电容位于竖直 Hall 板，针对更新总成重新执行 R13 检查：102 个后盖/探头抽出采样、18 个探头头部限位位移检查，以及 12 个单槽取出后的工具包络均通过相应几何判据。整机状态下侧向工具仍受相邻槽位阻挡，故仍按“取出单槽后维修”处理。这些是离散几何检查，不是连续运动、受力、焊接或寿命验收。

保留 72 片翻片、三处 4 mm 阅读下缘间隙和三处 12 mm NFC 卡片外露。无新增碰撞只适用于已说明的检查范围。焊接架高、端头公差、电气运行、完整线束、整槽拆卸、翻页释放/止挡、锁止、导光及麦克风密封仍未验证或未完成；`AD-ICD-FFC-001` 继续开放。完整需求审计仍为 13 项已表示、26 项部分完成、14 项开放。

证据路径与英文部分相同。已发布 Word/PDF 仍为历史草案，本补充件和当前 CAD 索引说明 R15 的实际评审状态。
