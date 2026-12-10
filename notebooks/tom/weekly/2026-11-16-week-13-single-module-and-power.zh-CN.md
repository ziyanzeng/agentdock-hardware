# 第 13 周 — 独立翻页模块与 V1 供电排障

[English](2026-11-16-week-13-single-module-and-power.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-11-16 – 2026-11-22 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

缩小机械验证范围，使结果容易解释，并排查已装配 V1 为什么尚不能进入正常编程和负载测试。

## 工作与工程思考

11 月 19 日，我准备独立 R32-F01 机构，尽量保持原参考几何和 35 mm 页宽，减少外壳适配因素。它被打包为 X1 Carbon 单模块、单盘验证打印；较完整的 A05B 仍是另一条整机集成路线。同时整理 CAD 审阅交付，使反馈能够对应实际模型，而不只依据截图。

11 月 20 日沿输入保护到逻辑稳压器排查 V1 供电。报告的逻辑电源为 0.227 V，保护输出侧约 0.075 V，输入侧接近 4.8 V；结合 EN／UVLO 和 OVLO 网络读数，将关注点集中到保护级。这些数值对应记录的探针位置，并不是所有芯片引脚的完整测量。

随后比较外露元件触点、地参考和原生 PCB 网络的电阻／连通性。部分探针接触读数不稳定，不能据此直接判定某个 IC 损坏。KiCad 可以说明设计中的地路径，却不能证明实板铜、焊点和探针接触同样可靠。

## 结果与后续

机械产出是独立验证模块与打印包，电气产出是围绕 U5 保护级和接地／接触路径的明确 TA 排障交接。恢复可靠电源后才能进行固件和电机实验。后续修复与编程结果按 11 月 30 日记录，不提前合并进本周尚未解决的测量。

## 资料

- [2026-11-19 CAD reviewer handoff](../sources/semester-2026/session-2026-11-19-cad-review-handoff.md.txt)
- [R32-F01 original one-module flipclock review](../sources/semester-2026/session-2026-11-19-r32-f01-original-flip.md.txt)
- [R32-F01-P01 single-module validation printing](../sources/semester-2026/session-2026-11-19-r32-f01-single-plate.md.txt)
- [V1 power bring-up: low 3.3 V rail](../sources/semester-2026/session-2026-11-20-v1-power-bringup.md.txt)
