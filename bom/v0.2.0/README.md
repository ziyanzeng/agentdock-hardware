# v0.2.0 PCB-reference assembly BOM

[English](README.md) · [中文](README.zh-CN.md) · [Excel](BOM.xlsx) · [CSV](BOM.csv) · [JSON](BOM.json) · [All versions / 全部版本](../INDEX.md)

1 main v0.2.0 + 1 A v0.2.1a + 1 C v0.2.1b + 1 mic-a; swap A/C with power off

Excel **By Spec** groups exact MPN + footprint. Use the left +/− controls to expand/collapse board and reference details. Totals are gross demand, DNP is zero, and offboard items keep names rather than invented references.

**Usage** explains each component’s circuit function in ten English words or fewer. Expand By Spec for individual uses when one MPN serves multiple functions.

**258 fitted PCB parts**. The first column is the PCB reference. Always select the board as well. External parts have no invented Cxx references.

Legacy catalog ID C23 denotes the external HLMP3301 lamp. Actual mainboard C23 is C0805C105K3RACTU, a 1 µF 0805 SMD capacitor (selected part rated 25 V). Prototype 1 D1–D4 are LTST-C170KGKT 0805 LEDs.

Status: Received = previously reported received; Ordered = receipt pending; Find at school = not collected; Not ordered = new demand; To source = unsecured; DNP = do not fit. Detailed evidence follows the tables.

DNP quantity is zero. PCB features are test pads/mounting holes, not purchased parts. Frozen CAD values can retain TBD text; the selected MPN is listed separately. Every package mounting type was checked; this update changes no PCB and does not establish physical acceptance.

