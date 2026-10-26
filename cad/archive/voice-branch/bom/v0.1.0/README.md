# v0.1.0 PCB-reference assembly BOM

[English](README.md) · [中文](README.zh-CN.md) · [Excel](BOM.xlsx) · [CSV](BOM.csv) · [JSON](BOM.json) · [All versions / 全部版本](../INDEX.md)

1 main + 3 Hall probes; main silk v0.1.0b

Excel **By Spec** groups exact MPN + footprint. Use the left +/− controls to expand/collapse board and reference details. Totals are gross demand, DNP is zero, and offboard items keep names rather than invented references.

**Usage** explains each component’s circuit function in ten English words or fewer. Expand By Spec for individual uses when one MPN serves multiple functions.

**113 fitted PCB parts**. The first column is the PCB reference. Always select the board as well. External parts have no invented Cxx references.

Legacy catalog ID C23 denotes the external HLMP3301 lamp. Actual mainboard C23 is C0805C105K3RACTU, a 1 µF 0805 SMD capacitor (selected part rated 25 V). Prototype 1 D1–D4 are LTST-C170KGKT 0805 LEDs.

Status: Received = previously reported received; Ordered = receipt pending; Find at school = not collected; Not ordered = new demand; To source = unsecured; DNP = do not fit. Detailed evidence follows the tables.

DNP quantity is zero. PCB features are test pads/mounting holes, not purchased parts. Frozen CAD values can retain TBD text; the selected MPN is listed separately. Every package mounting type was checked; this update changes no PCB and does not establish physical acceptance.

