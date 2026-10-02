# 2026-09-29 — Buck／LDO对比与60×100mm扩板布线

[English](2026-09-29-power-options-and-60mm-routing.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-29**，America/Chicago（UTC−05:00）。日期依据：f738acc于00:33／00:34记录初版未完成布线，5bac4c6于03:44记录60mm方案完成布线；这是先后状态，不是矛盾验收。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Alternatives / calculation / implemented CAD / recorded check**（含义见月度索引）。

## 目标与背景

从同一冻结基点比较3.3V转换方式，并补齐七项功能。最初50mm宽度下尝试布线受限，Tom明确允许两方案扩至60×100mm。

## 备选与计算

A为Buck，B为LDL1117S33R LDO；两者都需要输入保护、电机／NFC开关、ESD、储能、VBUS检测。最初Buck候选AP63203后来因供货及外露脚要求改TPS62160。

**式 PWR-2：历史预算比较，并非实测。** 以电机0.8A、逻辑0.6A、额外0.05A分配，A在4.4V、假设85%效率时`3.3×0.6/(4.4×0.85)=0.529A`，合计1.379A，加25%为1.724A；B为1.45A，加余量1.813A。预算不等于端口许可，也不证明LDO连续能力。

**式 LDO-1：关键热限制。** `(5−3.3)×0.6=1.02W`，5.5V时1.32W；按参考板120°C/W，温升122／158°C，在40°C环境不可接受。若0.2A、5.5V，则0.44W，同假设估结温约93°C。因此暂按持续≤0.2A审阅并要求实测，不能用LDO额定电流直接论证。

## 完成与验证

首提交明确布线未完成；后续60mm提交记录连通完成，但不关闭热、USB叠层、源许可或制造问题。新增面积为`10mm×100mm=10cm²`，并不增加电源能力。

## 决定与下一步

保留两个同基点候选供TA讨论。LDO电路较简单，但必须证明实际逻辑电流显著低于原分配；Buck在大负载下转换损耗较低。下一步全面重排并核对封装／供货；后来选LDO也不能倒推0.6A热假设成立。

## 来源

- [Initial option rationale](https://github.com/ziyanzeng/agentdock-hardware/blob/f738acc434badcabb7b4a4ab435b441c2bdefe39/proposals/power-options/engineering.md).
- [60 mm routing results](https://github.com/ziyanzeng/agentdock-hardware/blob/5bac4c65af4efd50eb2d300fb8dcd081c2029032/proposals/power-options/routing-60mm.md).
- [Revised calculations and parts](https://github.com/ziyanzeng/agentdock-hardware/blob/2714c3b997100e738c30b433bf15a47e2f38d423/proposals/power-options/engineering.md).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
