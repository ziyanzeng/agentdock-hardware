# Electrical interface contract — v0.1.0 LDO

[中文](zh/interfaces.md) · [Release](../releases/v0.1.0/README.md) · [Readable schematic](../pcb/agentslot_g431_readability_improvement.kicad_sch)

STM32G431RBT6, LQFP64; 60 × 100 mm, four layers. This contract reflects the promoted source and independent physical pin intent. All `_RESERVED` names below are retained identifiers, not claims that a circuit is omitted. Exact generic header/LED MPNs, harness orientation and physical tests remain open.

## Power, startup and debug

The selected path is USB `VBUS_RAW` → LM74700/Q1 reverse blocking (`VBUS_IDEAL`) → TPS259630 eFuse (`5V_PROTECTED`). LDL1117S33R supplies `3V3_LOGIC`; TPS2553 supplies `5V_MOTOR`; TPS22918 switches `3V3_NFC_RESERVED`. TVS/ESD, bulk/soft-start support and VBUS-present conditioning are included. PA15/pin51 is now `VBUS_PRESENT`, not NC. PB5 enables motors, PB9 enables NFC, and PB7 receives `POWER_FAULT_RESERVED`. Keep loads off until supply qualification; see the selected [power engineering](../archive/proposals/power-options/engineering.md) and [status](../STATUS.md). LDO review assumes at most 0.2 A sustained pending thermal validation; actual Mac current permission is unmeasured.

VDD16/32/48/64, VBAT1, VDDA29 and VREF+28 use `3V3_LOGIC`. Ground is common at VSS15/31/47/63 and VSSA27. Keep VREFBUF disabled for this connection. C1–C10 provide the drawn local decoupling. The clock plan uses HSI16/PLL and HSI48/CRS for USB; PF0/PF1 are intentionally unused. Firmware clock and startup behavior are not tested by this design release.

J1 is a custom 1×5 SWD header: VTref, SWDIO, SWCLK, GND, NRST. It is not a standard Cortex ribbon pinout; VTref does not authorize debugger power backfeed. R1/C11/SW1 form reset support. R2 pulls BOOT0 low; option bytes must match intended boot/reset behavior.

## USB-C

J2 A6/B6 → `USB_D_P` → PA12/pin46; A7/B7 → `USB_D_N` → PA11/pin45. Data ESD is U9. The rerouted main paths have **0.041421 mm planar skew**, one via each and no serpentine; actual stackup/impedance and enumeration remain validation items. [Routing evidence](../archive/proposals/power-options/option-b-ldo/review/usb-layout-improvement/README.md)

A5/CC1 goes to PB6/UCPD_CC1 (59) and PA9/DBCC1 (43); B5/CC2 goes to PB4/UCPD_CC2 (57) and PA10/DBCC2 (44). They are separate nets, protected by U10, and use the MCU's sink/dead-battery Rd scheme rather than floating inputs. Do not parallel external 5.1 kΩ resistors with active internal Rd. Firmware must preserve Rd during handover, avoid driving PA9/PA10 as GPIO, and release PB4 from full JTAG while retaining SWD. A4/A9/B4/B9 feed VBUS_RAW; ground contacts and shield join GND; SBU1/2 are NC.

## Motor channels

J3–J5 each carry four phase GPIOs, switched 5 V and ground to an **external ULN2003 module**. R3–R14 are 100 kΩ phase pull-downs. These are IN1–IN4, not STEP/DIR; clear phases before enabling supply. Check the received module's power polarity, 3.3 V input response and motor phase order. Its printed 5–12 V range does not permit feeding a 5 V motor with 12 V.

## NFC readers

J6–J8 connect external HiLetgo readers. The mainboard order below differs from the module's printed order: use a cross-wired, labeled harness, not an assumed straight cable. SPI1 is PA5/PA6/PA7, initially 1 MHz. U4 SN74LVC125AD gates each reader's raw MISO with its active-low CS; raw outputs are not directly joined. U4 is powered by the switched NFC rail. Verify power-off behavior and operate only one RF field at a time.

J6/J7/J8 pin7 is independently driven by PB10/PB11/PB12. R24–R26 remain **100 kΩ weak pull-downs**, not ground shorts. Firmware uses push-pull LOW to reset and HIGH for normal operation; a module pull-up may defeat passive default LOW. Before fabrication, confirm the purchased board's bias, active reset and power cycling. [Detailed reset decision and primary sources](../archive/proposals/power-options/option-b-ldo/review/usb-layout-improvement/nfc-reset-decision.md)

