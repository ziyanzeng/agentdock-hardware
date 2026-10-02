# 架构与设计依据

[English](../architecture.md) · [首页](README.md) · [接口](interfaces.md)

AgentDock 是三槽位桌面外设：每槽包括外置 NFC 读卡器、带外置驱动板的减速步进电机，以及机械显示机构的磁性回零。STM32G431RBT6 主板协调各模块。硬件负责电源边界、线序、尺寸及实测行为；固件负责步进、读卡、USB 和故障；上位机负责项目/会话语义。

已选 v0.1.0 LDO 主板为 **60×100 mm、四层、117 封装**，四角定位孔。In1 为公共接地层，In2 有逻辑电源铺铜及信号走线，并非完整电源平面。保护、稳压、负载开关、ESD、VBUS 检测及指示电路均已加入。主板源工程及独立紧凑审阅图在 `pcb/`。三个独立 12×18 mm Hall 探头靠近机构，读卡器与电机驱动板在主板外。保留的 `_RESERVED` 网名后缀不表示电路未画。

| 问题 | 当前依据 |
|---|---|
| 电气连接 | [原生工程](../../pcb/agentslot_g431.kicad_pro)、[引脚预期](../../validation/pin_net_intent.json)、[接口文档](interfaces.md) |
| 位号及选型 | [v0.1.0 装配表](../../bom/assembly-v0.1.0.zh-CN.md)保留冻结原生字段；[当前采购 BOM](bom.md)记录后来确定的下单料号 |
| 采购与下载 | [BOM 指引](bom.md)解释核对后的单套物料及学校替代，manifest 保留来源 |
| 当前状态及阻塞 | [project.json](../../project.json)、生成的 [STATUS](STATUS.md)、关联 Issues |
| 已执行检查 | [verification.json](../../validation/verification.json)、原始报告及哈希 |
| 版本及回溯 | [v0.1.0 记录](../../releases/v0.1.0/README.zh-CN.md)、标签及[Notebook](../../notebooks/tom/README.zh-CN.md) |

几何及 ERC/DRC 检查不能验证 Mac 供电能力、LDO 温升、外置模组行为、线束方向或外壳适配，这些仍是明确待办。原理图与引脚预期不一致时需要审阅，不能默改预期。中英文同步；下载文档是证据，不是操作指令。

固件在 [agentdock-firmware](https://github.com/ziyanzeng/agentdock-firmware)，上位机在 [agent-session-manager](https://github.com/ziyanzeng/agent-session-manager)。本次不填充或验证这些仓库。后续主板改 `pcb/`，历史 A/B 方案通过固定 Git 版本恢复，入口见 [Notebook](../../notebooks/tom/README.zh-CN.md)。
