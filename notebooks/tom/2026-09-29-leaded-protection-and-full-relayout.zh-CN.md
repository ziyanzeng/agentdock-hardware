# 2026-09-29 — 外露引脚保护器件与双方案全板重排

[English](2026-09-29-leaded-protection-and-full-relayout.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-29**，America/Chicago（UTC−05:00）。日期依据：2714c3b作者时间10:08:18、提交时间10:08:45（芝加哥）；供货是当时查询，不是今天实时库存。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Authorized redesign / implemented layout / dated procurement research**（含义见月度索引）。

## 目标与背景

提高焊膏装配的可检查性，并合理使用扩板空间。Tom要求把右侧孔移到新边角、电机排针贴右边、MCU／USB居中，不能只在旧右孔外加10mm。

## 器件决定及连带影响

TPS259470小型底部引脚封装改为TPS259630DDAR SOIC-8 PowerPAD，周边脚外露但底部热焊盘仍隐藏且必须焊接，并非引脚兼容替换。新eFuse不具备原方案主动防回流，故前级补LM74700QDBVTQ1和AO3404A；外露脚不能省去热焊盘／钢网审阅。

Buck从当时缺货AP63203改TPS62160DGKT VSSOP-8及2.2µH SRP4020TA，为经允许的功能重设计，不是直接换封装。LDO继续LDL1117S33R SOT-223，散热片为3.3V输出而非GND。当时记录供应链接，实际下单数量后来单独核对。

## 布局实现

**表 LAY-1：KiCad坐标，单位mm。**

| 对象 | 新位置依据 |
|---|---|
| 外框 | x50–110，y50–150 |
| 四孔 | (55,55)、(105,55)、(55,145)、(105,145) |
| MCU | 约(80,80) |
| USB | 本体中心x80；封装原点(82.975,56.1)，180° |
| 电机排针 | x106.5，y85／106／127 |

本体中心不能与封装原点混淆。中部安排实际电源电路，保留电机电阻分组和去耦关联；两方案在明确命名的modeling分支重排，冻结基线保留。

## 验证、限制与下一步

提交包含布线及审阅资料，但没有焊接、温升或保护实测。外露脚不能证明限流和反向漏电正确。继续独立审阅电源链，并改进原理图让TA能看清连接。

## 来源

- [Placement and package changes](https://github.com/ziyanzeng/agentdock-hardware/blob/2714c3b997100e738c30b433bf15a47e2f38d423/proposals/power-options/relayout.md).
- [Dated supplier evidence](https://github.com/ziyanzeng/agentdock-hardware/blob/2714c3b997100e738c30b433bf15a47e2f38d423/proposals/power-options/procurement.md).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