## Remote Hall probes

J9–J11 provide 3.3 V, GND and OUT to three remote Hall probes. Each probe contains DRV5023AJELPGMQ1, 100 nF local bypass and a header. Mainboard R18–R20 pull the open-drain signals up with 4.7 kΩ; R21–R23 are 220 Ω series resistors into PA0/PA1/PA2. C12–C14 are optional 1 nF filters, **DNP** by default. ESD protection is on the mainboard. One magnet marks the home position; startup homing followed by calibrated step counting is accepted, not absolute arbitrary-page sensing while stationary. [Probe and recovery plan](remote-sensors.md)

## Mainboard connector map

| Mainboard header | Nets in pad-number order |
|---|---|
| J1 | 1=`3V3_LOGIC`; 2=`SWDIO`; 3=`SWCLK`; 4=`GND`; 5=`NRST` |
| J3 | 1=`M1_IN1`; 2=`M1_IN2`; 3=`M1_IN3`; 4=`M1_IN4`; 5=`5V_MOTOR`; 6=`GND` |
| J4 | 1=`M2_IN1`; 2=`M2_IN2`; 3=`M2_IN3`; 4=`M2_IN4`; 5=`5V_MOTOR`; 6=`GND` |
| J5 | 1=`M3_IN1`; 2=`M3_IN2`; 3=`M3_IN3`; 4=`M3_IN4`; 5=`5V_MOTOR`; 6=`GND` |
| J6 | 1=`3V3_NFC_RESERVED`; 2=`GND`; 3=`SPI1_SCK`; 4=`SPI1_MOSI`; 5=`NFC1_MISO_RAW`; 6=`NFC1_CS_N`; 7=`NFC1_RST_N`; 8=`NFC1_IRQ_N` |
| J7 | 1=`3V3_NFC_RESERVED`; 2=`GND`; 3=`SPI1_SCK`; 4=`SPI1_MOSI`; 5=`NFC2_MISO_RAW`; 6=`NFC2_CS_N`; 7=`NFC2_RST_N`; 8=`NFC2_IRQ_N` |
| J8 | 1=`3V3_NFC_RESERVED`; 2=`GND`; 3=`SPI1_SCK`; 4=`SPI1_MOSI`; 5=`NFC3_MISO_RAW`; 6=`NFC3_CS_N`; 7=`NFC3_RST_N`; 8=`NFC3_IRQ_N` |
| J9 | 1=`3V3_LOGIC`; 2=`GND`; 3=`HALL1_RAW` |
| J10 | 1=`3V3_LOGIC`; 2=`GND`; 3=`HALL2_RAW` |
| J11 | 1=`3V3_LOGIC`; 2=`GND`; 3=`HALL3_RAW` |
| J12 | 1=`VALID_LED_A`; 2=`GND` |

TP1=VBUS_RAW, TP2=GND, TP3=3V3_LOGIC, TP4=GND, TP5=5V_MOTOR, TP6=NRST. All six are 4 × 4 mm square copper pads.

## Complete MCU pin map

