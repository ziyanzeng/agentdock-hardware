# 第 04 周 — 确定系统架构与供电方向

[English](2026-09-14-week-04-proposal-and-architecture.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-09-14 – 2026-09-20 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

把构想落实为三槽系统，明确主机软件、身份读取、机械运动与供电之间的分工。9 月 14–18 日的 proposal 修订提供了本周主要依据。

## 工作与工程思考

我把固定 NFC 卡片与翻页显示分开，使卡片能够稳定停留在读卡器附近，显示机构不再承担卡片升降和反复弹出。系统按七个子系统组织，原生 agent 执行、ASM 状态／上下文管理和设备控制分别承担不同职责。

供电方向从早期 12 V 设想回到单路 5 V USB。外部连接简化后，需要更仔细地处理负载预算与电源开关。MCU 选择围绕 STM32G431 展开，分配三个电机驱动、NFC 和 Hall 接口时，也必须保留调试口及共享总线资源。

运动时间预期同样需要修正。原先两秒的目标对预定机构和步进方式过于乐观，因此改为 15 秒目标；它是设计要求，不是已测结果。主机侧继续区分 NFC 上的小型身份／上下文引用与电脑或可选同步服务中的完整上下文。

## 结果与后续

本周形成了固定三卡槽、独立机械指示、5 V 供电和明确软件／设备职责的系统方案。焊接测试准备也强调先确认 LED 与 USB，再进入电机测试。下一步是把这些边界转成引脚级规格，并让协议区分请求状态与实际显示状态。

## 资料

- [2026-09-14 — Separating stationary NFC cards from the flip display](../sources/semester-2026/session-2026-09-14-fixed-slots-and-flip-display.md.txt)
- [2026-09-17 — Seven subsystem boundaries and the return to 5 V USB power](../sources/semester-2026/session-2026-09-17-architecture-and-5v-revision.md.txt)
- [2026-09-18 — G431 signal budget and realistic motion timing](../sources/semester-2026/session-2026-09-18-mcu-budget-and-motion.md.txt)
- [2026-09-16 — Preparing LED and USB checks before motor tests](../sources/semester-2026/session-2026-09-16-soldering-test-preparation.md.txt)