| PCB reference / 丝印 | Board / 板名 | Type / 类型 | Amount / 数量 | Status / 状态 | Usage / 用途 | Value / 规格 | MPN / 型号 | Mount / 安装 |
|---|---|---|---|---|---|---|---|---|
| C1 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU digital supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C2 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU digital supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C3 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU digital supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C4 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU digital supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C5 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU backup supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C6 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU analog supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C7 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU voltage reference supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C8 | mainboard | Capacitor | 1 | Not ordered | Buffer MCU 3.3 V supply | 4.7uF 10V X7R | C0805C475J3RACTU | SMD / 贴片 |
| C9 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU analog supply | 1uF 10V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C10 | mainboard | Capacitor | 1 | Not ordered | Decouple MCU voltage reference supply | 1uF 10V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C11 | mainboard | Capacitor | 1 | Not ordered | Filter MCU reset signal | 100nF | C0805C104K3RACTU | SMD / 贴片 |
| C12 | mainboard | Capacitor | 0 | DNP | Optional Hall 1 input filtering | 1nF DNP | C0805C102J5GACTU | SMD / 贴片 |
| C13 | mainboard | Capacitor | 0 | DNP | Optional Hall 2 input filtering | 1nF DNP | C0805C102J5GACTU | SMD / 贴片 |
| C14 | mainboard | Capacitor | 0 | DNP | Optional Hall 3 input filtering | 1nF DNP | C0805C102J5GACTU | SMD / 贴片 |
| C15 | mainboard | Capacitor | 1 | Not ordered | Decouple NFC MISO buffer supply | 100nF 10V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C16 | mainboard | Capacitor | 1 | Not ordered | Set eFuse output voltage rise time | 220nF 25V X7R | C0805C224K3RACTU | SMD / 贴片 |
| C17 | mainboard | Capacitor | 1 | Not ordered | Decouple USB input supply | 1uF 25V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C18 | mainboard | Capacitor | 1 | Not ordered | Decouple eFuse protected output | 1uF 16V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C19 | mainboard | Capacitor | 1 | Not ordered | Buffer LDO input supply | 10uF 16V X7R | GRM31CR71C106KAC7L | SMD / 贴片 |
| C21 | mainboard | Capacitor | 1 | Not ordered | Stabilize LDO 3.3 V output | 22uF 16V X5R | GRM32ER61C226KE20L | SMD / 贴片 |
| C23 | mainboard | Capacitor | 1 | Not ordered | Decouple motor switch 5 V input | 1uF 16V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C24 | mainboard | Capacitor | 1 | Not ordered | Buffer motor load transients | 220uF 10V | EEE-FK1A221P | SMD / 贴片 |
| C25 | mainboard | Capacitor | 1 | Not ordered | Suppress motor supply noise | 100nF 25V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C26 | mainboard | Capacitor | 1 | Not ordered | Set NFC power switch rise time | 4.7nF 25V C0G | C0805C472J5GACTU | SMD / 贴片 |
| C27 | mainboard | Capacitor | 1 | Not ordered | Decouple NFC power switch input | 1uF 16V X7R | C0805C105K3RACTU | SMD / 贴片 |
| C28 | mainboard | Capacitor | 1 | Not ordered | Buffer NFC reader supply | 10uF 16V X7R | GRM31CR71C106KAC7L | SMD / 贴片 |
| C29 | mainboard | Capacitor | 1 | Not ordered | Decouple USB presence buffer supply | 100nF 25V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C30 | mainboard | Capacitor | 1 | Not ordered | Filter USB supply detection voltage | 1nF C0G | C0805C102J5GACTU | SMD / 贴片 |
| C31 | mainboard | Capacitor | 1 | Not ordered | Decouple ideal diode charge pump | 100nF 25V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C32 | mainboard | Capacitor | 1 | Not ordered | Decouple eFuse input supply | 100nF 25V X7R | C0805C104K3RACTU | SMD / 贴片 |
| C40 | mainboard | Capacitor | 1 | Not ordered | Filter analog microphone signal at MCU ADC | 1nF 50V C0G 5% | C0805C102J5GACTU | SMD / 贴片 |
| D1 | mainboard | LED | 1 | Not ordered | Indicate USB input power | LED_0805_TBD | LTST-C170KGKT | SMD / 贴片 |
| D2 | mainboard | LED | 1 | Not ordered | Indicate 3.3 V logic power | LED_0805_TBD | LTST-C170KGKT | SMD / 贴片 |
| D5 | mainboard | Protection | 1 | Not ordered | Clamp USB input voltage transients | SMF6.0A-T13 | SMF6.0A-T13 | SMD / 贴片 |
| H1 | mainboard | Mount hole | 0 | PCB only | Mount mainboard to enclosure | M3 mechanical proposal |  | PCB feature / 板上结构 |
| H2 | mainboard | Mount hole | 0 | PCB only | Mount mainboard to enclosure | M3 mechanical proposal |  | PCB feature / 板上结构 |
| H3 | mainboard | Mount hole | 0 | PCB only | Mount mainboard to enclosure | M3 mechanical proposal |  | PCB feature / 板上结构 |
| H4 | mainboard | Mount hole | 0 | PCB only | Mount mainboard to enclosure | M3 mechanical proposal |  | PCB feature / 板上结构 |
| J1 | mainboard | Connector | 1 | Not ordered | Connect SWD programming and debug probe | SWD 1x5 (custom) | 61300511121 | THT / 通孔 |
| J2 | mainboard | Connector | 1 | Not ordered | Connect computer USB data and power | USB4085-GF-A | USB4085-GF-A | THT / 通孔 |
| J3 | mainboard | Connector | 1 | Not ordered | Connect motor 1 driver power and controls | EXT_MOTOR1 1x6 [MPN TBC] | 61300611121 | THT / 通孔 |
| J4 | mainboard | Connector | 1 | Not ordered | Connect motor 2 driver power and controls | EXT_MOTOR2 1x6 [MPN TBC] | 61300611121 | THT / 通孔 |
| J5 | mainboard | Connector | 1 | Not ordered | Connect motor 3 driver power and controls | EXT_MOTOR3 1x6 [MPN TBC] | 61300611121 | THT / 通孔 |
| J6 | mainboard | Connector | 1 | Not ordered | Connect NFC reader 1 | NFC1 1x8 [TBC] | 61300811121 | THT / 通孔 |
| J7 | mainboard | Connector | 1 | Not ordered | Connect NFC reader 2 | NFC2 1x8 [TBC] | 61300811121 | THT / 通孔 |
| J8 | mainboard | Connector | 1 | Not ordered | Connect NFC reader 3 | NFC3 1x8 [TBC] | 61300811121 | THT / 通孔 |
| J13 | mainboard | Connector | 1 | Not ordered | Connect interchangeable voice daughterboard power and signals | FH12-30S-0.5SH(55) | FH12-30S-0.5SH(55) | SMD / 贴片 |
| Q1 | mainboard | MOSFET | 1 | Not ordered | Block reverse current toward USB input | AO3404A | AO3404A | SMD / 贴片 |
| R1 | mainboard | Resistor | 1 | Not ordered | Pull up MCU reset signal | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R2 | mainboard | Resistor | 1 | Not ordered | Pull down MCU boot mode selection | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R3 | mainboard | Resistor | 1 | Not ordered | Pull down motor 1 IN1 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R4 | mainboard | Resistor | 1 | Not ordered | Pull down motor 1 IN2 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R5 | mainboard | Resistor | 1 | Not ordered | Pull down motor 1 IN3 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R6 | mainboard | Resistor | 1 | Not ordered | Pull down motor 1 IN4 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R7 | mainboard | Resistor | 1 | Not ordered | Pull down motor 2 IN1 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R8 | mainboard | Resistor | 1 | Not ordered | Pull down motor 2 IN2 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R9 | mainboard | Resistor | 1 | Not ordered | Pull down motor 2 IN3 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R10 | mainboard | Resistor | 1 | Not ordered | Pull down motor 2 IN4 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R11 | mainboard | Resistor | 1 | Not ordered | Pull down motor 3 IN1 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R12 | mainboard | Resistor | 1 | Not ordered | Pull down motor 3 IN2 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R13 | mainboard | Resistor | 1 | Not ordered | Pull down motor 3 IN3 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R14 | mainboard | Resistor | 1 | Not ordered | Pull down motor 3 IN4 control | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R15 | mainboard | Resistor | 1 | Not ordered | Pull up NFC 1 chip select | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R16 | mainboard | Resistor | 1 | Not ordered | Pull up NFC 2 chip select | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R17 | mainboard | Resistor | 1 | Not ordered | Pull up NFC 3 chip select | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R21 | mainboard | Resistor | 1 | Not ordered | Limit Hall 1 input transient current | 220 | RC0805FR-07220RL | SMD / 贴片 |
| R22 | mainboard | Resistor | 1 | Not ordered | Limit Hall 2 input transient current | 220 | RC0805FR-07220RL | SMD / 贴片 |
| R23 | mainboard | Resistor | 1 | Not ordered | Limit Hall 3 input transient current | 220 | RC0805FR-07220RL | SMD / 贴片 |
| R24 | mainboard | Resistor | 1 | Not ordered | Pull down NFC 1 reset signal | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R25 | mainboard | Resistor | 1 | Not ordered | Pull down NFC 2 reset signal | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R26 | mainboard | Resistor | 1 | Not ordered | Pull down NFC 3 reset signal | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R27 | mainboard | Resistor | 1 | Not ordered | Pull down NFC 1 MISO input | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R28 | mainboard | Resistor | 1 | Not ordered | Pull down NFC 2 MISO input | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R29 | mainboard | Resistor | 1 | Not ordered | Pull down NFC 3 MISO input | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R30 | mainboard | Resistor | 1 | Not ordered | Limit USB power LED current | 1k | RC0805FR-071KL | SMD / 贴片 |
| R31 | mainboard | Resistor | 1 | Not ordered | Limit logic power LED current | 1k | RC0805FR-071KL | SMD / 贴片 |
| R35 | mainboard | Resistor | 1 | Not ordered | Set eFuse undervoltage threshold, upper divider | 249k 1% | RC0805FR-07249KL | SMD / 贴片 |
| R36 | mainboard | Resistor | 1 | Not ordered | Set eFuse undervoltage threshold, lower divider | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R37 | mainboard | Resistor | 1 | Not ordered | Set eFuse overvoltage threshold, upper divider | 374k 1% | RC0805FR-07374KL | SMD / 贴片 |
| R38 | mainboard | Resistor | 1 | Not ordered | Set eFuse overvoltage threshold, lower divider | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R39 | mainboard | Resistor | 1 | Not ordered | Set eFuse input current limit | 464R 1% | RC0805FR-07464RL | SMD / 贴片 |
| R40 | mainboard | Resistor | 1 | Not ordered | Pull up shared power fault signal | 10k | RC0805FR-0710KL | SMD / 贴片 |
| R41 | mainboard | Resistor | 1 | Not ordered | Pull down motor power enable | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R42 | mainboard | Resistor | 1 | Not ordered | Set motor branch current limit | 26.1k 1% | RC0805FR-0726K1L | SMD / 贴片 |
| R43 | mainboard | Resistor | 1 | Not ordered | Pull down NFC power enable | 100k | RC0805FR-07100KL | SMD / 贴片 |
| R44 | mainboard | Resistor | 1 | Not ordered | Limit NFC rail discharge current | 100R | RC0805FR-07100RL | SMD / 贴片 |
| R45 | mainboard | Resistor | 1 | Not ordered | Scale USB detection voltage, upper divider | 47k 1% | RC0805FR-0747KL | SMD / 贴片 |
| R46 | mainboard | Resistor | 1 | Not ordered | Scale USB detection voltage, lower divider | 150k 1% | RC0805FR-07150KL | SMD / 贴片 |
| R49 | mainboard | Resistor | 1 | Not ordered | Damp I2S word-select clock edges | 33 1% | RC0805FR-0733RL | SMD / 贴片 |
| R50 | mainboard | Resistor | 1 | Not ordered | Damp I2S bit-clock edges | 33 1% | RC0805FR-0733RL | SMD / 贴片 |
| R51 | mainboard | Resistor | 1 | Not ordered | Limit and filter MCU audio ADC input | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R52 | mainboard | Resistor | 1 | Not ordered | Pull up I/O expander interrupt signal | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R53 | mainboard | Resistor | 1 | Not ordered | Pull up daughterboard presence detection | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R54 | mainboard | Resistor | 1 | Not ordered | Keep audio power disabled during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R55 | mainboard | Resistor | 1 | Not ordered | Keep recording LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R56 | mainboard | Resistor | 1 | Not ordered | Pull up daughterboard I2C clock | 4.7k 1% | RC0805FR-074K7L | SMD / 贴片 |
| R57 | mainboard | Resistor | 1 | Not ordered | Pull up daughterboard I2C data | 4.7k 1% | RC0805FR-074K7L | SMD / 贴片 |
| R58 | mainboard | Resistor | 1 | Not ordered | Bias Hall 1 input when daughterboard disconnected | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R59 | mainboard | Resistor | 1 | Not ordered | Bias Hall 2 input when daughterboard disconnected | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R60 | mainboard | Resistor | 1 | Not ordered | Bias Hall 3 input when daughterboard disconnected | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| TP1 | mainboard | Test pad | 0 | PCB only | Probe raw USB input voltage | VBUS_RAW |  | SMD / 贴片 |
| TP2 | mainboard | Test pad | 0 | PCB only | Connect ground reference for measurements | GND |  | SMD / 贴片 |
| TP3 | mainboard | Test pad | 0 | PCB only | Probe 3.3 V logic supply | 3V3_LOGIC |  | SMD / 贴片 |
| TP4 | mainboard | Test pad | 0 | PCB only | Connect ground reference for measurements | GND |  | SMD / 贴片 |
| TP5 | mainboard | Test pad | 0 | PCB only | Probe switched motor supply | 5V_MOTOR |  | SMD / 贴片 |
| TP6 | mainboard | Test pad | 0 | PCB only | Probe MCU reset signal | NRST |  | SMD / 贴片 |
| U1 | mainboard | IC | 1 | Not ordered | Control dock peripherals and stream microphone audio over USB | STM32G431RBT6 | STM32G431RBT6 | SMD / 贴片 |
| U4 | mainboard | IC | 1 | Not ordered | Isolate unselected NFC reader MISO outputs | SN74LVC125AD | SN74LVC125AD | SMD / 贴片 |
| U5 | mainboard | IC | 1 | Not ordered | Protect input against overcurrent and voltage faults | TPS259630DDAR | TPS259630DDAR | SMD / 贴片 |
| U6 | mainboard | IC | 1 | Not ordered | Regulate protected 5 V to 3.3 V | LDL1117S33R | LDL1117S33R | SMD / 贴片 |
| U7 | mainboard | IC | 1 | Not ordered | Switch and current-limit motor power | TPS2553DBVR-1 | TPS2553DBVR-1 | SMD / 贴片 |
| U8 | mainboard | IC | 1 | Not ordered | Switch NFC reader power | TPS22918DBVT | TPS22918DBVT | SMD / 贴片 |
| U9 | mainboard | IC | 1 | Not ordered | Protect USB data lines against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U10 | mainboard | IC | 1 | Not ordered | Protect USB configuration lines against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U13 | mainboard | IC | 1 | Not ordered | Convert USB supply sense into digital presence | SN74LVC1G17DBVT | SN74LVC1G17DBVT | SMD / 贴片 |
| U14 | mainboard | IC | 1 | Not ordered | Control reverse-current blocking MOSFET | LM74700QDBVTQ1 | LM74700QDBVTQ1 | SMD / 贴片 |
| C1 | voice-a | Capacitor | 1 | Not ordered | Debounce slot 1 selector input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C2 | voice-a | Capacitor | 1 | Not ordered | Debounce slot 2 selector input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C3 | voice-a | Capacitor | 1 | Not ordered | Debounce slot 3 selector input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C4 | voice-a | Capacitor | 1 | Not ordered | Debounce recording button input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C5 | voice-a | Capacitor | 1 | Not ordered | Decouple button Schmitt trigger supply | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| C6 | voice-a | Capacitor | 1 | Not ordered | Decouple I/O expander supply | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| C7 | voice-a | Capacitor | 1 | Not ordered | Buffer I/O expander supply | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C8 | voice-a | Capacitor | 1 | Not ordered | Decouple audio LDO input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C9 | voice-a | Capacitor | 1 | Not ordered | Stabilize audio LDO output | 2.2uF X7R | GRM21BR71C225KA12L | SMD / 贴片 |
| C10 | voice-a | Capacitor | 1 | Not ordered | Suppress audio supply noise | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| D1 | voice-a | LED | 1 | Not ordered | Indicate slot 1 selection | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D2 | voice-a | LED | 1 | Not ordered | Indicate slot 2 selection | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D3 | voice-a | LED | 1 | Not ordered | Indicate slot 3 selection | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D4 | voice-a | LED | 1 | Not ordered | Indicate recording | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D5 | voice-a | LED | 1 | Not ordered | Indicate power qualification | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D6 | voice-a | LED | 1 | Not ordered | Indicate heartbeat | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D7 | voice-a | LED | 1 | Not ordered | Indicate VALID status | GREEN | LTST-C170KGKT | SMD / 贴片 |
| H1 | voice-a | Mount hole | 0 | PCB only | Mount voice daughterboard to enclosure | M2.5 NPTH |  | PCB feature / 板上结构 |
| H2 | voice-a | Mount hole | 0 | PCB only | Mount voice daughterboard to enclosure | M2.5 NPTH |  | PCB feature / 板上结构 |
| H3 | voice-a | Mount hole | 0 | PCB only | Mount voice daughterboard to enclosure | M2.5 NPTH |  | PCB feature / 板上结构 |
| H4 | voice-a | Mount hole | 0 | PCB only | Mount voice daughterboard to enclosure | M2.5 NPTH |  | PCB feature / 板上结构 |
| J1 | voice-a | Connector | 1 | Not ordered | Connect mainboard power and shared control interface | FH12-30S-0.5SH(55) | FH12-30S-0.5SH(55) | SMD / 贴片 |
| J2 | voice-a | Connector | 1 | Not ordered | Connect remote Hall probe 1 | REMOTE_3P | 61300311121 | THT / 通孔 |
| J3 | voice-a | Connector | 1 | Not ordered | Connect remote Hall probe 2 | REMOTE_3P | 61300311121 | THT / 通孔 |
| J4 | voice-a | Connector | 1 | Not ordered | Connect remote Hall probe 3 | REMOTE_3P | 61300311121 | THT / 通孔 |
| J5 | voice-a | Connector | 1 | Not ordered | Connect external slot 1 latch detector | REMOTE_2P | 61300211121 | THT / 通孔 |
| J6 | voice-a | Connector | 1 | Not ordered | Connect external slot 2 latch detector | REMOTE_2P | 61300211121 | THT / 通孔 |
| J7 | voice-a | Connector | 1 | Not ordered | Connect external slot 3 latch detector | REMOTE_2P | 61300211121 | THT / 通孔 |
| J8 | voice-a | Connector | 0 | DNP | Connect optional external recording button | REMOTE_2P | 61300211121 | THT / 通孔 |
| J9 | voice-a | Connector | 1 | Not ordered | Connect digital microphone carrier | FH12-10S-0.5SH(55) | FH12-10S-0.5SH(55) | SMD / 贴片 |
| R1 | voice-a | Resistor | 1 | Not ordered | Pull up slot 1 selector input | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R2 | voice-a | Resistor | 1 | Not ordered | Limit slot 1 switch capacitor discharge current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R3 | voice-a | Resistor | 1 | Not ordered | Pull up slot 2 selector input | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R4 | voice-a | Resistor | 1 | Not ordered | Limit slot 2 switch capacitor discharge current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R5 | voice-a | Resistor | 1 | Not ordered | Pull up slot 3 selector input | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R6 | voice-a | Resistor | 1 | Not ordered | Limit slot 3 switch capacitor discharge current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R7 | voice-a | Resistor | 1 | Not ordered | Pull up recording button input | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R8 | voice-a | Resistor | 1 | Not ordered | Limit recording switch capacitor discharge current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R9 | voice-a | Resistor | 1 | Not ordered | Limit slot 1 selection LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R10 | voice-a | Resistor | 1 | Not ordered | Limit slot 2 selection LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R11 | voice-a | Resistor | 1 | Not ordered | Limit slot 3 selection LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R12 | voice-a | Resistor | 1 | Not ordered | Limit recording LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R13 | voice-a | Resistor | 1 | Not ordered | Limit power qualification LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R14 | voice-a | Resistor | 1 | Not ordered | Limit heartbeat LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R15 | voice-a | Resistor | 1 | Not ordered | Limit VALID status LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R16 | voice-a | Resistor | 1 | Not ordered | Keep slot 1 selection LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R17 | voice-a | Resistor | 1 | Not ordered | Keep slot 2 selection LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R18 | voice-a | Resistor | 1 | Not ordered | Keep slot 3 selection LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R19 | voice-a | Resistor | 1 | Not ordered | Keep recording LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R20 | voice-a | Resistor | 1 | Not ordered | Keep power qualification LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R21 | voice-a | Resistor | 1 | Not ordered | Keep heartbeat LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R22 | voice-a | Resistor | 1 | Not ordered | Keep VALID status LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R23 | voice-a | Resistor | 1 | Not ordered | Pull board ID bit 0 high for A | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R24 | voice-a | Resistor | 1 | Not ordered | Pull board ID bit 1 low for A | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R25 | voice-a | Resistor | 1 | Not ordered | Pull down unused expander GPIO 0 | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R26 | voice-a | Resistor | 1 | Not ordered | Pull down unused expander GPIO 1 | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R27 | voice-a | Resistor | 1 | Not ordered | Pull down unused expander GPIO 2 | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R28 | voice-a | Resistor | 1 | Not ordered | Pull down unused expander GPIO 3 | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R29 | voice-a | Resistor | 1 | Not ordered | Pull up Hall 1 sensor output | 4.7k 1% | RC0805FR-074K7L | SMD / 贴片 |
| R30 | voice-a | Resistor | 1 | Not ordered | Pull up Hall 2 sensor output | 4.7k 1% | RC0805FR-074K7L | SMD / 贴片 |
| R31 | voice-a | Resistor | 1 | Not ordered | Pull up Hall 3 sensor output | 4.7k 1% | RC0805FR-074K7L | SMD / 贴片 |
| R32 | voice-a | Resistor | 1 | Not ordered | Keep audio power disabled during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| SW4 | voice-a | Switch | 1 | Not ordered | Start or stop shared voice recording | RECORD / STOP | TL1105AF100Q | THT / 通孔 |
| SW5 | voice-a | Switch | 1 | Not ordered | Reset MCU and I/O expander | RESET | TL1105AF100Q | THT / 通孔 |
| TP1 | voice-a | Test pad | 0 | PCB only | Probe audio 3.3 V supply | 3V3_VOICE |  | SMD / 贴片 |
| TP2 | voice-a | Test pad | 0 | PCB only | Probe ground | GND |  | SMD / 贴片 |
| TP3 | voice-a | Test pad | 0 | PCB only | Probe I2S word select | I2S_WS |  | SMD / 贴片 |
| TP4 | voice-a | Test pad | 0 | PCB only | Probe I2S bit clock | I2S_BCLK |  | SMD / 贴片 |
| TP5 | voice-a | Test pad | 0 | PCB only | Probe I2S microphone data | I2S_DATA |  | SMD / 贴片 |
| TP6 | voice-a | Test pad | 0 | PCB only | Probe I2C clock | I2C3_SCL |  | SMD / 贴片 |
| TP7 | voice-a | Test pad | 0 | PCB only | Probe I2C data | I2C3_SDA |  | SMD / 贴片 |
| TP8 | voice-a | Test pad | 0 | PCB only | Probe Hall 1 output | HALL1_RAW |  | SMD / 贴片 |
| TP9 | voice-a | Test pad | 0 | PCB only | Probe Hall 2 output | HALL2_RAW |  | SMD / 贴片 |
| TP10 | voice-a | Test pad | 0 | PCB only | Probe Hall 3 output | HALL3_RAW |  | SMD / 贴片 |
| U1 | voice-a | IC | 1 | Not ordered | Read buttons and board ID; drive status LEDs | TCA9539PWR | TCA9539PWR | SMD / 贴片 |
| U2 | voice-a | IC | 1 | Not ordered | Clean and invert debounced button signals | SN74LVC14ADT | SN74LVC14ADT | SMD / 贴片 |
| U3 | voice-a | IC | 1 | Not ordered | Generate switchable 3.3 V audio supply | TPS7A2433DBVR | TPS7A2433DBVR | SMD / 贴片 |
| U4 | voice-a | IC | 1 | Not ordered | Protect Hall 1 and 2 signals against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U5 | voice-a | IC | 1 | Not ordered | Protect Hall 3 signal against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| C1 | voice-c | Capacitor | 1 | Not ordered | Debounce slot 1 selector input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C2 | voice-c | Capacitor | 1 | Not ordered | Debounce slot 2 selector input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C3 | voice-c | Capacitor | 1 | Not ordered | Debounce slot 3 selector input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C4 | voice-c | Capacitor | 1 | Not ordered | Debounce recording button input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C5 | voice-c | Capacitor | 1 | Not ordered | Decouple button Schmitt trigger supply | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| C6 | voice-c | Capacitor | 1 | Not ordered | Decouple I/O expander supply | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| C7 | voice-c | Capacitor | 1 | Not ordered | Buffer I/O expander supply | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C8 | voice-c | Capacitor | 1 | Not ordered | Decouple audio LDO input | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C9 | voice-c | Capacitor | 1 | Not ordered | Stabilize audio LDO output | 2.2uF X7R | GRM21BR71C225KA12L | SMD / 贴片 |
| C10 | voice-c | Capacitor | 1 | Not ordered | Suppress audio supply noise | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| C11 | voice-c | Capacitor | 1 | Not ordered | Couple microphone audio while blocking DC bias | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| C12 | voice-c | Capacitor | 1 | Not ordered | Set MAX9814 AGC attack and release timing | 470nF X7R | GRM21BR71H474KA88L | SMD / 贴片 |
| C13 | voice-c | Capacitor | 1 | Not ordered | Filter MAX9814 gain-control node | 2.2uF X7R | GRM21BR71C225KA12L | SMD / 贴片 |
| C14 | voice-c | Capacitor | 1 | Not ordered | Bypass MAX9814 internal bias | 470nF X7R | GRM21BR71H474KA88L | SMD / 贴片 |
| C15 | voice-c | Capacitor | 1 | Not ordered | Decouple microphone preamplifier supply | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| C16 | voice-c | Capacitor | 1 | Not ordered | Buffer microphone preamplifier supply | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| C17 | voice-c | Capacitor | 1 | Not ordered | Shape low-pass stage 1 feedback response | 3.9nF 50V C0G 5% | C0805C392J5GACTU | SMD / 贴片 |
| C18 | voice-c | Capacitor | 1 | Not ordered | Shunt high frequencies in low-pass stage 1 | 3.3nF 50V C0G 5% | C0805C332J5GACTU | SMD / 贴片 |
| C19 | voice-c | Capacitor | 1 | Not ordered | Shape low-pass stage 2 feedback response | 6.8nF 50V C0G 5% | C0805C682J5GACTU | SMD / 贴片 |
| C20 | voice-c | Capacitor | 1 | Not ordered | Shunt high frequencies in low-pass stage 2 | 1nF 50V C0G 5% | C0805C102J5GACTU | SMD / 贴片 |
| C21 | voice-c | Capacitor | 1 | Not ordered | Decouple audio filter op-amp supply | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| D1 | voice-c | LED | 1 | Not ordered | Indicate slot 1 selection | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D2 | voice-c | LED | 1 | Not ordered | Indicate slot 2 selection | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D3 | voice-c | LED | 1 | Not ordered | Indicate slot 3 selection | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D4 | voice-c | LED | 1 | Not ordered | Indicate recording | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D5 | voice-c | LED | 1 | Not ordered | Indicate power qualification | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D6 | voice-c | LED | 1 | Not ordered | Indicate heartbeat | GREEN | LTST-C170KGKT | SMD / 贴片 |
| D7 | voice-c | LED | 1 | Not ordered | Indicate VALID status | GREEN | LTST-C170KGKT | SMD / 贴片 |
| H1 | voice-c | Mount hole | 0 | PCB only | Mount voice daughterboard to enclosure | M2.5 NPTH |  | PCB feature / 板上结构 |
| H2 | voice-c | Mount hole | 0 | PCB only | Mount voice daughterboard to enclosure | M2.5 NPTH |  | PCB feature / 板上结构 |
| H3 | voice-c | Mount hole | 0 | PCB only | Mount voice daughterboard to enclosure | M2.5 NPTH |  | PCB feature / 板上结构 |
| H4 | voice-c | Mount hole | 0 | PCB only | Mount voice daughterboard to enclosure | M2.5 NPTH |  | PCB feature / 板上结构 |
| J1 | voice-c | Connector | 1 | Not ordered | Connect mainboard power and shared control interface | FH12-30S-0.5SH(55) | FH12-30S-0.5SH(55) | SMD / 贴片 |
| J2 | voice-c | Connector | 1 | Not ordered | Connect remote Hall probe 1 | REMOTE_3P | 61300311121 | THT / 通孔 |
| J3 | voice-c | Connector | 1 | Not ordered | Connect remote Hall probe 2 | REMOTE_3P | 61300311121 | THT / 通孔 |
| J4 | voice-c | Connector | 1 | Not ordered | Connect remote Hall probe 3 | REMOTE_3P | 61300311121 | THT / 通孔 |
| J5 | voice-c | Connector | 1 | Not ordered | Connect external slot 1 latch detector | REMOTE_2P | 61300211121 | THT / 通孔 |
| J6 | voice-c | Connector | 1 | Not ordered | Connect external slot 2 latch detector | REMOTE_2P | 61300211121 | THT / 通孔 |
| J7 | voice-c | Connector | 1 | Not ordered | Connect external slot 3 latch detector | REMOTE_2P | 61300211121 | THT / 通孔 |
| J8 | voice-c | Connector | 0 | DNP | Connect optional external recording button | REMOTE_2P | 61300211121 | THT / 通孔 |
| J9 | voice-c | Connector | 1 | Not ordered | Connect external analog electret microphone | REMOTE_2P | 61300211121 | THT / 通孔 |
| R1 | voice-c | Resistor | 1 | Not ordered | Pull up slot 1 selector input | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R2 | voice-c | Resistor | 1 | Not ordered | Limit slot 1 switch capacitor discharge current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R3 | voice-c | Resistor | 1 | Not ordered | Pull up slot 2 selector input | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R4 | voice-c | Resistor | 1 | Not ordered | Limit slot 2 switch capacitor discharge current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R5 | voice-c | Resistor | 1 | Not ordered | Pull up slot 3 selector input | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R6 | voice-c | Resistor | 1 | Not ordered | Limit slot 3 switch capacitor discharge current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R7 | voice-c | Resistor | 1 | Not ordered | Pull up recording button input | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R8 | voice-c | Resistor | 1 | Not ordered | Limit recording switch capacitor discharge current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R9 | voice-c | Resistor | 1 | Not ordered | Limit slot 1 selection LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R10 | voice-c | Resistor | 1 | Not ordered | Limit slot 2 selection LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R11 | voice-c | Resistor | 1 | Not ordered | Limit slot 3 selection LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R12 | voice-c | Resistor | 1 | Not ordered | Limit recording LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R13 | voice-c | Resistor | 1 | Not ordered | Limit power qualification LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R14 | voice-c | Resistor | 1 | Not ordered | Limit heartbeat LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R15 | voice-c | Resistor | 1 | Not ordered | Limit VALID status LED current | 1k 1% | RC0805FR-071KL | SMD / 贴片 |
| R16 | voice-c | Resistor | 1 | Not ordered | Keep slot 1 selection LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R17 | voice-c | Resistor | 1 | Not ordered | Keep slot 2 selection LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R18 | voice-c | Resistor | 1 | Not ordered | Keep slot 3 selection LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R19 | voice-c | Resistor | 1 | Not ordered | Keep recording LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R20 | voice-c | Resistor | 1 | Not ordered | Keep power qualification LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R21 | voice-c | Resistor | 1 | Not ordered | Keep heartbeat LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R22 | voice-c | Resistor | 1 | Not ordered | Keep VALID status LED off during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R23 | voice-c | Resistor | 1 | Not ordered | Pull board ID bit 0 low for C | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R24 | voice-c | Resistor | 1 | Not ordered | Pull board ID bit 1 high for C | 10k 1% | RC0805FR-0710KL | SMD / 贴片 |
| R25 | voice-c | Resistor | 1 | Not ordered | Pull down unused expander GPIO 0 | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R26 | voice-c | Resistor | 1 | Not ordered | Pull down unused expander GPIO 1 | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R27 | voice-c | Resistor | 1 | Not ordered | Pull down unused expander GPIO 2 | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R28 | voice-c | Resistor | 1 | Not ordered | Pull down unused expander GPIO 3 | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R29 | voice-c | Resistor | 1 | Not ordered | Pull up Hall 1 sensor output | 4.7k 1% | RC0805FR-074K7L | SMD / 贴片 |
| R30 | voice-c | Resistor | 1 | Not ordered | Pull up Hall 2 sensor output | 4.7k 1% | RC0805FR-074K7L | SMD / 贴片 |
| R31 | voice-c | Resistor | 1 | Not ordered | Pull up Hall 3 sensor output | 4.7k 1% | RC0805FR-074K7L | SMD / 贴片 |
| R32 | voice-c | Resistor | 1 | Not ordered | Keep audio power disabled during reset | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R33 | voice-c | Resistor | 1 | Not ordered | Supply bias current to electret microphone | 2.2k 1% | RC0805FR-072K2L | SMD / 贴片 |
| R34 | voice-c | Resistor | 1 | Not ordered | Set AGC threshold, upper divider | 150k 1% | RC0805FR-07150KL | SMD / 贴片 |
| R35 | voice-c | Resistor | 1 | Not ordered | Set AGC threshold, lower divider | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |
| R36 | voice-c | Resistor | 0 | DNP | Optional AGC disable bridge; remove R34 and R35 first | 0R | RC0805JR-070RL | SMD / 贴片 |
| R37 | voice-c | Resistor | 1 | Not ordered | Set low-pass stage 1 input time constant | 6.49k 1% | RC0805FR-076K49L | SMD / 贴片 |
| R38 | voice-c | Resistor | 1 | Not ordered | Set low-pass stage 1 second time constant | 6.49k 1% | RC0805FR-076K49L | SMD / 贴片 |
| R39 | voice-c | Resistor | 1 | Not ordered | Set low-pass stage 2 input time constant | 9.09k 1% | RC0805FR-079K09L | SMD / 贴片 |
| R40 | voice-c | Resistor | 1 | Not ordered | Set low-pass stage 2 second time constant | 9.09k 1% | RC0805FR-079K09L | SMD / 贴片 |
| R41 | voice-c | Resistor | 1 | Not ordered | Isolate audio op-amp output from cable capacitance | 100 1% | RC0805FR-07100RL | SMD / 贴片 |
| SW4 | voice-c | Switch | 1 | Not ordered | Start or stop shared voice recording | RECORD / STOP | TL1105AF100Q | THT / 通孔 |
| SW5 | voice-c | Switch | 1 | Not ordered | Reset MCU and I/O expander | RESET | TL1105AF100Q | THT / 通孔 |
| TP1 | voice-c | Test pad | 0 | PCB only | Probe audio 3.3 V supply | 3V3_VOICE |  | SMD / 贴片 |
| TP2 | voice-c | Test pad | 0 | PCB only | Probe ground | GND |  | SMD / 贴片 |
| TP3 | voice-c | Test pad | 0 | PCB only | Probe biased microphone signal | MIC_BIASED |  | SMD / 贴片 |
| TP4 | voice-c | Test pad | 0 | PCB only | Probe microphone preamplifier output | PREAMP_OUT |  | SMD / 贴片 |
| TP5 | voice-c | Test pad | 0 | PCB only | Probe low-pass stage 1 output | LP1_OUT |  | SMD / 贴片 |
| TP6 | voice-c | Test pad | 0 | PCB only | Probe low-pass stage 2 output | LP2_OUT |  | SMD / 贴片 |
| TP7 | voice-c | Test pad | 0 | PCB only | Probe ADC audio signal | ADC_AUDIO |  | SMD / 贴片 |
| TP8 | voice-c | Test pad | 0 | PCB only | Probe I2C clock | I2C3_SCL |  | SMD / 贴片 |
| TP9 | voice-c | Test pad | 0 | PCB only | Probe I2C data | I2C3_SDA |  | SMD / 贴片 |
| TP10 | voice-c | Test pad | 0 | PCB only | Probe Hall 1 output | HALL1_RAW |  | SMD / 贴片 |
| TP11 | voice-c | Test pad | 0 | PCB only | Probe Hall 2 output | HALL2_RAW |  | SMD / 贴片 |
| TP12 | voice-c | Test pad | 0 | PCB only | Probe Hall 3 output | HALL3_RAW |  | SMD / 贴片 |
| U1 | voice-c | IC | 1 | Not ordered | Read buttons and board ID; drive status LEDs | TCA9539PWR | TCA9539PWR | SMD / 贴片 |
| U2 | voice-c | IC | 1 | Not ordered | Clean and invert debounced button signals | SN74LVC14ADT | SN74LVC14ADT | SMD / 贴片 |
| U3 | voice-c | IC | 1 | Not ordered | Generate switchable 3.3 V audio supply | TPS7A2433DBVR | TPS7A2433DBVR | SMD / 贴片 |
| U4 | voice-c | IC | 1 | Not ordered | Protect Hall 1 and 2 signals against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U5 | voice-c | IC | 1 | Not ordered | Protect Hall 3 signal against ESD | TPD2E2U06DRLR | TPD2E2U06DRLR | SMD / 贴片 |
| U6 | voice-c | IC | 1 | Not ordered | Amplify microphone audio with automatic gain control | MAX9814ETD+T | MAX9814ETD+T | SMD / 贴片 |
| U7 | voice-c | IC | 1 | Not ordered | Implement two active audio low-pass filter stages | TLV9062IDR | TLV9062IDR | SMD / 贴片 |
| C1 | mic-a | Capacitor | 1 | Not ordered | Decouple digital microphone supply | 100nF X7R | C0805C104K5RAC7210 | SMD / 贴片 |
| C2 | mic-a | Capacitor | 1 | Not ordered | Buffer digital microphone supply | 1uF X7R | GRM219R71E105KA88D | SMD / 贴片 |
| J1 | mic-a | Connector | 1 | Not ordered | Connect microphone power and I2S to daughterboard A | FH12-10S-0.5SH(55) | FH12-10S-0.5SH(55) | SMD / 贴片 |
| MIC1 | mic-a | Microphone | 1 | Not ordered | Capture voice as digital I2S audio | DMM-4026-B-I2S-R | DMM-4026-B-I2S-R | SMD / 贴片 |
| R1 | mic-a | Resistor | 1 | Not ordered | Damp microphone data edges before FFC cable | 33 1% | RC0805FR-0733RL | SMD / 贴片 |
| R2 | mic-a | Resistor | 1 | Not ordered | Pull down microphone data during high-impedance intervals | 100k 1% | RC0805FR-07100KL | SMD / 贴片 |

