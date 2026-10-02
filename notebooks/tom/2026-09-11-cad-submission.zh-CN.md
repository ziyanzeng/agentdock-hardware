# 2026-09-11 — 作业提交快照：USB、线宽与测试点

[English](2026-09-11-cad-submission.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-11**，America/Chicago（UTC−05:00）。日期依据：提交目录的原理图修改时间为 9 月 11 日 20:56，PCB 为 23:39；后续工程设置时间不能作为提交日。这里是文件日期重建，并非实验签到记录。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Implementation evidence / later design policy**（含义见月度索引）。

## 目标与背景

从 `0911submission` 提交快照中识别可以沿用的具体做法，而不只参考教程文字。

## 讨论与实现证据

符号属性摘录包含 USB4085 系列连接器封装、`LED_SMD:LED_0805_2012Metric` 和 `TestPoint:TestPoint_Pad_4.0x4.0mm`。这说明后来用户记忆中的小长方块是 LED，大方块是测试焊盘；学校 USB 插座也有现成封装，无须另建自定义文件。

**表 CAD-2：后续明确要求沿用的线宽政策。**

| 线路用途 | 标称宽度 | 使用边界 |
|---|---:|---|
| 普通5V／3.3V供电干线 | 1.00mm | 宽度不代表USB取电许可 |
| MCU局部3.3V支线 | 0.50mm | 短供电及去耦连接 |
| 数据／控制 | 0.25mm | 细间距出线仍须检查间距 |

表格依据后续讨论中明确提出的作业要求，不代表此次逐段测过课程板。USB 阻抗还取决于叠层与几何。

## 结果、决定与限制

已保留必要属性摘录及原图哈希，完整作业仍在原目录，不作为本仓库第二套现役设计。没有足够证据补写该作业 DRC 验收或实物测试通过。

决定在核对实物型号和脚号后沿用 USB、0805 LED 和4mm测试点做法；MCU、电机及电源电路独立设计。9月28日记录说明这些约定何时在项目板实现。

## 来源

- [S14](sources/2026-09-11-cad-symbol-excerpt.txt) — submitted properties with source-file hash/times.
- [S01](sources/2026-09-08-cad-guide.md.txt) — workflow reference.
- [September 28 implementation of the width policy](https://github.com/ziyanzeng/agentdock-hardware/blob/881c96c238193a980a58bf9481539dc290cbb5d6/docs/routing-widths.md).
