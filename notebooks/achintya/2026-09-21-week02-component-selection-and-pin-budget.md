# Week 02 — Component Selection, Pin Budget, NFC Format Analysis & R1 Baseline

**Dates:** 2026-09-21 to 2026-09-27  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** Hardware Architecture & Preliminary R1 PCB Baseline (`2026-09-27`)

---

## 1. Weekly Objectives

1. Finalize the microcontroller family, NFC reader modules, stepper actuators, and system power-rail architecture (`3.3 V` and `5 V`) based on the Week 1 proposal constraints.
2. Perform a complete microcontroller pin-budget analysis to select the target package and define shared vs. dedicated peripheral buses.
3. Evaluate RFID/NFC tag memory formats (`MIFARE Classic S50` vs. `NTAG215`) against our $\le 400\text{ B}$ locator requirement.
4. Draft preliminary circuit interconnections and component selections to hand off to Ziyan for custom mainboard PCB layout (`R1`).

---

## 2. Session Logs & Record of Work

### 2026-09-21 – 2026-09-23 — MCU Architecture Evaluation & Rail Consolidation (`5 V` / `3.3 V`)

* **Objectives:** Lock in the core embedded components (`S4–S7`) and simplify the board's power distribution topology.
* **Record of Work & Architectural Decisions:**
  * **Team Microcontroller Selection (`STM32G431`):** As a team, we confirmed the `STM32G431` series (Arm Cortex-M4, up to $170\text{ MHz}$, $128\text{ KB}$ Flash, $32\text{ KB}$ SRAM) over the `STM32L476RG` and `ESP32-S3` due to four architectural advantages tailored to AgentDock:
    1. **Internal USB Type-C UCPD & Dead-Battery `Rd`:** Native Configuration Channel (`CC1`/`CC2`) pull-downs (`5.1 kΩ` dead-battery `Rd` on `PA9/PB6` and `PA10/PB4`) allow a USB-C host port to detect a sink and supply $5\text{ V}$ without an external CC controller IC or discrete `Rd` resistors.
    2. **Crystal-Less Full-Speed USB:** An internal $48\text{ MHz}$ RC oscillator (`HSI48`) paired with the Clock Recovery System (`CRS`) locks onto USB $1\text{ kHz}$ Start-of-Frame (`SOF`) packets, saving PCB area and eliminating an external HSE crystal and load capacitors.
    3. **Deterministic Motor & Scheduling Timers:** Dedicated general-purpose and advanced hardware timers (`TIM1`, `TIM2`, etc.) enable non-blocking commutation and precise millisecond scheduling across three independent motor slots.
    4. **GPIO Density & 3.3 V Compatibility:** Sufficient $3.3\text{ V}$ I/O pins (in the 64-pin package) to drive all three slots cleanly without external port expanders.
  * **Team Actuator, Reader & Dual-Rail Decisions:**
    * **Motors (`S6`):** Together we selected **$5\text{ V}$ `28BYJ-48` unipolar geared stepper motors** paired with **`ULN2003` Darlington sink driver boards**, replacing the preliminary `TS-24BYJ48A-25` datasheet placeholder. Keeping the high-current Darlington stages on external plug-in modules simplifies mainboard routing and isolates motor heat.
    * **NFC Readers (`S4`):** Together we selected **$3.3\text{ V}$ `MFRC522` ($13.56\text{ MHz}$) breakout modules** (HiLetgo RC522) interfacing over SPI.
    * **Streamlined Dual-Rail Policy (`5 V` & `3.3 V`):** As a team, we converged on powering the entire system strictly from **$5\text{ V}$** (directly feeding the `28BYJ-48` + `ULN2003` motor branch) and a single regulated **$3.3\text{ V}$** rail (feeding the STM32G431, `MFRC522` readers, and Hall-effect sensors), avoiding intermediate boost or $12\text{ V}$ rails.

---

### 2026-09-24 — Team Collaboration Boundaries & Subsystem Handoffs

* **Objectives:** Clarify ownership boundaries between host software (`S1–S3`), embedded firmware/circuit prep (`S4–S6`), PCB layout (`S7`), and mechanical packaging before hardware capture accelerates.
* **Record of Work:**
  * With Ziyan and Kevin, I reviewed draft team handoff gates (`S1–S7` interface definitions): explicit separation between host acknowledgment (`ACK`) and completed mechanical display movement, and mechanical clearance requirements (connectors, antenna spacing, wire routing) before 3D printing.
  * Noted that Ziyan is developing the host-side `Agent Session Manager` (`ASM`) baseline (`cd3f558`) separately with a simulated byte peer so firmware and hardware contracts can proceed in parallel.

---

### 2026-09-25 — Pin Budget Analysis, Shared `SPI1` MISO Buffering & NFC Card Format Study

* **Objectives:** Determine the required MCU package from the full 3-slot I/O count, design the shared NFC SPI bus topology, and evaluate `MIFARE Classic S50` vs. `NTAG215` tags.
* **Record of Work & Design Decisions:**
  * **64-Pin Package Analysis & Selection (`STM32G431RBT6`, LQFP64):** I performed the full peripheral pin-budget analysis (`Table 1`) across all three slots. Because 39+ dedicated/shared I/Os plus power/ground pins exceed the 32-pin LQFP32 envelope, my pin budget directly guided the team to lock in the **64-pin LQFP64 `STM32G431RBT6`**.

#### Table 1 — Preliminary 64-Pin `STM32G431RBT6` Signal Budget

