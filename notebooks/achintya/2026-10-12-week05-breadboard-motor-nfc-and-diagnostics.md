# Week 05 — Breadboard Motor Control, Diagnostic Dashboard & NFC Reliability Testing

**Dates:** 2026-10-12 to 2026-10-18  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** Single-Slot Breadboard Demo (`NUCLEO-G431KB` + `RC522` + `28BYJ-48`) (`2026-10-12` – `2026-10-18`)

---

## 1. Weekly Objectives

1. Wire the `28BYJ-48` stepper motor and `ULN2003` driver onto the `NUCLEO-G431KB` breadboard and implement non-blocking commutation firmware.
2. Integrate NFC card detection with motor actuation and pair the breadboard setup with a host diagnostic interface.
3. Test NFC spatial/angular reliability, diagnose edge read errors, and implement presence filtering and verified write/readback safeguards.
4. Measure dynamic $5\text{ V}$ rail stability and motor current draw on the oscilloscope and bench multimeter.

---

## 2. Session Logs & Record of Work

### 2026-10-12 — Motor Breadboard Wiring, Half-Step Firmware & Diagnostic Dashboard

* **Objectives:** Add `28BYJ-48` + `ULN2003` motor control to the `NUCLEO-G431KB` setup, resolve cross-platform build issues, and connect the serial link to a local test UI.
* **Record of Work (`commits 4dae32b – e717c8c`):**
  * **Breadboard Motor Wiring (`Table 1`):** I wired the `ULN2003` driver board onto our `NUCLEO-G431KB` breadboard across four free GPIOs (`PA9`, `PA10`, `PB0`, `PB6`) and powered the motor from a dedicated $5\text{ V}$ bench supply sharing a common ground with the Nucleo's $3.3\text{ V}$ logic domain, adding onboard debug LEDs (`PA4`, `PA12`) for visual heartbeat/activity checks.

#### Table 1 — Added `NUCLEO-G431KB` Breadboard Motor & Debug Connections

| Nucleo Pin | Function | Connected Destination | Notes |
| :--- | :--- | :--- | :--- |
| `PA9` | `GPIO_Output` | `ULN2003` Phase `IN1` | $3.3\text{ V}$ CMOS output into Darlington input |
| `PA10` | `GPIO_Output` | `ULN2003` Phase `IN2` | — |
| `PB0` | `GPIO_Output` | `ULN2003` Phase `IN3` | — |
| `PB6` | `GPIO_Output` | `ULN2003` Phase `IN4` | — |
| `PA4` / `PA12` | `GPIO_Output` | Debug LED 1 / Debug LED 2 | Visual state & heartbeat indicators |

  * **Non-Blocking Half-Step Commutation (`bench_motor.c`):** I authored an interrupt-driven **8-state half-stepping sequence** (`Table 2`, $4{,}096$ half-steps per nominal output revolution) using periodic timer ticks (`TIM2`) rather than blocking `HAL_Delay()` calls so serial command parsing and NFC polling stay responsive during motion. When `steps_remaining == 0`, the firmware immediately writes all four phase pins `LOW` (`MOTOR_IDLE`) to eliminate stationary coil heating.

#### Table 2 — 8-State Half-Stepping Commutation Sequence (`28BYJ-48`)

| State | Phase A (`IN1`) | Phase B (`IN2`) | Phase C (`IN3`) | Phase D (`IN4`) | Drive Mask |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | `HIGH` | `LOW` | `LOW` | `LOW` | `0x01` |
| **1** | `HIGH` | `HIGH` | `LOW` | `LOW` | `0x03` |
| **2** | `LOW` | `HIGH` | `LOW` | `LOW` | `0x02` |
| **3** | `LOW` | `HIGH` | `HIGH` | `LOW` | `0x06` |
| **4** | `LOW` | `LOW` | `HIGH` | `LOW` | `0x04` |
| **5** | `LOW` | `LOW` | `HIGH` | `HIGH` | `0x0C` |
| **6** | `LOW` | `LOW` | `LOW` | `HIGH` | `0x08` |
| **7** | `HIGH` | `LOW` | `LOW` | `HIGH` | `0x09` |

  * **Build Fixes & Host Diagnostic Dashboard:** I resolved Windows filename/build-script incompatibilities in the firmware repo, and the team tested my combined NFC + motor breadboard firmware. Separately, Ziyan added a self-contained **local HTML diagnostic dashboard** (and Python serial bridge) communicating over the $115{,}200\text{ baud}$ USART VCP so we could inspect live reader registers, tag UIDs, error counters, and bounded motor test commands.

---

### 2026-10-13 – 2026-10-16 — NFC Boundary Testing, Presence Filtering & Write/Readback Protocol

