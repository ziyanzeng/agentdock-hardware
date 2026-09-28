# 系统架构与设计依据

[English](../architecture.md) · [首页](README.md) · [接口](interfaces.md)

## 系统边界

AgentDock 预期通过三槽桌面设备，把 NFC 标签物件与主机项目状态关联，并用电机机械显示状态。每槽需要外部 MFRC522 读卡器、减速步进电机、磁回零和机械显示机构。主板以 LQFP64 封装的 STM32G431RBT6 协调这些功能。

硬件负责电气限制、连接器方向、供电时序、板形与实测行为；固件负责 GPIO、步进、读卡器、USB 和故障处理；主机负责项目/会话含义及协议。[固件仓库](https://github.com/ziyanzeng/agentdock-firmware)与[主机仓库](https://github.com/ziyanzeng/agent-session-manager)的实现不能由本 PCB 快照证明。

## 当前实现

单张 A2 原理图划分六个区域。R1 从原理图导入 40 个封装（包含六个测试焊盘），另有四个仅在 PCB 上的安装孔。J3–J5 是连接已购外置电机驱动板的候选六针排针；J6–J8 NFC 接口实物未定，仍排除在 PCB 外。四层基板为 50 × 100 mm：F.Cu/B.Cu 走信号，In1 为地，In2 为连续 3V3 平面。USB 本体约外伸 2.51 mm。

已有 MCU 支持、相位控制、调试与部分 USB/NFC。稳压器、保护负载开关、ESD/TVS、远端Hall电路、MISO 缓冲器与最终线束仍待完成。HiLetgo B07VLDSYRW和DRV5023AJELPGMQ1已选定并下单，见[外置传感器方案](remote-sensors.md)。STEP 是板级布局模型，不是外壳或整机模型。见[状态](STATUS.md)与[审阅记录](design-review.md)。

## 事实来源

| 问题 | 权威输入 | 衍生视图 |
|---|---|---|
| 电气上怎么连接？ | KiCad 原理图/PCB 与[引脚意图](../../validation/pin_net_intent.json) | 接口说明、原理图 PDF |
| 元件、价格、采购状态？ | [英文主数据](../../bom/catalog.json)及稳定 ID | CSV 与两份 XLSX |
| 资料来源？ | [PDF 清单](../../components/reference_manifest.json)、[CAD 清单](../../components/cad_manifest.json) | [资料索引](component-index.md) |
| 哪些完成、哪些阻塞？ | [项目清单](../../project.json) | README 状态块与 STATUS.md |
| 检查实际跑过什么？ | [验证记录](../../validation/verification.json)、输入输出哈希、原生报告 | 状态页与 CI 一致性检查 |
| 谁在做任务？ | GitHub Issues 与 PR | 项目清单中链接的待办 |

原理图与引脚意图不一致就是审阅失败，不能默默改一份来“通过”。英文为规范源；同一改动必须同步中文文档与 BOM 翻译。原规格、候选 Datasheet 和示例封装均有适用范围，不自动构成设计确认。

## 接口边界

[引脚约定](interfaces.md)定义板端电气命名，不等于最终带键线束顺序、主机传输协议或已实现的固件 API。网络、电平、供电限制和连接器顺序变化，需要 Issue、双语文档与固件影响说明。

## 已记录的设计决定

R1 为 UCPD 保留 PB4/PB6，电机相位移到 PC0–PC11；PA11 为 D−，PA12 为 D+；隔离器选定前，各读卡器原始 MISO 保持独立。US5881 最低 3.5 V，不能直接使用原规格的 3.3 V 假设。这些修正替代原规格对应示例，见[设计决定](decisions.md)。
