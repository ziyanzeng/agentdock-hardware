# Achintya Mohan — Fall 2026 Digital Engineering Notebook

**Project:** AgentDock — NFC Selector and Flip Display (ECE 445 Project No. 17)  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Primary Ownership:** Embedded architecture & state control (`S5`), three-channel `MFRC522` NFC driver (`S4`), stepper commutation & homing firmware (`S6`), preliminary circuit design & Hall sensitivity modeling, E-Shop / DigiKey procurement scaling, breadboard & V1 hardware bring-up.

---

## Weekly Index (Weeks 01–13)

| Week | Period | Entry | Key Milestones & Focus |
| :---: | :--- | :--- | :--- |
| **01** | `2026-09-13` – `2026-09-18` | [Proposal, System Architecture & Power Feasibility](2026-09-13-week01-proposal-and-system-architecture.md) | Team concept lock-in, TA onboarding, lab soldering/SWD, 5 V USB-C pivot, Project Proposal (`Sep 18`) |
| **02** | `2026-09-21` – `2026-09-27` | [Component Selection, Pin Budget & NFC Format Analysis](2026-09-21-week02-component-selection-and-pin-budget.md) | `STM32G431RBT6` (LQFP64) pin budget, `SN74LVC125AD` MISO isolation, `S50` vs. `NTAG215` study, `R1` baseline |
| **03** | `2026-09-28` – `2026-10-04` | [Circuit Finalization, Hall Modeling & Design Document](2026-09-28-week03-circuit-design-hall-modeling-and-design-doc.md) | `LDL1117S33R` thermal bounds, `DRV5023AJ` dipole modeling, `v0.1.0` PCB handoff, v1 BOM, Design Document (`Oct 2`) |
| **04** | `2026-10-05` – `2026-10-11` | [Design Review, Sourcing & `NUCLEO-G431KB` NFC Bring-Up](2026-10-05-week04-design-review-procurement-and-nucleo-nfc.md) | Formal Design Review, ECE Store SMD / DigiKey audit, `NUCLEO-G431KB` pivot, initial `MFRC522` `SPI1` driver |
| **05** | `2026-10-12` – `2026-10-18` | [Breadboard Motor Control, Diagnostics & NFC Testing](2026-10-12-week05-breadboard-motor-nfc-and-diagnostics.md) | Half-step `bench_motor.c`, HTML dashboard, 75-tx NFC boundary tests, `nfc_presence.c` filter, `5 V` rail scope checks |
| **06** | `2026-10-19` – `2026-10-25` | [v1 PCB Arrival, `~2×` Procurement & v2 Voice Design](2026-10-19-week06-pcb-arrival-procurement-and-v2-voice-design.md) | `~2×` E-Shop & bulk DigiKey orders, `v0.1.0b` board arrival (`Oct 23`), `v0.2.0` Voice A (`I²S`) / Voice C (`ADC`) math |
| **07** | `2026-10-26` – `2026-11-01` | [USB CDC Framing Core & Enclosure Print Iterations](2026-10-26-week07-usb-cdc-firmware-and-enclosure-iterations.md) | Pre-written `0x41 0x53` USB CDC framing & 1,000-packet unit tests, `R29–R31` print fit checks & control simplification |
| **08** | `2026-11-02` – `2026-11-08` | [Progress Demo, Ten-Leaf Pivot & Progress Report](2026-11-02-week08-progress-demo-ten-leaf-pivot-and-report.md) | 1-slot `NUCLEO-G431KB` Progress Demo, 10-leaf `#69603` drum (`0/2/4` states), Individual Progress Report (`Nov 5`) |
| **09** | `2026-11-09` – `2026-11-15` | [64-Pin Driver Port, USB Tests & PCB Assembly](2026-11-09-week09-64pin-driver-port-and-usb-test-prep.md) | Adapted NFC/motor drivers to `STM32G431RBT6` pinout, USB firmware test prep, `v0.1.0b` soldering wrap-up |
| **10** | `2026-11-16` – `2026-11-22` | [v1 Power Bring-Up Failure & `U5` Fault Isolation](2026-11-16-week10-v1-power-bringup-and-fault-isolation.md) | First `V0.1.0b` power test (`0.227 V` logic, `0.075 V` protected `5 V`, `38.8 kΩ` at `U5` pin 1), TA rework handoff |
| **11** | `2026-11-23` – `2026-11-29` | [Fall Break & Lean `v1_bringup` Firmware Architecture](2026-11-23-week11-v1-bringup-firmware-architecture.md) | Crystal-less `HSI48+CRS`, `1 ms` `diag_tick`, `2 s` `IWDG`/keepalive, flat JSON parser, `busy_stop_first` & anti-backfeed |
| **12** | `2026-11-30` – `2026-12-06` | [V1 Repairs, Integration, Live Demo & Presentation](2026-11-30-week12-v1-repairs-integration-and-live-demo.md) | `U5` recovery & SWD flash, VBUS/NFC jumper fixes, `0.3.0` full-step (`10.62 s`), `0.4.0` Classic R/W, Hall defer, Dec 4–5 demo |
| **13** | `2026-12-07` – `2026-12-09` | [Verification Audit & Final Report Closeout](2026-12-07-week13-verification-audit-and-final-report.md) | 29-row R&V audit (`H1–H3`, `S1–S7`), software vs. hardware test boundaries, Final Report (`Dec 9`) |
