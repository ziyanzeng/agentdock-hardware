# 2026-09-08 — 课程原理图与 PCB 方法准备

[English](2026-09-08-cad-methods.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-08**，America/Chicago（UTC−05:00）。日期依据：S01 指南创建／更新时间均在 9 月 8 日；没有逐时工作记录。以留存指南为调查日期，不据此认定全部练习完成。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Proposal / document preparation**（含义见月度索引）。

## 目标与背景

先建立可复现的 KiCad 操作方法，再做 AgentDock。课程板是教学参考；后续提交图使用 STM32F103C8Tx 和 L293D，不能当成项目最终 G431 与外置 ULN2003 电路。

## 讨论与推理

指南按功能分组，将电阻、电容放近关联引脚，用短线连组内器件、用 label 处理长距离连接，接地用专用电源符号。符号、封装、3D 模型分别解决逻辑、焊接位置和视觉问题，模型看起来合理并不证明脚号正确。

**图 CAD-1：按 S01 回溯绘制的流程。**

```mermaid
flowchart LR
  S[紧凑分组原理图] --> E[ERC与引脚审阅]
  E --> F[匹配准确封装]
  F --> P[更新PCB并按功能布局]
  P --> R[布线与回流检查]
  R --> D[DRC与视觉检查]
```

## 实际完成与验证

留存了中文操作指南，覆盖绘图、封装、布局和检查；没有证据说明 9 月 8 日已制板、焊接、运行固件或通过实物测试。后续作业提交文件更能证明实际封装选择。

## 决定、问题与下一步

沿用短线分组、明确模块边界、专用地符号，以及电气和视觉双重审阅的方法；具体电路仍按项目真实器件重新核对。下一步查看提交版本，提取 USB、LED 与测试点的可复用选型。

## 来源

- [S01](sources/2026-09-08-cad-guide.md.txt) — original guide; times and hash in [source ledger](sources/manifest.json).
- [S14](sources/2026-09-11-cad-symbol-excerpt.txt) — later submitted schematic excerpt, used only to identify the teaching-board parts.
