# 方案 B — LDL1117S33R

[English](README.md) · [对比](../README.zh-CN.md) · [BOM](BOM.zh-CN.md) · [60 mm 变更](../routing-60mm.zh-CN.md) · [计算](../engineering.zh-CN.md) · [采购](../procurement.zh-CN.md)

**布线已完成；制板前仍须 TA 审阅。** 独立起点为冻结 commit `64f5387`，根目录 `pcb/` 未改动；先前 50 mm 方案保留在 `f738acc`。

打开 [工程](pcb/agentslot_g431.kicad_pro)、[单页原理图](pcb/agentslot_g431.kicad_sch)、[PCB](pcb/agentslot_g431.kicad_pcb)、[原理图 SVG](review/agentslot_g431.svg) 或 [当前铜层/丝印图](review/pcb-60mm-front.svg)。

低负载备选：先按持续 ≤0.2 A 并实测温升；0.6 A 会耗散 1.02–1.32 W，尚未认可。SOT-223 散热片为 3.3 V 输出。

## 完成清单

- [x] 原理图包含七项建议功能，新增 35 个实物器件。
- [x] PA15/51 脚检测保护后 VBUS；其余基线焊盘含义保持不变。
- [x] 60 × 100 mm、四层，原有 78 个封装位置保留。
- [x] 所有预期网络已连接；原生未连接数 **0**。
- [x] ERC **0**、parity **0**、DRC 错误 **0**；只剩 **2 项此前已同意忽略的 USB 丝印/板边警告**。
- [x] 两处低速信号局部跨接后，地铜仍为一个连通多边形。
- [ ] TA 审查 5.718 mm BOOT0、5.201 mm VBUS 检测 In1 跨接，以及电源/USB 回流和细脚出口。
- [ ] 采购、本地封装/锡膏、实物/热/电源许可及 60 mm 机械配合验收。
- [ ] 原生 GUI 复核；本轮 computer use 读取 KiCad 持续超时。

证据：[ERC](review/erc.json)、[DRC](review/drc.json)、[快照哈希](../verification.json)、[线宽规则](pcb/routing-policy.json)、[摆放](placement.json)。各次布线/导入/移除记录在 `review/`；失败候选不代表电气验收，没有为新增电路增加忽略项。

## 最新视觉证据

以下为 **KiCad CLI 从当前 60 mm 原生板渲染的图片**，已检查器件摆放和丝印可读性，不是成功打开 GUI 的截图。旧 `pcb-gui.png` / `pcb-3d-gui.png` 是历史 50 mm 状态，不作为当前验证。U5 缺少已验证的实体模型，不能以模型缺失证明间距。

![当前 60 mm KiCad 渲染](review/pcb-60mm-render.png)

提升为主设计或生成生产文件前，需完成 [共同验收门槛](../routing-60mm.zh-CN.md)。
