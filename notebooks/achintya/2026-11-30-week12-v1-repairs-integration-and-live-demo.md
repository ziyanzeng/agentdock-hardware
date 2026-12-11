# Week 12 — V1 Board Repairs, Live Integration, Demo & Final Presentation

**Dates:** 2026-11-30 to 2026-12-06  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestones:** V1 Single-Slot End-to-End Hardware Demo (`2026-12-04`) & Final Presentation (`2026-12-05`)

---

## 1. Weekly Objectives

1. Recover `v0.1.0b` power after TA rework, connect via `SWD`, flash `v1_bringup`, and resolve any remaining board-level continuity faults discovered during team/TA bring-up.
2. Adapt motor stepping modes, NFC card read/write logic, and homing strategy in firmware based on bench test results and team protocol decisions.
3. Connect the V1 board to host lifecycle hooks for a multi-session, single-slot physical demonstration and deliver the Final Presentation.

---

## 2. Session Logs & Record of Work

### 2026-11-30 (Monday) — `U5` Joint Recovery, SWD Flashing & Passive Self-Test

* **Objectives:** Verify `3.3 V` restoration after TA inspection of `U5`, establish SWD target access, wire one slot (`J6`, `J3`, `J9`), and run passive USB checks.
* **Record of Team & Firmware Work:**
  * **Power Recovery & SWD Flashing:** Following the TA's identification and repair of the poor solder joint on `U5`'s upper-left lead, the $3.3\text{ V}$ supply recovered. Using an onboard SEGGER J-Link on a donor Nordic `nRF52840-DK` (`1050236830`) wired to `J1` (`SWD`), the team verified `STM32G431` `IDCODE 0x20036468` ($128\text{ KB}$ Flash, `UID 0044003930364B1832323833`), backed up factory Flash, and programmed `v1-bringup-0.1.0` (`f9e265adbd5563f6`).
  * **1-Slot Wiring & Passive Result:** Wired one channel (`J6` RC522, `J3` ULN2003 + 28BYJ-48, `J9` Hall probe). `V0.1.0b` enumerated cleanly as USB CDC (`0483:5740`). Passive self-test passed USB and fault checks (`fault_active = false`), but **`vbus_present` read `false`** (`PA15 = 0` confirmed via halted SWD register check), blocking motor and NFC commands through the safety interlock.

---

### 2026-12-01 (Tuesday) — Board Continuity Repairs, Full-Step Motion, NFC R/W & Hall Isolation

* **Objectives:** Diagnose and repair the `VBUS_PRESENT` and NFC power faults with the team/TA, port full NFC read/write and faster stepping into firmware, and test Hall-effect homing.
* **Record of Testing & Firmware Updates (Team Bench Effort; Achintya Firmware Ownership):**
  1. **Firmware `0.2.0` (`e66d055f91ed48e4`) — V1 `nfc_read` Port:** I ported my `mfrc522.c` ISO 14443A UID command (`WUPA` `0x52`, 3-level cascade, `HALT`, stage diagnostics) onto the V1 guarded `SPI1`/reset/rail layer.
  2. **Fault 1 Diagnosed & Repaired (`VBUS_PRESENT` Open Net):** Team multimeter tracing (`R46.1 = 3.5 V`, `U13.2 = 0 V` and `OL`) localized an open connection between the `R45/R46` divider and `U13` pin 2. Installing a same-net jumper wire (`R45.2 → U13.2`) restored `vbus_present = true` across **`20/20` consecutive samples** over $4.935\text{ s}$ (`TP1 = 5.25 V`, `TP3 = 3.28 V`).
  3. **Motor Testing & Firmware `0.3.0` (`805d8bc4a9c1b629`) — Full-Step Mode:** Two $4{,}096$-half-step sequences ran cleanly, and a $7\text{ ms}$ half-step loaded flip-clock run completed in $28.965\text{ s}$. Because the team targeted $\sim 10\text{ s}$ per full revolution, I updated the firmware (`0.3.0`) to add an explicit **two-coil full-step mode** (`3, 6, 12, 9`, $2{,}048$ full steps/rev at $5\text{ ms}/\text{step}$, $10\text{ ms}$ ramp on the first/last $32$ steps, $20\text{ ms}$ pre-step rail power-up). On the loaded bench run (`2,048` full steps at $5\text{ ms}$, hand-supported motor), rotation completed in **$10.62\text{ s}$** (`68` clean status samples, digit $9 \to \sim 9$, $\sim 2.7\times$ faster than half-step).
  4. **Fault 2 Diagnosed & Repaired (`NFC` Supply Break):** Initial `nfc_read` returned `READER_NOT_FOUND` (`VERSION_00_FF`). Timed supply-window probing found `U8` (`TPS22918`) pin 6 `VOUT = 3.30 V` while `C28.1` and `J7.1` sat at $0\text{ V}$, measuring **$130\text{ k}\Omega$** across the `U8.6 → C28.1` PCB path. Adding a same-net jumper (`U8.6 → C28.1`) restored `3.30 V` at the module, returning RC522 version `0x92`, scratch readback `0x55`, and card `UID 67DEC63E` (`ATQA 0x0004`, `SAK 0x08`).
  5. **Firmware `0.4.0` (`8a1fc1b0f1dcbee7`) — Classic Blocks 4/5 Write/Readback:** I implemented UID-checked `MIFARE Classic` block read/write (`Factory Key A = 0xFF×6`, two-phase `0xA` ACK + $16\text{ B}$ readback compare, restricting access strictly to **blocks 4 and 5** so block 0 and sector trailers can never be corrupted). Card `67DEC63E` passed a full **10-transaction backup → write (`AGENTDOCK_TEST_01`) → readback → restore** sequence with zero errors.
  6. **Hall Homing Isolation & Manual-Zero Pivot:** Bench probing on `J9` (and `J11`) showed the connected Hall `OUT` line stuck at **`1.42–1.44 V`** ($\approx 0.40\text{ mA}$ sink across the $4.7\text{ k}\Omega$ pull-up) regardless of magnet position, while disconnecting the purple `OUT` wire at the probe end restored `3.30 V` (reproduced across two probes and two channels). Because root-cause isolation remained unresolved, the team agreed to defer Hall homing for the demo and switch to **manual zero at startup + forward-only open-loop step tracking** (`N_target = 4·round((θ/360°)×2048/4)`, `ΔN = (N_target − N_prev) mod 2048`—4-step rounding keeps electrical phase aligned across moves).
  7. *Evening ASM `ADP1` Check:* A separate ASM adapter integration attempt failed NFC initialization (`0xC0` / `WUPA` timeouts).

