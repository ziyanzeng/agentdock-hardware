# 第 06 周 — 完善电源设计与采购基线

[English](2026-09-28-week-06-ldo-and-procurement.md) · [学期索引](README.zh-CN.md)

**期间：** 2026-09-28 – 2026-10-04 · **作者：** Ziyan Zeng（Tom）

**日期依据：** 以有日期的资料为锚点，持续工作按周概括。

## 目标

用经过比较的供电路线替代尚未完成电源的 R1，并形成可执行的一套系统采购清单。9 月 28–30 日集中完成了多项相互关联的电气设计决定。

## 工作与工程思考

我根据已选外部电机驱动、NFC 与远端 Hall 模块调整主板，同时修改走线宽度、测试焊盘、连接器和元件分组。电源修改前保留未完成的基线，便于比较后续方案。

供电研究比较了 buck 与 LDO，板框扩大到 60 × 100 mm。最终 LDO 方案包括输入保护、反向阻断、3.3 V 逻辑稳压，以及独立受控的电机／NFC 电源。保护器件封装改变时，需要同时复核电路功能，不能只看焊接是否方便。启动、储能、VBUS 检测及稳压器负载计算用于揭示假设，不替代温升和实际负载测试。

USB 与 NFC reset 也进行了细化：USB 差分布线避免无意义蛇形，读卡器复位采用主动 GPIO 控制和明确偏置，使固件初始化依赖与实际电路一致。

一套系统的 BOM 分开记录已报告购买的材料、学校库存候选及仍需按准确 MPN 采购的元件。厂家筛查和表格准备，与厂家接受或订单付款分别记录。

## 结果与后续

LDO 方案成为 v0.1.0 设计基线，用于固定可复查的电路版本，并不表示装配后的主板通过电源或射频测试。下一步继续核对采购、验证完整供电链，并在主板与外壳推进期间准备单槽模块演示。

## 资料

- [2026-09-28 — Freezing the incomplete power baseline before experiments](../sources/semester-2026/session-2026-09-28-pre-power-freeze.md.txt)
- [2026-09-29 — Buck/LDO studies and the move to 60 × 100 mm](../sources/semester-2026/session-2026-09-29-power-options-and-60mm-routing.md.txt)
- [2026-09-29 — Limits, startup, storage and VBUS sensing calculations](../sources/semester-2026/session-2026-09-29-power-chain-calculations.md.txt)
- [2026-09-29 — Resolving TA questions on USB length, CC and NFC reset](../sources/semester-2026/session-2026-09-29-ta-usb-cc-nfc-review.md.txt)
- [2026-09-29 — Promoting the selected LDO design to v0.1.0](../sources/semester-2026/session-2026-09-29-ldo-v010-selection.md.txt)
- [2026-09-30 — One-system BOM, purchased inventory and school-stock limits](../sources/semester-2026/session-2026-09-30-one-system-procurement.md.txt)
