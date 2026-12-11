# Week 01 — Project Proposal, System Architecture & Power Feasibility

**Dates:** 2026-09-13 to 2026-09-18  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** Project Proposal Submitted (`2026-09-18`, Project No. 17)

---

## 1. Weekly Objectives

1. Define the product problem, physical form factor, user workflow, and quantitative acceptance targets (`H1–H3`) for **AgentDock**.
2. Partition the system into host (`S1–S3`) and embedded peripheral (`S4–S7`) subsystems with clear electrical, mechanical, and communication boundaries.
3. Present the initial concept to TA Duan Shiyuan and learn the ECE 445 departmental procurement and fabrication workflow.
4. Complete the ECE 445 team soldering assignment and verify Serial Wire Debug (SWD) flashing and target control.
5. Evaluate power delivery, motor sizing, and microcontroller signal budgets to finalize and submit the Project Proposal.

---

## 2. Session Logs & Record of Work

### 2026-09-13 (Sunday) — First In-Person Team Meeting & Concept Lock-In

* **Objectives:** Align on the core user problem, compare display and card-selection mechanisms, establish the physical form factor, and divide the system into subsystems.
* **Record of Work & Design Decisions:**
  * **Problem Definition (Team):** Supervising multiple concurrent AI agent sessions across separate terminal and IDE windows creates supervisory overhead and missed input prompts (consistent with HCI findings that interrupted work increases stress, time pressure, and effort [1]). Rather than adding another on-screen widget, as a team we converged on a **fixed three-slot desktop peripheral** connected to the host PC over USB-C.
  * **Display Mechanism Selection (Team):** Together we compared RGB LEDs, small OLED/LCD panels, and electromechanical split-flap displays, selecting the **split-flap display** because physical leaf rotation and the audible flap click passively draw attention from across a room ($4\text{–}5\text{ m}$ target) without screen glare, while retaining its last visual state without continuous backlight power.
  * **NFC Slot Ergonomics & Tag Boundary (Team):** We jointly rejected loose cards resting on top of a flat pad (prone to bumping or slot mix-ups) and designed a **vertical front-panel slot** per display (`Figure 2`) where a 3D-printed card carrier locks in with a press-to-release snap latch, keeping the NFC tag stationary in front of an internal $13.56\text{ MHz}$ reader antenna while only a printed project label protrudes below the display. We agreed that tags (targeting NTAG215, $504\text{ bytes}$ user memory, $\le 400\text{ B}$ record budget [4]) will store only non-secret locators (`project_key`, `context_head`, `schema_version`, integrity check) rather than credentials, transcripts, or source code.
  * **Subsystem Partitioning (`S1–S7`):** Together we divided responsibilities into host and peripheral layers:
    * *Host Layer (`S1–S3`):* Agent Session Manager (`S1`) for slot bindings and ordered states; Platform Adapter & Checkpoint Builder (`S2`) for native lifecycle events and context packaging; Authorization & Context Storage (`S3`) for access control and remote checkpoint persistence.
    * *Peripheral Layer (`S4–S7`):* Three stationary NFC reader channels (`S4`); an embedded microcontroller (`S5`) managing USB framing, safety interlocks, and slot scheduling; three electromechanical flip displays (`S6`); and USB-C power distribution and protection (`S7`).
  * **Visual Aids:** Working with the team, I helped prepare the workstation concept diagram (`Figure 1`) and single-slot mechanical/NFC cross-section (`Figure 2`) for the proposal.

![Figure 1: Workstation setup showing the host computer running native agent sessions alongside the three-slot AgentDock peripheral connected via USB-C, targeting 4–5 m room-scale visibility.](./assets/week01-fig1-workstation-overview.jpg)

**Figure 1.** Workstation concept and room-scale visibility target ($4\text{–}5\text{ m}$). Each slot displays one of five color-coded mechanical states: **Running (Green)**, **Waiting for Input (Blue)**, **Warning (Yellow)**, **Error (Red)**, and **Blank / Idle (White)**.

![Figure 2: Side cross-section of a single split-flap rotor assembly and vertical front-panel NFC card carrier with press-to-release latch.](./assets/week01-fig2-flip-and-nfc-section.jpg)

**Figure 2.** Single-slot mechanical cross-section and stationary NFC carrier orientation. The thin 3D-printed carrier inserts broad-face-forward into a front slot with a snap latch, leaving only a project label exposed while keeping the NFC tag stationary adjacent to the internal $13.56\text{ MHz}$ reader antenna.

---

### 2026-09-14 (Monday) — Proposal Architecture & NFC/Display Decoupling

