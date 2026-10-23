# LDO 原理图可读性改进

> 历史报告／导出快照。2026-09-29 的 [USB 修正与原理图新注释](../usb-layout-improvement/README.zh-CN.md)更新了 USB 布线状态，并提供当前 ERC／DRC／哈希证据。[当前可读性 PDF](../usb-layout-improvement/agentslot_g431_readability_improvement.pdf)。该注释更新没有改变两份原理图的电气连接。

[English](README.md) · [方案 B](../../README.zh-CN.md) · [可编辑原理图](../../pcb/agentslot_g431_readability_improvement.kicad_sch) · [审阅项目](../../pcb/agentslot_g431_readability_improvement.kicad_pro) · [PDF](agentslot_g431_readability_improvement.pdf) · [SVG](agentslot_g431_readability_improvement.svg) · [验证记录](verification.json)

**仅用于审阅的排版副本，版本 B-view-2，2026-09-29。** 原始[原理图](../../pcb/agentslot_g431.kicad_sch)仍是现有 PCB 的设计源。本次调整绘图布局、标注位置及接地画法，没有修改 PCB、器件选型、引脚分配或装配／DNP 决定。标准接地符号使副本中的地网由原来的局部 `/GND` 命名为全局 `GND`，连接的器件引脚保持不变。

打开带后缀的项目／原理图交互审阅，或查看矢量 PDF。第二版从原先 A0 的审阅布局收紧为**单张 A2**；板子尺寸仍是 60 × 100 mm。

## 绘图约定

本地参考为 `CAD-Assignment/0911submission/kicad-cad-assignment-project.kicad_sch`。采用其中“一个功能模块内包含多个紧凑局部电路组”的方法。

- 每组器件仍留在所属 submodule 边界内。
- 分压电阻、RC、并联电容、LED／电阻、Hall 滤波和缓冲器偏置等局部关系用短线直连。
- 较远的组之间继续用标签，包括同一 submodule 内；电源标签与标准 `power:GND` 接地符号替代绕远的回线。所有接地标注均使用专用符号，不再保留裸 GND local/global label。接口处的接地符号沿短引脚线转向，隐藏重复的 GND 文字以避免拥挤。
- MCU 的 GPIO 标签贴近引脚、短线对齐。重复 CC 标签保留 PA9/PB6、PA10/PB4 原有连接，不再围绕 MCU 拉长线。
- MCU 电容分成 **VDD（C1–C4）、VBAT（C5）、VDDA（C6/C9）、VREF+（C7/C10）、储能（C8）**，每组通过短母线连接。它们仍接原有 `3V3_LOGIC` 和 `GND`。
- 信号及供电网络继续使用**同页 local label**，保留原始网络名称；接地单独使用标准全局电源符号。单张图中同名标签在电气上相连，不必画长线；assignment 的框形 global label 可以跨层级连接，本副本不需要扩大标签作用范围。
- 圆点表示线的连接；蓝叉是明确不接的引脚；红叉保留 DNP 装配状态。

[MCU 局部图](mcu-detail.png) · [Hall 局部图](hall-detail.png)

## C12–C14 和远端 Hall 的边界

**DNP = Do Not Populate，暂不焊接。** C12–C14 是主板上预留的 **1 nF 信号滤波电容**，接在 R21–R23 后、MCU 输入侧与地之间。焊盘和线路都保留，初次装配不装电容。红叉不代表漏连线、ERC 错误或取消 Hall 检测功能。

等实际线束在电机运行时测过噪声和回零边沿时序，再决定是否装上。此次排版改进不改变装配决定，因此保留红叉。

| 位置 | 电路／硬件 |
|---|---|
| 翻片机构附近的固定远端探头 | DRV5023AJELPGMQ1、**紧贴 VCC/GND 的 100 nF 去耦电容**、三线接口／小载板 |
| 回到主板 J9–J11 的线束 | 1 = `3V3_LOGIC`；2 = `GND`；3 = `HALLx_RAW` |
| 主板 | R18–R20 的 4.7 kΩ 上拉；R21–R23 的 220 Ω 串阻；可选 1 nF C12–C14；U11/U12 ESD；MCU PA0/PA1/PA2 输入 |
| 运动机构 | 标记唯一零位的磁铁 |

“Remote”表示远离主 PCB，**可以安装在外壳内部、靠近机构的位置**，不意味着必须放在外壳外。远端 **100 nF 是现有探头设计中的电源去耦，不是 C12–C14**。一颗 Hall／磁铁只提供“零位／非零位”，上电后回零再按步数定位，不能静止识别每一页。详见[远端传感器计划](../../../../../../docs/zh/remote-sensors.md)和[实施记录](../../../../../../docs/zh/sensor-implementation.md)。

## 审阅索引

| 区块 | 局部电路 |
|---|---|
| 01 | USB-C、USB2 成对引脚、数据／CC ESD、电源／地测试点 |
| 02 | TVS、LM74700＋Q1 防回灌、接 ANODE 的 C31 |
| 03 | eFuse、紧凑 UVLO／OVLO 分压、dV/dt、限流、故障上拉 |
| 04 | LDO、局部输入／输出电容与测试点 |
| 05 | VBUS 分压／滤波与施密特缓冲器 |
| 06 | STM32G431 贴近引脚的标签、按用途分组的去耦电容 |
| 07 | SWD、复位上拉／RC／按键、复位测试点、BOOT0 下拉 |
| 08 | 电机电源开关、默认关闭、限流和储能 |
| 09 | NFC 电源开关、默认关闭、CT、QOD 电阻 |
| 10 | 三路外置电机接口、三组下拉电阻 |
| 11 | 四组板载 LED／电阻、外接 VALID LED 接口 |
| 12 | 三组主板 Hall 调理、接口和 ESD |
| 13 | 三路 NFC、MISO 缓冲／偏置、U4 电源与未用单元 |

## 验证与范围

KiCad 10.0.6 导出并比对两份网表：**91 个网络的器件引脚归属完全一致**，包括故意不接的引脚网络。唯一的名称差异为标准接地符号产生的 `/GND` → `GND`，其余 90 个名称完全一致。保留 **113 个电气器件／120 个原有符号单元**，数值、封装、DNP、料号字段、符号 UUID 和原有内嵌库一致；新增 **66 个标准接地符号单元**及标准 `power:GND` 库定义。仅存在于 PCB 的定位孔不在这次原理图对比内。

[ERC](erc.json)：**0 错误、0 警告**，设置不变、没有新增豁免。本版有 **199 个 local label、66 个接地符号、404 段连线**；保留标签是为避免长线、提高审阅效率。原始原理图、原始项目及原先已被本地修改的 PCB 均保持起始 SHA-256。证据：[验证记录](verification.json)、[原始网表](source.net)、[副本网表](netlist.net)、[绘图连接意图](drawing-intent.json)。

已检查 KiCad 原生视图和导出的模块局部图。这是排版副本的验证，不代表[方案 B](../../README.zh-CN.md)的热设计、USB 供电资格、采购、实物测试或投板条件已经全部完成。

## 维护

副本可独立用于审阅；电气改动需另行同步到设计源。**不要从这个审阅项目执行“从原理图更新 PCB”。** 设计源后续变化不会自动更新到此副本。

[构建脚本](../../../tools/build_ldo_readability.py)校验源文件哈希、拒绝覆盖正在编辑的副本，且需要显式 `--replace-review-copy`。重新生成会丢弃此审阅副本后续的手工编辑。保存的 `source.net` 对应记录中的源文件哈希；重建后必须重新导出、比对网表并视觉检查。