| PCB reference / 丝印 | Board / 板名 | Type / 类型 | Amount / 数量 | Status / 状态 | Usage / 用途 | Value / 规格 | MPN / 型号 | Mount / 安装 |
|---|---|---|---|---|---|---|---|---|
| C1 | main | Capacitor | 1 | Find at school | Decouple MCU digital supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C2 | main | Capacitor | 1 | Find at school | Decouple MCU digital supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C3 | main | Capacitor | 1 | Find at school | Decouple MCU digital supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C4 | main | Capacitor | 1 | Find at school | Decouple MCU digital supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C5 | main | Capacitor | 1 | Find at school | Decouple MCU backup supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C6 | main | Capacitor | 1 | Find at school | Decouple MCU analog supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C7 | main | Capacitor | 1 | Find at school | Decouple MCU voltage reference supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C8 | main | Capacitor | 1 | Find at school | Buffer MCU 3.3 V supply | 4.7uF 10V X7R | C0805C475J3RACTU | SMD / 贴片 |
| C9 | main | Capacitor | 1 | Find at school | Decouple MCU analog supply | 1uF 10V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C10 | main | Capacitor | 1 | Find at school | Decouple MCU voltage reference supply | 1uF 10V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C11 | main | Capacitor | 1 | Find at school | Filter MCU reset signal | 100nF | C0805C104K3RACTU | SMD / 贴片 |
| C12 | main | Capacitor | 0 | DNP | Optional Hall 1 input filtering | 1nF DNP |  | SMD / 贴片 |
| C13 | main | Capacitor | 0 | DNP | Optional Hall 2 input filtering | 1nF DNP |  | SMD / 贴片 |
| C14 | main | Capacitor | 0 | DNP | Optional Hall 3 input filtering | 1nF DNP |  | SMD / 贴片 |
| C15 | main | Capacitor | 1 | Find at school | Decouple NFC MISO buffer supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C16 | main | Capacitor | 1 | To source | Set eFuse output voltage rise time | 220nF 25V X7R | C0805C224K3RACTU | SMD / 贴片 |
| C17 | main | Capacitor | 1 | Find at school | Decouple USB input supply | 1uF 25V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C18 | main | Capacitor | 1 | Find at school | Decouple eFuse protected output | 1uF 16V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C19 | main | Capacitor | 1 | To source | Buffer LDO input supply | 10uF 16V X7R | GRM31CR71C106KAC7L | SMD / 贴片 |
| C21 | main | Capacitor | 1 | To source | Stabilize LDO 3.3 V output | 22uF 16V X5R | GRM32ER61C226KE20L | SMD / 贴片 |
| C23 | main | Capacitor | 1 | Find at school | Decouple motor switch 5 V input | 1uF 16V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C24 | main | Capacitor | 1 | To source | Buffer motor load transients | 220uF 10V | EEE-FK1A221P | SMD / 贴片 |
| C25 | main | Capacitor | 1 | Find at school | Suppress motor supply noise | 100nF 25V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C26 | main | Capacitor | 1 | To source | Set NFC power switch rise time | 4.7nF 25V C0G | C0805C472J5GACTU | SMD / 贴片 |
| C27 | main | Capacitor | 1 | Find at school | Decouple NFC power switch input | 1uF 16V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C28 | main | Capacitor | 1 | To source | Buffer NFC reader supply | 10uF 16V X7R | GRM31CR71C106KAC7L | SMD / 贴片 |
| C29 | main | Capacitor | 1 | Find at school | Decouple USB presence buffer supply | 100nF 25V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C30 | main | Capacitor | 1 | To source | Filter USB supply detection voltage | 1nF C0G | C0805C102J5GACTU | SMD / 贴片 |
| C31 | main | Capacitor | 1 | Find at school | Decouple ideal diode charge pump | 100nF 25V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C32 | main | Capacitor | 1 | Find at school | Decouple eFuse input supply | 100nF 25V X7R | C0805C104K3RACTU | SMD / 贴片 |
| D1 | main | LED | 1 | Find at school | Indicate USB input power | LED_0805_TBD | LTST-C170KGKT | SMD / 贴片 |
| D2 | main | LED | 1 | Find at school | Indicate 3.3 V logic power | LED_0805_TBD | LTST-C170KGKT | SMD / 贴片 |
| D3 | main | LED | 1 | Find at school | Indicate power qualification status | LED_0805_TBD | LTST-C170KGKT | SMD / 贴片 |
| D4 | main | LED | 1 | Find at school | Indicate MCU heartbeat | LED_0805_TBD | LTST-C170KGKT | SMD / 贴片 |
| D5 | main | Protection | 1 | Ordered | Clamp USB input voltage transients | SMF6.0A-T13 | SMF6.0A-T13 | SMD / 贴片 |
| H1 | main | Mount hole | 0 | PCB only | Mount mainboard to enclosure | M3 mechanical proposal |  | PCB feature / 板上结构 |
| H2 | main | Mount hole | 0 | PCB only | Mount mainboard to enclosure | M3 mechanical proposal |  | PCB feature / 板上结构 |
| H3 | main | Mount hole | 0 | PCB only | Mount mainboard to enclosure | M3 mechanical proposal |  | PCB feature / 板上结构 |
| H4 | main | Mount hole | 0 | PCB only | Mount mainboard to enclosure | M3 mechanical proposal |  | PCB feature / 板上结构 |
| J1 | main | Connector | 1 | Find at school | Connect SWD programming and debug probe | SWD 1x5 (custom) | 61300511121 | THT / 通孔 |
| J2 | main | Connector | 1 | Find at school | Connect computer USB data and power | USB4085-GF-A | USB4085-GF-A | THT / 通孔 |
| J3 | main | Connector | 1 | Find at school | Connect motor 1 driver power and controls | EXT_MOTOR1 1x6 [MPN TBC] | 61300611121 | THT / 通孔 |
| J4 | main | Connector | 1 | Find at school | Connect motor 2 driver power and controls | EXT_MOTOR2 1x6 [MPN TBC] | 61300611121 | THT / 通孔 |
| J5 | main | Connector | 1 | Find at school | Connect motor 3 driver power and controls | EXT_MOTOR3 1x6 [MPN TBC] | 61300611121 | THT / 通孔 |
| J6 | main | Connector | 1 | Find at school | Connect NFC reader 1 | NFC1 1x8 [TBC] | 61300811121 | THT / 通孔 |
| J7 | main | Connector | 1 | Find at school | Connect NFC reader 2 | NFC2 1x8 [TBC] | 61300811121 | THT / 通孔 |
| J8 | main | Connector | 1 | Find at school | Connect NFC reader 3 | NFC3 1x8 [TBC] | 61300811121 | THT / 通孔 |
| J9 | main | Connector | 1 | Find at school | Connect remote Hall probe 1 | HALL1 3-wire | 61300311121 | THT / 通孔 |
| J10 | main | Connector | 1 | Find at school | Connect remote Hall probe 2 | HALL2 3-wire | 61300311121 | THT / 通孔 |
| J11 | main | Connector | 1 | Find at school | Connect remote Hall probe 3 | HALL3 3-wire | 61300311121 | THT / 通孔 |
| J12 | main | Connector | 1 | Find at school | Connect external VALID status LED | PANEL VALID LED | 61300211121 | THT / 通孔 |
| Q1 | main | MOSFET | 1 | Ordered | Block reverse current toward USB input | AO3404A | AO3404A | SMD / 贴片 |
| R1 | main | Resistor | 1 | Find at school | Pull up MCU reset signal | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R2 | main | Resistor | 1 | Find at school | Pull down MCU boot mode selection | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R3 | main | Resistor | 1 | Find at school | Pull down motor 1 IN1 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R4 | main | Resistor | 1 | Find at school | Pull down motor 1 IN2 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R5 | main | Resistor | 1 | Find at school | Pull down motor 1 IN3 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R6 | main | Resistor | 1 | Find at school | Pull down motor 1 IN4 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R7 | main | Resistor | 1 | Find at school | Pull down motor 2 IN1 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R8 | main | Resistor | 1 | Find at school | Pull down motor 2 IN2 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R9 | main | Resistor | 1 | Find at school | Pull down motor 2 IN3 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R10 | main | Resistor | 1 | Find at school | Pull down motor 2 IN4 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R11 | main | Resistor | 1 | Find at school | Pull down motor 3 IN1 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R12 | main | Resistor | 1 | Find at school | Pull down motor 3 IN2 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R13 | main | Resistor | 1 | Find at school | Pull down motor 3 IN3 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R14 | main | Resistor | 1 | Find at school | Pull down motor 3 IN4 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R15 | main | Resistor | 1 | Find at school | Pull up NFC 1 chip select | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R16 | main | Resistor | 1 | Find at school | Pull up NFC 2 chip select | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R17 | main | Resistor | 1 | Find at school | Pull up NFC 3 chip select | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R18 | main | Resistor | 1 | To source | Pull up Hall 1 sensor output | 4.7k | RC0805FR-074K7L | SMD / 贴片 |
| R19 | main | Resistor | 1 | To source | Pull up Hall 2 sensor output | 4.7k | RC0805FR-074K7L | SMD / 贴片 |
| R20 | main | Resistor | 1 | To source | Pull up Hall 3 sensor output | 4.7k | RC0805FR-074K7L | SMD / 贴片 |
| R21 | main | Resistor | 1 | To source | Limit Hall 1 input transient current | 220 | RC0805FR-07220RL | SMD / 贴片 |
| R22 | main | Resistor | 1 | To source | Limit Hall 2 input transient current | 220 | RC0805FR-07220RL | SMD / 贴片 |
| R23 | main | Resistor | 1 | To source | Limit Hall 3 input transient current | 220 | RC0805FR-07220RL | SMD / 贴片 |
| R24 | main | Resistor | 1 | Find at school | Pull down NFC 1 reset signal | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R25 | main | Resistor | 1 | Find at school | Pull down NFC 2 reset signal | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R26 | main | Resistor | 1 | Find at school | Pull down NFC 3 reset signal | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R27 | main | Resistor | 1 | Find at school | Pull down NFC 1 MISO input | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R28 | main | Resistor | 1 | Find at school | Pull down NFC 2 MISO input | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R29 | main | Resistor | 1 | Find at school | Pull down NFC 3 MISO input | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R30 | main | Resistor | 1 | Find at school | Limit USB power LED current | 1k | RC0805FR-071KL | SMD / 贴片 |
| R31 | main | Resistor | 1 | Find at school | Limit logic power LED current | 1k | RC0805FR-071KL | SMD / 贴片 |
| R32 | main | Resistor | 1 | Find at school | Limit power qualification LED current | 1k | RC0805FR-071KL | SMD / 贴片 |
| R33 | main | Resistor | 1 | Find at school | Limit heartbeat LED current | 1k | RC0805FR-071KL | SMD / 贴片 |
| R34 | main | Resistor | 1 | Find at school | Limit external VALID LED current | 1k | RC0805FR-071KL | SMD / 贴片 |
| R35 | main | Resistor | 1 | To source | Set eFuse undervoltage threshold, upper divider | 249k 1% | RC0805FR-07249KL | SMD / 贴片 |
| R36 | main | Resistor | 1 | Find at school | Set eFuse undervoltage threshold, lower divider | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R37 | main | Resistor | 1 | To source | Set eFuse overvoltage threshold, upper divider | 374k 1% | RC0805FR-07374KL | SMD / 贴片 |
| R38 | main | Resistor | 1 | Find at school | Set eFuse overvoltage threshold, lower divider | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R39 | main | Resistor | 1 | To source | Set eFuse input current limit | 464R 1% | RC0805FR-07464RL | SMD / 贴片 |
| R40 | main | Resistor | 1 | Find at school | Pull up shared power fault signal | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R41 | main | Resistor | 1 | Find at school | Pull down motor power enable | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R42 | main | Resistor | 1 | To source | Set motor branch current limit | 26.1k 1% | RC0805FR-0726K1L | SMD / 贴片 |
| R43 | main | Resistor | 1 | Find at school | Pull down NFC power enable | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R44 | main | Resistor | 1 | To source | Limit NFC rail discharge current | 100R | RC0805FR-07100RL | SMD / 贴片 |
| R45 | main | Resistor | 1 | To source | Scale USB detection voltage, upper divider | 47k 1% | RC0805FR-0747KL | SMD / 贴片 |
| R46 | main | Resistor | 1 | To source | Scale USB detection voltage, lower divider | 150k 1% | RC0805FR-07150KL | SMD / 贴片 |
| SW1 | main | Switch | 1 | Find at school | Manually reset MCU | TL1105AF100Q | TL1105AF100Q | THT / 通孔 |
| TP1 | main | Test pad | 0 | PCB only | Probe raw USB input voltage | VBUS_RAW |  | SMD / 贴片 |
| TP2 | main | Test pad | 0 | PCB only | Connect ground reference for measurements | GND |  | SMD / 贴片 |
| TP3 | main | Test pad | 0 | PCB only | Probe 3.3 V logic supply | 3V3_LOGIC |  | SMD / 贴片 |
| TP4 | main | Test pad | 0 | PCB only | Connect ground reference for measurements | GND |  | SMD / 贴片 |
| TP5 | main | Test pad | 0 | PCB only | Probe switched motor supply | 5V_MOTOR |  | SMD / 贴片 |
| TP6 | main | Test pad | 0 | PCB only | Probe MCU reset signal | NRST |  | SMD / 贴片 |
| U1 | main | IC | 1 | Received | Control NFC, motors, Hall sensors and USB | STM32G431RBT6 | STM32G431RBT6 | SMD / 贴片 |
| U4 | main | IC | 1 | Ordered | Isolate unselected NFC reader MISO outputs | SN74LVC125AD | SN74LVC125AD | SMD / 贴片 |
| U5 | main | IC | 1 | Ordered | Protect input against overcurrent and voltage faults | TPS259630DDAR | TPS259630DDAR | SMD / 贴片 |
| U6 | main | IC | 1 | Ordered | Regulate protected 5 V to 3.3 V | LDL1117S33R | LDL1117S33R | SMD / 贴片 |
| U7 | main | IC | 1 | Ordered | Switch and current-limit motor power | TPS2553DBVR-1 | TPS2553DBVR-1 | SMD / 贴片 |
| U8 | main | IC | 1 | Ordered | Switch NFC reader power | TPS22918DBVT | TPS22918DBVT | SMD / 贴片 |
| U9 | main | IC | 1 | Ordered | Protect USB data lines against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U10 | main | IC | 1 | Ordered | Protect USB configuration lines against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U11 | main | IC | 1 | Ordered | Protect Hall 1 and 2 signals against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U12 | main | IC | 1 | Ordered | Protect Hall 3 signal against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U13 | main | IC | 1 | Ordered | Convert USB supply sense into digital presence | SN74LVC1G17DBVT | SN74LVC1G17DBVT | SMD / 贴片 |
| U14 | main | IC | 1 | Ordered | Control reverse-current blocking MOSFET | LM74700QDBVTQ1 | LM74700QDBVTQ1 | SMD / 贴片 |
| C1 | probe1 | Capacitor | 1 | Find at school | Decouple Hall sensor supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| J1 | probe1 | Connector | 1 | Find at school | Connect Hall probe power and output | TO MAINBOARD | 61300311121 | THT / 通孔 |
| U1 | probe1 | IC | 1 | Received | Detect magnet for motor homing | DRV5023AJELPGMQ1 | DRV5023AJELPGMQ1 | THT / 通孔 |
| C1 | probe2 | Capacitor | 1 | Find at school | Decouple Hall sensor supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| J1 | probe2 | Connector | 1 | Find at school | Connect Hall probe power and output | TO MAINBOARD | 61300311121 | THT / 通孔 |
| U1 | probe2 | IC | 1 | Received | Detect magnet for motor homing | DRV5023AJELPGMQ1 | DRV5023AJELPGMQ1 | THT / 通孔 |
| C1 | probe3 | Capacitor | 1 | Find at school | Decouple Hall sensor supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| J1 | probe3 | Connector | 1 | Find at school | Connect Hall probe power and output | TO MAINBOARD | 61300311121 | THT / 通孔 |
| U1 | probe3 | IC | 1 | Received | Detect magnet for motor homing | DRV5023AJELPGMQ1 | DRV5023AJELPGMQ1 | THT / 通孔 |

