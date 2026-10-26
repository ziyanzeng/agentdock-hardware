# Added-part procurement audit

[EN](procurement.md) · [中文](procurement.zh-CN.md) · [A BOM](option-a-buck/BOM.md) · [B BOM](option-b-ldo/BOM.md) · [Machine-readable evidence](procurement-evidence.json)

Every added reference has an exact MPN and a DigiKey listing showing stock and a purchasing option. Nothing has been ordered or reserved. Checked 2026-09-29; page caches range from today to four months, so this is not a live inventory or quotation guarantee. TPS62160 search and open snapshots disagree (2,379 versus 994); both show availability, but refresh before checkout.

U13 has a Marketplace page title while listing TI/DigiKey cut-tape SKU 296-26599-1-ND; verify the selected seller and manufacturer at checkout. This audit does not claim every quantity is direct DigiKey-owned stock. AO3404A and the 22 uF Murata capacitor are NRND but stocked; review active-lifecycle alternatives before long-term production.

| MPN / DigiKey | Package / specification | Observed stock | USD / 1 | Cache age |
|---|---|---:|---:|---|
| [TPS259630DDAR](https://www.digikey.com/en/products/detail/texas-instruments/TPS259630DDAR/10445335) | SOIC-8 gull-wing; bottom thermal pad | 3,469 | 0.95 | today |
| [LM74700QDBVTQ1](https://www.digikey.com/en/products/detail/texas-instruments/LM74700QDBVTQ1/9953058) | SOT-23-6; external leads | 8,159 | 2.58 | today |
| [AO3404A](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3404A/1855776) | SOT-23; NRND; external leads | 264,744 | 0.50 | cached |
| [TPS62160DGKT](https://www.digikey.com/en/products/detail/texas-instruments/TPS62160DGKT/3133878) | VSSOP-8 DGK; external leads; no bottom thermal pad | 994 | 2.04 | 4 months |
| [LDL1117S33R](https://www.digikey.com/en/products/detail/stmicroelectronics/LDL1117S33R/7102071) | SOT-223; exposed leads and output tab | 72,938 | 0.41 | cached |
| [TPS2553DBVR-1](https://www.digikey.com/en/products/detail/texas-instruments/TPS2553DBVR-1/2047901) | SOT-23-6; latch-off | 5,243 | 1.13 | cached |
| [TPS22918DBVT](https://www.digikey.com/en/products/detail/texas-instruments/TPS22918DBVT/5979972) | SOT-23-6 | 4,821 | 1.26 | cached |
| [TPD2E2U06DRLR](https://www.digikey.com/en/products/detail/texas-instruments/TPD2E2U06DRLR/4878710) | SOT-553; external 0.5 mm pitch leads | 79,508 | 0.99 | cached |
| [SN74LVC1G17DBVT](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC1G17DBVT/2255063) | SOT-23-5; select TI 296-26599-1-ND; page title says Marketplace, confirm seller at checkout | 5,184 | 0.96 | today |
| [SRP4020TA-2R2M](https://www.digikey.com/en/products/detail/bourns-inc/SRP4020TA-2R2M/4901068) | 2.2 uH; Isat 6 A; Irms 4 A | 37,097 | 1.07 | 2 months |
| [SMF6.0A-T13](https://www.digikey.com/en/products/detail/littelfuse-inc/SMF6-0A-T13/5235578) | SOD-123F | 13,686 | 0.53 | cached |
| [EEE-FK1A221P](https://www.digikey.com/en/products/detail/panasonic-industry/EEE-FK1A221P/766151) | 220 uF 10 V; 8 x 6.2 mm | 54,647 | 0.73 | 4 months |
| [GRM31CR71C106KAC7L](https://www.digikey.com/en/products/detail/murata-electronics/GRM31CR71C106KAC7L/965995) | 10 uF 16 V X7R 1206 | 87,260 | 0.99 | cached |
| [GRM32ER61C226KE20L](https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER61C226KE20L/586553) | 22 uF 16 V X5R 1210; NRND | 221,876 | 1.88 | cached |
| [C0805C224K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C224K3RACTU/2212304) | 220 nF 25 V X7R 0805 +/-10% | 38,550 | 0.24 | 3 weeks |
| [C0805C104K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C104K3RACTU/411167) | 100 nF 25 V X7R 0805 +/-10% | 1,170,709 | 0.16 | today |
| [C0805C105K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C105K3RACTU/3471727) | 1 uF 25 V X7R 0805 +/-10% | 374,062 | 0.19 | 4 days |
| [C0805C472J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C472J5GACTU/2212835) | 4.7 nF 50 V C0G 0805 +/-5% | 12,627 | 0.80 | 2 weeks |
| [C0805C102J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C102J5GACTU/411411) | 1 nF 50 V C0G 0805 +/-5% | 437,441 | 0.17 | 2 weeks |
| [RC0805FR-07249KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07249KL/727766) | 249k 1% 0805 0.125 W | 60,786 | 0.10 | 3 months |
| [RC0805FR-07374KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07374KL/727893) | 374k 1% 0805 0.125 W | 22,990 | 0.10 | 1 month |
| [RC0805FR-07464RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07464RL/727970) | 464 ohm 1% 0805 0.125 W | 22,201 | 0.10 | 4 months |
| [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491) | 100k 1% 0805 0.125 W | 857,928 | 0.11 | 2 days |
| [RC0805FR-0710KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0710KL/727535) | 10k 1% 0805 0.125 W | 1,780,926 | 0.10 | today |
| [RC0805FR-0726K1L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0726K1L/727772) | 26.1k 1% 0805 0.125 W | 27,978 | 0.10 | 3 weeks |
| [RC0805FR-07100RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100RL/727543) | 100 ohm 1% 0805 0.125 W | 1,440,187 | 0.10 | 2 days |
| [RC0805FR-0747KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0747KL/727973) | 47k 1% 0805 0.125 W | 151,892 | 0.10 | 5 days |
| [RC0805FR-07150KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07150KL/727614) | 150k 1% 0805 0.125 W | 73,844 | 0.10 | 5 days |
| [RC0805FR-0749K9L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0749K9L/730932) | 49.9k 1% 0805 0.125 W | 1,181,281 | 0.10 | 4 months |
| [RC0805FR-0716KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0716KL/727620) | 16k 1% 0805 0.125 W | 57,039 | 0.10 | 2 weeks |

## Substitution record

TPS259470 → TPS259630 + LM74700 + AO3404A: visible-lead protection with a separate reverse-blocking stage. Unavailable AP63203 → TPS62160DGKT: compatible system output, **not pin-to-pin**; feedback, inductor, C20 connections and PCB are redesigned. Unavailable TPD2E2U06DCKR → DRLR: same IC in another visible-lead package; pins 3/5 are signals, 4 is GND, 1/2 are NC. Obsolete GRM31CR71C106KA12L → KAC7L: same 1206, 10 uF, 16 V, X7R specification.

All resistors are 0805, 1%, 0.125 W. Small capacitors are 0805; 1 uF uses 25 V and 4.7 nF / 1 nF use 50 V, exceeding the original minima. Effective MLCC capacitance under bias remains a validation item. This audit covers additions after the baseline; unresolved baseline LED/header MPNs are not declared purchased or frozen.
