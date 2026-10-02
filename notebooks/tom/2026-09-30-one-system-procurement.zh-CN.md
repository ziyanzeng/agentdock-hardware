# 2026-09-30 — 单套BOM、已购库存与学校核领边界

[English](2026-09-30-one-system-procurement.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-30**，America/Chicago（UTC−05:00）。日期依据：采购资料及订单截图确定9月30日核对；保存提交26543f0实际在10月1日，不回填Git提交时间。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Final quantity decision / procurement reconciliation / no new purchase**（含义见月度索引）。

## 目标与最终数量决定

按**一块主板、三个Hall探头**准备v0.1.0物料，不自动加备件。Tom先考虑两套，随后明确改为单套，备件下单时手动增减。“单套”需覆盖重复位号，不是每个型号只买一个。

## 已购核对

**表 BUY-1：当时所需与已下单。**

| 元件 | 所需 | 已下单 | 说明 |
|---|---:|---:|---|
| STM32G431RBT6 | 1 | 2 | 主板MCU，不重复购买 |
| 电机＋外置驱动 | 3组 | 5组 | 用户确认 |
| RC522 | 3 | 3 | 一包三套 |
| DRV5023 | 3 | 5 | 每探头一只 |
| 9098磁铁 | 3 | 10 | 直径3mm、厚2.5mm，径向N35 |
| NUCLEO-G431KB | 开发用 | 1 | 不是早期推荐G431RB |

截图Purchased但实收列仍0，不能写已到货。旧3×1.5mm磁铁占位已替代；套件S50卡／钥匙扣不证明买了NTAG215或标签流程兼容。

## 实际工作与来源核对

主板113个原理图封装位置，三探头合计9个；6测试焊盘不买，C12–C14不装，因此主板实装104件、探头合计9件。C30仍需一只1nF。主板／探头共六个三针排针，不是三个；同值合计包括16只100nF、6只1µF、22只100k。

英文／中文BOM、CSV、手动DigiKey清单有26条主采购，记录估价23.84美元；条件性学校阻容替代6.46美元。这是9月30日估价，不是今天报价。学校150103025只列通用SMD阻容类别，不证明准确数值／封装／介质／数量；直插LED不匹配0805，因此保留准确贴片LED与排针采购。

## 验证、决定与下一步

采购位号覆盖与原生设计核对，未改PCB或发布装配快照，也未代下MyECE订单。继续确认实时库存、实收、学校核领规格、线束，用户按需加备件；裸板和钢网另行采购。

## 来源

- [Preserved one-system order list](https://github.com/ziyanzeng/agentdock-hardware/blob/26543f072cd5dbadcf1f1195b48e45b12b0d951d/bom/DIGIKEY_ORDER.md).
- [Reference-level procurement record](https://github.com/ziyanzeng/agentdock-hardware/blob/26543f072cd5dbadcf1f1195b48e45b12b0d951d/bom/procurement-v0.1.0.json).
- [Purchased and school-source distinctions](https://github.com/ziyanzeng/agentdock-hardware/blob/26543f072cd5dbadcf1f1195b48e45b12b0d951d/bom/catalog.json).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