* **Objectives:** Characterize `MFRC522` read distance, tilt tolerance, and error rates; resolve false removal/re-insertion triggers caused by rapid polling; and verify reliable card read/write sequencing.
* **Observed Problem & Root Cause:**
  * During team bench tests with two S50 cards (`67DEC63E` white card and `576C1C64` blue fob) across **$75$ logged test transactions**, we recorded **$49$ UID reads, $19$ removals, $0$ wrong-card mix-ups, and $7$ read errors** (`~9.3%` raw transaction error rate in the mixed log, `~5%` under steady contact).
  * Analyzing the failures together showed that fast polling caught cards while they were still entering/leaving the antenna field at **acute angles** or poor alignment—especially beyond **$\sim 45^\circ$ tilt for small coin/fob tags**, **$\sim 60^\circ$ tilt for rectangular cards**, and beyond **$18\text{ mm}$ perpendicular range**. Without filtering, a single missed poll caused the host to falsely register a card removal followed immediately by a duplicate re-insertion event.
* **Joint Solution (Ziyan & Achintya):**
  * **Multi-Poll Presence Filter (`nfc_presence.c`):** Together with Ziyan, we implemented a hysteresis-based double/multi-poll presence gate. Once a card triggers a valid presentation event, the filter locks that binding and requires **consecutive empty polls** (configurable threshold, $\ge 3$ empty polls / absence debounce timer) before unlocking and reporting removal. Because the firmware runs a non-blocking poll every $100\text{–}200\text{ ms}$, any isolated transient miss (`~5%` raw error) is masked or recovered within one poll cycle without false removal events.
  * **Verified Write/Readback Protocol:** Ziyan and I jointly wrote an explicit **write-then-readback verification protocol** (paired with double presence checks before committing state transitions) so block writes must pass both phase ACKs and byte-for-byte readback comparison before reporting success to the host. *(Note: Full `NTAG215` 400 B NDEF writes remain separate from these S50 UID/presence bench checks.)*

---

### 2026-10-17 – 2026-10-18 — Stepper Motion Verification & `5 V` Rail Oscilloscope Measurements

* **Objectives:** Validate open-loop step accuracy on the breadboard motor and verify that inductive coil switching does not cause unacceptable $5\text{ V}$ rail droop.
* **Setup & Test Results:**
  * **Dynamic Motion Check:** I commanded and verified repeated **$2{,}048$ half-step ($180^\circ$ half-turn)** and **$4{,}096$ half-step ($360^\circ$ full-turn)** moves using a shaft marker with the team observing. All commanded moves executed cleanly without stalling or visibly missed steps, and coils cooled properly in `MOTOR_IDLE`.
  * **Power Rail Stability & Current Draw:** Working in the lab, I connected a digital storage oscilloscope and bench multimeter across the $5\text{ V}$ motor supply rail during startup acceleration and continuous half-stepping:
    * **Voltage Stability:** No observable voltage droop was detected on the $5\text{ V}$ rail during step transitions (well inside our $\le 250\text{ mV}$ rail-droop criterion).
    * **Current Draw:** Measured **$\sim 180\text{ mA}$ steady-state** and **$\sim 200\text{ mA}$ peak** (during two-coil overlap states `0x03`, `0x06`, `0x0C`, `0x09`) for one motor. Extrapolating $3\times$ to three simultaneous motors yields $\sim 540\text{ mA}$ steady / $\sim 600\text{ mA}$ peak—safely inside the `TPS2553` motor switch's $0.989\text{ A}$ nominal limit on the upcoming custom board.
  * **Scope Note:** Because the 3D-printed flip drum and enclosure were still in CAD/printing iteration, these breadboard tests verified unloaded electrical commutation and reader/firmware integration rather than loaded flap flipping or 3-slot RF coexistence.

---

## 3. Next Steps (Week 6)

1. Confirm remaining external DigiKey orders for precision SMD passives and protection ICs, and monitor delivery of the fabricated custom v1 PCB.
2. Begin planning the post-Design-Review hardware expansion (exploring practical user-input / voice-interaction architectures that can attach without disrupting the v1 mainboard baseline).
3. Draft the `STM32G431RBT6` target USB CDC communication layer and test harnesses so firmware is ready once the custom PCB arrives and is assembled.

---

## 4. References

1. ELEGOO, *"5V Stepper Motor 28BYJ-48 and ULN2003 Driver Board User Manual,"* Shenzhen, China, 2020.
2. NXP Semiconductors, *"MFRC522 Standard Performance MIFARE and NTAG Frontend,"* Product Data Sheet, Rev. 3.9, April 2016.
3. Team 17, *"October NFC Breadboard Test Log (`October_NFC_test.json`) & Firmware Commits (`4dae32b–e717c8c`),"* `agentdock-firmware` repository, Oct. 2026.
