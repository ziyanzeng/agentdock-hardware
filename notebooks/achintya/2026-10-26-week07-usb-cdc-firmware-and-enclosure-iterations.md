# Week 07 — USB CDC Firmware Framing & Enclosure Print Iterations

**Dates:** 2026-10-26 to 2026-11-01  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** Pre-Written USB CDC Framing Core & R29–R31 Enclosure/Control Iterations

---

## 1. Weekly Objectives

1. Author the USB CDC communication framing layer and Python host test harness for the 64-pin `STM32G431RBT6` target in parallel with SMD passive delivery and board soldering.
2. Support team 3D-printing and mechanical fit checks as the enclosure design iterates toward serviceable connectors and card slots.
3. Review mechanical simplification decisions for slot selection controls and card retention.

---

## 2. Session Logs & Record of Work

### 2026-10-26 – 2026-10-29 — Pre-Written USB CDC Framing Core & Host Test Harness

* **Objectives:** Avoid stalling firmware progress while waiting on remaining precision SMD passives for `v0.1.0b` by developing and unit-testing the USB CDC framing and diagnostic protocol in advance.
* **Record of Work (Achintya):**
  * **USB CDC Protocol Core:** Authored the target USB CDC framing module aligned with the Design Document's binary wire contract (`Table 1`, $\le 512\text{ B}$ complete frame) alongside the Python diagnostic console (`tools/nfc_interface.py`) and automated unit tests (`test_interface.py`).
  * **Simulated Framing Verification (`S5-R1` Baseline):** Tested frame boundary enforcement, fragmented packet reassembly, reconnect/epoch invalidation, and keepalive timeouts across $1{,}000$ simulated malformed and boundary packets in Python (`100\%$ rejection of corrupt CRC and syntax errors`).

#### Table 1 — Pre-Written Binary USB CDC Wire Contract (`<= 512 B`)

| Field | Size (Bytes) | Encoding / Purpose |
| :--- | :---: | :--- |
| **Magic / Version / Type** | $2 + 1 + 1$ | ASCII `AS` (`0x41 0x53`); version `1`; enumerated message type (`1–12`) |
| **Payload Length / Sequence** | $2 + 4$ | Little-endian unsigned integers |
| **Payload** | $0\text{–}498$ | Compact UTF-8 JSON object (`<= 498 B`) |
| **CRC** | $4$ | Little-endian CRC-32/ISO-HDLC over the 10-byte header + payload |

---

### 2026-10-29 – 2026-11-01 — Shared Enclosure Print Trials & Control Simplification

* **Objectives:** Print and evaluate early enclosure/display mechanics (`R29–R31`) and simplify user-control and card-slot interfaces based on physical fit feedback.
* **Record of Work (Team Collaboration):**
  * **Control & Slot Simplification (`Oct 29`):** Working as a team to reduce mechanical fragility, we moved away from custom 3D-printed push-push latch mechanisms and complex card ejectors in favor of **four commercial latching buttons** (three slot selectors + one record switch), **five exterior white LEDs** (three slot + two master indicators), and **straight gravity card slots**. Ziyan updated the `R31` control-panel and Voice A PCBs accordingly (`f11f9c0`).
  * **Print Execution & Fit Feedback:** Supported slicing and test-printing enclosure/mechanism assemblies on campus 3D printers (`A12`, `A20`). Physical inspection of these early prints revealed three recurring mechanical issues:
    1. **Fragile retaining pins** on the split-flap rotor/leaf mounts.
    2. **Difficult support-material removal** inside tight leaf pockets.
    3. **Obstructed RC522 header access** once the reader boards were seated inside the housing.
  * Flagged these assembly clearances and connector removal paths as priority mechanical fixes ahead of the upcoming Progress Demo.

---

## 3. Next Steps (Week 8)

1. Prepare and execute the **Week 8 Progress Demo**—falling back to the integrated 1-slot `NUCLEO-G431KB` breadboard prototype if `v0.1.0b` SMD passive deliveries and soldering remain incomplete.
2. Address the fragile rotor retaining pins, support removal, and RC522 header clearance issues identified in the enclosure print trials.
3. Compile all Week 1–8 design calculations, component justifications, breadboard test logs, and schedule updates for the **Individual Progress Report** (`Nov 5`).

---

## 4. References

1. Team 17, *"AgentDock — ECE 445 Design Document,"* §2.7 Binary Wire Format, Oct. 2, 2026.
2. Team 17, *"R29–R31 Serviceable Enclosure & Controls CAD Records (`2026-10-26` – `2026-10-31`),"* `agentdock-hardware`.
