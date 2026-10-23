# B 方案：LDL1117S33R 线性稳压

> Option B LDO 已选为 v0.1.0，并复制到权威根目录 `pcb/`。这里保留比较/审阅历史，后续主板修改使用根工程。见[已选版本](../../../../releases/v0.1.0/README.zh-CN.md)。

[English](README.md) · [比较](../README.zh-CN.md) · [BOM](BOM.zh-CN.md) · [布局](../relayout.zh-CN.md) · [推算](../engineering.zh-CN.md) · [采购](../procurement.zh-CN.md)

需要审阅 A2 紧凑分组、局部短线和 MCU 引脚标签时，请打开独立的[可读性改进副本](review/readability_improvement/README.zh-CN.md)或其 [PDF](review/usb-layout-improvement/agentslot_g431_readability_improvement.pdf)。原始原理图和 PCB 仍是设计源。

[USB 布局修正（2026-09-29）](review/usb-layout-improvement/README.zh-CN.md)：主路径长度差已降为 **0.041 mm**，未增加蛇形线；DRC 错误／未连接／一致性问题均为 0。CC 保留内部 Rd。[NFC 复位决定与制板前检查](review/usb-layout-improvement/nfc-reset-decision.zh-CN.md)记录主动 GPIO 顺序及电平裕量计算。

**评审模型，尚未批准制板。** 独立基线 `64f5387`；本次工作分支 `modeling/two-power-options-leaded-protection-relayout`，根目录基线未改。

打开[工程](pcb/agentslot_g431.kicad_pro)、[单页原理图](pcb/agentslot_g431.kicad_sch)、[PCB](pcb/agentslot_g431.kicad_pcb)、[当前注释版原理图](review/usb-layout-improvement/agentslot_g431_readability_improvement.svg)、[USB 铜线局部](review/usb-layout-improvement/usb-routing-layers.png)。

- 新增 39 个物理元件，总计 117 个；新增料号均有 DigiKey 条目。
- 60 × 100 mm 四层板；定位孔位于矩形四角，MCU/USB 居中，电机接口靠右边。
- 保留电阻电容功能编组与基线引脚含义；唯一已记录变化为 U1 第 51 脚 VBUS 检测。
- 本版本以 [ERC](review/usb-layout-improvement/erc-source.json)、[DRC/一致性](review/usb-layout-improvement/drc.json)、[哈希快照](review/usb-layout-improvement/verification.json)为准。旧 `relayout/` 报告／渲染及 `../verification.json` 保留为历史快照。
- [线宽审计](pcb/routing-policy.json)及[实际元件位置](placement.json)对应原生文件。

仅作为低负载对照，先限制为持续 ≤0.2 A；不能把它当作与 0.6 A Buck 热性能等价的方案，须实测最坏温升。

以下为历史整板布局渲染；U9/C29 及 USB 铜线已按上述报告调整。

![先前 KiCad 顶视图](review/relayout/pcb-render.png)

剩余验收见[布局评审](../relayout.zh-CN.md)。检查通过不代表已采购或可以直接下单制板。
