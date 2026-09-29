# 供 TA 讨论的电源方案 — 2026-09-29

[English](README.md) · [冻结版 TBD](../../TBD.zh-CN.md) · [计算依据](engineering.zh-CN.md) · [采购清单](procurement.zh-CN.md)

**推荐方案 A：AP63203 降压。** 方案 B 是低负载 LDO 对照方案，不能当作等效的 0.6 A 供电方案。两套都是可编辑的原理图／PCB 草案，**均已在 60 × 100 mm 上完成布线，但尚未获准制板**。

两套分别从已先行推送的 **64f5387**、标签 **r1-pre-power-tbd-20260928** 出发，互不派生。根目录 `pcb/` 与冻结版逐字节一致；见 [追溯与检查](verification.json)。团队选定方案前，不覆盖冻结版。

| 对比 | [A：AP63203 降压](option-a-buck/README.zh-CN.md) | [B：LDL1117 LDO](option-b-ldo/README.zh-CN.md) |
|---|---|---|
| 3.3 V 规划负载 | 0.6 A，须实测核实 | 先按 ≤0.2 A，须验证温升 |
| 稳压损耗估算 | 假设效率 90–85%，0.6 A 时约 0.22–0.35 W | 5 V、0.6 A 时 1.02 W；5.5 V 时 1.32 W |
| PCB | 60 × 100 mm、四层、116 个封装 | 同尺寸层数、113 个封装 |
| 原理图新增 | 七项 TBD 都已画出 | 同样七项，稳压部分不同 |
| 主要代价 | 开关回路、纹波／EMI、电感 | 电路较简单，但散热限制严格 |
| KiCad 检查 | ERC 0、parity 0；0 未连接，仅 2 项已同意忽略的 USB 丝印警告 | ERC 0、parity 0；0 未连接，仅 2 项已同意忽略的 USB 丝印警告 |
| 建议 | 首选方向，待 TA 和台架验证 | 只有实测负载较低时考虑 |

## 五分钟检查顺序

1. 看 [冻结版缺失的七项功能](../../TBD.zh-CN.md) 和 [GitHub 标签](https://github.com/ziyanzeng/agentdock-hardware/tree/r1-pre-power-tbd-20260928)。
2. 看 [电流、保护、启动计算](engineering.zh-CN.md)，区分设计假设和器件保证值。
3. 打开 A 的 [KiCad 工程](option-a-buck/pcb/agentslot_g431.kicad_pro)、[原理图](option-a-buck/pcb/agentslot_g431.kicad_sch) 和 [PCB](option-a-buck/pcb/agentslot_g431.kicad_pcb)。B 目录也有独立整套文件。每套原理图仍是一张 A1，左侧原模块，右侧新增电源分模块。
4. 查看各方案 BOM 和 [来源／价格](procurement.zh-CN.md)。新增元件都是“建议采购”，没有下单，也未改动冻结主 BOM。
5. 和 TA 按以下清单讨论，做出选择后再把选中方案提升为根目录主设计。

## 与 TA 讨论的决定

- [ ] 是否接受 A 的降压方向及 0.6 A 预算；实测 MCU、三块 NFC、Hall 的总电流。
- [ ] STM32 UCPD 如何确认 **5 V / 3 A** 供电，以及权限丢失时如何关负载。2 A 限流电路不能替代 USB 取电许可。
- [ ] 是否能可靠焊接 2 × 2 mm RPW eFuse；复核本地焊盘、钢网和回流流程。
- [ ] 电流／欠压／过压阈值、220 µF 储能、故障锁存／重试和热插拔／短路测试方法。
- [ ] 制板前复核降压输入环路、FB 取样、回流路径、USB 走线与 CC／线束保护范围。
- [ ] 测量机构保持力、反向驱动后，再决定机械定位卡扣；Hall 回零不能代替机械保持。
- [ ] 确定 LED、排针、配套线束完整料号及 MLCC 有效容量，并确认采购。

## 60 mm 布线结果及剩余门槛

[60 mm 修订记录](routing-60mm.zh-CN.md) 说明扩板、局部重布与线宽例外。两版均达到 **0 未连接、0 DRC 错误、0 parity 问题**。报告中的两条警告是用户此前同意忽略的 USB 丝印/板边项，没有新增忽略项。原有电机、USB、Hall、NFC 网络均已连接。

增加的 10 cm² 用于右侧新增电源器件。BOOT0 与 VBUS 检测分别用了 **5.718 mm、5.201 mm 的局部 In1 跨接**，才能离开 MCU 周围封闭的走线通道。填充后的地铜仍为一个连通多边形，原生 DRC 没有地网开路。**直流连通不代表高频回流合格**，制板前必须请 TA 检查这两处地铜局部开槽及 USB、开关电源的回流。In2 电源铜区用显式桥接连通。

一般电源主干仍为 1 mm，MCU 局部供电 0.5 mm，信号 0.25 mm；细间距焊盘及小电流检测/放电支路例外逐项记录。Buck 环路/反馈、LDO 散热、完整料号、本地封装、实际 Mac/线缆取电验证及机械配合仍待审阅或实测。没有生成 Gerber 或制板订单包。

最新 [A 3D 预览](option-a-buck/review/pcb-60mm-render.png)、[B 3D 预览](option-b-ldo/review/pcb-60mm-render.png) 由最终原生文件渲染。本轮 computer use 重开 KiCad 持续超时，原生 GUI 复核尚待完成；之前的 50 mm GUI 截图仅作历史记录。

## 目录与 agent 接口

- `option-*/pcb/`：独立工程、原理图、PCB 和本地库。
- `option-*/README*.md`、`BOM*.md`：方案、完成状态和新增元件。
- `engineering*.md`、`procurement*.md`：计算、来源、待决定问题。
- `sources/manifest.json`：官方来源、已存 PDF 哈希和未下载项；第三方版权保留，见 [资料声明](../../components/NOTICE.md)。
- `option-*/review/`：原生检查、原理图 SVG、布线记录、GUI 截图。
- `tools/`：可审计的本次构建脚本，**会改写方案文件，不是日常安全重生成命令**。`build_boards.py` 会把指定草案恢复到冻结板起点，不可覆盖后续人工编辑。

运行 `python3 proposals/power-options/tools/check_snapshot.py` 核对哈希、起点和引脚不变量；根目录的 `python3 tools/hw.py check` 检查仓库一致性。均不代表电气验收。需要 KiCad 10.0.6 标准库；本地 RPW／电感封装待独立复核。未填充 firmware 仓库。
