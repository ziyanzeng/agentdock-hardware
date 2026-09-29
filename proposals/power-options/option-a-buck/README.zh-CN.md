# A 方案：TPS62160DGKT 降压

[English](README.md) · [比较](../README.zh-CN.md) · [BOM](BOM.zh-CN.md) · [布局](../relayout.zh-CN.md) · [推算](../engineering.zh-CN.md) · [采购](../procurement.zh-CN.md)

**评审模型，尚未批准制板。** 独立基线 `64f5387`；本次工作分支 `modeling/two-power-options-leaded-protection-relayout`，根目录基线未改。

打开[工程](pcb/agentslot_g431.kicad_pro)、[单页原理图](pcb/agentslot_g431.kicad_sch)、[PCB](pcb/agentslot_g431.kicad_pcb)、[原理图预览](review/relayout/agentslot_g431.svg)、[正面铜层](review/relayout/pcb-front.svg)。

- 新增 44 个物理元件，总计 122 个；新增料号均有 DigiKey 条目。
- 60 × 100 mm 四层板；定位孔位于矩形四角，MCU/USB 居中，电机接口靠右边。
- 保留电阻电容功能编组与基线引脚含义；唯一已记录变化为 U1 第 51 脚 VBUS 检测。
- 当前以 [ERC](review/relayout/erc.json)、[DRC/一致性](review/relayout/drc.json)、[哈希快照](../verification.json)为准。`relayout/` 外的旧评审结果属于历史版本。
- [线宽审计](pcb/routing-policy.json)及[实际元件位置](placement.json)对应原生文件。

推荐按 0.6 A 预算继续验证；需复核高频回路、反馈和电容有效容量。L1 暂无经过验证的厂家 3D 外形，必须同时查看 2D courtyard 与数据手册。

![当前 KiCad 顶视图](review/relayout/pcb-render.png)

剩余验收见[布局评审](../relayout.zh-CN.md)。检查通过不代表已采购或可以直接下单制板。
