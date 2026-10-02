# 2026-09-29 — 回应TA的USB长度、CC与NFC复位问题

[English](2026-09-29-ta-usb-cc-nfc-review.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-29**，America/Chicago（UTC−05:00）。日期依据：e58c9d9于20:07收录最终布线及复位推理。TA问题由Tom在讨论中转述，不补会议时长或出席名单。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**TA question review / calculation / implemented routing / unperformed test plan**（含义见月度索引）。

## 目标与背景

按TA提出的三个问题复查LDO：USB两条差分路径及A/B触点长度、CC是否悬空、NFC第7脚是否持续被拉低。Tom要求通过布局改善USB，明确禁止加固定长度蛇形线。

## USB实现及计算

调整U9 ESD和附近C29，缩短并拉直局部布线。**表 USB-1：焊盘中心平面路径计算，不是示波器实测。**

| 路径 | 修改前 | 修改后 |
|---|---:|---:|
| D+ A触点到MCU | 19.816mm | 19.540mm |
| D− A触点到MCU | 28.461mm | 19.582mm |
| 差值 | 8.645mm | 0.041421mm |

两路各一个过孔。A/B桥约1.702mm，因此B触点路径约21.242／21.284mm；末段约10.975mm正面耦合段宽／间距均0.25mm，没有蛇形补长。计算未包含孔桶及连接器内部长度，也不能证明90Ω阻抗，叠层与回流仍需核实。

## CC核对

G431原生UCPD／dead-battery接线承担sink Rd功能，图中没有独立下拉并不代表CC1/CC2故意悬空。不可未经复核再并接外部Rd。固件需维持正确UCPD／电流检测；能连接不等于Mac已经给3A许可。

## NFC复位推理

模块排针7为RST，芯片NRSTPD是IC第6脚；低为复位／硬件掉电，高才正常工作。SunFounder指南将RST接主机可控GPIO，不公开HiLetgo内部偏置。

**式 NFC-1：100k不是永久低电平钳位。** `3.3V/100kΩ=33µA`，正常推挽高电平可以覆盖弱下拉。审阅GPIO高2.9V，高于芯片0.7×3.3=2.31V约0.59V；低0.4V低于0.99V门限。假设模块有10k上拉，和100k下拉会在MCU高阻时得到3.0V；这是反例，不能写成实际买到的阻值。

保留独立GPIO及R24–R26=100k，运行主动拉高，不加可能向关电NFC回灌的常供上拉。手册≥100ns低脉冲、依赖晶振的启动时间不保证项目等待量：计划电源稳定后主动低1ms，再高，初始给50ms初始化预算并有限次读ID／寄存器重试。硬件掉电不保证共享MISO高阻，缓冲隔离保留。

## 验证、未决与下一步

PCB改动和软件检查有记录，原理图电气含义保持；没有模组偏置、波形、USB枚举或三读卡器实测。制板前用已购模组测偏置和电平，再按预定线束／隔离做每块100次冷启动及100次复位；次数是测试要求，不是成绩。

## 来源

- [USB correction review](https://github.com/ziyanzeng/agentdock-hardware/blob/e58c9d9165a7d95c75cb9c38b43090f043e40565/proposals/power-options/option-b-ldo/review/usb-layout-improvement/README.md).
- [Reset reasoning and primary datasheet citations](https://github.com/ziyanzeng/agentdock-hardware/blob/e58c9d9165a7d95c75cb9c38b43090f043e40565/proposals/power-options/option-b-ldo/review/usb-layout-improvement/nfc-reset-decision.md).
- [Retained raw length record](../../validation/usb-layout/measurements.json).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
