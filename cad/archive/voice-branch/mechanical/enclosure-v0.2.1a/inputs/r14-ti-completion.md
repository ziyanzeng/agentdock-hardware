# R14 — completion of the authorized TI model batch

Status: nominal CAD review; not manufacturing or physical acceptance. Geometry base: R13. Local review archive: `cad/fusion/AgentDock_R14_TI_Batch_Complete.f3d`.

## English

Six additional TI-linked source packages replace six generic native-PCB package instances. The electrical BOM, PCB files, procurement state and R13 mechanical geometry are unchanged. The source ZIPs, STEP files, TI exact-part pages and package drawings are retained with SHA-256 hashes.

| PCB reference | BOM MPN | CAD page MPN | Source class | Package / pins |
|---|---|---|---|---|
| mainboard:U8 | TPS22918DBVT | TPS22918DBVR | Carrier-only equivalent | DBV0006A / 6 |
| mainboard:U13 | SN74LVC1G17DBVT | SN74LVC1G17DBVR | Carrier-only equivalent | DBV0005A / 5 |
| mainboard:U14 | LM74700QDBVTQ1 | LM74700QDBVRQ1 | Carrier-only equivalent | DBV0006A / 6 |
| voice-a:U1 | TCA9539PWR | TCA9539PWR | Exact MPN | PW0024A / 24 |
| voice-a:U2 | SN74LVC14ADT | SN74LVC14AD | Carrier-only equivalent | D0014A / 14 |
| voice-a:U3 | TPS7A2433DBVR | TPS7A2401DBVR | Family-package reference | DBV0005A / 5 |

The four carrier equivalences are explicitly identified by TI's exact-part pages as the same product in different carriers. The TPS7A24 CAD page displays the adjustable `01` variant, whereas the BOM uses fixed 3.3 V `33`; only the linked five-pin package geometry is used. No electrical substitution is made. The earlier TPS2596 family-package qualification remains. Across the eleven-part authorized TI batch, five sources are exact MPN, four are carrier-only equivalent, and two are family-package linked. All eleven sources are now retained and represented in the assembly: thirteen main/Voice IC positions plus three Hall probes. This count does not mean that every non-TI BOM item has exact vendor CAD.

The five-pin DBV model contains a raised `LEAD-DUMMY` tie-bar stub. It is retained as `Leadframe_TieBar_NotPin` and excluded from electrical pin numbering. Pins are numbered from the package top-view convention, starting at local −X,+Y and proceeding counterclockwise. The source files themselves carry no electrical pin metadata. TSSOP pin-one marking and SOIC package orientation were visually reviewed in the native Fusion source view.

Reopening the exported F3D confirmed:

- Six placements match native PCB positions and seating planes; maximum numerical error is below 0.000001 mm.
- All 60 numbered lead-bottom bounding projections overlap the corresponding native pad. The smallest overlap in either projected axis is 0.245 mm. This is a geometric projection test, not a solder-fillet or PCB electrical acceptance test.
- The 68 new solids versus 2277 other visible solids have no reported interference above 0.005 mm³ and no boolean-check errors. No new cross-component interference is reported. Internal source-overlap comparison passes.
- All 72 leaves remain, the three reading-leaf gaps are 4 mm, and the three NFC card exposures are 12 mm.

The package models are nominal geometry. For example, DBV0005A/0006A models have 1.20 mm overall height while the TI drawings allow up to 1.45 mm; PW0024A is modeled at 1.13 mm versus a 1.20 mm maximum. D0014A is modeled at 1.75 mm, matching its stated maximum height. Maximum-body tolerance envelopes, solder standoff and component tolerances remain separate mechanical inputs; nominal clearance alone does not close those requirements.

Evidence: `cad/evidence/r14-ti-downloads.json`, `r14-native-pads.json`, `r14-ti-batch-status.json`, `r14-ti-official/manifest.json`, `cad/fusion/r14-inspection.json`, `r14-integration.json`, `r14-reopen-qa.json`, and `r14-active-document.json`. The official-source archive includes the exact-part pages and drawings MPDS018T, MPDS026Q, MPDS177H and MPDS363A. Original downloads remain in `cad/vendor/ti-ultralibrarian/`.

