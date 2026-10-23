# Prototype 1 尚缺物料与获取渠道

[English](PROTOTYPE1_REMAINING.md) · [中文](PROTOTYPE1_REMAINING.zh-CN.md) · [BOM](README.md)

**2026-10-21：学校物料全部未领。必须先向TA提交表单，再由TA／E-Shop安排，不能直接去拿。**

范围：1块v0.1.0 LDO主板＋3块Hall探头，不加备件。113件焊装元件中，4件为此前用户报告已收的MCU/Hall，13件新订单待收，96件仍需获取。6个铜测试点与C12–C14三颗DNP不计入。

学校表单为8类／59件：29件规格匹配＋30件替代候选。候选仍需评审；即使领到，也不能直接视为可装配。学校目录依据是10月6日留档，当前库存尚未复查。

[School form / 学校表单](request-form/AgentDock-Eshop-Request-2026-10-07.xlsx) · [Selection evidence / 选料依据](request-form/README.md)

## 最新订单：已购待收

[MyECE 348739 / department 264690](https://my.ece.illinois.edu/purchasing/purchases/order.asp?id=348739) — 2026-10-20 purchased; 10 MPNs / 13 pieces / $14.17 item subtotal. 10月21日页面全部实收0；不重复购买。

| MPN | Qty | Placement |
|---|---:|---|
| TPS259630DDAR | 1 | main:U5 |
| LM74700QDBVTQ1 | 1 | main:U14 |
| AO3404A | 1 | main:Q1 |
| LDL1117S33R | 1 | main:U6 |
| TPS2553DBVR-1 | 1 | main:U7 |
| TPS22918DBVT | 1 | main:U8 |
| TPD2E2U06DRLR | 4 | main:U9, main:U10, main:U11, main:U12 |
| SN74LVC125AD | 1 | main:U4 |
| SN74LVC1G17DBVT | 1 | main:U13 |
| SMF6.0A-T13 | 1 | main:D5 |

## TA表单：已匹配规格，29件

| 基准型号／规格 | 数量 | 位号 | 学校候选／获取条件 |
|---|---:|---|---|
| [USB4085-GF-A](https://www.digikey.com/en/products/detail/gct/USB4085-GF-A/9859662) — GCT USB4085-GF-A | 1 | main:J2 | USB4085-GF-A; 准确连接器。 |
| [C0805C104K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C104K3RACTU/411167) — C0805C104K3RACTU / 100nF 25V X7R / C_0805_2012Metric | 16 | main:C1, main:C2, main:C3, main:C4, main:C5, main:C6, main:C7, main:C15, main:C11, probe1:C1, probe2:C1, probe3:C1, main:C25, main:C29, main:C31, main:C32 | CC0805KRX7R9BB104; 100nF、X7R、0805；学校件50V，高于基准25V。 |
| [C0805C105K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C105K3RACTU/3471727) — C0805C105K3RACTU / 1uF 25V X7R / C_0805_2012Metric | 6 | main:C9, main:C10, main:C17, main:C18, main:C23, main:C27 | CL21B105KAFNNNE; 1uF、25V、X7R、0805。 |
| [RC0805FR-0710KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0710KL/727535) — RC0805FR-0710KL / 10k / R_0805_2012Metric | 6 | main:R1, main:R2, main:R15, main:R16, main:R17, main:R40 | AA0805FR-0710KL; 10k、1%、0805。 |

## TA表单：替代候选，30件

| 基准型号／规格 | 数量 | 位号 | 学校候选／获取条件 |
|---|---:|---|---|
| [LTST-C170KGKT](https://www.digikey.com/en/products/detail/liteon/LTST-C170KGKT/386776) — LTST-C170KGKT, green 0805 LED | 4 | main:D1, main:D2, main:D3, main:D4 | LTST-C171GKT; D1-D4：核对焊盘、极性和现有限流下的亮度。 |
| [C0805C475J3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C475J3RACTU/12700961) — C0805C475J3RACTU / 4.7 uF, 25 V X7R, 0805 | 1 | main:C8 | CL21A475KAQNNNE; C8：X5R替代X7R，需评审温度及有效容量。 |
| [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491) — RC0805FR-07100KL / 100k 1% / R_0805_2012Metric | 20 | main:R3, main:R4, main:R5, main:R6, main:R7, main:R8, main:R9, main:R10, main:R11, main:R12, main:R13, main:R14, main:R24, main:R25, main:R26, main:R27, main:R28, main:R29, main:R41, main:R43 | RMCF0805JT100K; 仅20个偏置位置；R36/R38仍需100k 1%两颗。 |
| [RC0805FR-071KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-071KL/730391) — RC0805FR-071KL / 1k, 1%, 1/8 W, 0805 LED resistors | 5 | main:R30, main:R31, main:R32, main:R33, main:R34 | RMCF0805JT1K00; 1k、5%替代基准1%；R30-R34限流用途，装配前评审。 |

## 通过TA申请排针，共14段

| 基准型号／规格 | 数量 | 位号 | 学校候选／获取条件 |
|---|---:|---|---|
| [61300511121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300511121/4846831) — Würth 61300511121, 1x5, 2.54 mm vertical male header | 1 | main:J1 | 2.54mm直式单排公针，核对针长及电流额定值。 |
| [61300611121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300611121/4846833) — Würth 61300611121, 1x6, 2.54 mm vertical male header | 3 | main:J3, main:J4, main:J5 | 2.54mm直式单排公针，核对针长及电流额定值。 |
| [61300811121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300811121/4846839) — Würth 61300811121, 1x8, 2.54 mm vertical male header | 3 | main:J6, main:J7, main:J8 | 2.54mm直式单排公针，核对针长及电流额定值。 |
| [61300311121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300311121/4846825) — Würth 61300311121, 1x3, 2.54 mm vertical male header | 6 | main:J9, main:J10, main:J11, probe1:J1, probe2:J1, probe3:J1 | 2.54mm直式单排公针，核对针长及电流额定值。 |
| [61300211121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300211121/4846823) — Würth 61300211121, 1x2, 2.54 mm vertical male header | 1 | main:J12 | 2.54mm直式单排公针，核对针长及电流额定值。 |

## 学校另行申请：复位按钮

| 基准型号／规格 | 数量 | 位号 | 学校候选／获取条件 |
|---|---:|---|---|
| [TL1105AF100Q](https://my.ece.illinois.edu/storeroom/catalog.asp) — E-Switch TL1105AF100Q | 1 | main:SW1 | TL1105AF100Q；ECE目录240127100；直插6mm，不能用表单中的SMD按钮直接替换。 |

## 尚未匹配准确学校型号，共22件

| 基准型号／规格 | 数量 | 位号 | 学校候选／获取条件 |
|---|---:|---|---|
| [EEE-FK1A221P](https://www.digikey.com/en/products/detail/panasonic-industry/EEE-FK1A221P/766151) — EEE-FK1A221P — 220 uF 10 V SMD aluminum capacitor | 1 | main:C24 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491) — RC0805FR-07100KL / 100k 1% / R_0805_2012Metric | 2 | main:R36, main:R38 | 保护分压保留1%容差。 |
| [RC0805FR-074K7L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-074K7L/730876) — RC0805FR-074K7L / 4.7k, 1%, 1/8 W, 0805 Hall pull-ups | 3 | main:R18, main:R19, main:R20 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-07220RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07220RL/727741) — RC0805FR-07220RL / 220 ohm, 1%, 1/8 W, 0805 Hall series | 3 | main:R21, main:R22, main:R23 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-07249KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07249KL/727766) — RC0805FR-07249KL / 249k 1% / R_0805_2012Metric | 1 | main:R35 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-07374KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07374KL/727893) — RC0805FR-07374KL / 374k 1% / R_0805_2012Metric | 1 | main:R37 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-07464RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07464RL/727970) — RC0805FR-07464RL / 464R 1% / R_0805_2012Metric | 1 | main:R39 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [C0805C224K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C224K3RACTU/2212304) — C0805C224K3RACTU / 220nF 25V X7R / C_0805_2012Metric | 1 | main:C16 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [GRM31CR71C106KAC7L](https://www.digikey.com/en/products/detail/murata-electronics/GRM31CR71C106KAC7L/965995) — GRM31CR71C106KAC7L / 10uF 16V X7R / C_1206_3216Metric | 2 | main:C19, main:C28 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [GRM32ER61C226KE20L](https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER61C226KE20L/586553) — GRM32ER61C226KE20L / 22uF 16V X5R / C_1210_3225Metric | 1 | main:C21 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-0726K1L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0726K1L/727772) — RC0805FR-0726K1L / 26.1k 1% / R_0805_2012Metric | 1 | main:R42 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-07100RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100RL/727543) — RC0805FR-07100RL / 100R / R_0805_2012Metric | 1 | main:R44 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [C0805C472J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C472J5GACTU/2212835) — C0805C472J5GACTU / 4.7nF 25V C0G / C_0805_2012Metric | 1 | main:C26 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-0747KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0747KL/727973) — RC0805FR-0747KL / 47k 1% / R_0805_2012Metric | 1 | main:R45 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [RC0805FR-07150KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07150KL/727614) — RC0805FR-07150KL / 150k 1% / R_0805_2012Metric | 1 | main:R46 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |
| [C0805C102J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C102J5GACTU/411411) — C0805C102J5GACTU / 1nF C0G / C_0805_2012Metric | 1 | main:C30 | 请TA查准确规格；若无，按基准料号外购。链接为历史备选，不是当前报价。 |

100k：20颗5%只作为偏置候选，R36/R38另需2颗1%。不要用243k替249k、470Ω替464Ω或26.1Ω替26.1kΩ。GMK316F106ZL-T是Y5V，不能按学校表单误标的X7R直接替换C19/C28。

## 板外仍需落实

面板LED HLMP3301 ×1（ECE 30150250）仍需TA申请，独立于D1–D4。另核实主板×1和Hall探头板×3的制板／到货；电机线束×3、NFC交叉接线线束×3、Hall线束×3、面板灯引线×1、可传数据的USB-C线×1、SWD调试连接、外壳／三个翻页机构及安装五金。排针已包含在焊装计数，配对母端、端子和线缆不在其中，长度待结构确定。

此前用户报告已收到：STM32G431RBT6×2、DRV5023AJELPGMQ1×5、磁铁9098×10、RC522×3、五组电机／驱动套装及NUCLEO-G431KB×1。数量沿用订单，未重新实物盘点。

## PCB基线核实

远端main核对时为`33f9a84da829732c5e2d785affbf45659f0e3aff`，已合入LDO v0.1.0。原生主板U6为LDL1117S33R，60×100mm、四层；原理图和PCB哈希与发布manifest、本地当前工作目录一致。本次只更新采购资料，未改CAD。

[Reference-by-reference coverage / 逐位号覆盖](prototype1-coverage-2026-10-21.json) · [Order evidence / 订单依据](order-348739.json) · [Assembly baseline / 装配基线](assembly-v0.1.0.md)