| Pin | Function | Net | Other endpoints |
|---|---|---|---|
| 1 | VBAT | `3V3_LOGIC` | Common supply/ground; see schematic |
| 2 | PC13 | `NC` | No connect |
| 3 | PC14 | `NC` | No connect |
| 4 | PC15 | `NC` | No connect |
| 5 | PF0 | `NC` | No connect |
| 6 | PF1 | `NC` | No connect |
| 7 | PG10 | `NRST` | C11.1, J1.5, R1.2, SW1.1, TP6.1 |
| 8 | PC0 | `M1_IN1` | J3.1, R3.1 |
| 9 | PC1 | `M1_IN2` | J3.2, R4.1 |
| 10 | PC2 | `M1_IN3` | J3.3, R5.1 |
| 11 | PC3 | `M1_IN4` | J3.4, R6.1 |
| 12 | PA0 | `HALL1_RESERVED` | C12.1, R21.2 |
| 13 | PA1 | `HALL2_RESERVED` | C13.1, R22.2 |
| 14 | PA2 | `HALL3_RESERVED` | C14.1, R23.2 |
| 15 | VSS | `GND` | Common supply/ground; see schematic |
| 16 | VDD | `3V3_LOGIC` | Common supply/ground; see schematic |
| 17 | PA3 | `VALID_LED_RESERVED` | R34.1 |
| 18 | PA4 | `QUAL_LED_RESERVED` | R32.1 |
| 19 | PA5 | `SPI1_SCK` | J6.3, J7.3, J8.3 |
| 20 | PA6 | `SPI1_MISO` | U4.3, U4.6, U4.8 |
| 21 | PA7 | `SPI1_MOSI` | J6.4, J7.4, J8.4 |
| 22 | PC4 | `M2_IN1` | J4.1, R7.1 |
| 23 | PC5 | `M2_IN2` | J4.2, R8.1 |
| 24 | PB0 | `NFC1_CS_N` | J6.6, R15.2, U4.1 |
| 25 | PB1 | `NFC2_CS_N` | J7.6, R16.2, U4.4 |
| 26 | PB2 | `NFC3_CS_N` | J8.6, R17.2, U4.10 |
| 27 | VSSA | `GND` | Common supply/ground; see schematic |
| 28 | VREF+ | `3V3_LOGIC` | Common supply/ground; see schematic |
| 29 | VDDA | `3V3_LOGIC` | Common supply/ground; see schematic |
| 30 | PB10 | `NFC1_RST_N` | J6.7, R24.1 |
| 31 | VSS | `GND` | Common supply/ground; see schematic |
| 32 | VDD | `3V3_LOGIC` | Common supply/ground; see schematic |
| 33 | PB11 | `NFC2_RST_N` | J7.7, R25.1 |
| 34 | PB12 | `NFC3_RST_N` | J8.7, R26.1 |
| 35 | PB13 | `NFC1_IRQ_N` | J6.8 |
| 36 | PB14 | `NFC2_IRQ_N` | J7.8 |
| 37 | PB15 | `NFC3_IRQ_N` | J8.8 |
| 38 | PC6 | `M2_IN3` | J4.3, R9.1 |
| 39 | PC7 | `M2_IN4` | J4.4, R10.1 |
| 40 | PC8 | `M3_IN1` | J5.1, R11.1 |
| 41 | PC9 | `M3_IN2` | J5.2, R12.1 |
| 42 | PA8 | `HEARTBEAT_RESERVED` | R33.1 |
| 43 | PA9 | `USB_CC1` | J2.A5, U10.3 |
| 44 | PA10 | `USB_CC2` | J2.B5, U10.5 |
| 45 | PA11 | `USB_D_N` | J2.A7, J2.B7, U9.5 |
| 46 | PA12 | `USB_D_P` | J2.A6, J2.B6, U9.3 |
| 47 | VSS | `GND` | Common supply/ground; see schematic |
| 48 | VDD | `3V3_LOGIC` | Common supply/ground; see schematic |
| 49 | PA13 | `SWDIO` | J1.2 |
| 50 | PA14 | `SWCLK` | J1.3 |
| 51 | PA15 | `VBUS_PRESENT` | U13.4 |
| 52 | PC10 | `M3_IN3` | J5.3, R13.1 |
| 53 | PC11 | `M3_IN4` | J5.4, R14.1 |
| 54 | PC12 | `NC` | No connect |
| 55 | PD2 | `NC` | No connect |
| 56 | PB3 | `NC` | No connect |
| 57 | PB4 | `USB_CC2` | J2.B5, U10.5 |
| 58 | PB5 | `MOTOR_EN_RESERVED` | R41.1, U7.3 |
| 59 | PB6 | `USB_CC1` | J2.A5, U10.3 |
| 60 | PB7 | `POWER_FAULT_RESERVED` | R40.2, U5.6, U7.4 |
| 61 | PB8 | `BOOT0` | R2.1 |
| 62 | PB9 | `NFC_EN_RESERVED` | R43.1, U8.3 |
| 63 | VSS | `GND` | Common supply/ground; see schematic |
| 64 | VDD | `3V3_LOGIC` | Common supply/ground; see schematic |

## Remaining validation

Review exact mating parts and current ratings, source-current qualification, LDO/driver temperatures, inrush/droop, NFC module behavior, Hall magnetic margin, enclosure fit and controlled-impedance stackup before fabrication. Native checks and version selection do not establish these measurements. Historical source-document pin conflicts are superseded by this reviewed map; detailed manufacturer references are linked in the release and proposal engineering records.
