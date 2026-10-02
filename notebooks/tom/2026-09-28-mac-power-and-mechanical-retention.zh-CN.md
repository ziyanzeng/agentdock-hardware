# 2026-09-28 — Mac USB供电与断电保持的证据要求

[English](2026-09-28-mac-power-and-mechanical-retention.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-28**，America/Chicago（UTC−05:00）。日期依据：Git 6ee0dc2于17:48记录可行性审阅；Mac型号和三电机同时动作是用户约束，不是测量结果。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Calculation / operating requirement / proposed tests**（含义见月度索引）。

## 目标与背景

只保障2024年14英寸M4 Pro MacBook Pro通过C-to-C直连，暂不覆盖另一台ROG。三台必须能同时动作；机构未证明断电保持前，预算包含持续通电保持。

## 计算与备选

已购电机系列不同于120Ω旧参考，留存ELEGOO手册给出25°C下50Ω±7%，实物批次仍未测。

**式 PWR-1：电机支路保守筛查。**

`Rmin=50×0.93=46.5Ω；I=3台×2相×5.5V/46.5Ω≈0.710A。`

忽略达林顿压降会高估线圈电流，加驱动LED等暂留0.8A。5.5V是器件筛查包络，不是正常USB电压声明。早期0.6A逻辑预算后来受LDO热限制约束。

USB-C／Thunderbolt名称不自动授予USB2.0外设3A，须先确认电流许可再启高负载，线宽不能替代协议判断。网上flip-clock只可参考机构，不证明当前电机能断电抗翻片力矩；Hall只给位置参考，不提供保持力。可持续通电，或验证卡扣／定位结构；只有端点限位未必能锁住中间页。

## 完成、限制与决定

形成供电／保持推算并查学校器件类别，没有绕组电流、保持力矩、端口告知电流或三电机瞬态实测。学校普通阻容不替代稳压、负载开关、防回灌和ESD选型；焊膏方案已接受，可检查封装仍需单独考虑。

## 下一步

测冷态电阻、驱动后电压、实际翻片带载及断电脱位力矩；检查准确Mac和线缆的CC许可、压降。电源等待团队讨论，不能凭目录宣称供电充足。

## 来源

- [Dated feasibility and retention review](https://github.com/ziyanzeng/agentdock-hardware/blob/6ee0dc2c834291274b9d2f93e103ac262d036608/docs/power-feasibility.md).
- [Saved motor-family reference](https://github.com/ziyanzeng/agentdock-hardware/blob/6ee0dc2c834291274b9d2f93e103ac262d036608/components/datasheets/28BYJ48/ELEGOO_5V_motor_guide.docx).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
