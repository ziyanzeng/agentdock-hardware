# 2026-09-29 — 短线编组、专用接地符号与Hall易读图

[English](2026-09-29-compact-schematic-review.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-29**，America/Chicago（UTC−05:00）。日期依据：fd144eb于15:41记录主板紧凑图；Hall报告20:50 UTC对应芝加哥15:50，后续随e58c9d9进入提交。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Presentation implementation / CAD equivalence / software check**（含义见月度索引）。

## 目标与背景

改善TA／团队审阅，但不改变电气源或PCB。第一版“多连线”仍太长太绕；Tom明确要求紧凑分组，不是模块内彻底禁用label。

## 修改与理由

独立`_readability_improvement`副本重排局部电路。MCU参照课程图：供电、复位、去耦贴近分组，短线直连，远端用清楚标签，接地统一`power:GND`专用符号；仍单页分submodule。

Hall探头也制作独立易读图，三器件仍为插座、传感器、局部去耦，短线连接关联组，远处允许label。主板C12–C14仍DNP，不是在每块探头额外装三只滤波电容。

## 验证与限制

主板比较91条网络的电气成员，而非只看外观。Hall三条电气网络保留全部器件引脚关系，ERC零错误／警告；`/GND`变`GND`来自全局地符号，并未改变导通。历史报告保存原探头PCB／源图哈希。

这些是CAD等价和表达检查，不能证明Hall极性、线噪声、焊接或RF性能。图清楚且ERC通过不等于实机工作。

## 决定与下一步

明确源图及易读副本，PCB唯一；以后电气变更需同步归一化网络。用紧凑图向TA审阅，将实质修正同步到两图。10月1日迁移后再次检查库解析与等价，原生字节未变。

## 来源

- [Mainboard readability check](https://github.com/ziyanzeng/agentdock-hardware/blob/fd144ebc34c4d480fd6ad415f9d136203a4489a5/proposals/power-options/option-b-ldo/review/readability_improvement/verification.json).
- [Historical Hall comparison](https://github.com/ziyanzeng/agentdock-hardware/blob/e58c9d9165a7d95c75cb9c38b43090f043e40565/proposals/hall-probe-readability/review/verification.json).
- [October 1 relocation check](../../validation/hall-readability/relocation-check.json) — a later check, not a September experiment.
