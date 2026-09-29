# 供 TA 讨论的电源方案 — 2026-09-29

[English](README.md) · [冻结版 TBD](../../TBD.zh-CN.md) · [计算依据](engineering.zh-CN.md) · [采购清单](procurement.zh-CN.md)

**推荐方案 A：AP63203 降压。** 方案 B 是低负载 LDO 对照方案，不能当作等效的 0.6 A 供电方案。两套都是可编辑的原理图／PCB 草案，**均未完成布线，不能制板**。

两套分别从已先行推送的 **64f5387**、标签 **r1-pre-power-tbd-20260928** 出发，互不派生。根目录 `pcb/` 与冻结版逐字节一致；见 [追溯与检查](verification.json)。团队选定方案前，不覆盖冻结版。

| 对比 | [A：AP63203 降压](option-a-buck/README.zh-CN.md) | [B：LDL1117 LDO](option-b-ldo/README.zh-CN.md) |
|---|---|---|
| 3.3 V 规划负载 | 0.6 A，须实测核实 | 先按 ≤0.2 A，须验证温升 |
| 稳压损耗估算 | 假设效率 90–85%，0.6 A 时约 0.22–0.35 W | 5 V、0.6 A 时 1.02 W；5.5 V 时 1.32 W |
| PCB | 50 × 100 mm、四层、116 个封装 | 同尺寸层数、113 个封装 |
| 原理图新增 | 七项 TBD 都已画出 | 同样七项，稳压部分不同 |
| 主要代价 | 开关回路、纹波／EMI、电感 | 电路较简单，但散热限制严格 |
| KiCad 检查 | ERC 0、parity 0；48 项未连接、88 项 DRC 警告 | ERC 0、parity 0；42 项未连接、90 项 DRC 警告 |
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
- [ ] 布线前复核降压输入环路、FB 取样、回流路径、USB 走线与 CC／线束保护范围。
- [ ] 测量机构保持力、反向驱动后，再决定机械定位卡扣；Hall 回零不能代替机械保持。
- [ ] 确定 LED、排针、配套线束完整料号及 MLCC 有效容量，并确认采购。

## PCB 尝试尚未完成什么

新增封装已放下且无 courtyard 重叠，但保留全部原器件位置限制了扇出。DRC 仍有表中未连接项，以及悬空铜线、丝印警告。为让出空间，草案里的部分既有 USB、Hall2、M3_IN4、NFC3_CS 走线被打开，必须在各自草案中补回；`review/removed-baseline-copper.json` 有记录。原理图 ERC 和板图 parity 通过，不代表这些实际连线已完成。

本次布线尝试主电源干线为 1 mm；继承的 MCU 局部电源为 0.5 mm；数据为 0.25 mm。细间距焊盘／接地的短 0.25 mm 扇出记录在 `review/routing-progress.json`，须复核电流密度和制造能力。Buck 的 SW 铜形、宽度和环路仍需专门优化，USB 差分几何也未验收。没有生成制板 Gerber 或下单包。

## 目录与 agent 接口

- `option-*/pcb/`：独立工程、原理图、PCB 和本地库。
- `option-*/README*.md`、`BOM*.md`：方案、完成状态和新增元件。
- `engineering*.md`、`procurement*.md`：计算、来源、待决定问题。
- `sources/manifest.json`：官方来源、已存 PDF 哈希和未下载项；第三方版权保留，见 [资料声明](../../components/NOTICE.md)。
- `option-*/review/`：原生检查、原理图 SVG、布线记录、GUI 截图。
- `tools/`：可审计的本次构建脚本，**会改写方案文件，不是日常安全重生成命令**。`build_boards.py` 会把指定草案恢复到冻结板起点，不可覆盖后续人工编辑。

运行 `python3 proposals/power-options/tools/check_snapshot.py` 核对哈希、起点和引脚不变量；根目录的 `python3 tools/hw.py check` 检查仓库一致性。均不代表电气验收。需要 KiCad 10.0.6 标准库；本地 RPW／电感封装待独立复核。未填充 firmware 仓库。
