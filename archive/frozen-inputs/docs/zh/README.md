# AgentDock 硬件

**装配找件请按 PCB 丝印使用：**[v0.1.0 BOM](../../bom/v0.1.0/README.zh-CN.md) · [v0.2.0 BOM](../../bom/v0.2.0/README.zh-CN.md) · [BOM 总入口及 Excel](../../bom/INDEX.zh-CN.md)。第一列已改为实际位号，旧目录 Cxx 编号仅供历史追溯。

Prototype 2 的 CAD 与 BOM 在 `hw/prototype2-modular-voice` 分支单独维护：[四板工程](../../pcb/prototype2/README.zh-CN.md)、[验证与预览](../../validation/prototype2/README.zh-CN.md)、[验证套件 BOM](../../bom/prototype2/validation-kit.zh-CN.md)。下方 v0.1.0 文件仍为保留的 Prototype 1 基线。等待用户复核，不自动合并或放行打样。

**v0.1.0：已选定的 LDO 版本，用于三槽 NFC 与电机机械显示桌面设备。**

[English](../../README.md) · [版本说明](../../releases/v0.1.0/README.zh-CN.md) · [当前状态](STATUS.md) · [快速开始](getting-started.md) · [Agent 入口](agents.md)

[![仓库检查](https://github.com/ziyanzeng/agentdock-hardware/actions/workflows/repository-checks.yml/badge.svg)](https://github.com/ziyanzeng/agentdock-hardware/actions/workflows/repository-checks.yml)
[![v0.1.0 LDO](../assets/review.svg)](../../releases/v0.1.0/README.zh-CN.md)
[![KiCad 10.0.6](../assets/kicad.svg)](getting-started.md)
[![60 × 100 mm 四层板](../assets/board.svg)](pcb.md)

AgentDock 将实体 NFC 槽位与软件项目状态、三组机械显示关联。STM32G431RBT6 主板连接三块外置电机驱动板、三块 MFRC522 读卡板和三个远端 Hall 探头；硬件、固件与主机软件各自维护仓库及验收记录。

<!-- status:start -->
**v0.1.0 设计基线 · 尚未达到制造条件 · 未进行实物验证。**

证据状态：`current`。ERC **0 错误 / 0 警告**；DRC 活动问题 **2**（逐项忽略 **0**），未连线 **0**，一致性问题 **0**。

[检查记录](../../validation/verification.json) · [当前状态](../../STATUS.md)

<!-- status:end -->

## 打开当前设计

| 目的 | 当前入口 |
| --- | --- |
| 修改主板 | [KiCad 工程](../../pcb/agentslot_g431.kicad_pro)、[源原理图](../../pcb/agentslot_g431.kicad_sch)、[PCB](../../pcb/agentslot_g431.kicad_pcb) |
| 审阅紧凑分组 | [易读原理图](../../pcb/agentslot_g431_readability_improvement.kicad_sch)、[PDF](../../releases/v0.1.0/mainboard-readable.pdf) |
| 审阅布局布线 | [正面铜层／丝印](../../releases/v0.1.0/pcb-front.svg)、[USB 修正记录](../../proposals/power-options/option-b-ldo/review/usb-layout-improvement/README.zh-CN.md) |
| 固件和线束 | [当前接口约定](interfaces.md)、[NFC 复位决定](../../proposals/power-options/option-b-ldo/review/usb-layout-improvement/nfc-reset-decision.zh-CN.md) |
| 准备元件 | [单套 DigiKey 下单清单](../../bom/DIGIKEY_ORDER.zh-CN.md)、[当前装配 BOM](../../bom/INDEX.zh-CN.md)、[学校／缺件清单](../../bom/PROTOTYPE1_REMAINING.zh-CN.md)、[元件资料](component-index.md) |
| 远端 Hall | [探头工程](../../pcb/hall_probe.kicad_pro)、[紧凑探头 PDF](../../proposals/hall-probe-readability/review/hall_probe_readability_improvement.pdf) |
| 团队任务 | [协作指南](CONTRIBUTING.md)、[Issues](https://github.com/ziyanzeng/agentdock-hardware/issues)、[milestones](https://github.com/ziyanzeng/agentdock-hardware/milestones) |

当前设计源已提升至 `pcb/`。`proposals/` 中的 LDO 保留为已审阅的提升来源，Buck 为替代方案研究；不要继续把方案副本当作主板修改。[版本清单](../../releases/v0.1.0/manifest.json)记录来源及哈希。

## 系统关系

```mermaid
flowchart LR
    Host[主机应用] <-->|USB FS / 计划 CDC 固件| MCU[STM32G431RBT6]
    USB[USB-C 5 V] --> Protect[TVS + 防回灌 + eFuse]
    Protect --> LDO[LDL1117S33R 3.3 V]
    LDO --> MCU
    Protect --> MotorSwitch[TPS2553 电机开关]
    MotorSwitch --> Drivers[三块外置 ULN2003 板]
    MCU -->|12 路相位 GPIO| Drivers
    Drivers --> Motors[三台 5 V 步进电机]
    LDO --> NFCSwitch[TPS22918 NFC 开关]
    NFCSwitch --> NFC[三块外置 MFRC522]
    MCU <-->|SPI / CS / RST / IRQ| NFC
    Hall[三个远端 Hall 探头] --> MCU
```

图示为已选电路，不代表固件或台架测试完成。见[架构](architecture.md)、[模块状态](STATUS.md)、[装配验证](assembly-validation.md)。

## 快速开始

```bash
git clone git@github.com:ziyanzeng/agentdock-hardware.git
cd agentdock-hardware
python3 tools/hw.py status --json
python3 tools/hw.py check
python3 -m unittest discover -s tools/tests
```

使用 Python 3.11+、KiCad 10.0.6 及标准库，打开 `pcb/agentslot_g431.kicad_pro`。外部改文件前先保存关闭旧 CAD 窗口。`python3 tools/hw.py verify --record` 执行原生检查；保留警告会使严格检查返回 1。见[工具约定](tools.md)。

## 仓库导览

| 路径 | 用途 |
| --- | --- |
| [pcb/](pcb.md) | 当前 LDO 主板、审阅图及远端 Hall 源文件 |
| [releases/v0.1.0/](../../releases/v0.1.0/README.zh-CN.md) | 版本范围、提升哈希及审阅导出 |
| [bom/](bom.md) | 当前装配表与明确适用范围的采购记录 |
| [components/](components.md) | Datasheet、模型与来源 |
| [mechanical/](mechanical.md) | 主板／探头摆件导出及机械验收边界 |
| [docs/](index.md) | 英文设计协作规范，中文位于 docs/zh/ |
| [validation/](validation.md) | 原生报告、引脚意图及哈希验证 |
| [proposals/power-options/](../../proposals/power-options/README.zh-CN.md) | A/B 电源历史研究与推算 |
| [tools/](tools.md) | 状态、一致性、原生验证及文档生成 |

## 版本范围和下一步

- [x] 采用 LDO 为 v0.1.0，将已审阅的 60×100 mm 设计提升至 pcb/。
- [x] 包含电源保护、电机/NFC/Hall、调试、LED 及测试点。
- [x] 通过布局改善 USB，保留主动 NFC 复位与内部 USB-C Rd。
- [ ] 补齐准确接口／LED 采购，完成模组偏置、线束与三读卡器测试。
- [ ] 制板前验证 Mac 供电许可、LDO 温升、三电机同时工作、USB 叠层及机械装配。

此版本标记已确认的**设计基线**，不包含制造文件或实物验收。旧 R1 导出为历史资料；电源补全前的板子可从 [r1-pre-power-tbd-20260928](https://github.com/ziyanzeng/agentdock-hardware/tree/r1-pre-power-tbd-20260928)恢复。[TBD 文档](../../TBD.zh-CN.md)记录该历史快照，不表示 v0.1.0 仍缺这些电路。

## 协作与资料

[Issues](https://github.com/ziyanzeng/agentdock-hardware/issues)记录负责人和证据。同一 KiCad 文件修改前先协调，通过分支／PR 协作，同时更新中英文。[project.json](../../project.json)驱动状态；[AGENTS.md](../../AGENTS.md)为 agent 入口。

- [agentdock-firmware](https://github.com/ziyanzeng/agentdock-firmware)：预留 STM32 工作，此硬件版本未实现固件。
- [agent-session-manager](https://github.com/ziyanzeng/agent-session-manager)：主机软件，有独立接口约定。
- [ST G431](https://www.st.com/en/microcontrollers-microprocessors/stm32g431rb.html)、[NXP MFRC522](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf)、[本地资料](component-index.md)。

本仓库为 ECE445 团队私有仓库，项目源文件未授予开源许可。第三方资料保留原条款，见[声明](component-notice.md)。
