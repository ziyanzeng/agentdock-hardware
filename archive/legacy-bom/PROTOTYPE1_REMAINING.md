# Prototype 1 remaining parts and sourcing

[English](PROTOTYPE1_REMAINING.md) · [中文](PROTOTYPE1_REMAINING.zh-CN.md) · [BOM](README.md)

**2026-10-21: no school materials have been collected. Submit the form to the TA before TA/E-Shop fulfillment; direct walk-in pickup is not available for this request.**

Scope: one v0.1.0 LDO mainboard plus three Hall probes, no new spares. Of 113 fitted components, 4 MCU/Hall parts were previously reported received, 13 are ordered but unreceived, and 96 still need sourcing. Six copper test pads and three DNP capacitors C12-C14 are excluded.

The school form has 8 lines / 59 pieces: 29 specification matches plus 30 substitution candidates. Candidates need review before assembly even after receipt. School catalog evidence is archived from October 6; current availability has not been rechecked.

[School form / 学校表单](request-form/AgentDock-Eshop-Request-2026-10-07.xlsx) · [Selection evidence / 选料依据](request-form/README.md)

## Latest order: purchased, awaiting receipt

[MyECE 348739 / department 264690](https://my.ece.illinois.edu/purchasing/purchases/order.asp?id=348739) — 2026-10-20 purchased; 10 MPNs / 13 pieces / $14.17 item subtotal. All item receipt counts are zero as observed October 21; do not reorder.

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

## TA form: matched specifications, 29 pieces

| Baseline MPN / specification | Qty | References | School candidate / condition |
|---|---:|---|---|
| [USB4085-GF-A](https://www.digikey.com/en/products/detail/gct/USB4085-GF-A/9859662) — GCT USB4085-GF-A | 1 | main:J2 | USB4085-GF-A; Exact connector. |
| [C0805C104K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C104K3RACTU/411167) — C0805C104K3RACTU / 100nF 25V X7R / C_0805_2012Metric | 16 | main:C1, main:C2, main:C3, main:C4, main:C5, main:C6, main:C7, main:C15, main:C11, probe1:C1, probe2:C1, probe3:C1, main:C25, main:C29, main:C31, main:C32 | CC0805KRX7R9BB104; 100nF, X7R, 0805, 50V school part exceeds baseline 25V rating. |
| [C0805C105K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C105K3RACTU/3471727) — C0805C105K3RACTU / 1uF 25V X7R / C_0805_2012Metric | 6 | main:C9, main:C10, main:C17, main:C18, main:C23, main:C27 | CL21B105KAFNNNE; 1uF, 25V, X7R, 0805. |
| [RC0805FR-0710KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0710KL/727535) — RC0805FR-0710KL / 10k / R_0805_2012Metric | 6 | main:R1, main:R2, main:R15, main:R16, main:R17, main:R40 | AA0805FR-0710KL; 10k, 1%, 0805. |

## TA form: substitution candidates, 30 pieces

| Baseline MPN / specification | Qty | References | School candidate / condition |
|---|---:|---|---|
| [LTST-C170KGKT](https://www.digikey.com/en/products/detail/liteon/LTST-C170KGKT/386776) — LTST-C170KGKT, green 0805 LED | 4 | main:D1, main:D2, main:D3, main:D4 | LTST-C171GKT; D1-D4: verify land pattern, polarity and brightness at existing current. |
| [C0805C475J3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C475J3RACTU/12700961) — C0805C475J3RACTU / 4.7 uF, 25 V X7R, 0805 | 1 | main:C8 | CL21A475KAQNNNE; C8: X5R instead of X7R; review temperature and effective capacitance. |
| [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491) — RC0805FR-07100KL / 100k 1% / R_0805_2012Metric | 20 | main:R3, main:R4, main:R5, main:R6, main:R7, main:R8, main:R9, main:R10, main:R11, main:R12, main:R13, main:R14, main:R24, main:R25, main:R26, main:R27, main:R28, main:R29, main:R41, main:R43 | RMCF0805JT100K; 20 bias positions only; R36/R38 still require 100k 1% x2. |
| [RC0805FR-071KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-071KL/730391) — RC0805FR-071KL / 1k, 1%, 1/8 W, 0805 LED resistors | 5 | main:R30, main:R31, main:R32, main:R33, main:R34 | RMCF0805JT1K00; 1k, 5% instead of 1%; R30-R34 LED resistors, review before substitution. |

## Ask TA for lab headers, 14 sections

| Baseline MPN / specification | Qty | References | School candidate / condition |
|---|---:|---|---|
| [61300511121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300511121/4846831) — Würth 61300511121, 1x5, 2.54 mm vertical male header | 1 | main:J1 | 2.54 mm straight single-row male; verify pin geometry and current rating. |
| [61300611121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300611121/4846833) — Würth 61300611121, 1x6, 2.54 mm vertical male header | 3 | main:J3, main:J4, main:J5 | 2.54 mm straight single-row male; verify pin geometry and current rating. |
| [61300811121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300811121/4846839) — Würth 61300811121, 1x8, 2.54 mm vertical male header | 3 | main:J6, main:J7, main:J8 | 2.54 mm straight single-row male; verify pin geometry and current rating. |
| [61300311121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300311121/4846825) — Würth 61300311121, 1x3, 2.54 mm vertical male header | 6 | main:J9, main:J10, main:J11, probe1:J1, probe2:J1, probe3:J1 | 2.54 mm straight single-row male; verify pin geometry and current rating. |
| [61300211121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300211121/4846823) — Würth 61300211121, 1x2, 2.54 mm vertical male header | 1 | main:J12 | 2.54 mm straight single-row male; verify pin geometry and current rating. |

## Separate school request: reset switch

| Baseline MPN / specification | Qty | References | School candidate / condition |
|---|---:|---|---|
| [TL1105AF100Q](https://my.ece.illinois.edu/storeroom/catalog.asp) — E-Switch TL1105AF100Q | 1 | main:SW1 | TL1105AF100Q; ECE catalog 240127100; 6 mm through-hole, not the SMD switch in the dropdown. |

## Exact parts still unmatched, 22 pieces

| Baseline MPN / specification | Qty | References | School candidate / condition |
|---|---:|---|---|
| [EEE-FK1A221P](https://www.digikey.com/en/products/detail/panasonic-industry/EEE-FK1A221P/766151) — EEE-FK1A221P — 220 uF 10 V SMD aluminum capacitor | 1 | main:C24 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491) — RC0805FR-07100KL / 100k 1% / R_0805_2012Metric | 2 | main:R36, main:R38 | Keep 1% protection-divider tolerance. |
| [RC0805FR-074K7L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-074K7L/730876) — RC0805FR-074K7L / 4.7k, 1%, 1/8 W, 0805 Hall pull-ups | 3 | main:R18, main:R19, main:R20 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-07220RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07220RL/727741) — RC0805FR-07220RL / 220 ohm, 1%, 1/8 W, 0805 Hall series | 3 | main:R21, main:R22, main:R23 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-07249KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07249KL/727766) — RC0805FR-07249KL / 249k 1% / R_0805_2012Metric | 1 | main:R35 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-07374KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07374KL/727893) — RC0805FR-07374KL / 374k 1% / R_0805_2012Metric | 1 | main:R37 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-07464RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07464RL/727970) — RC0805FR-07464RL / 464R 1% / R_0805_2012Metric | 1 | main:R39 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [C0805C224K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C224K3RACTU/2212304) — C0805C224K3RACTU / 220nF 25V X7R / C_0805_2012Metric | 1 | main:C16 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [GRM31CR71C106KAC7L](https://www.digikey.com/en/products/detail/murata-electronics/GRM31CR71C106KAC7L/965995) — GRM31CR71C106KAC7L / 10uF 16V X7R / C_1206_3216Metric | 2 | main:C19, main:C28 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [GRM32ER61C226KE20L](https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER61C226KE20L/586553) — GRM32ER61C226KE20L / 22uF 16V X5R / C_1210_3225Metric | 1 | main:C21 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-0726K1L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0726K1L/727772) — RC0805FR-0726K1L / 26.1k 1% / R_0805_2012Metric | 1 | main:R42 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-07100RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100RL/727543) — RC0805FR-07100RL / 100R / R_0805_2012Metric | 1 | main:R44 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [C0805C472J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C472J5GACTU/2212835) — C0805C472J5GACTU / 4.7nF 25V C0G / C_0805_2012Metric | 1 | main:C26 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-0747KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0747KL/727973) — RC0805FR-0747KL / 47k 1% / R_0805_2012Metric | 1 | main:R45 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [RC0805FR-07150KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07150KL/727614) — RC0805FR-07150KL / 150k 1% / R_0805_2012Metric | 1 | main:R46 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |
| [C0805C102J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C102J5GACTU/411411) — C0805C102J5GACTU / 1nF C0G / C_0805_2012Metric | 1 | main:C30 | Ask TA for exact stock; otherwise source the baseline MPN externally. Link is historical, not a refreshed quote. |

For 100k, the 20 school 5% parts are bias candidates only; R36/R38 need two separate 1% parts. Do not approximate 249k with 243k, 464 ohm with 470 ohm, or 26.1k with 26.1 ohm. GMK316F106ZL-T is Y5V and is not an X7R replacement for C19/C28 despite the school-sheet label.

## Off-board items still to resolve

Panel LED HLMP3301 x1 (ECE 30150250) still needs a TA request and is separate from D1-D4. Also verify fabrication/receipt of one mainboard and three Hall PCBs; three motor harnesses, three cross-wired NFC harnesses, three Hall harnesses, one panel-LED lead, one USB-C data cable, SWD connection, enclosure/three mechanisms and mounting hardware. Board headers are counted above; mating sockets, contacts and wires are not. Lengths depend on the enclosure.

Earlier receipt report: STM32G431RBT6 x2, DRV5023AJELPGMQ1 x5, 9098 magnets x10, RC522 x3, five motor/driver pairs and NUCLEO-G431KB x1. Counts follow the earlier orders; no new physical count.

## PCB baseline verification

Remote main at verification was `33f9a84da829732c5e2d785affbf45659f0e3aff`, which includes LDO v0.1.0. The native mainboard uses LDL1117S33R at U6, 60 x 100 mm / four layers. Schematic and PCB hashes match the release manifest and current local checkout. This update changes procurement records only; CAD is unchanged.

[Reference-by-reference coverage / 逐位号覆盖](prototype1-coverage-2026-10-21.json) · [Order evidence / 订单依据](order-348739.json) · [Assembly baseline / 装配基线](assembly-v0.1.0.md)