| Subsystem / Function | Assigned Pins | Count | Purpose & Constraints |
| :--- | :--- | :---: | :--- |
| **Motor Phases (`M1–M3`)** | `PC0–PC3`, `PC4–PC7`, `PC8–PC11` | 12 | Four low-side phase inputs per external `ULN2003` board |
| **Shared `SPI1` Bus** | `PA5` (`SCK`), `PA6` (`MISO`), `PA7` (`MOSI`) | 3 | Shared clock/data bus for all three `MFRC522` readers |
| **Dedicated NFC Controls** | `PB0–PB2` (`CS_N`), `PB10–PB12` (`RST_N`), `PB13–PB15` (`IRQ_N`) | 9 | Independent chip-select, hardware reset, and interrupt per slot |
| **Hall-Effect Home Sensors** | `PA0`, `PA1`, `PA2` | 3 | Open-drain home-position inputs (with external pull-ups) |
| **USB Type-C & UCPD** | `PA11` (`D−`), `PA12` (`D+`), `PA9`/`PB6` (`CC1`), `PA10`/`PB4` (`CC2`) | 6 | Full-Speed USB data + internal dead-battery `Rd` sink |
| **Power & Safety Controls** | `PA15` (`VBUS_PRESENT`), `PB5` (`MOTOR_EN`), `PB7` (`POWER_FAULT`), `PB9` (`NFC_EN`) | 4 | Default-off rail enables, fault monitoring, VBUS sense |
| **Indicators, Debug & Boot** | `PA3/PA4/PA8` (LEDs), `PA13/PA14` (`SWD`), `PG10` (`NRST`), `PB8` (`BOOT0`) | 7 | Status LEDs, 5-pin SWD header (`J1`), reset button |

  * **Shared `SPI1` MISO Isolation (`SN74LVC125AD`):** Because commercial RC522 modules do not reliably tri-state their `MISO` output when `CS_N` is high (risking bus contention across three readers on `PA6`), I added an external **`SN74LVC125AD` quadruple bus buffer gate** (`U4`) to the preliminary circuit design. Each reader's raw MISO line (`NFC1/2/3_MISO_RAW`) passes through a `125` gate whose active-low output enable is driven directly by that slot's `NFCx_CS_N` line, guaranteeing only the selected reader drives `SPI1_MISO`. (Separately, a single-gate Schmitt-trigger buffer `SN74LVC1G17DBVT` was planned to condition the digital `VBUS_PRESENT` signal into `PA15`.)
  * **My NFC Tag Format Analysis (`MIFARE Classic S50` vs. `NTAG215`):**
    * I researched NFC tag standards and evaluated the **S50 (`MIFARE Classic 1K`)** cards/keyfobs bundled with RC522 breakout kits. While usable for basic 4-byte UID discovery during bring-up, S50 memory is partitioned into small 16-byte blocks across 16 sectors, where every sector requires individual Crypto1 Key A/B authentication and sector-trailer management (creating risk of accidentally locking sectors and lacking native NDEF interoperability).
    * I concluded that production context-locator cards require **ISO 14443A / NFC Forum Type 2 `NTAG215` tags**, which provide **$504\text{ bytes}$** of contiguous user memory ($540\text{ B}$ total EEPROM, 4-byte pages without per-sector Crypto1 auth) and native NDEF/TLV framing—comfortably holding our $\le 400\text{ B}$ metadata record.

---

### 2026-09-26 – 2026-09-27 — Preliminary Circuit Connection List & `R1` PCB Baseline

* **Objectives:** Consolidate the preliminary circuit connections and component list for custom PCB layout and separate the hardware and firmware repositories.
* **Record of Work:**
  * I consolidated my preliminary circuit connections and component list (MCU decoupling, `SWD` header mapping, `ULN2003` `100 kΩ` input pull-downs so coils stay off during reset, `MFRC522` `100 kΩ` `RST_N` pull-downs and `CS_N` `10 kΩ` pull-ups, `SN74LVC125AD` MISO gating, and branch power switches) and handed them off to Ziyan for KiCad schematic capture and custom PCB layout.
  * **First Tracked `R1` PCB Baseline (`2026-09-27`):** Building on that handoff, Ziyan committed the initial $50 \times 100\text{ mm}$ 4-layer `R1` KiCad baseline (`4bd1557`) containing the `STM32G431RBT6` core, USB/SWD interfaces, and motor headers, leaving the full power protection/regulation chain and external module headers to be completed once power options are analyzed. Ziyan also established the dedicated `agentdock-firmware` repository (`a3803d0`) separate from `agentdock-hardware`.

---

## 3. Next Steps (Week 3)

1. Finalize the $5\text{ V}$ input protection and $5\text{ V}\to 3.3\text{ V}$ regulation architecture (evaluating Buck vs. LDO thermal/area trade-offs) and complete the custom mainboard schematic/layout.
2. Perform magnetic flux and sensitivity modeling for the Hall-effect home sensor to select the exact sensor variant and magnet mounting gap.
3. Expand the preliminary component list into a complete, costed v1 Bill of Materials (BOM) and finalize all subsystem verification tables for the **October 2 Design Document**.

---

## 4. References

1. STMicroelectronics, *"STM32G431x6/x8/xB Arm Cortex-M4 32-bit MCU,"* Datasheet DS12589, Rev. 6, 2021.
2. NXP Semiconductors, *"MFRC522 Standard Performance MIFARE and NTAG Frontend,"* Product Data Sheet, Rev. 3.9, April 2016.
3. NXP Semiconductors, *"NTAG 213/215/216 NFC Forum Type 2 Tag Compliant IC,"* Product Data Sheet, Rev. 3.2, June 2015.
4. Texas Instruments, *"SN74LVC125A Quadruple Bus Buffer Gates With 3-State Outputs,"* Datasheet SCAS290, 2015.
