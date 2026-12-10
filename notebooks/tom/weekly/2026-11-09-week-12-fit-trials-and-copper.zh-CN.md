# 第 12 周 — 分离配合试件并修复 PCB 铜间距

[English](2026-11-09-week-12-fit-trials-and-copper.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-11-09 – 2026-11-15 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

降低机械试错成本，并处理后期主板的制造间距反馈。两条工作线都采用定位具体问题、保留周围设计并检查实际输出文件的方法。

## 工作与工程思考

11 月 9 日 A04／A05B 简化控制件连接，完善平背 NFC 模块的一体式配合。11 月 10 日将配合试件与完整装配盘分开，通过小型接合样件先检查间隙和固定效果，避免每次都打印整机。打印交付需要一致的版本名、数量、方向，并区分试件与目标装配。

后期主板的细小铜缝和同网络凹槽，不能仅靠不同网络间距检查解决。SP1 复查说明有限的电气筛查不能代表制造几何完整通过。SP2 在四层铜上合并适当的同网铜形，同时保留原走线、过孔、封装、焊盘网络和元件值。

SP2 增加 136 个有网络归属的铜多边形，记录的最终 DRC 为 0 错误、3 个保留警告、0 未连接及 0 原理图一致性问题。最终 Gerber 各铜层最小异网间距均为 0.150 mm；独立连通性比较中，85,491 对焊盘关系全部一致，模型中未发现跨网短接或绕过器件。这些结果属于数字几何和直流拓扑检查，不是温升或 USB 信号完整性测量。

加急采购讨论同时明确七块板的范围：主板、Voice A、MIC-A 各一块，控制面板四块。报价和预计交付仍与实际下单、收货区分。

## 结果与后续

本周产出针对性打印试件包和经过检查的 SP2 制造压缩包。下一步是实际配合、厂家 CAM 审核以及对应版本的装配／上电验证。SP2 后期设计与最终演示使用的 V1 主板始终分开记录。

## 资料

- [2026-11-09 — R32-A05B NFC clearance and integral fits](../sources/semester-2026/session-2026-11-09-r32-a05b-nfc-integral-fit.md.txt)
- [R32-A05B-P01 — separate coupons from assembly printing](../sources/semester-2026/session-2026-11-10-r32-a05b-p01-separate-tests.md.txt)
- [2026-11-11 — SP1 manufacturing spacing re-audit](../sources/semester-2026/session-2026-11-11-mainboard-sp1-spacing-reaudit.md.txt)
- [2026-11-11 — Mainboard SP2 copper-spacing repair](../sources/semester-2026/session-2026-11-11-mainboard-sp2-spacing-repair.md.txt)
- [Seven-board procurement within $300](../sources/semester-2026/session-2026-11-11-procurement-300-budget.md.txt)