## External parts, harnesses and historical non-fitted items

| Type / 类型 | MPN | Amount | Status / 状态 | Usage / 用途 |
|---|---|---:|---|---|
| Motor + driver | 28BYJ-48 + ULN2003AN module | 3 | Received | Drive mechanical display rotation |
| Unused driver |  | 0 | Not required | Historical motor driver alternative, not fitted |
| NFC reader | B07VLDSYRW | 3 | Received | Read slot tag identities |
| NFC tags |  | 0 | Not required | Historical slot identification media option |
| Unused crystal |  | 0 | Not required | Historical external MCU clock option |
| Unused crystal caps |  | 0 | Not required | Historical crystal oscillator load tuning |
| Magnets | 9098 | 3 | Received | Trigger Hall sensors at motor home positions |
| Panel LED | HLMP3301 | 1 | Find at school | Indicate VALID status on enclosure |
| Main PCB |  | 1 | Received | Support and interconnect mainboard components |
| M3 fasteners |  | 4 | Select part | Secure mainboard to enclosure |
| Hall probe PCB |  | 3 | PCB item | Support remote Hall sensor and connector |
| Development board | NUCLEO-G431KB | 0 | Received | Prototype firmware separately from custom mainboard |
| Motor harness |  | 3 | Select part | Connect mainboard to external motor drivers |
| NFC harness |  | 3 | Select part | Connect mainboard to NFC readers |
| Hall harness |  | 3 | Select part | Connect controller board to remote Hall probes |
| Panel LED cable |  | 1 | Select part | Connect enclosure VALID LED to mainboard |

