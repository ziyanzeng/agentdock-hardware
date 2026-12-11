# Week 08 — Progress Demo, Ten-Leaf Mechanical Pivot & Individual Progress Report

**Dates:** 2026-11-02 to 2026-11-08  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestones:** Progress Demo Completed (`Week of 2026-11-02`) & Individual Progress Report Submitted (`2026-11-05`)

---

## 1. Weekly Objectives

1. Execute the formal ECE 445 **Progress Demo** using our working hardware/firmware setup despite PCB passive shipping delays.
2. Pivot the display mechanics to a more reliable split-flap drum geometry that addresses the print-retention and assembly issues seen in Week 7.
3. Compile and submit the **Individual Progress Report** documenting embedded firmware ownership, Hall-effect modeling, breadboard verification, and schedule mitigation.

---

## 2. Session Logs & Record of Work

### 2026-11-02 – 2026-11-04 — Progress Demo Execution (`NUCLEO-G431KB` Contingency) & Ten-Leaf Mechanical Pivot

* **Objectives:** Demonstrate live single-slot NFC identification and stepper actuation to course staff, and lock in a dependable split-flap mechanism revision.
* **Record of Work:**
  * **Progress Demo (`Week of Nov 2`):** Because shipping backlogs for precision SMD passives kept our `v0.1.0b` mainboard assembly from finishing in time, I pivoted our Progress Demo hardware to the **1-slot `NUCLEO-G431KB` breadboard prototype** (`USART2` Virtual COM Port at `115,200` baud). Working with the team during the demo, we successfully demonstrated end-to-end single-slot `MFRC522` tag reading (`S50` & `NTAG215` awareness) driving `28BYJ-48` half-step actuation to course staff.
  * **Team Pivot to Ten-Leaf Split-Flap Drum (`Nov 3–4`, `R32`):** Following the fragile pin/support issues in earlier 5-leaf prints, the team decided on November 3 to abandon our scratch 5-color geometry and adapt an established, reliable **10-leaf split-flap counter mechanism** (adapted from Thomas H 3D's Printables model `#69603` under `CC BY-NC 4.0` [1]).
    * *Drive & Geometry:* Ziyan adapted the CAD (`R32-A01..A03`) around a **$20\text{T}:60\text{T}$ ($3:1$ reduction, module $0.875$, $35\text{ mm}$ nominal center distance)** gear train, a double-D coupling, a four-screw serviceable top cover, and a simplified flat Hall mast.
    * *State Interleaving & Demo Digit Choice (Team Decision):* Adopting a **10-leaf drum (`0–9`, $36^\circ$ per leaf)** also offered the advantage of **interleaving the 5 planned display states** around the drum to shorten rotation times between updates. For testing simplicity, however, the team decided to map our three core agent session states onto three alternating flaps—digits **`0`, `2`, and `4`** (`0 = Stopped`, `2 = Running`, `4 = Waiting for Input`).

---

### 2026-11-05 – 2026-11-08 — Individual Progress Report & Remaining Assembly Planning

* **Objectives:** Document all individual technical contributions, math derivations, breadboard test datasets, and schedule remediation plans in the Individual Progress Report.
* **Record of Work (Achintya):**
  * **Individual Progress Report (`2026-11-05`):** Authored and submitted `ECE 445: Senior Design — Individual Progress Report` (`mohan19`), consolidating:
    * Pin-budget rationale for the 64-pin `STM32G431RBT6` and `SN74LVC125AD` MISO bus isolation.
    * Magnetic dipole / air-gap modeling justifying the `DRV5023AJELPGMQ1` (`6.9 mT`) choice over ECE store `BI` (`12.3 mT`) stock.
    * `NUCLEO-G431KB` breadboard pinout (`Appendix B`), 8-state half-stepping commutation driver (`Appendix A`), S50/NTAG215 angular bounds (`~45°` coin / `~60°` card, `200 ms` polling recovery), and `$5\text{ V}$` oscilloscope stability (`~180 mA` steady / `~200 mA` peak).
    * v2 voice governing models (4th-order Sallen–Key LPF, `76.8 MHz` `I²S` PLL, `SRAM1` DMA budgets).
    * Workload accounting (`96 h` allocated across `6 h` preliminary circuit/BOM, `28 h` firmware/USB CDC, `22 h` breadboard/testing, `20 h` shared 3D printing, `10 h` integration/docs) and schedule mitigation plan.

---

## 3. Next Steps (Week 9)

1. Complete physical hand-soldering of all remaining precision SMD passives and ICs onto the `v0.1.0b` mainboard as shipments arrive.
2. Port and adapt the Nucleo `MFRC522` NFC and `28BYJ-48` motor drivers onto the actual **64-pin `STM32G431RBT6`** mainboard pinout (`PC0–PC11`, `SPI1`, dedicated `CS/RST/IRQ`, and power-enable pins).
3. Prepare automated tests and bench test harnesses for the custom mainboard's USB firmware ahead of powered hardware bring-up.

---

## 4. References

1. Thomas H 3D, *"Split-Flap Counter – Fully Printable,"* Printables Model `#69603`, CC BY-NC 4.0.
2. A. Mohan, *"ECE 445: Senior Design — Individual Progress Report (`mohan19`),"* University of Illinois Urbana-Champaign, Nov. 5, 2026.
3. Team 17, *"R32 Ten-Leaf Mechanism Adaptation Records (`2026-11-04` – `2026-11-07`),"* `agentdock-hardware`.
