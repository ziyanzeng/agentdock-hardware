# 2026-09-28 — 三个远端Hall探头与三块外置NFC

[English](2026-09-28-remote-hall-and-nfc.md) · [9 月索引](README.zh-CN.md)

**回溯整理：实际补录日期 2026-10-01。** 事件日期：**2026-09-28**，America/Chicago（UTC−05:00）。日期依据：Git 1e08573于18:02记录选型及回零决定，a458138于20:56记录原生实现；下文区分计划与实现。

**贡献说明：** 这是 Tom 的设计审阅记录，由 Codex 根据所引项目资料及现有讨论辅助补录。团队或助手准备的成果在正文说明，不代表所有实现由 Tom 本人完成。没有证据的参与者、时长及工时不补造。证据类型：**Purchased selection / decision / implemented circuit / calculation**（含义见月度索引）。

## 目标与背景

按已购HiLetgo RC522三套装B07VLDSYRW与DRV5023AJELPGMQ1设计三槽。NFC本身是外置模块；Hall需贴近翻页机构，不能把传感器本体放在主板上。

## 电路与行为决定

每块12×18mm探头含TO-92 Hall、100nF去耦和三针接口。Hall脚号1=VCC、2=GND、3=开漏OUT；主板J9–J11为3.3V/GND/RAW。主板4.7k上拉令未触发时为高，经220Ω串阻进MCU；C12–C14的1nF对地电容暂DNP，叉号代表主动不装，不是必需传感器没接好。

**图 HALL-1：回溯电路关系；后续ESD另说明。**

```mermaid
flowchart LR
  Logic[常供逻辑3.3V] --> Probe[机构附近Hall加100nF]
  Probe --> Raw[RAW线缆信号与4.7k上拉]
  Raw --> R[220欧串阻]
  R --> MCU[PA0／PA1／PA2]
  R --> C[可选1nF对地，DNP]
```

**式 HALL-1：** `3×(3.5mA+3.3V/4.7kΩ)≈12.6mA`，约42mW，在总逻辑负载内留15mA。探头接3V3_LOGIC而非NFC开关电源；后续在主板RAW侧增加ESD。

Tom接受启动转到唯一磁铁零位，再按步数定位；不能静止识别任意页，也不是连续编码器。单极Hall需验证磁铁方向与间隙，主板布线不能替代三个小探头板及支架。

## NFC线序与实现

主板接口顺序为3.3V、GND、SCK、MOSI、原始MISO、CS、RST、IRQ；模块实物为SDA、SCK、MOSI、MISO、IRQ、GND、RST、3.3V，必须按名称接线，不能盲用直通线。SPI模式SDA即CS；SN74LVC125A按各CS门控MISO，不能假定读卡器取消片选或复位总会高阻。初始SPI约1MHz待测，共享总线不解决相邻RF串扰。

## 结果、限制与下一步

两个提交分别证明决定和CAD实现，没有到货脚位通断、RF共存、磁场间隙或回零重复性实测。开线与无磁铁都可能读高。下一步检查模组偏置／极性，先单槽，设置回零超时和退回重靠，再测三槽与最长线束。

## 来源

- [Selection and homing plan](https://github.com/ziyanzeng/agentdock-hardware/blob/1e085730dce9e73f5a7c1a2ed3fb47ab02b2035d/docs/remote-sensors.md).
- [Native implementation record](https://github.com/ziyanzeng/agentdock-hardware/blob/a458138282cfbcde03211dcec3f58e51880bc712/docs/sensor-implementation.md).
- [Probe source at implementation](https://github.com/ziyanzeng/agentdock-hardware/blob/a458138282cfbcde03211dcec3f58e51880bc712/pcb/hall_probe.kicad_sch).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
