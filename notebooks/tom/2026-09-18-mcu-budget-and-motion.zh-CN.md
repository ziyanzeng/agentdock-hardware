# 2026-09-18 — G431引脚预算与现实的动作时间

[English](2026-09-18-mcu-budget-and-motion.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-18**，America/Chicago（UTC−05:00）。日期依据：S08明确标为9月18日MCU讨论材料；S07及提交PDF S13支持该修订阶段，但不证明实际开会或实验发生。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Recommendation / calculation / proposal submission**（含义见月度索引）。

## 目标与背景

为有线USB、三读卡器、三电机和回零选择MCU，AI执行仍在电脑。优先评估G431RB/LQFP64；L476RG保留为ST读卡库已有例程基线，ESP32-S3无线功能不是当前需求。

## 计算与备选

**式 MCU-1：S08保守信号预算。**

`12相位+3回零+3共享SPI+3CS+3IRQ+3复位+3CC控制+2负载/故障+1有效显示=33；加2USB、2SWD=37。`

加UART、ADC、卡片存在和备用后规划为48，不代表全部能同时放下。12路相位控制不等于12路PWM，专用PWM必需数为0；还需核对封装复用、启动／调试及开发板可用引脚。当时推荐NUCLEO-G431RB，与后来采购G431KB不同。

**式 MOT-1：仅适用于当时参考电机的时序。**

`5.625°/25=0.225°；每圈1600增量；五状态每档320；最远向前4档1280步/100pps=12.8s。`

因此将2秒预想修订为暂定15秒，至少95%转换达标仍是待验证要求。

**式 MOT-2：电气与力矩筛查。** 5V/120Ω得到每相41.7mA，三台各两相约1.25W；5.25V/108Ω约1.53W。200gf·cm约0.0196N·m。按5g偏心质量、40mm偏心距、0.004N·m摩擦、8×10⁻⁵kg·m²惯量、0.2秒加速，并取2倍余量，需求约0.0122N·m；摩擦翻倍则约0.0202N·m。以上是高度依赖假设的计算，不是实测力矩。

## 完成、限制与决定

形成MCU审阅资料及提交proposal；并未由此证明引脚无冲突、固件大小合格或电机带载通过。推荐G431的依据是接口及工具，不是“电机控制MCU”的名称。回零加计步不能证明每片都成功释放。

## 下一步

编译读卡库、核查Flash/RAM、验证MCU原生USB而非ST-Link串口桥，测量带载动作并联调三槽。电机、齿比、压降或机构改变后需重算。

## 来源

- [S08](sources/2026-09-18-mcu-review.md.txt) — signal allocation and motor assumptions.
- [S07](sources/2026-09-18-proposal.txt) — revised proposal with mechanical calculation.
- [S13](sources/2026-09-18-submitted-proposal.pdf) — submitted proposal PDF; proposal targets are not test results.