## Details and procurement evidence

348739: 10 MPNs / 13 pieces, purchased 2026-10-20, receipt pending as observed 2026-10-21. Earlier six categories were reported received 2026-10-06; counts remain unknown. 学校件全部未领：在学校找，可询问其他实验室。Candidate substitutions remain unapproved. P2 stock is not automatically credited from P1.

Later Excel columns retain full footprints, positions, notes and sources. Procurement records purchase quantities once per MPN.

| Board:ref / 板名:位号 | Details / 说明 |
|---|---|
| main:C12 | Do not fit; quantity zero / 不装，数量为零。 |
| main:C13 | Do not fit; quantity zero / 不装，数量为零。 |
| main:C14 | Do not fit; quantity zero / 不装，数量为零。 |
| main:C23 | 1 uF capacitor, NOT panel LED / 1 µF 电容，非面板 LED；selected part rated 25 V. |
| main:C24 | Polarized SMD can, 8 mm diameter; not radial THT / 有极性贴片铝电解。 |
| main:D1 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:D2 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:D3 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:D4 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:J3 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:J4 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:J5 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:J6 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:J7 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:J8 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| main:U5 | SMD PowerPAD; through holes are thermal vias / 通孔为散热孔。 |

| External / 板外件 | Details / 说明 |
|---|---|
| Motor + driver | ELEGOO 28BYJ-48 5 V + external driver, five-set kit; Offboard / 板外; User confirms five purchased motor/driver pairs; system uses three. Prior price $15/kit; total physical received count not recorded. Receipt update: user reported arrival on 2026-10-06; quantities follow order records, no fresh stock count. Earlier zero receipt fields are historical. |
| Unused driver | Superseded loose ULN2003A SOIC-16 alternative — not fitted; Offboard / 板外; Mainboard U2/U3 removed after inspecting the purchased ULN2003AN driver module. Use three kit modules from C02, one per motor. Retain this zero-quantity row and SOIC references as historical evidence only. |
| NFC reader | HiLetgo RC522 kit, one three-reader pack; Offboard / 板外; Screenshot: one 3-pack purchased for $9.99, received packs 0. Included S50 cards/key rings are not proof of NTAG215 purchase. Do not reorder readers. Receipt update: user reported arrival on 2026-10-06; quantities follow order records, no fresh stock count. Earlier zero receipt fields are historical. |
| NFC tags | NTAG215 25 mm PVC coin, 20-pack / B0BKZVMPCV; Offboard / 板外; Historical NTAG215 option retained at zero order quantity. Purchased reader kit includes S50 media; firmware tag-format requirements remain a separate decision. |
| Unused crystal | 8 MHz / 16 MHz HSE crystal; Offboard / 板外; No HSE crystal or load capacitors in released native schematic. HSI48/CRS design; do not buy the historical placeholder. |
| Unused crystal caps | HSE load capacitors; Offboard / 板外; No HSE crystal or load capacitors in released native schematic. HSI48/CRS design; do not buy the historical placeholder. |
| Magnets | Radial Magnets 9098, 3 mm diameter x 2.5 mm, diametric; Offboard / 板外; 469-9098-ND. Paid $3.32/10, rounded unit $0.33. Replaces old 3x1.5 mm placeholder. Diametric magnet: present the south-pole side to the Hall marked face; do not assume flat-face poles. Receipt update: user reported arrival on 2026-10-06; quantities follow order records, no fresh stock count. Earlier zero receipt fields are historical. |
| Panel LED | HLMP3301 red 5 mm through-hole panel LED; main:J12 (external LED, no PCB reference); ECE 30150250: 318 listed, $0.34. External to PCB; J12 pin 1 anode via R34=1k, pin 2 ground. Panel mounting dimensions remain mechanical work. 2026-10-21: user confirms no school pickup. Find at school; other laboratories may also supply parts. |
| Main PCB | v0.1.0 main PCB, 60 x 100 mm, four layers; Offboard / 板外; One physical mainboard requested. Bare board/stencil/manufacturing charges excluded from DigiKey order; release remains review-only. Bare main PCB received, soldering in progress; user report 2026-10-23. |
| M3 fasteners | Four M3 mounting positions; fastener lengths TBD; Offboard / 板外; Mounting holes are PCB features. Four corner locations exist; screw/standoff length depends on enclosure. No arbitrary hardware purchase. |
| Hall probe PCB | Remote Hall probe PCB, 12 x 18 mm; Offboard / 板外; Three copies of pcb/hall_probe.kicad_pcb. Each needs one Hall, one 100nF, one 1x3 header; those are separately counted. |
| Development board | NUCLEO-G431KB development board (not mainboard BOM); Offboard / 板外; 497-19489-ND. One purchased at $20.13, received 0. Nucleo-32 / STM32G431KB, not NUCLEO-G431RB. Separate development equipment; no automatic pin/peripheral or debugger equivalence claim. Receipt update: user reported arrival on 2026-10-06; quantities follow order records, no fresh stock count. Earlier zero receipt fields are historical. |
| Motor harness | Motor harness; Offboard / 板外; Each board 1x6 splits into module 1x4 IN1–IN4 plus 5V/GND. Need rated wire/contacts and polarity check; not a five-wire motor connector. Length depends on mechanics. |
| NFC harness | NFC harness; Offboard / 板外; Eight wires per reader; cross-wire by docs/interfaces.md labels, not numerical pin-to-pin. Reader kit connector inclusion and usable harness length need inspection. |
| Hall harness | Hall harness; Offboard / 板外; Three wires per probe, 1=3V3, 2=GND, 3=OUT at mainboard and probe. Both board headers already counted in C22; cable/socket terminals are not those headers. |
| Panel LED cable | Panel LED cable; Offboard / 板外; Two insulated conductors to external LED; length/strain relief depends on enclosure. LED and board header separately counted. |

[Audit / 核对记录](../reference-audit/README.md) · [Original order / 原始订单](../../archive/legacy-bom/order-348739.json)
