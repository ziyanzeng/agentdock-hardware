# 2026-09-27 — 首个50×100mm R1审阅基线与仓库分离

[English](2026-09-27-r1-baseline-and-repositories.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-27**，America/Chicago（UTC−05:00）。日期依据：Git提交4bd1557为芝加哥03:58，a3803d0为04:00，确定此快照日期；工作可能跨前一晚，不补工时。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Implemented CAD subset / recorded check scope**（含义见月度索引）。

## 目标与背景

让硬件审阅可复现，并与预留固件仓库分开。追踪50×100mm四层PCB、单页分模块原理图、器件资料及明确待完成项。

## 实际工作与理由

R1提交G431核心、USB／调试及部分电机接口与布线，但只是未完成的硬件子集。命名电源网／预留框不等于已提供3.3V、VBUS保护、电机／NFC开关或外设验证。自定义五针SWD需要专门线序，不能默认任意ST-Link线都适用。

硬件仓库保存主板及后续探头；固件仓库仅为未来STM32代码、板级配置、驱动预留，建仓不等于已实现固件。HSI48／USB时钟计划同样需后续实机证明。

## 验证与限制

9月28日议程检查早期报告时记录ERC 2错误／13警告，已布子集DRC、未连线、parity均为0；议程明确没有重跑KiCad。这些数值不能推广到尚未画的模块或后续v0.1.0。

## 决定与下一步

R1是可恢复的审阅基线，不是制造批准。保持唯一现役来源、清楚模块边界，分开已画／已布／已测状态。继续按真实外置驱动更新接口，并让新协作者能快速理解仓库。

## 来源

- [4bd1557](https://github.com/ziyanzeng/agentdock-hardware/tree/4bd15577bcdfd5f2f01ed87a7988f8734cff657c) and [a3803d0](https://github.com/ziyanzeng/agentdock-hardware/tree/a3803d0ce31e5474cd98379e116b5ef7b76c2f73) — native baseline/repository linkage.
- [S10](sources/2026-09-28-meeting-agenda.md.txt) — later agenda describing the inspected early reports, not fresh test results.
