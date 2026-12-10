# 第 05 周 — 主机状态实现与 R1 电路基线

[English](2026-09-21-week-05-host-state-and-r1.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-09-21 – 2026-09-27 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

让主机状态模型能够准确控制实体指示器，同时把元件规格转成第一版定制主板。

## 工作与工程思考

9 月 22 日的 ASM 工作建立了干净基线和 host-foundation 开发版本，分离项目／会话状态、槽位绑定、设备传输及可选上下文存储。本地运行时状态和模拟字节对端让软件能够在实物主板到位前测试。上下文归档与同步属于可选能力，卡片指针预览不等于写入实体卡片。

关键接口决定是区分目标显示状态、设备应答和机械观测状态。设备接收命令并不能证明翻页已经发生。绑定代次同样重要：换卡或换项目后，旧绑定的延迟应答不能再控制新项目；重连应先获取状态快照，而不是盲目重放旧电机命令。

硬件方面，我将元件规格落实到引脚和 BOM，9 月 27 日形成 50 × 100 mm 的 R1 跟踪基线。三槽接口需求也暴露了供电保护和实际连接器的空间约束，不能把最早的一版布局当成完成的主板。

## 结果与后续

本周形成了可继续开发的软件架构和 PCB 基线。团队职责文件仍是草案，不能视为各成员已完成工作的证明。下一步是补全电源链与外部模块接口，并继续处理过期状态、断线和硬件测试的独占控制。虚拟主机结果与真实 USB、NFC、电机及跨电脑验收分别记录。

## 资料

- [2026-09-22 — The host must distinguish requested and observed display state](../sources/semester-2026/session-2026-09-22-host-device-state-contract.md.txt)
- [2026-09-24 — Draft team responsibilities and hardware handoff gates](../sources/semester-2026/session-2026-09-24-team-hardware-handoffs.md.txt)
- [2026-09-25 — Translating the component specification into a pin and BOM plan](../sources/semester-2026/session-2026-09-25-component-specification-review.md.txt)
- [2026-09-27 — First tracked 50 × 100 mm R1 review baseline](../sources/semester-2026/session-2026-09-27-r1-baseline-and-repositories.md.txt)
- [ASM host architecture](../sources/semester-2026/host-architecture.txt)
- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
