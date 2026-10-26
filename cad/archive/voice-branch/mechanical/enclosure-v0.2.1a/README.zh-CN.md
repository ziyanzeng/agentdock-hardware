# AgentDock 数字方案外壳需求包

[English](README.md) · [机械目录](../../docs/zh/mechanical.md)

**AD-MRS-001 Rev 0.1，2026-10-25，提交需求评审。** 配置为 v0.2.0 主板＋v0.2.1a Voice A＋MIC-A；分支 `hw/v0.2.0-voice`，电路输入提交 `03ce694616a7f1f797079bf53010b97a1a297e06`。

本包包含证据核查与需求评审草案。用户随后已授权依据保存的示意图开展首轮 Fusion 三维迭代，见[授权记录](inputs/3d-iteration-authorization-2026-10-25.md)和[当前 CAD 进度](cad/README.zh-CN.md)。下方原计划的“仅限二维”边界不再限制本次已授权迭代；仍未发布整机外形尺寸、制造或实物验收结论。

## 评审文件

| 版本 | 可编辑 Word | PDF |
|---|---|---|
| 英文主版 | [MRS 英文](documents/AD-MRS-001_Enclosure_Requirements_EN_Rev0.1.docx) | [英文 PDF](documents/AD-MRS-001_Enclosure_Requirements_EN_Rev0.1.pdf) |
| 完整中文版 | [MRS 中文](documents/AD-MRS-001_Enclosure_Requirements_ZH_Rev0.1.docx) | [中文 PDF](documents/AD-MRS-001_Enclosure_Requirements_ZH_Rev0.1.pdf) |

已发布的 Rev 0.1 文档含 44 条需求、16 项未决输入关闭任务、5 个预留图纸组及下一阶段约定。每条需求具有编号、验收依据、来源、验证方法和设计追踪。关键未知尺寸明确保留，相关接口不能冻结。

当前可编辑追踪表含 **53 条需求**，包括 R03/R04/R05 的 8 条新增以及 R09 麦克风采购要求。见 [R05 中英文紧凑布局补充件](inputs/r05-compact-display.md)和[当前原生 CAD](cad/README.zh-CN.md)。这些新增内容尚未重新发布至 Rev 0.1 Word/PDF。

## 已确认的产品输入

- 四个外壳打印主件，左右分别永久胶合成完整底座与完整上盖。维修时拆上下壳螺钉，不拆任一左右胶缝。
- 三张静止定制卡片具有独立卡槽锁止，一面为圆形 NFC 凹位，另一面为条形纸标签凹位；卡片锁止与语音 push-push 选择键不同。
- 已选 NFC 为 [ASIN B0BKZVMPCV](https://www.amazon.com/dp/B0BKZVMPCV)。已查看商品页标注 25 mm PVC、**无背胶**。厚度、公差与另加胶层仍待核实。选型不表示已购买或收货。
- 恰好五个外显点：Voice A D1/D2/D3/D4/D7。四个 PCB 诊断灯留在内部；外部模块自带灯同样检查漏光。
- 用户确认学校为**拓竹 P1S**，普通打印材料可选蓝色或橙色。具体聚合物/牌号、实装喷嘴及配置禁区待核实。原 MakerWorld 文件仍未取得；完整 iz2k 参考及其 R05 衍生模型现已保存在 CAD 包中。

## 可编辑工程记录

| 记录 | 覆盖范围 |
|---|---|
| [逐器件核查](data/component-audit.csv) | 210 个原生封装实例：182 应装、4 DNP、24 机械/测试特征 |
| [封装包络](data/package-envelopes.csv) | 51 组应装 MPN；封装依据及待核实高度/焊脚 |
| [板框](data/board-envelopes.csv) / [板接口](data/board-interfaces.csv) | 6 块实物板；原生位置、旋转、孔及焊盘网络 |
| [尺寸台账](data/dimension-register.csv) | 53 个参数，含证据类别、公差及未决状态 |
| [线束台账](data/harness-register.csv) | 19 条路径，含两条 FFC 和临时 SWD 维护通道 |
| [外部机械 BOM](data/external-mechanical-bom.csv) | 26 条卡片、模块、机构、光学、胶及紧固件记录 |
| [LED 可见性](data/led-visibility.csv) | 9 个 PCB LED，恰好 5 个外显 |
| [需求追踪](data/requirements-trace.csv) | 双语需求关联未来 MDD 章节和图纸组 |
| [未决项](data/open-issues.csv) | 测量/决策、建议责任角色及受影响接口 |
| [来源](data/source-register.csv) / [输入清单](data/input-audit.json) | 来源位置、哈希、电路提交及核查结果 |

自动核查检查原生 PCB/BOM/原理图标识及装配状态，**不**测量实装高度、认证配对插头、证明机构净空或确立 NFC/声学/温升性能。Courtyard 不是实装或维护包络。未决项责任人为建议角色，不代表已接受分工。

`bom_procurement_record` 保留版本化 BOM 的原文，不代表本次重新清点库存或确认收货。

## 评审与后续执行

1. 评审 MRS 配置、需求及未决输入关闭计划；下一修订记录接受的修改及评审人/日期。
2. 关闭或明确约束影响 MDD 布置的输入；取得机构原文件，实测具体模块、连接器与 NFC 片。
3. 编制 AD-MDD-001，包含空间预算、尺寸链、接缝、控件、光学、声学、布线与装配，并完成计划中的 MDD 评审。
4. 原计划为通过 Fusion Computer Use 执行 AD-DRW-2D，核实纯草图出图能力，交付可编辑原生文件、PDF 与分草图 DXF。后续授权已允许首轮三维迭代，但不表示实物或制造验收通过。

## 可复现性

用户确认事项记录在[接受输入](inputs/accepted-inputs.md)。双语结构化内容为 `inputs/content.json`。`tools/audit_inputs.py` 只读原生电路文件；`tools/build_content.py` 生成台账；`tools/build_mrs.py` 创建两种语言的 Word。DOCX 生成使用 Codex bundled Python；每次修改文档后均须重新渲染 PDF 并逐页检查。[QA 记录](data/qa-report.json) 说明检查及其边界。

[R09 microphone CAD and procurement / 麦克风模型与采购要求](inputs/r09-microphone-procurement.md).
