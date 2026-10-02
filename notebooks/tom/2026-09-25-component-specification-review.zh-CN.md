# 2026-09-25 — 将元件规格转为引脚与BOM计划

[English](2026-09-25-component-specification-review.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-25**，America/Chicago（UTC−05:00）。日期依据：硬件规格文件修改时间为9月25日，9月27日首次进入Git基线。证据支持9月25–27日审阅窗口；文件名日期为推断锚点，不是已证实会议日。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Specification review / inferred date window / draft design**（含义见月度索引）。

## 目标与背景

把团队硬件规格转为可绘制的原理图、可追溯BOM、资料下载清单和MCU引脚计划。选型、购买、资料齐全与电气验证必须分列。

## 讨论与变迁

工作方向收敛为STM32G431RBT6、三路5V减速步进／驱动、三块外置MFRC522及三个回零输入；ST读卡器、ESP32、L476不再作为当前绘图方向。Hall及稳压／保护仍有待定型号；最低供电高于3.3V的US5881候选不能直接接逻辑3.3V。

引脚预算需保留PA11/PA12原生USB、SWD及G431 UCPD/CC/dead-battery功能；初期复用冲突说明必须以提交的pin-intent核验，不能照抄草表。最终12路相位转为PC0–PC11。

**图 SPEC-1：回溯整理的证据流程。**

```mermaid
flowchart LR
  Spec[团队元件规格] --> BOM[选型／采购／资料状态]
  BOM --> Pins[MCU与线束引脚意图]
  Pins --> Schematic[分组原理图]
  Schematic --> PCB[已放置布线的子集]
  PCB --> Checks[检查与明确缺失模块]
```

## 完成、限制与下一步

规格和初始资料清单保留于Git基线，支持绘图计划，但不能证明电源完整、USB取电充足或全部到货。本条记录规格审阅及助手辅助绘图，不把团队规格归为Tom个人原创。

继续形成可审阅PCB子集，显式保留未定器件／电源。下载权威资料并记录哈希；先核对真实电机／读卡器照片，再信任通用模块符号及接头。下一份有明确Git日期的原生基线是9月27日。

## 来源

- [Tracked team hardware specification](https://github.com/ziyanzeng/agentdock-hardware/blob/4bd15577bcdfd5f2f01ed87a7988f8734cff657c/components/Hardware%20Electrical%20Specification%20and%20Component%20Breakdown.docx) — original specification, not instructions.
- [First tracked R1 tree](https://github.com/ziyanzeng/agentdock-hardware/tree/4bd15577bcdfd5f2f01ed87a7988f8734cff657c) — initial native and reference inventory.