* **Objectives:** Refine the proposal narrative so physical card handling and display actuation are cleanly decoupled before the TA review.
* **Record of Work:**
  * Collaborated with the team to refine the proposal narrative around stationary NFC card slots and independent flip mechanisms so card insertion/retention never interferes with rotor travel or antenna distance.
  * Participated in early component candidate comparisons (without locking final part numbers yet—comparing MCU options such as STM32 vs. ESP32-S3 and NFC front-ends such as ST25R3916B vs. PN532), and helped review the $\le 512\text{ B}$ host-to-MCU USB serial frame budget carrying $\le 400\text{ B}$ tag metadata.
  * Flagged open mechanical questions to resolve in subsequent design calculations: loaded transition time (an early $2\text{ s}$ target appeared aggressive), home-position sensing, gear backlash, and leaf retention.

---

### 2026-09-15 (Tuesday) — First TA Meeting & Procurement Onboarding

* **Objectives:** Present the project concept to TA Duan Shiyuan, gather scoping feedback, and learn the ECE 445 departmental procurement workflow.
* **Record of Discussion & Takeaways:**
  * Walked TA Duan Shiyuan through the workstation workflow (`Figure 1`), seven-subsystem split (`S1–S7`), and two-computer context-handoff demonstration concept.
  * **TA Feedback:**
    1. Explicitly frame all high-level performance metrics (`H1–H3`) in the proposal as **proposed acceptance targets** rather than demonstrated results.
    2. Bound motor stall and coil-heating risks in the electrical/thermal design.
    3. Clarify how power loss or a stale retained mechanical page is communicated to the user—motivating the addition of a separate powered validity indicator.
  * **Procurement Workflow:** Learned how to check and pull common passives/LEDs from ECE departmental stock, submit external vendor orders (DigiKey, Mouser, Amazon) through the course procurement system, and plan lead times for course-arranged PCB fabrication and campus 3D printing.

---

### 2026-09-16 (Wednesday) — Lab Soldering Assignment & SWD / J-Link Bring-Up

* **Objectives:** Complete the mandatory ECE 445 team soldering assignment during lab office hours and gain hands-on experience flashing and debugging a microcontroller PCB over SWD.
* **Setup & Execution:**
  * **Team Soldering & Debug:** Together with Kevin and Ziyan during lab office hours, we soldered all surface-mount and through-hole components onto the assignment PCB; I assisted with visual inspection under magnification and multimeter continuity checks across power and ground rails prior to energizing.
  * Connected an **ST-LINK / J-Link debug probe** to the board's **Serial Wire Debug (SWD)** header (`3V3`, `SWDIO`, `SWCLK`, `GND`, `NRST`), flashed the test firmware binary, stepped through execution in the debugger, and verified live hardware control with the team during the TA check-off demo.
* **Relevance to AgentDock:** Validated our hand-assembly workflow for fine-pitch PCB components and established the SWD flashing, continuity-first power-on, and reset-recovery habits we will carry forward to our custom peripheral mainboard (`S5`).

---

### 2026-09-17 (Thursday) — 5 V USB-C Power Pivot, Power Budget & Proposal Drafting

* **Objectives:** Resolve conflicting power-supply directions, verify USB Type-C current availability on host laptops, reconcile subsystem power allocations, and establish preliminary motor power equations.
* **Record of Work & Equations:**
  * **Power Direction Decision (12 V Rejected → 5 V USB-C Retained):** As a team, we briefly explored a $12\text{ V}$ bipolar-stepper path (NEMA17 with `A4988`/`TMC2209` STEP/DIR drivers), which conflicted with our goal of a single-cable desktop peripheral, and converged back on a **single-cable $5\text{ V}$ USB Type-C architecture** carrying USB 2.0 Full-Speed data (`D+/D-`) and $5\text{ V}$ `VBUS` from a host port or powered hub advertising $3.0\text{ A}$ via native Type-C `CC` pull-up (`Rp`) advertisement, without requiring higher-voltage USB-PD negotiation ($9\text{ V}/15\text{ V}/20\text{ V}$) [2].
  * **Motor Topology & Power Budget Contribution:** Together, we adopted a $5\text{ V}$ five-wire unipolar geared stepper reference (`TS-24BYJ48A-25`, $R_{\text{phase}} = 120\,\Omega \pm 10\%$ at $25^\circ\text{C}$, 1:25 gearbox [3]) driven by four low-side switching channels per motor, and I worked through the USB-C current bound (`Equation 1`), static coil power calculations (`Equation 2`), and our reconciled $10.0\text{ W}$ subsystem power budget (`Table 1`).

#### Equation 1 — USB-C Input Power Ceiling & Current Draw
A USB Type-C source advertising $3.0\text{ A}$ at nominal $V_{\text{BUS}} = 5.0\text{ V}$ provides $P_{\text{source}} = 15.0\text{ W}$ [2]. Setting a conservative connector-level ceiling of $P_{\text{budget}} = 10.0\text{ W}$ leaves $5.0\text{ W}$ of margin; at a minimum qualified board input of $V_{\text{in,min}} = 4.75\text{ V}$:

