# Week 04 — Design Review, E-Shop / DigiKey BOM Sourcing & `NUCLEO-G431KB` NFC Bring-Up

**Dates:** 2026-10-05 to 2026-10-11  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** Design Review & Breadboard `NUCLEO-G431KB` + `MFRC522` Bring-Up (`2026-10-11`)

---

## 1. Weekly Objectives

1. Present the preliminary circuit architecture, SPI MISO buffering, power-tree design, and v1 BOM at the formal ECE 445 **Design Review**.
2. Audit the v1 BOM against the ECE Supply Store SMD inventory, substitute verified equivalent school stock where safe, and prepare DigiKey orders for all remaining precision/unavailable parts before the custom PCB arrives.
3. Acquire a development board and `MFRC522` module, wire a 1-slot NFC breadboard prototype, and bring up low-level `SPI1` tag identification firmware.

---

## 2. Session Logs & Record of Work

### 2026-10-05 (Monday) — Formal Design Review

* **Objectives:** Present the subsystem electrical design and verification plan to course staff and collect technical feedback.
* **Record of Discussion & Takeaways:**
  * Together with Ziyan and Kevin, I presented the `STM32G431RBT6` pin allocation, `SN74LVC125AD` MISO tri-state isolation for the three shared-SPI `MFRC522` readers, `DRV5023AJ` Hall sensitivity modeling, and `LDL1117S33R` / `TPS259630` power-tree design.
  * **Course Feedback:** Faculty and TA feedback noted that the hardware complexity could be strengthened further, recommending an expansion of the physical/electrical contribution beyond passive display actuation. The team agreed to begin exploring practical HCI hardware extensions (such as physical controls or slot-targeted voice input) in parallel with completing the baseline v1 breadboard bring-up.

---

### 2026-10-06 – 2026-10-07 — ECE Supply Store SMD Audit & DigiKey Order Preparation

* **Objectives:** Reconcile the v1 BOM against the ECE Supply Store's in-house SMD catalog, identify safe equivalents, and lock down DigiKey part numbers for precision/unstocked items.
* **Record of Work:**
  * **School Stock Matching (`bom/request-form/`):** I audited every passive, LED, connector, and IC on our v1 BOM against the ECE Supply Store SMD inventory and self-service drawer list, finding where close-enough/equivalent school parts could satisfy our constraints and preparing the initial E-Shop request:
    * *Exact / Verified Equivalent Matches (`Oct 6`, 4 lines / 29 pcs):* `USB4085-GF-A` ($\times 1$), `10 kΩ` 1% `0805` ($\times 6$), `100 nF` 50 V X7R `0805` ($\times 16$ — upgrading voltage rating from 25 V while preserving X7R dielectric and `0805` footprint, explicitly rejecting Y5V parts), and `1 µF` 25 V X7R `0805` ($\times 6$).
    * *Additional Candidate Matches (`Oct 7`, expanded to 8 lines / 59 pcs):* Added `1 kΩ` 5% `0805` ($\times 5$, LED current limiting), `100 kΩ` 5% `0805` ($\times 20$, general pull-downs), `4.7 µF` X5R `0805` ($\times 1$), and `LTST-C171GKT` green `0805` LEDs ($\times 4$) for assembly review, plus off-dropdown lab-pickup items (`TL1105AF100Q` reset switch, `HLMP3301` 5 mm panel LED, and `2.54 mm` Würth male headers). Note: school `10 µF` `Y5V` stock was rejected for `X7R` decoupling positions.
  * **DigiKey Order Preparation for High-Constraint / Unavailable Parts:** Because many v1 BOM items were unavailable in ECE stock or lacked required tolerances—particularly tight-tolerance **1% sensing/current-limit resistors** (`464 Ω`, `249 kΩ`, `374 kΩ`, `26.1 kΩ`, `47 kΩ`, `150 kΩ`), `C0G` timing capacitors (`4.7 nF`, `1 nF`), and dedicated power/interface ICs (`TPS259630DDAR`, `LM74700QDBVTQ1`, `AO3404A`, `LDL1117S33R`, `TPS2553DBVR-1`, `TPS22918DBVT`, `SN74LVC1G17DBVT`, `SN74LVC125AD`)—I found matching DigiKey offerings that met every electrical constraint (preparing a 10-line, 13-piece priority MyECE DigiKey draft at `$14.17` subtotal alongside the remaining 26-line list) so components would be ready ahead of custom v1 PCB delivery.

---

### 2026-10-08 – 2026-10-11 — Pivot to 32-Pin `NUCLEO-G431KB` & Initial `MFRC522` Breadboard Bring-Up