Remaining complete-assembly work includes non-TI source coverage, flip release and stop geometry, bearing and axial fastener stacks, frame retention, push-push latches, full harness and service envelopes, optical routing and the acoustic seal. The electrical interconnect conflict `AD-ICD-FFC-001` remains open; neither a cable-folding geometry nor this TI model integration resolves it. The full requirement audit remains 13 represented / 26 partial / 14 open. No physical acceptance is claimed.

## 中文

本版以 R13 为几何基线，将六处板上通用封装替换为新增的 TI 关联来源模型。电路 BOM、PCB 文件、采购状态和 R13 机械结构均保留。ZIP、STEP、TI 准确料号页面及封装图纸均归档并记录 SHA-256。

对应关系为：主板 U8 — TPS22918DBVT / 页面 DBVR；主板 U13 — SN74LVC1G17DBVT / 页面 DBVR；主板 U14 — LM74700QDBVTQ1 / 页面 DBVRQ1；Voice A U1 — TCA9539PWR；Voice A U2 — SN74LVC14ADT / 页面 D；Voice A U3 — TPS7A2433DBVR / 页面 TPS7A2401DBVR。上表中全部编号、型号与引脚数同时适用于中英文版本。

前述四项载带差异由 TI 准确料号页面确认：产品本身相同，仅包装载带不同。TPS7A24 页面提供的是可调输出 `01`，BOM 则为固定 3.3 V `33`，仅采用其关联的五引脚封装几何，不进行电气替换。原 TPS2596 的系列共用封装标记继续保留。已授权的 11 种 TI 来源现均已取得并在总装中表示：5 种准确料号、4 种仅载带不同、2 种系列共用封装，对应主板/Voice 共 13 处 IC 和 3 套 Hall 探头。这不代表所有非 TI 器件均已取得准确厂家 CAD。

五引脚 DBV 源模型含一小段悬空的 `LEAD-DUMMY` 金属支撑，现作为 `Leadframe_TieBar_NotPin` 保留，不计为额外引脚。按封装顶视图从局部 −X、+Y 处起始，逆时针编号；源 STEP 本身不包含电气引脚元数据。已在 Fusion 来源视图中观察 TSSOP 的一脚标记及 SOIC 封装方向。

导出的 F3D 重开检查结果：

- 六处模型均对应原生 PCB 的坐标和贴板面，最大数值误差小于 0.000001 mm。
- 60 个编号引脚底部包围投影均与对应焊盘重叠，两个投影轴中的最小重叠量为 0.245 mm。这是几何投影检查，不等于焊点或 PCB 电气验收。
- 68 个新增实体与其余 2277 个可见实体之间，未报告超过 0.005 mm³ 的干涉或布尔计算错误；新增跨组件检查无报告干涉，源模型内部交叠比较通过。
- 保留 72 片翻片、三处 4 mm 阅读下缘间隙，以及三处 12 mm NFC 卡片外露。

厂家模型仍为标称几何。例如 DBV0005A/0006A 模型高 1.20 mm，TI 图纸最大允许 1.45 mm；PW0024A 模型高 1.13 mm，最大允许 1.20 mm；D0014A 模型高 1.75 mm，与其最大高度相同。最大尺寸包络、焊接架高及元件公差仍需单独纳入机械输入，不能仅凭标称模型净空关闭这些需求。

来源及检查文件见英文部分列出的同名路径。原始下载保存在 `cad/vendor/ti-ultralibrarian/`；官方页面及 MPDS018T、MPDS026Q、MPDS177H、MPDS363A 图纸保存在 `cad/evidence/r14-ti-official/`。

完整总成仍需完成非 TI 器件来源、翻片释放和止挡、轴承与轴向紧固件、框架固定、push-push 锁止、完整线束及维修空间、导光和麦克风声学密封。`AD-ICD-FFC-001` 电气引脚反序问题继续保持开放；折叠排线的几何或本次 TI 模型集成均不能解决它。全部需求状态仍为 13 项已表示、26 项部分完成、14 项开放；未宣称实物验收。
