# 第 03 周 — 学习 PCB 工作流并独立 ASM

[English](2026-09-07-week-03-cad-and-asm-baseline.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-09-07 – 2026-09-13 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

建立 AgentDock 独立开发需要的工具和软件基础。本周工作结合了原理图／PCB 作业，以及从已有 Concurrent Project Manager 代码中分离项目专用主机软件。

## 工作与工程思考

9 月 8 日和 11 日的作业记录涵盖符号、封装、电气网络、USB 连接、走线宽度和测试焊盘。关键认识是图画得合理并不等于电路正确：引脚编号必须与封装一致，布线必须保持网络意图，装配后仍应能够接触测试点。这些习惯后来也用于自制主板排障。

9 月 13 日，我明确使用 Agent Session Manager 作为项目适配软件的名称。外设服务于项目管理流程，不替代原生 agent runtime。早期 ASM 历史保留了从已有应用迁移的过程，因此已有前后端代码需要保留来源，不能全部算作本课程新写的代码。

独立仓库也有助于隔离开发数据、模拟样例与原来的实际项目。软件保留可用的界面和 API 基础，逐步把重点转到项目／会话身份与面向硬件的状态。后来的干净根提交不包含所有早期讨论，因此迁移记录能够补充软件来源。

## 结果与后续

本周建立了 PCB 工具实践和明确的主机软件方向。课程作业样例与 AgentDock 定制主板分开记录，软件基线也不等于已连接外设。下一步是完成系统 proposal、选择 MCU 和供电路线，并明确 ASM 与固件之间的接口。

## 资料

- [2026-09-08 — Learning the course schematic and PCB workflow](../sources/semester-2026/session-2026-09-08-cad-methods.md.txt)
- [2026-09-11 — Assignment snapshot: USB, routing widths and probe pads](../sources/semester-2026/session-2026-09-11-cad-submission.md.txt)
- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
- [Early concept and ASM naming](../sources/semester-2026/concept-excerpts.json)
