# AgentDock 硬件

[TA 电源方案 A／B、计算、采购与 PCB 草案](../../proposals/power-options/README.zh-CN.md)

[电源补全前冻结基线与待定项](../../TBD.zh-CN.md)

**通过 NFC 关联的机械显示，让软件项目状态在三槽桌面设备上可见。**

[English](../../README.md) · [当前状态](STATUS.md) · [快速开始](getting-started.md) · [待办](https://github.com/ziyanzeng/agentdock-hardware/issues) · [Agent 入口](agents.md)

[![仓库检查](https://github.com/ziyanzeng/agentdock-hardware/actions/workflows/repository-checks.yml/badge.svg)](https://github.com/ziyanzeng/agentdock-hardware/actions/workflows/repository-checks.yml)
[![R1 review](../assets/review.svg)](STATUS.md)
[![KiCad 10.0.6](../assets/kicad.svg)](getting-started.md)
[![50 × 100 mm 四层板](../assets/board.svg)](pcb.md)

AgentDock 将实体槽位、NFC 标签与主机应用连接。预期设备识别插入的标签，控制三个电机显示机构，并通过 Hall 传感器建立回零位置。本仓库包含 STM32G431RBT6 主板、元件资料、板级机械布局模型、采购记录和硬件验证工作。

主板仍是可编辑的工程原型。NFC 读卡器和电机是外部模块，最终线束和机械装配尚待完成。完整系统边界见[架构说明](architecture.md)。

<!-- status:start -->
**R1 审阅版 · 尚未达到制造条件 · 未进行实物验证。**

证据状态：`current`。ERC **3 错误 / 3 警告**；DRC 活动问题 **0**（逐项忽略 **2**），未连线 **0**，一致性问题 **0**。

[检查记录](../../validation/verification.json) · [当前状态](../../STATUS.md)

<!-- status:end -->

> [!IMPORTANT]
> CI 徽章只表示仓库一致性。电气验收、实物测试与制造条件分别判断；当前部分电源和接口模块仍未加入板上。

[供电可行性与学校库存核查](power-feasibility.md)：2024 M4 Pro MacBook Pro 的电流预算、机械保持计算和送板前测量项目。

## 按角色开始

| 目的 | 第一步 | 接着查看 |
|---|---|---|
| 了解项目 | [系统架构](architecture.md) | [状态与阻塞项](STATUS.md) |
| 审阅或修改电路 | [KiCad 快速开始](getting-started.md) | [引脚接口](interfaces.md)、[设计审阅](design-review.md) |
| 采购或装配 | [BOM 说明](bom.md) | [中文表格](../../bom/BOM.zh-CN.xlsx)、[资料索引](component-index.md)、[装配检查](assembly-validation.md) |
| 对接固件 | [接口约定](interfaces.md) | [固件仓库](https://github.com/ziyanzeng/agentdock-firmware)，目前预留且为空 |
| Agent 接手 | [Agent 指南](agents.md) | [工具接口](tools.md)、`python3 tools/hw.py status --json` |
| 认领任务 | [协作指南](CONTRIBUTING.md) | [Issues](https://github.com/ziyanzeng/agentdock-hardware/issues)、[里程碑](https://github.com/ziyanzeng/agentdock-hardware/milestones) |

## 系统概览

```mermaid
flowchart LR
    Host[主机应用] <-->|USB CDC 预期接口| MCU[STM32G431RBT6]
    USB[USB-C 5 V 输入] --> Power[电源与保护：未完成]
    Power -.-> MCU
    MCU -->|12 路相位 GPIO| Drivers[三块外置 ULN2003AN 模组]
    Drivers --> Motors[三个外部步进电机]
    Hall[三块外置 DRV5023 Hall 探头] -.-> MCU
    MCU <-->|SPI 与独立控制| NFC[三个外部 MFRC522 读卡器]
    NFC <-->|射频| Tags[NTAG215 标签]
```

图示为预期架构。虚线表示未完成的供电或反馈模块；其余连线表示接口关系，不代表实测通过。完成度以[模块状态](STATUS.md)为准，网络和引脚以[接口约定](interfaces.md)为准。

<p align="center"><a href="../../validation/PCB_LAYOUT_R1.pdf"><img src="../../validation/pcb-preview.svg" alt="实际 R1 PCB 铜层与丝印图，50 × 100 mm" width="330"></a></p>

*由当前 KiCad 文件导出的实际 PCB 图。已选定 USB4085-GF-A，外伸超过板边；J3–J5 接外置电机模块；本图不是制造发布。* [原理图 PDF](../../validation/agentslot_g431_schematic.pdf) · [PCB PDF](../../validation/PCB_LAYOUT_R1.pdf) · [板级 STEP](../../mechanical/agentslot_g431_R1_placement.step)

## 快速开始

需要仓库访问权限、Git、Python 3.11 或更新版本。编辑设计还需要 **KiCad 10.0.6 及标准库**。

```bash
git clone git@github.com:ziyanzeng/agentdock-hardware.git
cd agentdock-hardware
python3 tools/hw.py status
python3 tools/hw.py check
```

在 KiCad 打开 `pcb/agentslot_g431.kicad_pro`，保留项目旁的本地封装表。外部修改文件前，先处理并关闭编辑器中的旧缓冲区。[完整操作步骤](getting-started.md)

## 目录导航

| 位置 | 内容 | 修改规则 |
|---|---|---|
| [pcb/](pcb.md) | 原理图、PCB、工程与本地封装 | 保持引脚网络含义，编辑前协调 |
| [mechanical/](mechanical.md) | 板级 STEP 与后续装配 CAD | 区分暂定和实测几何 |
| [bom/](bom.md) | 主数据、翻译、CSV 与 Excel | 按 ID 修改 JSON，再生成输出 |
| [components/](components.md) | Datasheet、库模型、来源与许可 | 保留适用范围、下载结果和哈希 |
| [docs/](index.md) | 架构、接口、决策与验证流程 | 英文规范源，中文对应版本 |
| [validation/](validation.md) | 当前检查、审阅输出与历史证据 | 绑定设计输入，不将旧证据冒充新检查 |
| [tools/](tools.md) | 状态、检查、BOM 与 KiCad 验证 | 默认读取，显式生成 |
| [.github/](../../.github/) | Issue/PR 模板与 CI | 英文团队流程 |

[project.json](../../project.json) 索引模块、阻塞项和入口。[事实来源规则](architecture.md)说明不同修改应更新哪个文件。

## 路线与协作

- [ ] **Bench Validation：**核对料号与到货；测试单电机/Hall 和单 NFC 通道。
- [ ] **Design Completion：**补齐电源保护、最终连接器、USB 布线与机械适配。
- [ ] **Fabrication Review：**完成独立审阅、最新 ERC/DRC/一致性检查及发布证据。

Issues 管讨论和认领，状态页记录随仓库版本保存的设计快照。认领 Issue、协调受影响文件、建立独立分支，再附证据提交 PR。同一 KiCad 板文件同时修改前，先和当前编辑者协调。[协作细则](CONTRIBUTING.md)

## 相关仓库与引用

- [固件仓库](https://github.com/ziyanzeng/agentdock-firmware)：预留 STM32 工程，目前没有固件实现。
- [主机应用](https://github.com/ziyanzeng/agent-session-manager)：以其版本化协议约束主机行为；本仓库不能证明主机功能已实现。
- [原始规格与差异](references.md)：历史输入及 R1 修正。
- [ST 官方 STM32G431 页面](https://www.st.com/en/microcontrollers-microprocessors/stm32g431rb.html)、[本地资料索引](component-index.md)、[KiCad CLI 手册](https://docs.kicad.org/10.0/en/cli/cli.html)。

## 归属与复用

仓库保持 private，项目自有设计未授予开源许可。第三方 PDF 与 KiCad 库资产保留原作者权利和许可，见[资料归属](component-notice.md)。通过 Issues 联系维护者；贡献与任务负责人以 GitHub 记录为准，不从文档作者推断。