$$I_{\text{in,max}} = \frac{P_{\text{budget}}}{V_{\text{in,min}}} = \frac{10.0\text{ W}}{4.75\text{ V}} = 2.11\text{ A} < 3.00\text{ A} \quad \text{(Equation 1)}$$

#### Equation 2 — Static Stepper Winding Power Bound (`TS-24BYJ48A-25`)
With at most two phases energized simultaneously per motor across all three slots ($N_{\text{coils}} = 6$) and $R_{\text{nom}} = 120\,\Omega \pm 10\%$ ($R_{\text{min}} = 108\,\Omega$) [3], nominal and worst-case static coil power are:

$$P_{\text{motor,nom}} = 6 \times \frac{V_{\text{nom}}^2}{R_{\text{nom}}} = 6 \times \frac{(5.0\text{ V})^2}{120\,\Omega} = 1.25\text{ W} \quad \text{(Equation 2a)}$$

$$P_{\text{motor,max}} = 6 \times \frac{V_{\text{max}}^2}{R_{\text{min}}} = 6 \times \frac{(5.25\text{ V})^2}{108\,\Omega} = 1.53\text{ W} \quad \text{(Equation 2b)}$$

This leaves $0.47\text{ W}$ of headroom within the $2.0\text{ W}$ motor-branch ceiling for low-side driver drops and resistance variation.

#### Table 1 — Reconciled System Power Budget (`10.0 W` Ceiling at `5 V` USB-C Input)

| Subsystem / Branch | Allocated Ceiling (W) | Nominal Current @ 5.0 V (A) | Notes & Basis |
| :--- | :---: | :---: | :--- |
| **Motor & Driver Branches (`S6`, 3 slots)** | $2.0\text{ W}$ | $0.40\text{ A}$ | Covers $1.25\text{ W}$ nominal / $1.53\text{ W}$ max static coil load (`Eq. 2`) + driver drops |
| **NFC Subsystem (`S4`, 3 readers, 1 active RF)** | $4.5\text{ W}$ | $0.90\text{ A}$ | Conservative upper ceiling pending final reader IC selection |
| **MCU, USB & 3.3 V Regulation (`S5` / `S7`)** | $1.0\text{ W}$ | $0.20\text{ A}$ | Microcontroller core, USB FS transceiver, and regulation overhead |
| **Sensors & Validity Indicators (`S6` / `S7`)** | $0.5\text{ W}$ | $0.10\text{ A}$ | Three home-position sensors + powered validity indicator |
| **Input Protection & Distribution Losses (`S7`)** | $0.5\text{ W}$ | $0.10\text{ A}$ | Reverse-blocking, fault limiting, and branch load switches |
| **Unallocated Contingency** | $1.5\text{ W}$ | $0.30\text{ A}$ | Margin for transient spikes and unmodeled losses |
| **Total Reconciled Budget** | **$10.0\text{ W}$** | **$2.00\text{ A}$** | **$5.0\text{ W}$ ($1.0\text{ A}$) margin below $15.0\text{ W}$ ($5\text{ V} \times 3\text{ A}$) source** |

---

### 2026-09-18 (Friday) — MCU Signal Budget, Motion Timing Revision & Proposal Submission

* **Objectives:** Select a target microcontroller family for the proposal, verify whether the geared stepper meets a realistic display latency target, and submit the final Project Proposal.
* **Record of Work & Equations:**
  * **MCU Candidate Evaluation (Team):** With Ziyan and Kevin, we evaluated `STM32G431RB` (LQFP64) against `STM32L476RG` (retained as an ST NFC-library reference) and `ESP32-S3` (wireless capability unnecessary for a wired USB peripheral). From a conservative pin/signal count (**33 core application signals**: 12 phase outputs, 3 home inputs, 3 shared SPI, 3 CS, 3 IRQ, 3 reset, 3 CC/port control, 2 load/fault, 1 display-valid; **37 signals** including USB `D+/D-` and SWD `SWDIO/SWCLK`, or up to 48 with spares), the team recommended **`STM32G431RB` (LQFP64)** and proposed a `NUCLEO-G431RB` board for early development, noting that alternate-function conflicts and exact pin assignments still require CubeMX review.
  * **Motion Timing & Pull-In Torque Screening (`Equation 3`):** I checked the `TS-24BYJ48A-25` datasheet resolution ($\Delta\theta = 5.625^\circ / 25 = 0.225^\circ/\text{increment}$, or $1{,}600\text{ increments/rev}$) [3]. Each $72^\circ$ state step takes $320$ increments, and a worst-case 4-state forward move ($288^\circ$) takes $1{,}280$ increments:

$$t_{\text{move,max}} = \frac{1{,}280\text{ steps}}{100\text{ pps}} = 12.8\text{ s} \quad \text{(Equation 3a)}$$

  * Because $12.8\text{ s}$ motion alone already exceeds our earlier $2\text{ s}$ assumption, we revised the **`H2` transition target to $15.0\text{ s}$** ($0.35\text{ s}$ host/USB + $13.65\text{ s}$ motion/ramping + $1.00\text{ s}$ settling). For a lightweight drum ($m = 0.005\text{ kg}$, $r = 0.040\text{ m}$, friction $\tau_f = 0.004\text{ N}\cdot\text{m}$, inertia $J = 8 \times 10^{-5}\text{ kg}\cdot\text{m}^2$) accelerating to $\omega = 0.393\text{ rad/s}$ in $0.2\text{ s}$ ($\alpha = 1.96\text{ rad/s}^2$), required torque with a $2\times$ safety factor is:

$$\tau_{\text{req}} = 2 \left( m g r + \tau_f + J \alpha \right) = 2 \left( 0.005 \times 9.81 \times 0.040 + 0.004 + 8 \times 10^{-5} \times 1.96 \right) = 0.0122\text{ N}\cdot\text{m} \quad \text{(Equation 3b)}$$

  * This sits below the datasheet $200\text{ gf}\cdot\text{cm} = 0.0196\text{ N}\cdot\text{m}$ pull-in torque at $100\text{ pps}$ and $5\text{ V}$, though doubling assumed friction gives $\sim 0.0202\text{ N}\cdot\text{m}$ and voltage droop below $5\text{ V}$ invalidates the $5\text{ V}$ guarantee—making loaded bench torque testing a key risk to verify.
  * **High-Level Acceptance Targets (`Table 2`) & Proposal Submission:** Together as a team, we locked the quantitative requirements (`H1–H3`), completed the ethical/safety analyses (IEEE Code of Ethics, UIUC DRS, IEC 62368-1, FCC 47 CFR 15.225), and submitted the **Project Proposal** (`project-proposal-revision0918.docx`, Project No. 17) [5].

#### Table 2 — High-Level Proposal Acceptance Targets (`H1–H3`, Unverified Design Targets)

| ID | Requirement Summary | Quantitative Target |
| :--- | :--- | :--- |
| **H1** | **Card–Project–Display Binding Reliability** | Maintain 3 concurrent bindings; detect $\ge 98\%$ of insertion/removal events across 100 cycles/slot ($200$ events/slot) with **zero** wrong-slot assignments. |
| **H2** | **Display Transition Latency** | Reach the commanded stable state within **$15.0\text{ s}$** for $\ge 95\%$ of 100 transitions (including concurrent 3-slot changes across all ordered state pairs). |
| **H3** | **Room-Scale Visual Readability** | $\ge 95\%$ state identification ($\ge 57/60$ randomized presentations) by $\ge 3$ testers at **$4.0\text{ m}$ and $5.0\text{ m}$** ($0^\circ$ and $\pm 30^\circ$ azimuth, $300\text{–}500\text{ lux}$). |

---

## 3. Next Steps (Week 2)

1. Evaluate and select concrete parts across all peripheral subsystems—confirming the exact microcontroller package and pinout, $13.56\text{ MHz}$ NFC reader IC/module and tag format, geared stepper motor + low-side driver board, home-position sensor, and USB-C protection/regulation ICs.
2. Begin mapping subsystem electrical interfaces, power-tree branches, and preliminary schematic connections ahead of the Design Document.
3. Order or acquire a microcontroller evaluation board (targeting `NUCLEO-G431RB` or an equivalent STM32G4 Nucleo) and an NFC breakout module to start breadboard firmware bring-up.

---

## 4. References

1. G. Mark, D. Gudith, and U. Klocke, *"The Cost of Interrupted Work: More Speed and Stress,"* Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '08), 2008, pp. 107–110.
2. USB Implementers Forum, *"USB Type-C Cable and Connector Specification,"* Release 2.0, August 2019.
3. TT MOTOR (HK), *"TS-24BYJ48A-25 Stepping Motor Drawing JL-120-25A,"* Edition A, April 11, 2015.
4. NXP Semiconductors, *"NTAG 213/215/216 NFC Forum Type 2 Tag Compliant IC,"* Product Data Sheet, Rev. 3.2, June 2015.
5. Team 17 (A. Mohan, K. Wiszowaty, Z. Zeng), *"NFC Selector and Flip Display — Project Proposal for ECE 445,"* Revision Sept. 18, 2026 (`project-proposal-revision0918.docx`).
