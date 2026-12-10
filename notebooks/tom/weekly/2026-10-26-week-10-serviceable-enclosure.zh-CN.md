# 第 10 周 — 迭代可维护外壳、控制件与打印装配

[English](2026-10-26-week-10-serviceable-enclosure.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-10-26 – 2026-11-01 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

让外壳更容易打印、装配和维修。10 月 26–31 日版本很多，主线是保留有效几何，同时减少脆弱或不必要复杂的连接结构。

## 工作与工程思考

R29 试件需要保留整机空间约束。过大的独立机构即使单独成功，放到真实读卡器、PCB 和线缆旁也可能失效，因此我整理了统一 CAD 入口、保留历史模型，并让试件对应实际外壳空间。

R30 重点是可维护性，包括可拆读卡器底座、可接近的 Hall 固定、驱动板卡持和不会困住主板的支撑。FFC 入口、麦克风位置、盖板方向和拆卸路径需要一起考虑；夹扣和螺丝只有装配后仍能接近才有意义。

10 月 29 日将控制方案简化为四个商用自锁开关、五个外部白色 LED 和直插重力卡槽，放弃复杂卡片锁止／弹出结构。R31 电路增加对应控制／LED 面板，凹入式控制件和 PCB 固定方式也随之对齐线缆定义与机械堆叠。

10 月 30–31 日继续处理紧凑布局、卡片居中、读卡器内置、可拆 PCB 紧固、侧盖释放、USB 内凹及打印盘安排，并研究页数和重力原点。A20 修复了第二盘的支撑筋、后方间隙和 Hall 开放式固定。各候选版本并非同一个最终装配，必须按版本保留已打印盘，避免混用不兼容零件。

## 结果与后续

本周形成清晰的 CAD 权威来源和多套制造／装配包。反复迭代也说明，整机外观完整不等于翻页释放、轴连接或打印配合可靠。下一步需要简化核心翻页机构，采用更可靠的参考几何，并先做小范围配合试件。

## 资料

- [R29 integrable prototypes and CAD registry / 可集成试件与 CAD 管理](../sources/semester-2026/session-2026-10-26-r29-integrable-prototypes.md.txt)
- [R30 serviceable assembly iteration](../sources/semester-2026/session-2026-10-27-r30-serviceable-iteration.md.txt)
- [2026-10-29 — R31 controls PCB and native visual review](../sources/semester-2026/session-2026-10-29-r31-controls-pcb.md.txt)
- [2026-10-30 — A12 compact assembly and centered NFC cards](../sources/semester-2026/session-2026-10-30-a12-compact-nfc.md.txt)
- [A20 · Plate 02 mount repair](../sources/semester-2026/session-2026-10-31-a20-plate02-mount-repair.md.txt)
- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