* **Objectives:** Adapt the preliminary firmware target to available evaluation silicon, wire a single `MFRC522` reader on a breadboard, and validate `SPI1` register access and tag UID reads.
* **Hardware Pivot (`NUCLEO-G431RB` → `NUCLEO-G431KB`):**
  * Distributor searches showed the 64-pin **`NUCLEO-G431RB`** development board was out of stock across major suppliers. To avoid stalling firmware bring-up, the team pivoted to the **32-pin `NUCLEO-G431KB`** (`LQFP32`), which shares the same `STM32G431` Cortex-M4 core and `SPI1` peripheral.
  * Because `LQFP32` lacks sufficient GPIOs for three concurrent slots and routes its USB pins to the onboard ST-LINK debugger rather than exposing native USB-C, I remapped a **1-slot breadboard pinout** (`Table 1`) communicating over **`USART2` Virtual COM Port (`115,200` baud, 8N1)**.

#### Table 1 — `NUCLEO-G431KB` Breadboard Pin Mapping (Phase 1: NFC Bring-Up)

| Nucleo Pin | Function | Breadboard Destination | Notes |
| :--- | :--- | :--- | :--- |
| `PA2` / `PA3` | `USART2_TX` / `RX` | ST-LINK Virtual COM Port | `115,200` baud host diagnostic console |
| `PB3` | `SPI1_SCK` | `MFRC522` `SCK` | Mode 0, `1 MHz` (`16 MHz` HSI / 16) |
| `PB4` | `SPI1_MISO` | `MFRC522` `MISO` | Direct 1-slot line (no external `74LVC125` needed for 1 reader) |
| `PB5` | `SPI1_MOSI` | `MFRC522` `MOSI` | — |
| `PA11` | `GPIO_Output` | `MFRC522` `CS_N` (`SDA`) | Active-low chip select |
| `PA8` | `GPIO_Output` | `MFRC522` `RST_N` | Hardware reset (`>=1 ms` low pulse, then high) |
| `3V3` / `GND` | Power | `MFRC522` `3.3V` / `GND` | Powered from Nucleo $3.3\text{ V}$ regulator |

* **Firmware Implemented (`mfrc522.c`, commits `2dfd2f3` – `f77ba08`):**
  * I wired the `NUCLEO-G431KB` and `MFRC522` module on a breadboard and authored the `MFRC522` low-level SPI driver and initialization sequence: hardware reset (`PA8`), software reset (`SoftReset` with `50 ms` `PowerDown` clear wait), version register read (`0x91` / `0x92`), bidirectional SPI verification by writing/reading back `0xA5` and `0x5A` to a scratch register, $25\text{ ms}$ internal timer setup (`40 kHz × 1,000 ticks`), $100\%$ ASK modulation, CRC preset (`0x6363`), and `TxControlReg` antenna enable readback.
  * I implemented ISO 14443A anticollision using `WUPA` (`0x52`, 7-bit frame—chosen over `REQA` so halted cards left on the reader wake up on every poll), 3-level cascade UID extraction (`0x93`/`0x95`/`0x97` with `BCC` XOR and `CRC_A` checks), and `HALT`.
  * I committed the initial Nucleo project and build fixes to `agentdock-firmware`; Ziyan added staged initialization diagnostics (`INIT_VERSION`, `INIT_READBACK`, `INIT_RF`) so register failures report their exact failing stage rather than a generic "no card" message.
  * **Initial Team Bench Check:** Together, we tested my breadboard firmware and confirmed SPI register communication (`0x92` version) and successful 4-byte UID extraction from our MIFARE Classic S50 test tags (`67DEC63E` white card and `576C1C64` blue key fob).

---

## 3. Next Steps (Week 5)

1. Wire the `28BYJ-48` stepper motor and `ULN2003` driver board onto the `NUCLEO-G431KB` breadboard (with a separate $5\text{ V}$ supply and common ground) and implement non-blocking step commutation firmware.
2. Connect NFC tag detection to motor actuation for a combined single-slot breadboard demonstration.
3. Quantify NFC read stability across distances and tilt angles, implement software debouncing/filtering if edge errors occur, and measure $5\text{ V}$ rail current draw and voltage stability during stepping.

---

## 4. References

1. STMicroelectronics, *"UM2397: STM32G4 Nucleo-32 Board (`NUCLEO-G431KB`),"* User Manual, 2019.
2. NXP Semiconductors, *"MFRC522 Standard Performance MIFARE and NTAG Frontend,"* Product Data Sheet, Rev. 3.9, April 2016.
3. Team 17, *"School Stock Audit & MyECE Draft Requests (`2026-10-06` / `2026-10-07`),"* `agentdock-hardware/bom/request-form/`.
