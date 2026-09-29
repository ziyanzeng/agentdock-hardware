# Electrical interface contract — R1 review

[中文](zh/interfaces.md) · [Home](../README.md)

2026-09-28. MCU: **STM32G431RBT6, LQFP64**. Board: four layers, one A2 schematic sheet with seven functional regions (NFC signal and buffer-power regions are split 6A/6B). This is a proposed engineering pin assignment, not a claim of physically validated hardware.

## Scope and decisions

- User-confirmed: G431 MCU, three ELEGOO 28BYJ-48 motors, ULN2003A driver function, three external MFRC522 readers, NTAG215 media, four layers.
- **USB4085-GF-A is selected** for USB 2.0 data and 5 V input. The prior CAD assignment uses the USB4085 footprint; the user confirms the school supply channel. J2 DNP is removed. Pickup count and received-part inspection remain separate. [GCT product page](https://gct.co/connector/usb4085) and [2023 PCN](../components/datasheets/USB4085/USB4085_PCN_20230426.pdf) confirm applicability and unchanged PCB footprint.
- Regulator, power switches and protection remain omitted by the user’s team-discussion decision. Hall carrier, generic NFC/Hall connector footprints and the SN74LVC125AD buffer are now drawn; exact connector and passive procurement remains open. There is no closed operational power path yet.
- Support capacitor/resistor values and the custom SWD header are engineering proposals. They are not silently promoted to purchased or team-approved exact MPNs.
- Motor GPIOs move to PC0–PC11; this resolves the source document's PB4/PB6 conflict with UCPD. Stepper phases are ordinary GPIO outputs sequenced by a timer; dedicated PWM channels are not required.

## Power and clock

U1 VDD pins 16/32/48/64 and VBAT1 use `3V3_LOGIC`. VDDA29 and VREF+28 also use this rail in the draft; keep VREFBUF disabled. VSS15/31/47/63 and VSSA27 join a continuous common ground. Place C1–4 (100 nF) at the four VDD pins, C5 at VBAT, C6+C9 (100 nF+1 uF) at VDDA, C7+C10 (100 nF+1 uF) at VREF+, and C8 (4.7 uF) locally. Final voltage/DC-bias ratings and part numbers remain procurement items.

Plan: HSI16/PLL for the core and HSI48 with CRS synchronized to USB for USB FS. HSE pins PF0/PF1 are intentionally unused in this iteration; confirm external crystal CL/ESR and load capacitors before adding it. Do not copy the STM32F103 external 1.5k D+ pull-up.

The future power path must provide an always-available logic rail to start the MCU and evaluate CC. `VBUS_RAW -> protected soft-start switch -> 5V_MOTOR` is still missing. A second switched NFC rail is also pending. Motor EN defaults low, and firmware must clear all 12 phase outputs at boot. Require 3 A advertisement while running the motor branch and shut it down if qualification is lost. The prior 1000–2200 uF suggestion is provisional; final bulk belongs downstream of inrush control. The planning budget covers three simultaneous moving/holding motors with a 2 A whole-device continuous ceiling and prefers evaluating a buck regulator. Actual Mac current permission, thermal behavior and droop remain unmeasured. If a PD contract is necessary, 5 V sink negotiation must first be implemented and verified. See [power feasibility and qualification](power-feasibility.md).

## USB-C mapping

J2 A6/B6 → `USB_D_P` → U1 PA12/pin46. J2 A7/B7 → `USB_D_N` → U1 PA11/pin45. The original document reversed the D−/D+ pin listing in its GPIO-budget sentence; this plan follows the ST pin table.

J2 A5 → `USB_CC1` → PB6/pin59 **and** PA9/DBCC1/pin43. J2 B5 → `USB_CC2` → PB4/pin57 **and** PA10/DBCC2/pin44. CC1 and CC2 are separate nets. Use the UCPD sink/dead-battery scheme; do not parallel external 5.1k pull-downs with active internal Rd. Firmware must not repurpose PA9/PA10 as UART or drive them as GPIO. PB4 must be released from full JTAG while retaining SWD.

J2 A4/A9/B4/B9 → `VBUS_RAW`; A1/A12/B1/B12 and shield → GND in this draft. SBU1/A8 and SBU2/B8 are NC. Connector shell/EMC strategy and ESD/TVS implementation remain review items. VBUS sensing circuitry is not implemented; assign a suitable unused ADC-capable pin after power topology is chosen, reallocating a reserved indicator pin if necessary. USB routing remains provisional until ESD and manufacturer impedance stackup are fixed.

## Debug / boot / reset

J1 is a **custom 1×5 2.54 mm header**, viewed by pad number: 1=3V3 VTref, 2=SWDIO (PA13/49), 3=SWCLK (PA14/50), 4=GND, 5=NRST (PG10/7). This is not the prior assignment's 2×5 header and is not a standard Cortex ribbon pinout. Wire the selected debugger by labeled signal; VTref is a reference, not permission to backfeed power. R1 10k pulls NRST up; C11 100nF to GND. SW1 TL1105AF100Q candidate now connects NRST to GND. R2 10k pulls PB8/BOOT0 pin61 down; verify nSWBOOT0/nBOOT0 option bytes and NRST mode.

## Motor channels

Three purchased **external ULN2003AN modules** drive the three 28BYJ-48 **5 V DC** motors. Mainboard U2/U3 are removed. Each motor's original five-wire plug connects only to its driver module. See the [photo inspection and harness guide](motor-interface.md).

J3/J4/J5 are now mainboard **1×6, 2.54 mm** headers selected by the user: pins 1–4 = IN1–IN4, pin5 = `5V_MOTOR`, pin6 = `GND`. The generic footprint is provisional until the exact header, mating cable and current rating are selected. The far end splits into the module's four control inputs and its supply pair; board pin numbering does not establish the obscured module supply polarity.

| Control | MCU port | LQFP64 pin | Mainboard header | External module |
|---|---|---|---|---|
| M1 IN1 | PC0 | 8 | J3.1 | Module 1 IN1 |
| M1 IN2 | PC1 | 9 | J3.2 | Module 1 IN2 |
| M1 IN3 | PC2 | 10 | J3.3 | Module 1 IN3 |
| M1 IN4 | PC3 | 11 | J3.4 | Module 1 IN4 |
| M2 IN1 | PC4 | 22 | J4.1 | Module 2 IN1 |
| M2 IN2 | PC5 | 23 | J4.2 | Module 2 IN2 |
| M2 IN3 | PC6 | 38 | J4.3 | Module 2 IN3 |
| M2 IN4 | PC7 | 39 | J4.4 | Module 2 IN4 |
| M3 IN1 | PC8 | 40 | J5.1 | Module 3 IN1 |
| M3 IN2 | PC9 | 41 | J5.2 | Module 3 IN2 |
| M3 IN3 | PC10 | 52 | J5.3 | Module 3 IN3 |
| M3 IN4 | PC11 | 53 | J5.4 | Module 3 IN4 |

These are four phase-control GPIOs per motor, not STEP/DIR. R3–R14 retain 100 kΩ pull-downs. Keep inputs low at reset and before switching the motor supply. Verify 3.3 V input drive, winding current, ULN voltage drop, phase order, homing and temperature on the purchased assembly. The module's printed 5–12 V range does not change the motor's 5 V rating. Module jumper function and supply +/- positions remain unverified; no onboard jumper is assumed to be an enable signal.

## Complete MCU pin table

| Pin | Port / function | Net | Connected endpoints (excluding U1) |
|---|---|---|---|
| 1 | VBAT | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 2 | PC13 | `NC` | Unconnected / reserved |
| 3 | PC14 | `NC` | Unconnected / reserved |
| 4 | PC15 | `NC` | Unconnected / reserved |
| 5 | PF0 | `NC` | Unconnected / reserved |
| 6 | PF1 | `NC` | Unconnected / reserved |
| 7 | PG10 | `NRST` | C11.1, J1.5, R1.2, SW1.1, TP6.1 |
| 8 | PC0 | `M1_IN1` | J3.1, R3.1 |
| 9 | PC1 | `M1_IN2` | J3.2, R4.1 |
| 10 | PC2 | `M1_IN3` | J3.3, R5.1 |
| 11 | PC3 | `M1_IN4` | J3.4, R6.1 |
| 12 | PA0 | `HALL1_RESERVED` | C12.1, R21.2 |
| 13 | PA1 | `HALL2_RESERVED` | C13.1, R22.2 |
| 14 | PA2 | `HALL3_RESERVED` | C14.1, R23.2 |
| 15 | VSS | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 16 | VDD | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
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
| 27 | VSSA | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 28 | VREF+ | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 29 | VDDA | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 30 | PB10 | `NFC1_RST_N` | J6.7, R24.1 |
| 31 | VSS | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 32 | VDD | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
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
| 43 | PA9 | `USB_CC1` | J2.A5 |
| 44 | PA10 | `USB_CC2` | J2.B5 |
| 45 | PA11 | `USB_D_N` | J2.A7, J2.B7 |
| 46 | PA12 | `USB_D_P` | J2.A6, J2.B6 |
| 47 | VSS | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 48 | VDD | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |
| 49 | PA13 | `SWDIO` | J1.2 |
| 50 | PA14 | `SWCLK` | J1.3 |
| 51 | PA15 | `NC` | Unconnected / reserved |
| 52 | PC10 | `M3_IN3` | J5.3, R13.1 |
| 53 | PC11 | `M3_IN4` | J5.4, R14.1 |
| 54 | PC12 | `NC` | Unconnected / reserved |
| 55 | PD2 | `NC` | Unconnected / reserved |
| 56 | PB3 | `NC` | Unconnected / reserved |
| 57 | PB4 | `USB_CC2` | J2.B5 |
| 58 | PB5 | `MOTOR_EN_RESERVED` | Unconnected / reserved |
| 59 | PB6 | `USB_CC1` | J2.A5 |
| 60 | PB7 | `POWER_FAULT_RESERVED` | Unconnected / reserved |
| 61 | PB8 | `BOOT0` | R2.1 |
| 62 | PB9 | `NFC_EN_RESERVED` | Unconnected / reserved |
| 63 | VSS | `GND` | C1.2, C10.2, C11.2, C12.2, C13.2, C14.2, C15.2, C2.2, C3.2, C4.2, C5.2, C6.2, C7.2, C8.2, C9.2, D1.1, D2.1, D3.1, D4.1, J1.4, J10.2, J11.2, J12.2, J2.A1, J2.A12, J2.B1, J2.B12, J2.SH, J3.6, J4.6, J5.6, J6.2, J7.2, J8.2, J9.2, R10.2, R11.2, R12.2, R13.2, R14.2, R2.2, R24.2, R25.2, R26.2, R27.2, R28.2, R29.2, R3.2, R4.2, R5.2, R6.2, R7.2, R8.2, R9.2, SW1.2, TP2.1, TP4.1, U4.12, U4.7 |
| 64 | VDD | `3V3_LOGIC` | C1.1, C10.1, C2.1, C3.1, C4.1, C5.1, C6.1, C7.1, C8.1, C9.1, J1.1, J10.1, J11.1, J9.1, R1.1, R18.1, R19.1, R20.1, R31.1, TP3.1 |

## NFC logical interfaces (not module mating order)

J6/J7/J8: 1=`3V3_NFC_RESERVED`, 2=GND, 3=SPI1_SCK, 4=SPI1_MOSI, 5=reader-specific MISO_RAW, 6=CS_N, 7=RST_N, 8=IRQ_N. Headers are included in PCB using generic 1x8 2.54 mm candidate footprints. Exact mating parts remain open; use the documented cross-wired module harness. PA5/19=SCK, PA6/20=MISO, PA7/21=MOSI use SPI1 AF5, initially 1 MHz. PB0/24, PB1/25, PB2/26 are separate active-low CS; PB10/30, PB11/33, PB12/34 are resets; PB13/35, PB14/36, PB15/37 are IRQs (EXTI13/14/15). Hall reservations PA0/12, PA1/13, PA2/14 use separate EXTI0/1/2.

Pending 74x125 standard 14-pin function mapping: reader1 raw MISO→A1/2, CS1→OE1/1, Y1/3→SPI1_MISO; reader2→A2/5, CS2→OE2/4, Y2/6→SPI1_MISO; reader3→A3/9, CS3→OE3/10, Y3/8→SPI1_MISO. VCC14=3.3V, GND7=GND; unused A4/12=GND, OE4/13=VCC, Y4/11=NC. Verify these numbers against the selected vendor/package before placing U4. Do not join raw MISO nets directly. Check partial-power-down/backfeed behavior and CS pull-up rail when switching reader power. Run only one RF field at a time; tri-state buffering does not isolate RF fields.

## Unresolved work that changes the board

Select exact power/protection parts and finalize connectors; establish the operating/current/thermal budget; verify USB source qualification/startup and firmware clocks; measure external module/motor geometry; define mounting holes, board outline and four-layer stackup; add final bulk capacitors; validate the drawn indicators; complete every signal and power net; rerun ERC/DRC and review the 3D fit. No fabricated-board readiness is implied by the partial layout.

## Sources

- ST DS12589 Rev 6, LQFP64 pinout and Table 12/13: https://www.st.com/resource/en/datasheet/stm32g431rb.pdf
- ST AN5093, power/clock/reset: https://www.st.com/resource/en/application_note/an5093-getting-started-with-stm32g4-series--hardware-development-boards-stmicroelectronics.pdf
- ST AN5225, sink/dead-battery: https://www.st.com/content/ccc/resource/technical/document/application_note/group1/38/94/1d/41/0e/ba/49/21/DM00536349/files/DM00536349.pdf/jcr%3Acontent/translations/en.DM00536349.pdf
- TI ULN2003A: ../components/datasheets/ULN2003A/uln2003a.pdf
- TI SN74LVC125A (candidate): ../components/datasheets/74LVC125A/sn74lvc125a.pdf
- NXP MFRC522 IC: ../components/datasheets/MFRC522/MFRC522.pdf
- GCT USB4085: https://gct.co/connector/usb4085
- Prior course workflow: ../CAD-Assignment/stm32-cad-guide-zh.md

## R1 physical layout update

The PCB now targets 50 × 100 mm. Logical pin/net assignments are unchanged. J2 uses the unmodified standard `Connector_USB:USB_C_Receptacle_GCT_USB4085` footprint from CAD-assignment. The custom USB library was removed; two board-edge silk warnings are individually excluded by explicit user instruction and remain documented. USB4085-GF-A is now selected and fitted (not DNP). See the mechanical README for its board-edge alignment.

Test-point pin 1: TP1=`VBUS_RAW`, TP2=`GND`, TP3=`3V3_LOGIC`, TP4=`GND`, TP5=`5V_MOTOR`, TP6=`NRST`. See [routing and probe guide](routing-widths.md).

## Ordered remote sensors — 2026-09-28

HiLetgo B07VLDSYRW readers and DRV5023AJELPGMQ1 Hall sensors are selected and ordered per user. Three external readers use J6–J8; three remote Hall probes will use proposed J9–J11, 1=3V3_LOGIC, 2=GND, 3=OUT, feeding existing PA0/PA1/PA2 reservations. J9–J11 and Hall support circuitry are drawn, together with the separate hall_probe design. See [implementation detail](sensor-implementation.md). Startup homing followed by calibrated step counting is accepted. See the [probe circuit, labelled NFC harness and recovery state plan](remote-sensors.md).
