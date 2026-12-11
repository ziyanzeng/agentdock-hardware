# Week 09 — 64-Pin Mainboard Driver Adaptation, USB Firmware Tests & PCB Assembly

**Dates:** 2026-11-09 to 2026-11-15  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** 64-Pin `STM32G431RBT6` Driver Port & USB Test Suite Ready (`v0.1.0b` Assembly Concluding)

---

## 1. Weekly Objectives

1. Complete physical assembly of the custom `v0.1.0b` mainboard as the remaining precision SMD passives arrive.
2. Port and adapt the breadboard `MFRC522` NFC and `28BYJ-48` stepper drivers to the exact 64-pin `STM32G431RBT6` pinout and switched power-rail architecture on the mainboard.
3. Prepare regression tests and verification harnesses for the USB firmware in advance of mainboard bring-up.

---

## 2. Session Logs & Record of Work

### 2026-11-09 – 2026-11-12 — Mainboard Soldering Completion & 64-Pin Driver Adaptation

* **Objectives:** Finish populating the custom `v0.1.0b` board and retarget the embedded drivers from the 32-pin `NUCLEO-G431KB` pinout to the 64-pin `STM32G431RBT6` hardware map.
* **Record of Work:**
  * **64-Pin Driver Port (Achintya):** With the custom mainboard assembly nearing readiness for bring-up testing, I adapted our earlier breadboard NFC (`mfrc522.c`) and stepper motor drivers to the actual **64-pin `STM32G431RBT6`** mainboard pinout (`Table 1`) and switched-rail architecture:
    * **Motor Phase Mapping (`GPIOC` `BSRR`):** Mapped all three motor channels to `PC0–PC11` (`M1: PC0–3`, `M2: PC4–7`, `M3: PC8–11`) so all four phases of a slot update simultaneously via a single `GPIOC->BSRR` register write, gated behind the `PB5` (`MOTOR_EN`) load switch.
    * **Shared `SPI1` & Buffered NFC Channels:** Remapped `SPI1` from the Nucleo pins (`PB3–PB5`) to the mainboard pins (`PA5` `SCK`, `PA6` `MISO`, `PA7` `MOSI`) with per-slot chip selects (`PB0–PB2`, driving the `SN74LVC125AD` MISO buffer enables) and per-slot resets (`PB10–PB12`), gated behind `PB9` (`NFC_EN`).
    * **Safety & Sensing Inputs:** Bound `PA15` (`VBUS_PRESENT`), `PB7` (`POWER_FAULT` active-low shared eFuse/motor-switch fault), and `PA0–PA2` (`HALL1–3`) to the hardware-interlock polling layer.

#### Table 1 — Adapted Pin Mapping (`NUCLEO-G431KB` Breadboard → `STM32G431RBT6` v0.1.0b Mainboard)

| Peripheral / Signal | Breadboard (`LQFP32`) | Custom Mainboard (`LQFP64`) | Change / Firmware Impact |
| :--- | :--- | :--- | :--- |
| **Motor 1 (`IN1–IN4`)** | `PA9, PA10, PB0, PB6` | `PC0, PC1, PC2, PC3` (+ `PC4–11` for M2/M3) | Single-register `GPIOC->BSRR` phase writes; gated by `PB5` |
| **`SPI1` (`SCK/MISO/MOSI`)** | `PB3, PB4, PB5` | `PA5, PA6, PA7` | `MISO` gated through `U4` `SN74LVC125AD` |
| **NFC1 `CS_N` / `RST_N`** | `PA11` / `PA8` | `PB0` / `PB10` (+ `PB1–2`/`PB11–12` for S2/S3) | Dedicated per-reader `CS_N` and push-pull `RST_N` |
| **Host Interface** | `USART2` (`PA2/PA3`) VCP | Native USB FS (`PA11/PA12`) + `UCPD` | Crystal-less `HSI48 + CRS` USB CDC replaces UART VCP |
| **Power & Safety** | Always-on 5 V / 3.3 V | `PA15` (`VBUS`), `PB7` (`FAULT`), `PB5`, `PB9` | Firmware must enforce rail sequencing and fault checks |

  * **Team Assembly & Parallel CAD/Fab Work:** Hand-soldering of the `v0.1.0b` mainboard (`117` footprints across `66` BOM items, including the `LQFP-64` MCU, `TPS259630` PowerPAD eFuse, and `0805` passives) progressed toward bring-up readiness. In parallel, Ziyan separated 3D-print fit-test coupons (`R32-A05B-P01`, `Nov 10`) and resolved a PCB fab CAM finding on the later `SP1` mainboard (`0.050 mm` same-net copper sliver on `3V3_LOGIC`, repaired in `SP2` with `136` polygons and `0.150 mm` minimum spacing, `Nov 11`)—keeping our physical demo target strictly on the `v0.1.0b` board.

---

### 2026-11-13 – 2026-11-15 — USB Firmware Test Preparation & Verification Harnesses

* **Objectives:** Build automated software test harnesses for the USB firmware so parser, interlock, and command handling are thoroughly checked prior to powering the physical `v0.1.0b` board.
* **Record of Work (Achintya):**
  * **USB Firmware Test Suite Preparation:** Prepared host-side and unit-level verification tests for the USB firmware layer—covering strict command parsing, boundary/malformed input rejection, `DTR` link-state resets, `arm` / `power_checked` interlock enforcement, and `busy_stop_first` mutual exclusion between motor and NFC rails—while all hardware-connected tests remained marked pending (`hardware_connected: false`).
  * **Schedule Note:** Because PCB assembly and passive deliveries pushed bring-up past the original Week 9 Mock Demo target, the team prioritized staged electrical bring-up on `v0.1.0b` as our immediate Week 10 focus.

---

## 3. Next Steps (Week 10)

1. Perform initial staged power-on checks on the soldered `v0.1.0b` mainboard (measuring `VBUS_RAW`, `5V_PROTECTED`, and `3V3_LOGIC` with loads disabled before attempting any actuator or RF tests).
2. Verify `SWD` target connection, flash the adapted 64-pin firmware, and verify native USB CDC enumeration on a host computer.
3. Begin single-slot motor, NFC, and Hall-sensor bring-up checks once power rails are confirmed within specification.

---

## 4. References

1. Team 17, *"V1 Hardware Interfaces & Pin Map,"* `agentdock-hardware/docs/interfaces.md`.
2. Team 17, *"R32-A05B Print Coupons & SP2 Copper-Spacing Repair (`2026-11-10` – `2026-11-11`),"* `agentdock-hardware`.
