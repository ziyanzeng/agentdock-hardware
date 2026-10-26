# R10 manufacturer-linked resistor integration / 厂家关联电阻模型集成

R10 replaces the generic resistor envelopes at all 86 fitted PCB references: 52 mainboard, 32 Voice A and 2 MIC-A. Each of the 13 exact BOM MPN spec sheets links the same manufacturer-hosted RC0805 STEP. This is one shared package geometry with 13 verified part links, not 13 different geometries. The original STEP/PDF bytes, hashes and per-MPN links are retained under `cad/vendor/r10-passives/`.

The source model envelope is 2.1 × 1.35 × 0.6001 mm (the last 0.0001 mm is lettering). Its package dimensions correspond to the specification maxima: length 2.0 ± 0.1, width 1.25 ± 0.1 and thickness 0.5 ± 0.1 mm. The 9 source solids per component remain unaltered. Native KiCad position, rotation and board seating plane determine placement. No electrical CAD, BOM part selection or procurement state was changed.

Reopened native archive QA confirms 774 new bodies against 1415 other visible bodies, no intersections above 0.005 mm³, no cross-component resistor intersections and no geometry-check errors. All 86 positions and seating planes match within 0.000001 mm numerical tolerance. Visual review of main, Voice A and MIC-A confirms placement. The 72 leaves, three 4 mm lower gaps and three 12 mm NFC exposures remain.

The USB4085 public candidate remains rejected for integration: 970 free edges remain after conventional sewing, so its absent shield/housing material must not be invented. KEMET's exact-part CAD links expose a model-request workflow rather than an available STEP; no request email was sent. TI downloads are being collected separately for the next integration. Full fastener stacks, latches, harnesses, acoustic and optical paths remain open; no manufacturing or physical acceptance is implied.

## 中文

R10 在全部 86 个应装 PCB 位号上替换通用电阻包络：主板 52、Voice A 32、MIC-A 2。13 个准确 BOM 料号的厂家规格页指向同一 RC0805 STEP，属于一种共享封装几何、13 条准确料号关联依据，不是 13 种不同几何。原始 STEP/PDF、哈希和逐料号来源保存在 `cad/vendor/r10-passives/`。

源模型包络为 2.1×1.35×0.6001 mm（最后 0.0001 mm 为字样高度），对应规格上限：长 2.0±0.1、宽 1.25±0.1、厚 0.5±0.1 mm。每个器件 9 个源实体保持原样。位置、方向和贴板高度来自原生 KiCad；未修改电路、BOM 选型或采购状态。

重开原生档案后，774 个新增实体对 1415 个其余可见实体未发现超过 0.005 mm³ 的相交；电阻器件之间无相交，几何检查无错误。86 个位置和贴板平面均在 0.000001 mm 数值容差内对应。主板、Voice A、MIC-A 局部图已目视复核。72 片翻片、3 处 4 mm 下缘间隙及 3 处 12 mm NFC 外露保持。

USB4085 公开候选常规缝合后仍有 970 条自由边，暂不导入，不能猜测补出屏蔽壳/塑料缺失材料。KEMET 准确料号链接目前为申请建模流程，没有可直接取得的 STEP；未发送申请邮件。TI 下载另行汇总供下一次集成。紧固件堆叠、锁止、线束、声道和导光等仍未完成，本次不构成制造或实物验收。
