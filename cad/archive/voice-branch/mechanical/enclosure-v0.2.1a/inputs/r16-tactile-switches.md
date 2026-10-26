# R16 — tactile switch source integration and open lead fit

Status: **review assembly with an unresolved fit finding; not manufacturing release**. Base: R15. Archive: `cad/fusion/AgentDock_R16_Tactile_Switches.f3d`.

## English

Two unmodified E-Switch TL1105AFxxxx supplier solids replace the generic switch models at Voice A SW4 (RECORD/STOP) and SW5 (RESET). DigiKey identifies the STEP as Manufacturer Provided. Exact BOM drawing J100019 rev B, dated 2023-09-01, covers TL1105AF100Q. The STEP is a shared variant-group file, not evidence of operating force, contact material, procurement or a uniquely marked exact part. It is one fused solid, so it cannot independently move the actuator.

| Interface, in mm | Exact drawing | Supplier STEP / placement |
|---|---:|---:|
| Housing plan | 6.00 × 6.00 | 6.00 × 6.00 |
| Height above support face | 5.00 | 5.00 |
| Housing height | 3.60 | 3.50 |
| Lead extension below support face | 3.50 | 3.55 |
| Lead pattern | 6.50 × 4.50 | Terminal ends on this pattern |
| Maximum outer lead span | 7.90 | 7.8945 |
| Actuator travel | 0.25 ± 0.10 | Not simulated by fused source |
| Recommended hole / native PCB hole | Ø1.00 / Ø1.10 | Native board is 1.60 thick |
| Lead protrusion below native PCB | — | 1.95 |

The drawing's X.XX general tolerance is ±0.25 mm; the stated height/tail differences are inside it. This comparison supports using the source as a dimensional reference, but does not close its installed-lead fit. Source Z=-1.79 mm has two actual planar support faces; the actuator top is Z=3.21 mm. The source is translated by (3.25, -2.25, 1.79) mm into the pad-1-origin footprint before the native board transform. The generic KiCad package center was 0.10 mm left of the drawing-based center and its top was 0.005 mm lower; the replacement follows native hole coordinates rather than inheriting this package offset. The PCB is unchanged.

### AD-ICD-SW-001: free-state formed leads versus installed PCB

Reopening the exported archive verifies two source solids against 2436 other visible solids. XY position, 5 mm installed height, source volume and compact invariants pass. However, **all eight full-thickness lead-hole checks fail for the unmodified supplier free-state lead shape**. Each lead has approximately 0.020970 mm³ of material outside its Ø1.10 mm hole over the 1.60 mm board thickness. The PCB substrate overlap is approximately 0.083880 mm³ per switch. At the 0.005 mm³ reporting threshold there are 18 reported body pairs: two substrate pairs and sixteen pad/copper pairs, all localized to this same lower-hole issue. There are no other reported new intersections or Boolean-check errors. These counts are CAD body pairs, not eighteen independent physical faults.

The file shows a bowed retention lead. Elastic deformation during insertion, the source's applicability to the current lead shape and actual seating are not verified. The exact drawing recommends a smaller Ø1.00 mm hole, so this finding alone is **not evidence that the PCB footprint is wrong**. Neither increasing holes nor trimming the supplier model is justified by this check. The factory source remains unchanged; no interference is relabeled as accepted contact. `through_holes_pass` and `fit_qualified` remain false in the QA record. `review_export_check_pass` only means that the known finding is localized and explicitly recorded; it is not a fit acceptance gate.

Closure: inspect/measure the actual selected switch lead form, insertion force and seated height in a representative 1.60 mm PCB or hole coupon; obtain a reliable installed-state geometry or qualify any project-derived deformation. Record whether the current model is a free-state reference or needs correction. Electrical/mechanical owners are proposed; no supplier message, purchase or fabrication has been submitted. Do not freeze the REC plunger stack or PCB-support load path until this interface is closed.

The front reading-leaf gaps remain 4 mm, NFC card exposures remain 12 mm, and all 72 leaves remain. External REC transmission/cap, guarded RESET access, switch overtravel protection, full mechanism retention/release, harnesses, optics and microphone seal remain open. `AD-ICD-FFC-001` is still unresolved. All eleven authorized TI sources were already obtained and integrated by R14; there are no remaining TI downloads from that batch. The remaining BOM source work is separate.