## External parts, harnesses and historical non-fitted items

| Type / 类型 | MPN | Amount | Status / 状态 | Usage / 用途 |
|---|---|---:|---|---|
| Motor + driver | 28BYJ-48 + ULN2003AN module | 3 | Reuse planned | Drive mechanical display rotation |
| NFC reader | B07VLDSYRW | 3 | Reuse planned | Read slot tag identities |
| Magnets | 9098 | 3 | Reuse planned | Trigger Hall sensors at motor home positions |
| Development board | NUCLEO-G431KB | 0 | Reuse planned | Prototype firmware separately from custom mainboard |
| Motor harness |  | 3 | Select part | Connect mainboard to external motor drivers |
| NFC harness |  | 3 | Select part | Connect mainboard to NFC readers |
| Hall harness |  | 3 | Select part | Connect controller board to remote Hall probes |
| 30-way FFC | 0150200323 | 1 | Not ordered | Connect mainboard and interchangeable voice daughterboard |
| 10-way FFC | 0150200095 | 1 | Not ordered | Connect daughterboard A to digital microphone carrier |
| Analog microphone | AOM-5024L-HD-R | 1 | Not ordered | Capture voice for analog preamplifier |
| Latch detector | FB15ANEP4 | 3 | Not ordered | Sense enclosure slot selector latch position |
| Hall probe assembly |  | 3 | Reuse planned | Detect motor home positions using magnets |