---

### 2026-12-02 (Wednesday) — RC522 Module Hardware Defect Discovery

* **Objectives:** Verify whether baseline reflash resolves the late-evening NFC failures.
* **Record of Work:** Team reflash of the verified `0.4.0` image still yielded `INIT_READBACK` (`0x08`). Subsequent physical inspection revealed a **broken SMD capacitor on the RC522 module**, which was reworked/replaced prior to the final demo video run.

---

### 2026-12-03 – 2026-12-05 — End-to-End Native Session Demo & Final Presentation

* **Objectives:** Demonstrate live AI agent sessions driving the single-slot physical split-flap display over custom `v0.1.0b` hardware, record timing logs, and deliver the ECE 445 Final Presentation.
* **Record of Work:**
  * **Live V1 Console & `ADS1` Session-Card Demo (`Dec 4`):** Using the standalone V1 console (`tools/v1_video.py` on `127.0.0.1:8766`), native Codex hooks (`v1_codex_hook.py`, `v1_lifecycle.py`), and the 32-byte **`ADS1`** Classic blocks 4/5 codec (`4 B magic + 16 B UUID + 8 B zero + 4 B CRC32`), the team registered **3 live software sessions** bound to **3 NFC cards** driving **1 physical slot (`NFC1`/`Motor1`)**:
    * `2 = Running` ($72^\circ \to 408$ steps), `4 = Waiting for Input` ($144^\circ \to 820$ steps), `0 = Stopped` ($0^\circ \to 0$ steps); slowest forward return `4 → 2` = $1{,}636$ steps.
  * **Logged Demo Metrics (`commands.jsonl`, `Dec 4`):**
    * **9 / 9** movement-bearing lifecycle commands completed in **$2.460\text{–}8.665\text{ s}$** (mean **$6.113\text{ s}$**, linear fit $t \approx 0.413 + 0.00501 N\text{ s}$, matching $10.67\text{ s}$ predicted vs. $10.62\text{ s}$ measured at $2{,}048$ steps—measuring host state update to logged completion, excluding hook startup and mechanical settling).
    * **21 / 23** explicit card operations succeeded (`2` `READER_NOT_FOUND` at RF enable); **37 / 37** `already_at_target` card-sync checks confirmed cached states without redundant motion.
  * **Final Presentation (`v6`, `Dec 5`):** Delivered the team Final Presentation. My section covered `H1–H3` targets vs. the 1-slot build, Phase 1 breadboard & Phase 2 V1 NFC validation, command completion timing, the live 3-session demo, IEEE I.1/I.5 ethics/attribution, and engineering lessons learned. *(Note: During Q&A prep, we also flagged simplified slide phrasing vs. the actual code—such as `ULN2003` Darlington low-side sink vs. "H-bridge", `0.99 A` `TPS2553` vs. `1.5 A`/`1.97 A` limits, `0.176°/step` vs. `0.18°`, `>= 3` empty polls in `nfc_presence.c` vs. 2-poll target, and uncalibrated 3:1 gear ratio vs. the 2,048-step command model.)*

---

## 3. Next Steps (Week 13)

1. Audit all recorded bench logs (`Nov 30–Dec 4`) and software suites against the original 29 subsystem R&V criteria (`H1–H3`, `S1–S7`).
2. Document all scope reductions, remaining open hardware risks, and unbuilt extensions honestly in the **Final Report** (`Dec 9`).

---

## 4. References

1. Team 17, *"V1 Electrical Bring-Up, Hall Isolation & Native Lifecycle Logs (`2026-11-30` – `2026-12-04`),"* `outputs/v1-debug-2026-12-01/` & `commands.jsonl`.
2. Team 17, *"ECE 445 Team 17 Final Presentation (`v6`),"* Dec. 5, 2026.
