# 方案 A — AP63203WU-7

[English](README.md) · [对比入口](../README.zh-CN.md) · [BOM](BOM.zh-CN.md) · [计算](../engineering.zh-CN.md) · [采购](../procurement.zh-CN.md)

**TA 讨论草案，不能制板。** 独立起点为冻结 commit `64f5387`，不是从另一个方案修改；根目录 `pcb/` 保持不变。

打开 [工程](pcb/agentslot_g431.kicad_pro)、[单页原理图](pcb/agentslot_g431.kicad_sch)、[PCB](pcb/agentslot_g431.kicad_pcb) 或 [原理图 SVG](review/agentslot_g431.svg)。[原理图 GUI 检查](review/schematic-gui.png)。

针对 0.6 A 规划负载，发热更低，所以推荐此方向。包含 4.7 µH 电感、自举电容、两颗 22 µF 输出电容。稳定性、有效容量和开关环路仍需验证。

## 完成状态

- [x] 原理图画出七项缺失功能，新增 38 个实物器件。
- [x] PA15／51脚新增保护后 VBUS 检测；其余基线焊盘网络含义不变。
- [x] 保留 50 × 100 mm、四层板和基线器件位置。
- [x] 新增器件已摆放，仅在本草案移除局部冲突铜线并尝试布线。
- [x] 原生 ERC 0 项，原理图／PCB parity 0 项。
- [ ] 布线尚未完成：**48 项未连接**。
- [ ] DRC 尚未清零：**88 项警告**，主要为悬空铜线和丝印碰撞；该次检查没有新增铜间距／courtyard 错误。
- [ ] 补回打开的原有网络，优化供电回流／USB，调整丝印。
- [ ] 确认采购、独立复核本地焊盘／钢网、完成实物／热／电源许可验证。

记录：[ERC](review/erc.json)、[DRC](review/drc.json)、[布线尝试](review/routing-progress.json)、[移除的原铜线](review/removed-baseline-copper.json)、[摆放](placement.json)。全局忽略项及原有个别排除项继承自基线，没有为隐藏新增错误而增加忽略。

## 视觉检查

已通过 computer use 在 KiCad 原生 GUI 打开；状态栏 **Unrouted 48** 与报告一致。除了继承的 USB 正常探出，器件留在板内；新增电源区域文字拥挤，仍要整理。RPW／电感缺少已验证的 3D 实体，不能用“看不到模型”证明间距合格。

![KiCad 实际 PCB 截图](review/pcb-gui.png)

## 选定后的完成顺序

1. 给稳压器／输入网络留出合理局部空间，必要时移动基线元件；空白铜区不一定没有走线。
2. 完成电源路径／铜面、细脚扇出，再完成 EN／FAULT／PA15 和被打开的 USB／电机／Hall／NFC 网络。
3. 检查回流与敏感路径、整理丝印，重跑 DRC／parity、引脚和装配检查。
4. 按共用工程计划完成台架与实际 Mac／线缆供电验证。

[3D GUI 截图](review/pcb-3d-gui.png) 可看标准器件和 8 mm 电机储能电容；U5、L1 的实体模型缺失。
