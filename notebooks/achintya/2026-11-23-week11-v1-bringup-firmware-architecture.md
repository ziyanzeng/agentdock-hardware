# Week 11 — Fall Break & Lean V1 Bring-Up Firmware Architecture

**Dates:** 2026-11-23 to 2026-11-29  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** Fall Break (Unbudgeted Lab Week) & `v1_bringup` Firmware Architecture Complete

---

## 1. Weekly Objectives

1. Continue embedded firmware development under individual ownership during Fall Break while awaiting TA rework of the `U5` solder joint on `v0.1.0b`.
2. Finalize a lightweight, deterministic bring-up firmware (`v1_bringup/src/`) with crystal-less USB CDC framing, strict safety interlocks, and non-blocking motor/NFC control ready for immediate post-repair flashing.

---

## 2. Session Logs & Record of Work

### 2026-11-23 – 2026-11-29 — `v1_bringup` Firmware Architecture & Safety Interlocks *(Fall Break — Zero Budgeted Hours)*

* **Objectives:** Structure a self-contained, bare-metal bring-up firmware image (`v1_bringup/src/`) that isolates power/USB readiness from motor and NFC execution and prevents hardware backfeeding or runaway coils.
* **Record of Work (Achintya):**
  * **Bare-Metal Execution & Clock Tree (`main.c`):** Rather than introducing an RTOS, I structured the firmware around two clean execution contexts:
    * *`1 ms` SysTick Interrupt (`diag_tick` in `diagnostics.c`):* Checks `USB configured`, `PA15` (`VBUS_PRESENT`), `PB7` (`POWER_FAULT`), enforces the $2\text{ s}$ host keepalive timeout, blinks the heartbeat LED (`PA8`), and advances the stepper one step when due (scheduling delayed steps one interval ahead rather than firing catch-up bursts that would cause missed steps).
    * *Main Loop:* Feeds the $2\text{ s}$ independent watchdog (`IWDG`, $\text{LSI} \approx 32\text{ kHz} / 32$, reload $1{,}999$), consumes one complete USB command line when no reply is `pending`, executes the command, and enters `__WFI()` sleep.
    * *Crystal-Less Clocking:* CPU runs at $16\text{ MHz}$ from internal `HSI16`; Full-Speed USB runs from internal `HSI48` ($48\text{ MHz}$) locked to $1\text{ kHz}$ USB Start-of-Frame (`SOF`) packets via the `CRS` peripheral.
  * **USB CDC Console & Strict Flat JSON Parser (`usb_console.c`, `flat_json.c`):**
    * Chose **newline-delimited flat JSON over USB CDC** (`<= 255` printable ASCII chars per line, `1 KB` interrupt ring buffer, `0483:5740` with MCU UID serial) for bring-up observability so every command echoes its request `id` and `ok: true` strictly acknowledges software execution (not physical drum angle).
    * Implemented session tracking (`DTR` assertion + `generation` counter incremented on disconnect/suspend/reset/overflow to discard partial lines and stop all loads) and a strict parser rejecting nesting, floats, escapes, duplicate keys, and unknown fields (`20{,}000` fuzzed inputs verified with zero crashes).
  * **Layered Hardware Safety & Anti-Backfeed Sequencing (`board.c`, `diagnostics.c`):**
    1. *Pre-Init Safe Latching:* Every control pin's output register is latched `LOW` before switching to output mode so no rail or motor pin glitches on at boot.
    2. *Arming & Keepalive:* Nothing powers on until the host explicitly sends `arm` with `power_checked: true`, followed by keepalives at least every $2\text{ s}$ (paired with the $2\text{ s}$ `IWDG` so keepalive catches a dead host while `IWDG` catches a hung MCU).
    3. *Atomic Pre-Enable Check:* `begin_action()` re-verifies all safety flags with interrupts disabled right before energizing any rail, preventing SysTick disarm races.
    4. *Single-Load Policy (`busy_stop_first`):* Enforces mutual exclusion so the stepper motor and NFC reader rail never run simultaneously, keeping peak draw safely within the $500\text{ mA}$ USB 2.0 descriptor (`bMaxPower = 250`).
    5. *NFC Safe Power-Down:* Before cutting `PB9` (`NFC_EN`), the firmware drives all reader control lines `LOW` and switches `SPI1` pins to analog mode so logic-high GPIOs cannot back-power an unpowered `MFRC522` through its ESD input protection diodes; after each SPI transfer, it also verifies the rail remained powered before raising `CS_N`.

#### Table 1 — `v1_bringup/src/` Module Organization

| Source Module | Responsibility |
| :--- | :--- |
| **`main.c`** | `HSI16` / `HSI48+CRS` clock setup, `IWDG` (`2 s`), main command/reply loop, `__WFI()` |
| **`usb_console.c`** | USB CDC-ACM device stack, `1 KB` RX ring buffer, `DTR`/`generation` link-state resets |
| **`flat_json.c`** | Strict non-nested ASCII JSON parser (duplicate-key & `int32` bounds enforcement) |
| **`diagnostics.c`** | Command dispatcher, `arm`/keepalive safety logic, `diag_tick` stepper engine |
| **`board.c`** | Safe GPIO init, `PB5`/`PB9` rail switching, `GPIOC->BSRR` phase writes, `SPI1` bus & `PA15`/`PB7` checks |
| **`mfrc522.c`** | `MFRC522` driver adapted to V1 guarded `SPI1` / reset / power-gate layer |

---

## 3. Next Steps (Week 12)

1. Verify the TA's `U5` (`TPS259630`) solder rework on `v0.1.0b` and confirm healthy `5V_PROTECTED` and `3V3_LOGIC` rails.
2. Establish `SWD` target connection via J-Link, back up existing Flash, program `v1-bringup-0.1.0`, and verify USB CDC enumeration and passive self-tests.
3. Wire one physical slot (`NFC1`, `Motor1`, `Hall1`) to `v0.1.0b` and run staged team/TA bring-up tests on each peripheral.

---

## 4. References

1. STMicroelectronics, *"RM0440: STM32G4 Series Reference Manual (CRS, IWDG, GPIO BSRR, SPI),"* Rev. 7, 2022.
2. Team 17, *"V1 Bring-Up Protocol & Firmware (`v1-bringup.md` & `v1_bringup/src/`),"* `agentdock-firmware`.
