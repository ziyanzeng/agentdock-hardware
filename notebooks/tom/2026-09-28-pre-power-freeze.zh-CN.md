# 2026-09-28 — 在电源方案实验前冻结未完成基线

[English](2026-09-28-pre-power-freeze.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-28**，America/Chicago（UTC−05:00）。日期依据：Git 64f5387于23:44及标签r1-pre-power-tbd-20260928明确基线日期；之后方案是9月29日，不因连续通宵讨论而全写成28日。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Decision / committed baseline / explicit incompleteness**（含义见月度索引）。

## 目标与背景

在加入不确定电源前保存电机／传感接口基线，使后续方案可对比和回滚。此前Tom只授权先画NFC、Hall及简单外围，电源等团队讨论。

## 决定与冻结范围

**表 FREEZE-1：冻结版本缺失的七项功能。**

| 缺失功能 | 已布预留网为什么不够 |
|---|---|
| 3.3V稳压与电容 | 料号、稳定及热设计未定 |
| VBUS输入保护 | 限流、过压、防回灌及封装未定 |
| 电机电源开关 | 三电机负载、默认关闭、故障未定 |
| NFC电源开关 | 浪涌、放电、信号回灌时序未定 |
| USB／CC／Hall ESD | 钳位与位置未完成 |
| 电机储能电容 | 容量、浪涌和尺寸未选 |
| VBUS存在检测 | 安全接口与MCU脚未实现 |

标签保存当时真实缺项，不代表后来的LDO仍缺这些模块。需要向TA提供各方案的器件、来源、计算、原理图、PCB与明确限制。

## 实际完成、验证与限制

原生工程及中英文TBD说明已经提交，可回滚比较；检查通过也仅适用于已画电路，没有实物电源或测试结果。旧TBD是历史证据，不应当作今天的缺模块清单。

## 下一步

从相同基点独立制作Buck与LDO，保留引脚和编组逻辑，记录必要变更。电路存在、布线连通、可制造分别验收。后续main清理移除过时工程树，但保留标签和固定提交证据。

## 来源

- [Frozen missing-circuit record](https://github.com/ziyanzeng/agentdock-hardware/blob/64f5387a74b294624bb5d7ed6e6e8279c9d18dc1/TBD.md).
- [Frozen baseline manifest](https://github.com/ziyanzeng/agentdock-hardware/blob/64f5387a74b294624bb5d7ed6e6e8279c9d18dc1/validation/baselines/r1-before-power-tbd.json).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