## Details and procurement evidence

348739: 10 MPNs / 13 pieces, purchased 2026-10-20, receipt pending as observed 2026-10-21. Earlier six categories were reported received 2026-10-06; counts remain unknown. 学校件全部未领：在学校找，可询问其他实验室。Candidate substitutions remain unapproved. P2 stock is not automatically credited from P1.

Later Excel columns retain full footprints, positions, notes and sources. Procurement records purchase quantities once per MPN.

| Board:ref / 板名:位号 | Details / 说明 |
|---|---|
| mainboard:C12 | Do not fit; quantity zero / 不装，数量为零。 |
| mainboard:C13 | Do not fit; quantity zero / 不装，数量为零。 |
| mainboard:C14 | Do not fit; quantity zero / 不装，数量为零。 |
| mainboard:C23 | 1 uF capacitor, NOT panel LED / 1 µF 电容，非面板 LED；selected part rated 25 V. |
| mainboard:C24 | Polarized SMD can, 8 mm diameter; not radial THT / 有极性贴片铝电解。 |
| mainboard:D1 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| mainboard:D2 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| mainboard:J3 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| mainboard:J4 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| mainboard:J5 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| mainboard:J6 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| mainboard:J7 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| mainboard:J8 | Frozen CAD placeholder; use selected MPN / 历史 CAD 待定文字，按本表型号装配。 |
| mainboard:U5 | SMD PowerPAD; through holes are thermal vias / 通孔为散热孔。 |
| voice-a:J8 | Do not fit; quantity zero / 不装，数量为零。 |
| voice-c:J8 | Do not fit; quantity zero / 不装，数量为零。 |
| voice-c:R36 | Do not fit; quantity zero / 不装，数量为零。 |

