# PCB 设计源文件 — v0.1.0

[English](../../pcb/README.md) · [主工程](../../pcb/agentslot_g431.kicad_pro) · [版本说明](../../releases/v0.1.0/README.zh-CN.md) · [接口](interfaces.md)

当前权威主板为 **LDO 方案、60×100 mm、四层、117 个封装**：113 个原理图封装（含六个测试点）及四个板级定位孔。以后主板修改在 `pcb/` 进行。旧 R1 可由 `r1-pre-power-tbd-20260928` 标签恢复，`proposals/` 保留 A/B 方案历史。

| 用 KiCad 10.0.6 打开 | 用途 |
|---|---|
| [主工程](../../pcb/agentslot_g431.kicad_pro) | 与 PCB 关联的源原理图及板图 |
| [紧凑易读工程](../../pcb/agentslot_g431_readability_improvement.kicad_pro) | 独立审阅副本：短线分组、标签及接地符号 |
| [Hall 探头工程](../../pcb/hall_probe.kicad_pro) | 12×18 mm 双层小板，装配三份 |
| [Hall 易读版](../../archive/proposals/hall-probe-readability/review/README.zh-CN.md) | 独立易读原理图及 PDF |

需安装 KiCad 标准符号、封装和 3D 库。J2 使用 CAD-assignment 原有的 `Connector_USB:USB_C_Receptacle_GCT_USB4085`，选定 USB4085-GF-A，非 DNP；不需要单独定制 USB 封装。项目内 AgentDock 和 PowerProposal 库用于 Hall/电源器件，保留历史库名以维持引用。

J3–J5 接外置电机驱动板，J6–J8 接外置读卡器，J9–J11 接 Hall 探头。每个探头包含 DRV5023AJELPGMQ1、100 nF 去耦及三针接口；上拉、串联电阻、可选 C12–C14 滤波及保护在主板。线束采购及机械方向仍待验证。

外部编辑前保存并关闭旧 GUI 缓冲区。改铜后重新铺铜、保存，执行 `python3 tools/hw.py verify --record`，再执行 `docs`、`check`。两条已接受 USB 丝印边缘警告保留显示。v0.1.0 不代表制造文件包或实物验收。
