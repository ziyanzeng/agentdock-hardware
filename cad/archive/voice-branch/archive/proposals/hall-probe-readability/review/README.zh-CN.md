# Hall 探头原理图可读性改进

[English](README.md) · [可编辑原理图](../hall_probe_readability_improvement.kicad_sch) · [审阅项目](../hall_probe_readability_improvement.kicad_pro) · [PDF](hall_probe_readability_improvement.pdf) · [预览](preview.png) · [验证记录](verification.json)

**P1-view-1，2026-09-29。** 这是[原 Hall 探头原理图](../../../../pcb/hall_probe.kicad_sch)的独立 A4 审阅副本。原始项目和 PCB 保持不变，仍是设计源。

同一个探头模块内部划分为两个紧凑局部组：主板线束接口／外部供电声明，以及 Hall 传感器／本地去耦。U1 和 C1 的电源、地通过短线直接连接；组间保留标签，避免长线绕行。所有接地标注使用标准 `power:GND` 符号，J1.2 使用侧向接地符号。

| 器件 | 审阅说明 |
|---|---|
| J1 | 1 = 3.3 V，2 = GND，3 = OUT；接主板 J9、J10 或 J11 |
| U1 | 原有 DRV5023AJELPGMQ1：1 = VCC，2 = GND，3 = OUT |
| C1 | 原有 100 nF 去耦；实物紧贴 U1 供电引脚 |
| PWR_FLAG | 原有外部供电 ERC 声明，不是实体器件，也不是本地稳压器 |

这一套设计复用为三个相同探头。上拉电阻、串阻、可选 1 nF 滤波及 ESD 仍在主板。传感器固定在机构附近，磁铁随机构移动。原有标记面／磁铁朝向以及机械、连接器和线束测试要求继续适用，详见[远端传感器计划](../../../../docs/zh/remote-sensors.md)。

KiCad 原生网表确认 **3 个网络的全部器件引脚连接保持一致**。标准接地符号使副本中的局部 `/GND` 改为全局 `GND`，其余两个名称不变。保留三个实体器件、五个原有符号单元、数值、封装和 UUID，新增三个接地符号。原图与副本均为 **ERC 0 错误／0 警告**，未修改 ERC 设置。已检查 PDF 和 KiCad 原生视图；证据见[验证记录](verification.json)。

副本用于审阅，**不要从这个独立审阅项目更新现有 PCB**。电气改动应同步到原始设计源。此次排版检查不代表候选探头已经满足投板条件。
