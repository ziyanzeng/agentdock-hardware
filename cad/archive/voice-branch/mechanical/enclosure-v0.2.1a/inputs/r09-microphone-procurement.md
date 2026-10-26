# AD-MDD-001 / R09 — Exact microphone and procurement

2026-10-25 · Review addendum · English canonical / 中文对照

The selected microphone remains **PUI DMM-4026-B-I2S-R**, fitted at MIC-A MIC1. No electrical BOM or PCB change is made. Requirement **AD-MR-AUD-05** adds the user's constraint that the part must be available for prompt procurement, preferably through DigiKey. The requirement is recorded in the editable bilingual trace; published Rev 0.1 Word/PDF documents have not yet been reissued.

## Procurement decision

The [live DigiKey product page](https://www.digikey.com/en/products/detail/pui-audio-inc/DMM-4026-B-I2S-R/11587483), checked at 2026-10-25 21:08:42 UTC, showed:

| Field | Observation |
|---|---|
| Exact purchase SKU | 668-DMM-4026-B-I2S-RCT-ND |
| Available stock | 14,425 |
| Packaging / minimum order | Cut Tape / 1 piece |
| Unit price at quantity 1 | USD 3.17 |
| Manufacturer standard lead time | 29 weeks, separate from available stock |
| Fast US delivery services | Overnight and two-day services listed in the [DigiKey shipping policy](https://www.digikey.com/en/help-support/delivery-information/delivery-time-and-cost) |
| Address-specific arrival date | Not yet confirmed |
| Purchase / receipt | Neither claimed |

Retain this MPN. Before ordering, recheck stock, required quantity, actual dispatch estimate, shipping cutoff and the arrival date shown for the destination and selected service. A shipping service label alone does not guarantee next-day receipt. If stock changes, review I²S electrical behavior, supply, footprint, pin assignment, bottom-port position and acoustic compatibility before proposing a substitution.

Evidence: [availability record](../cad/evidence/mic-digikey-availability-2026-10-25.json).

## CAD source and placement

The model was downloaded from the [PUI product page](https://puiaudio.com/products/dmm-4026-b-i2s-r) through its embedded SnapMagic service after the user approved the download terms. Classify it as **exact-MPN CAD from the manufacturer-embedded service**, not independently authenticated factory-authored geometry. The source archive, STEP, SHA-256 and license are retained. The license permits integration into PCB designs and restricts redistribution of the individual library item; no standalone public model publication is made.

R09 replaces the earlier rectangular microphone envelope with nine source bodies: substrate, six signal pads, ground ring and metal cap. It uses only a rigid transform at 1:1 scale. The source envelope is **3 × 4 × 1 mm**, with seating plane **Z=18.6 mm**, component center **X=208.5, Y=50 mm**, and bottom-port axis **X=208.5, Y=49 mm**. The earlier envelope is hidden and retained in the assembly; R08 archives remain available.

The public USB4085-GF-A candidate is retained as reference only. Fusion found **16 solid terminals and 233 surface bodies**. Its housing and shield were not complete solids, so it did not replace the existing complete KiCad reference.

## Verification and limits

[R09 reopening evidence](../cad/fusion/r09-reopen-qa.json) confirms:

- Nine microphone bodies checked against 1492 remaining visible bodies: no reported intersection above 0.005 mm³ and no checking errors.
- Six pad centers differ from native footprint targets by at most 0.005 mm per axis, matching source-model rounding. The CAD was not scaled to remove that difference.
- The ground-ring/port axis aligns with the native PCB sound-hole center. A Ø0.48 mm probe through the PCB has zero solid overlap. This checks the PCB passage, not the complete exterior acoustic route.
- The archive reopens with 72 leaves, three 4 mm reading-leaf gaps and three 12 mm NFC exposures.
- Native Fusion archive, STEP and views are saved. [Cloud document identity](../cad/fusion/r09-active-document.json) records version 1.

The microphone carrier seal, exterior sound channel, vibration isolation and actual acoustic response remain open under AD-MR-AUD-01/03/04. The short FFC route and the electrical pin-order conflict AD-ICD-FFC-001 also remain open. The added exact model does not establish these interfaces or physical acceptance.

## 中文对照

麦克风继续采用 **PUI DMM-4026-B-I2S-R**，对应 MIC-A 的 MIC1，未修改电气 BOM 或 PCB。新增 **AD-MR-AUD-05**：器件必须有满足原型数量的可购现货、能快速发货，优先 DigiKey。已同步可编辑双语追踪表；Rev 0.1 Word/PDF 尚未重新发布。

2026-10-25 21:08:42 UTC 查看 DigiKey 实时产品页：现货 **14,425 件**，剪切带 SKU **668-DMM-4026-B-I2S-RCT-ND**，**1 件起购、单件 $3.17**。页面另列厂家标准交期 **29 周**，不能与现货发货时间混同。DigiKey 美国配送提供隔夜和两日服务；具体收货地址的发货及到货日期尚未确认，未下单、未宣称收货。下单前重新核查库存、数量、发货时间、截单时点及所选运输服务的到货日期。若库存变化，换型前检查 I²S、电源、封装、引脚、底部声孔和声学兼容性。

用户同意下载条款后，已从 PUI 产品页内嵌 SnapMagic 取得准确型号 CAD，保存原始 ZIP、STEP、哈希及许可证。来源分类为“厂家页面嵌入服务提供的准确型号”，未冒称独立认证的厂家自建 CAD。许可证允许集成至 PCB 设计并限制独立模型再分发；未公开发布独立库件。

R09 用 9 个原始实体替换此前矩形包络：基板、6 个信号焊盘、接地环和金属盖。仅旋转、平移，比例 1:1。外形 **3×4×1 mm**，贴装平面 **Z=18.6 mm**，中心 **X=208.5、Y=50 mm**，底部声孔轴线 **X=208.5、Y=49 mm**。旧包络在总成中隐藏保留，R08 档案保留。

USB4085-GF-A 公开候选在 Fusion 中只有 **16 个端子实体和 233 个曲面体**，壳体和屏蔽罩未形成完整实体，因此仅保留参考，未替换现有 KiCad 完整模型。

原生档案重开后，9 个麦克风实体与其余 1492 个可见实体之间未报告超过 **0.005 mm³** 的相交，检查无错误。6 个焊盘中心每轴差异最多 **0.005 mm**，对应来源模型的舍入，未缩放模型消除差异。声孔轴线对齐，直径 **0.48 mm** 探测圆柱穿过 PCB 无相交。这只验证 PCB 孔通畅，尚未验证整条外壳声道。**72 片翻片、3 处 4 mm 阅读间隙、3 处 12 mm NFC 外露量**保留；Fusion、STEP 和图像已保存，云文档为版本 1。

载板密封、外壳声道、隔振和真实声学效果仍待完成；短 FFC 路径及 **AD-ICD-FFC-001** 引脚顺序冲突仍未关闭。本次准确模型导入不代表这些接口或实物已经验收。