Evidence: [source and drawing](../cad/evidence/r16-switch-download.json), [source inspection](../cad/fusion/r16-inspection.json), [integration](../cad/fusion/r16-integration.json), [reopen QA](../cad/fusion/r16-reopen-qa.json), [Voice A](../cad/fusion/R16_voice_detail.png), [SW4 section](../cad/fusion/R16_SW4_hole_section.png). Orange in the diagnostic section is a cut copy of the supplier switch, green is the PCB substrate and gray is copper; diagnostic copies are not added to the product archive.

## 中文

本版将 E-Switch 提供的两份 TL1105AFxxxx 原始实体放入 Voice A 的 SW4（录音/停止）和 SW5（复位），替换通用开关外形。STEP 来自 DigiKey「厂家提供」链接；准确 BOM 型号 TL1105AF100Q 对照 J100019 B 版图纸（2023-09-01）。源文件为同系列共用模型，不能证明操作力、触点材料、采购状态或特定料号实物标记；整个开关融合为一个实体，不能独立模拟按钮行程。

上表为中英文共用尺寸。外壳高度 3.50/3.60 mm、引脚外伸 3.55/3.50 mm 的模型与图纸差异位于 X.XX 通用 ±0.25 mm 公差内，但这不代表装入 PCB 后的引脚形态已合格。源模型有两块 Z=-1.79 mm 的实际平面支承面，顶面为 Z=3.21 mm；先平移 (3.25,-2.25,1.79) mm，再按原生板坐标定位。原通用模型中心向左偏 0.10 mm、顶面低 0.005 mm；本次位置以准确图纸和 PCB 孔位为准，未修改 PCB。

### AD-ICD-SW-001：自由状态弯脚与装配孔的相交

重新打开导出的 F3D 后，检查两份新增实体与其余 2436 个可见实体。位置、5 mm 安装高度、源体积和紧凑布局均通过；但**八根引脚在完整 1.60 mm 板厚内的贯穿孔检查均未通过**。每根引脚约有 0.020970 mm³ 几何超出 Ø1.10 mm 孔，每只开关与板基材相交约 0.083880 mm³。按 0.005 mm³ 阈值，共报告 18 对实体相交：两对板基材、十六对焊盘/铜实体，均位于同一类下侧孔壁问题；未报告其他新增相交或布尔运算错误。这是 CAD 实体对数，不是十八个独立实物故障。

厂家模型显示带凸弯的保持引脚。插装时的弹性变形、源模型与当前批次引脚的一致性、实际坐落高度仍未验证。准确图纸建议孔径甚至为更小的 Ø1.00 mm，因此**不能仅凭本次相交就判定 PCB 封装错误**，也不能直接扩大板孔或切掉模型的相交部分。源模型保持原样，QA 的 `through_holes_pass`、`fit_qualified` 均为 false；`review_export_check_pass` 只表示已定位并记录此问题，不代表装配通过。

关闭方法：测量所选实物开关的引脚形态，在代表性 1.60 mm PCB 或孔位试片上检查插入力和坐落高度；取得可靠的装配状态几何，或验证明确标注为项目派生的变形模型。责任角色暂拟为电气与机械负责人；未联系供应商、下单或发起制作。该问题关闭前，不冻结 REC 传力件高度与 PCB 承力结构。

保持 72 片翻片、三处 4 mm 下缘间隙和三处 12 mm NFC 外露高度。REC 按钮帽/传力件、受保护的复位入口、过行程保护、完整翻页固定与释放、排线、导光及麦克风密封仍待完成；`AD-ICD-FFC-001` 保持开放。已授权的十一种 TI 来源在 R14 已全部下载并集成，不再列为待下载项目。其他 BOM 器件的来源核验另行继续。

证据链接与英文共用。剖面橙色为厂家按钮的诊断切片，绿色为板基材，灰色为铜；这些诊断副本不写入整机归档。本版依旧为供审阅的中间版本，正式 Word/PDF 需求和图纸尚未重发。