| External / 板外件 | Details / 说明 |
|---|---|
| Motor + driver | ELEGOO 28BYJ-48 5 V + external driver, five-set kit; Offboard / 板外; User confirms five purchased motor/driver pairs; system uses three. Prior price $15/kit; total physical received count not recorded. Receipt update: user reported arrival on 2026-10-06; quantities follow order records, no fresh stock count. Earlier zero receipt fields are historical. |
| NFC reader | HiLetgo RC522 kit, one three-reader pack; Offboard / 板外; Screenshot: one 3-pack purchased for $9.99, received packs 0. Included S50 cards/key rings are not proof of NTAG215 purchase. Do not reorder readers. Receipt update: user reported arrival on 2026-10-06; quantities follow order records, no fresh stock count. Earlier zero receipt fields are historical. |
| Magnets | Radial Magnets 9098, 3 mm diameter x 2.5 mm, diametric; Offboard / 板外; 469-9098-ND. Paid $3.32/10, rounded unit $0.33. Replaces old 3x1.5 mm placeholder. Diametric magnet: present the south-pole side to the Hall marked face; do not assume flat-face poles. Receipt update: user reported arrival on 2026-10-06; quantities follow order records, no fresh stock count. Earlier zero receipt fields are historical. |
| Development board | NUCLEO-G431KB development board (not mainboard BOM); Offboard / 板外; 497-19489-ND. One purchased at $20.13, received 0. Nucleo-32 / STM32G431KB, not NUCLEO-G431RB. Separate development equipment; no automatic pin/peripheral or debugger equivalence claim. Receipt update: user reported arrival on 2026-10-06; quantities follow order records, no fresh stock count. Earlier zero receipt fields are historical. |
| Motor harness | Motor harness; Offboard / 板外; Each board 1x6 splits into module 1x4 IN1–IN4 plus 5V/GND. Need rated wire/contacts and polarity check; not a five-wire motor connector. Length depends on mechanics. |
| NFC harness | NFC harness; Offboard / 板外; Eight wires per reader; cross-wire by docs/interfaces.md labels, not numerical pin-to-pin. Reader kit connector inclusion and usable harness length need inspection. |
| Hall harness | Hall harness; Offboard / 板外; Three wires per probe, 1=3V3, 2=GND, 3=OUT at mainboard and probe. Both board headers already counted in C22; cable/socket terminals are not those headers. |
| 30-way FFC | Shared 127 mm / 30-way FFC; power-off A/C swap; Offboard; selected |
| 10-way FFC | 30 mm / 10-way FFC for A microphone carrier; Offboard; selected |
| Analog microphone | C offboard microphone; shielded lead <=100 mm; Offboard; selected |
| Latch detector | Recommended external gold-contact detectors, shared between A/C; printed latch/mechanical review pending; Offboard; mechanical_review_pending |
| Hall probe assembly | Three existing Hall probe assemblies / 三块既有 Hall 探头; voice-a / voice-c Hall headers; See v0.1.0 probe1/probe2/probe3 BOM; sensor receipt does not establish a populated probe. / 见旧版探头清单；传感器到货不等于探头已装配。 |

[Audit / 核对记录](../reference-audit/README.md) · [Original order / 原始订单](../../archive/legacy-bom/order-348739.json)
