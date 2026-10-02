# v0.1.0 LDO: DigiKey order for one system

[中文](DIGIKEY_ORDER.zh-CN.md) · [Complete English BOM](BOM.xlsx) · [Procurement data](procurement-v0.1.0.json) · [Release assembly snapshot](assembly-v0.1.0.md)

**Build quantity: one mainboard plus three Hall probe boards; zero spares.** This is the user's final quantity instruction. Repeated placements are consolidated by MPN; “one set” does not mean one of each MPN. Reuse purchased motors, driver boards and NFC modules. This is a list for manual MyECE purchasing; no order was submitted.

Checked against native v0.1.0 on `main` (`33f9a84`): 113 mainboard schematic footprint positions plus 9 positions across three probes. Six mainboard positions are copper test pads and three are DNP: 104 populated mainboard components plus 9 populated probe components. Native CAD and the released assembly snapshot remain unchanged; this procurement revision assigns orderable MPNs to generic footprints.

## 1. Order from DigiKey

The public school catalog does not establish availability of these exact parts, including special passives, SMD LEDs and matched headers. Choose **Cut Tape (CT)** for small SMD quantities, Tube for the SOIC buffer, and Bag for headers. Avoid full reels and Digi-Reel's additional $7 reeling charge.

| Component / specification | Exact MPN / order link | One-set qty | References | Estimate USD |
|---|---|---:|---|---:|
| MISO buffer, SOIC-14 | [SN74LVC125AD](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC125AD/377409) | **1** | main: U4 | $1.11 |
| 1x5 vertical 2.54 mm male header | [61300511121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300511121/4846831) | **1** | main: J1 | $0.25 |
| 3.3 V LDO, SOT-223 | [LDL1117S33R](https://www.digikey.com/en/products/detail/stmicroelectronics/LDL1117S33R/7102071) | **1** | main: U6 | $0.41 |
| Motor current-limited switch, SOT-23-6 | [TPS2553DBVR-1](https://www.digikey.com/en/products/detail/texas-instruments/TPS2553DBVR-1/2047901) | **1** | main: U7 | $1.13 |
| NFC load switch, SOT-23-6 | [TPS22918DBVT](https://www.digikey.com/en/products/detail/texas-instruments/TPS22918DBVT/5979972) | **1** | main: U8 | $1.26 |
| 2-channel ESD, SOT-553; exact DRL package | [TPD2E2U06DRLR](https://www.digikey.com/en/products/detail/texas-instruments/TPD2E2U06DRLR/4878710) | **4** | main: U9, U10, U11, U12 | $3.96 |
| 6 V TVS, SOD-123F | [SMF6.0A-T13](https://www.digikey.com/en/products/detail/littelfuse-inc/SMF6-0A-T13/5235578) | **1** | main: D5 | $0.53 |
| 220 uF / 10 V, SMD can 8 mm diameter | [EEE-FK1A221P](https://www.digikey.com/en/products/detail/panasonic-industry/EEE-FK1A221P/766151) | **1** | main: C24 | $0.93 |
| 1x6 vertical 2.54 mm male header | [61300611121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300611121/4846833) | **3** | main: J3, J4, J5 | $0.99 |
| 1x8 vertical 2.54 mm male header | [61300811121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300811121/4846839) | **3** | main: J6, J7, J8 | $1.14 |
| 1x3 vertical 2.54 mm male header | [61300311121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300311121/4846825) | **6** | main: J9, J10, J11; probe1: J1; probe2: J1; probe3: J1 | $0.78 |
| Green 0805 LED | [LTST-C170KGKT](https://www.digikey.com/en/products/detail/liteon/LTST-C170KGKT/386776) | **4** | main: D1, D2, D3, D4 | $0.76 |
| eFuse, SO-PowerPAD-8 | [TPS259630DDAR](https://www.digikey.com/en/products/detail/texas-instruments/TPS259630DDAR/10445335) | **1** | main: U5 | $0.95 |
| 1x2 vertical 2.54 mm male header | [61300211121](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/61300211121/4846823) | **1** | main: J12 | $0.13 |
| 249k, 1%, 1/8 W, 0805 | [RC0805FR-07249KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07249KL/727766) | **1** | main: R35 | $0.10 |
| 374k, 1%, 1/8 W, 0805 | [RC0805FR-07374KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07374KL/727893) | **1** | main: R37 | $0.10 |
| 464 ohm, 1%, 1/8 W, 0805 | [RC0805FR-07464RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07464RL/727970) | **1** | main: R39 | $0.10 |
| 220 nF / 25 V X7R, 0805 | [C0805C224K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C224K3RACTU/2212304) | **1** | main: C16 | $0.24 |
| 10 uF / 16 V X7R, 1206 | [GRM31CR71C106KAC7L](https://www.digikey.com/en/products/detail/murata-electronics/GRM31CR71C106KAC7L/965995) | **2** | main: C19, C28 | $1.98 |
| 22 uF / 16 V X5R, 1210 | [GRM32ER61C226KE20L](https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER61C226KE20L/586553) | **1** | main: C21 | $1.88 |
| 26.1k, 1%, 1/8 W, 0805 | [RC0805FR-0726K1L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0726K1L/727772) | **1** | main: R42 | $0.10 |
| 4.7 nF / 50 V C0G, 0805 | [C0805C472J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C472J5GACTU/2212835) | **1** | main: C26 | $0.80 |
| Schmitt buffer, SOT-23-5 | [SN74LVC1G17DBVT](https://www.digikey.com/en/products/detail/texas-instruments/SN74LVC1G17DBVT/2255063) | **1** | main: U13 | $0.96 |
| 1 nF / 50 V C0G, 0805 (C30 fitted) | [C0805C102J5GACTU](https://www.digikey.com/en/products/detail/kemet/C0805C102J5GACTU/411411) | **1** | main: C30 | $0.17 |
| Ideal-diode controller, SOT-23-6 | [LM74700QDBVTQ1](https://www.digikey.com/en/products/detail/texas-instruments/LM74700QDBVTQ1/9953058) | **1** | main: U14 | $2.58 |
| 30 V N-MOSFET, SOT-23 | [AO3404A](https://www.digikey.com/en/products/detail/alpha-omega-semiconductor-inc/AO3404A/1855776) | **1** | main: Q1 | $0.50 |

**Estimated subtotal: $23.84**.

The [purchase CSV](DIGIKEY_ORDER.csv) contains only the table above; conditional school-stock fallbacks are separate.

## 2. School pickup: add to DigiKey only if unavailable

The [ECE Supply Center catalog](https://my.ece.illinois.edu/storeroom/catalog.asp) lists `150103025 / SMT/SMD Resistors & Capacitors` without value-level package, voltage or quantity details. These are **unconfirmed exact school stock**, not guaranteed supplies. Match value, tolerance, package, dielectric and rating when picking up. Add unavailable rows using their links. Special precision values and larger power capacitors are in the first table to prevent omissions; remove them yourself if the school supplies exact matches.

| Component / specification | Exact MPN / order link | One-set qty | References | Estimate USD |
|---|---|---:|---|---:|
| 100 nF / 25 V X7R, 0805 | [C0805C104K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C104K3RACTU/411167) | **16** | main: C1, C2, C3, C4, C5, C6, C7, C15, C11, C25, C29, C31, C32; probe1: C1; probe2: C1; probe3: C1 | $1.44 |
| 4.7 uF / 25 V X7R, 0805 | [C0805C475J3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C475J3RACTU/12700961) | **1** | main: C8 | $1.09 |
| 1 uF / 25 V X7R, 0805 | [C0805C105K3RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C105K3RACTU/3471727) | **6** | main: C9, C10, C17, C18, C23, C27 | $1.14 |
| 10k, 1%, 1/8 W, 0805 | [RC0805FR-0710KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0710KL/727535) | **6** | main: R1, R2, R15, R16, R17, R40 | $0.60 |
| 100k, 1%, 1/8 W, 0805 | [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491) | **22** | main: R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R24, R25, R26, R27, R28, R29, R36, R38, R41, R43 | $0.79 |
| 4.7k, 1%, 1/8 W, 0805 | [RC0805FR-074K7L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-074K7L/730876) | **3** | main: R18, R19, R20 | $0.30 |
| 220 ohm, 1%, 1/8 W, 0805 | [RC0805FR-07220RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07220RL/727741) | **3** | main: R21, R22, R23 | $0.30 |
| 1k, 1%, 1/8 W, 0805 | [RC0805FR-071KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-071KL/730391) | **5** | main: R30, R31, R32, R33, R34 | $0.50 |
| 100 ohm, 1%, 1/8 W, 0805 | [RC0805FR-07100RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100RL/727543) | **1** | main: R44 | $0.10 |
| 47k, 1%, 1/8 W, 0805 | [RC0805FR-0747KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-0747KL/727973) | **1** | main: R45 | $0.10 |
| 150k, 1%, 1/8 W, 0805 | [RC0805FR-07150KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07150KL/727614) | **1** | main: R46 | $0.10 |

If all conditional rows must be bought, add approximately **$6.46**, for **$30.30** across both tables.

Also pick up from school:

| Item | Qty | Catalog / evidence | Included in DigiKey subtotal? |
|---|---:|---|---|
| SW1: TL1105AF100Q | 1 | 240127100; 173 listed, $0.51; pickup not recorded | No |
| External panel LED: HLMP3301 | 1 | 30150250; 318 listed, $0.34; 5 mm through-hole | No |
| J2: USB4085-GF-A | 1 | Prior user-confirmed school channel; exact MPN absent from public catalog | No; [fallback](https://www.digikey.com/en/products/detail/gct/USB4085-GF-A/9859662), about $0.91 |

School through-hole LEDs do not fit D1–D4's 0805 footprints. School 6/8-pin connectors remain candidates without verified body, orientation and hole-pattern fit, so the first table retains matched Würth vertical headers. Hall interfaces require **six 1x3 headers**, not three; these are unkeyed.

## 3. Already purchased: do not reorder

The screenshot marks all three orders Purchased, with received columns still 0. Purchase and receipt are tracked separately. The motor count comes from the user's current confirmation.

| Item | One-system need | Ordered | Buy now | Order / paid total |
|---|---:|---:|---:|---|
| STM32G431RBT6 | 1 | 2 | 0 | 262241 / $15.00 |
| 28BYJ-48 + external ULN2003 driver | 3 pairs | 5 pairs | 0 | User confirmation; previous $15 bundle price |
| HiLetgo RC522 module | 3 | 3 (one pack) | 0 | 262249 / $9.99 |
| DRV5023AJELPGMQ1 Hall | 3 | 5 | 0 | 262243 / $2.46 |
| Radial Magnets 9098 | 3 | 10 | 0 | 262243 / $3.32 |
| NUCLEO-G431KB development board | Development only | 1 | 0 | 262243 / $20.13 |

Magnet dimensions are 3 mm diameter by 2.5 mm thick, diametrically magnetized; the old 3x1.5 mm placeholder is corrected. The development board is **G431KB / Nucleo-32**, not the previously planned G431RB. The custom board still uses purchased G431RBT6. RC522 kits include S50 cards/key rings; there is no evidence of NTAG215 purchase, and none is automatically added here.

## 4. Required separately / not in this DigiKey component order

- Fabrication: one 60x100 mm four-layer mainboard and three 12x18 mm probes; bare boards and stencil quoted separately. Procurement does not close the existing fabrication-validation gates.
- C12–C14: three optional 1nF DNP positions; buy **0**. **Fitted C30 still needs one 1nF C0G capacitor**.
- TP1–TP6 are PCB copper pads; buy **0**. No external crystal, crystal capacitors, onboard ULN2003, buck IC or inductor is required by this released LDO board.
- Harnesses: three motor, three eight-wire NFC, three three-wire Hall, and one two-wire panel LED cable. All board headers are counted. Motor six-wire harnesses split into control/power at the module; NFC numbering is not straight-through. Cable housings, crimp terminals, rated wire, lengths and strain relief are not finalized or purchased. See the [interface table](../docs/interfaces.md).
- Four M3 screw/standoff lengths depend on the enclosure. Use available/lab USB-C data cable, SWD debugger and the custom 1x5 debug wiring after checking compatibility. The purchased NUCLEO-G431KB does not by itself establish an external-target debugging setup.

## 5. Selection and pricing basis

Retrieved 2026-09-30. DigiKey pages can reflect earlier crawls, not a live cart quote. Each linked MPN is the source for identity, stock and price; structured observations are in [procurement-v0.1.0.json](procurement-v0.1.0.json). Each first-table MPN had stock listed at review; verify CT/Tube/Bag, quantity and price at checkout. Tax, shipping, tariffs, school charges, harnesses and mechanical materials are excluded.

- Power MPNs match v0.1.0. AO3404A and GRM32ER61C226KE20L are marked NRND but stocked; retained for this prototype without changing footprints or parameters. The 220uF capacitor had $0.73/$0.93 snapshots; the estimate uses the newer $0.93 observation.
- New procurement assignments fill existing generic parts: LTST-C170KGKT for 0805 LEDs; Würth 61300x11121 for 2.54 mm headers. The [manufacturer header drawing](https://www.we-online.com/components/products/datasheet/61300611121.pdf) gives 2.54 mm pitch, 6 mm mating length, 3 mm posts and 3 A/contact. Recommended holes 1.10 +/-0.15 mm encompass nominal 1.00 mm PCB holes; fabrication tolerance still matters. LED cathode goes to existing pad 1; see the [Lite-On datasheet mirror](https://www.ic-components.de/files/ab/LTST-C170KGKT.pdf); the original download endpoint rejected access.
- Consolidated 100nF/1uF parts use 25 V X7R; the selected 4.7uF is also 25 V X7R, meeting the schematic's >=10 V requirement. Do not substitute 0805 for the power circuit's 1206/1210 capacitors based on capacitance alone. Effective capacitance, thermal, USB power and harness validation remain in the release workflow.

For MyECE, start with table 1 and add only unavailable school quantities from table 2. Add spares manually if desired. No extra quantity is included for pack rounding, price breaks or soldering loss.

