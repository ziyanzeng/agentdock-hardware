# B 方案：LDL1117S33R 线性稳压

[English](README.md) · [比较](../README.zh-CN.md) · [BOM](BOM.zh-CN.md) · [布局](../relayout.zh-CN.md) · [推算](../engineering.zh-CN.md) · [采购](../procurement.zh-CN.md)

需要审阅 A2 紧凑分组、局部短线和 MCU 引脚标签时，请打开独立的[可读性改进副本](review/readability_improvement/README.zh-CN.md)或其 [PDF](review/readability_improvement/agentslot_g431_readability_improvement.pdf)。原始原理图和 PCB 仍是设计源。

**评审模型，尚未批准制板。** 独立基线 `64f5387`；本次工作分支 `modeling/two-power-options-leaded-protection-relayout`，根目录基线未改。

打开[工程](pcb/agentslot_g431.kicad_pro)、[单页原理图](pcb/agentslot_g431.kicad_sch)、[PCB](pcb/agentslot_g431.kicad_pcb)、[原理图预览](review/relayout/agentslot_g431.svg)、[正面铜层](review/relayout/pcb-front.svg)。

- 新增 39 个物理元件，总计 117 个；新增料号均有 DigiKey 条目。
- 60 × 100 mm 四层板；定位孔位于矩形四角，MCU/USB 居中，电机接口靠右边。
- 保留电阻电容功能编组与基线引脚含义；唯一已记录变化为 U1 第 51 脚 VBUS 检测。
- 当前以 [ERC](review/relayout/erc.json)、[DRC/一致性](review/relayout/drc.json)、[哈希快照](../verification.json)为准。`relayout/` 外的旧评审结果属于历史版本。
- [线宽审计](pcb/routing-policy.json)及[实际元件位置](placement.json)对应原生文件。

仅作为低负载对照，先限制为持续 ≤0.2 A；不能把它当作与 0.6 A Buck 热性能等价的方案，须实测最坏温升。

![当前 KiCad 顶视图](review/relayout/pcb-render.png)

剩余验收见[布局评审](../relayout.zh-CN.md)。检查通过不代表已采购或可以直接下单制板。
