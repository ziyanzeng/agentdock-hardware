# Week 01 — Project Proposal, System Architecture & USB-C Power Feasibility

**Dates:** 2026-09-13 to 2026-09-17  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** Project Proposal (Submitted 2026-09-18)  

---

## 1. Weekly Objectives

1. Establish the high-level product concept, form factor, user experience (UX), and quantitative acceptance criteria (`H1–H3`) for **AgentDock** (Project No. 17).
2. Partition the system into clear host (`S1–S3`) and embedded peripheral (`S4–S7`) subsystems with well-defined electrical, mechanical, and protocol interfaces.
3. Present the initial concept to TA Duan Shiyuan and learn the ECE 445 departmental procurement workflow.
4. Complete the ECE 445 lab soldering assignment and verify Serial Wire Debug (SWD) firmware flashing and target control using an ST-LINK / J-Link probe.
5. Conduct USB Type-C / USB-PD power feasibility research, reconcile subsystem power budgets across the team, and finalize the Project Proposal document.

---

## 2. System Architecture, Diagrams & Design Equations

### 2.1 High-Level Architecture & Physical Concept

AgentDock addresses supervisory cognitive overload when running multiple concurrent AI agent sessions across separate terminal or IDE windows (where interrupted workflows increase stress, time pressure, and effort [1]). Rather than adding another on-screen notification widget, AgentDock provides a **fixed three-slot desktop peripheral** connected to the host PC over a single USB Type-C cable:

* **Host Layer (`S1–S3`):** Agent Session Manager (`S1`) tracks slot-to-project bindings and ordered session states; the Platform Adapter & Checkpoint Builder (`S2`) normalizes native agent lifecycle events and packages context checkpoints; Authorization & Context Storage (`S3`) manages user/project access control and cloud checkpoint storage.
* **Peripheral Layer (`S4–S7`):** Three stationary front-panel NFC reader channels (`S4`) identify 3D-printed project cards; an STM32 microcontroller (`S5`) manages USB communication, safety interlocks, and scheduling; three electromechanical split-flap displays (`S6`) provide persistent room-scale status cues; and a custom USB-C power distribution board (`S7`) regulates and protects the $5\text{ V}$ and $3.3\text{ V}$ rails.

![Figure 1: Workstation setup showing the host computer running native agent sessions alongside the three-slot AgentDock peripheral connected via USB-C, targeting 4–5 m room-scale visibility.](./assets/week01-fig1-workstation-overview.jpg)

**Figure 1.** Workstation concept and room-scale visibility target ($4\text{–}5\text{ m}$). Each slot displays one of five color-coded mechanical flap states: **Running (Green)**, **Waiting for Input (Blue)**, **Warning (Yellow)**, **Error (Red)**, and **Blank / Stopped (White)**.

![Figure 2: Side cross-section of a single split-flap rotor assembly and vertical front-panel NFC card carrier with press-to-release latch.](./assets/week01-fig2-flip-and-nfc-section.jpg)

**Figure 2.** Single-slot mechanical cross-section and stationary NFC carrier orientation. The thin 3D-printed carrier inserts broad-face-forward into a front slot with a snap latch, leaving only a printed project label exposed while keeping the NFC tag stationary adjacent to the internal $13.56\text{ MHz}$ reader antenna.

### 2.2 High-Level Requirements (`H1–H3`)

| ID | Requirement Summary | Quantitative Target |
| :--- | :--- | :--- |
| **H1** | **Card–Project–Display Binding Reliability** | Maintain 3 concurrent bindings; detect $\ge 98\%$ of insertion/removal events across 100 cycles/slot with **zero** wrong-slot assignments. |
| **H2** | **Display Transition Latency** | Reach the commanded stable state within **$15.0\text{ s}$** for $\ge 95\%$ of 100 transitions (including concurrent 3-slot changes across all state pairs), budgeted as $0.35\text{ s}$ host/USB + $13.65\text{ s}$ motion/ramping + $1.00\text{ s}$ settling. |
| **H3** | **Room-Scale Visual Readability** | $\ge 95\%$ state identification across 60 randomized presentations by $\ge 3$ testers at **$4.0\text{ m}$ and $5.0\text{ m}$** ($0^\circ$ and $\pm 30^\circ$ azimuth, $300\text{–}500\text{ lux}$). |

### 2.3 Preliminary Power Budget & Tolerance Equations

#### Equation 1 — USB-C Input Power Ceiling & Current Draw
A standard USB Type-C source advertising $3.0\text{ A}$ at nominal $V_{\text{BUS}} = 5.0\text{ V}$ provides $P_{\text{source}} = 15.0\text{ W}$ [2]. Setting the device connector-level ceiling to $P_{\text{budget}} = 10.0\text{ W}$ leaves a $5.0\text{ W}$ margin, and at the minimum qualified board input voltage $V_{\text{in,min}} = 4.75\text{ V}$:

$$I_{\text{in,max}} = \frac{P_{\text{budget}}}{V_{\text{in,min}}} = \frac{10.0\text{ W}}{4.75\text{ V}} = 2.11\text{ A} < 3.00\text{ A} \quad \text{(Equation 1)}$$

#### Equation 2 — Static Stepper Winding Power Bound (`TS-24BYJ48A-25`)
From the preliminary motor datasheet ($R_{\text{phase}} = 120\,\Omega \pm 10\%$ at $25\,^\circ\text{C}$, unipolar 5-wire common-terminal topology) [3], energizing at most two phases simultaneously across all three slots ($N_{\text{coils}} = 6$) yields nominal and worst-case static coil power:

$$P_{\text{motor,nom}} = 6 \times \frac{V_{\text{nom}}^2}{R_{\text{nom}}} = 6 \times \frac{(5.0\text{ V})^2}{120\,\Omega} = 1.25\text{ W} \quad \text{(Equation 2a)}$$

$$P_{\text{motor,max}} = 6 \times \frac{V_{\text{max}}^2}{R_{\text{min}}} = 6 \times \frac{(5.25\text{ V})^2}{108\,\Omega} = 1.53\text{ W} \quad \text{(Equation 2b)}$$

This leaves $0.47\text{ W}$ of headroom within the $2.0\text{ W}$ motor-branch ceiling to account for driver drops and temperature variation.

#### Equation 3 — Angular Indexing, Step Latency & Pull-In Torque Margin
With a motor step resolution of $\Delta\theta = \frac{5.625^\circ}{25} = 0.225^\circ/\text{increment}$ ($1{,}600\text{ increments/rev}$) [3], each $72^\circ$ state increment requires $320$ steps, and a worst-case 4-state forward transition ($288^\circ$) requires $1{,}280$ steps:

$$t_{\text{move,max}} = \frac{1{,}280\text{ steps}}{100\text{ pps}} = 12.8\text{ s} < 13.65\text{ s motion budget} \quad \text{(Equation 3a)}$$

For a lightweight flap drum ($m = 0.005\text{ kg}$, $r = 0.040\text{ m}$, friction $\tau_f = 0.004\text{ N}\cdot\text{m}$, inertia $J = 8 \times 10^{-5}\text{ kg}\cdot\text{m}^2$) accelerating to $\omega = 0.393\text{ rad/s}$ over $0.2\text{ s}$ ($\alpha = 1.96\text{ rad/s}^2$), required torque with a $2\times$ safety factor is:

$$\tau_{\text{req}} = 2 \left( m g r + \tau_f + J \alpha \right) = 2 \left( 0.005 \times 9.81 \times 0.040 + 0.004 + 8 \times 10^{-5} \times 1.96 \right) = 0.0122\text{ N}\cdot\text{m} \quad \text{(Equation 3b)}$$

This sits below the datasheet minimum pull-in torque of $200\text{ gf}\cdot\text{cm} = 0.0196\text{ N}\cdot\text{m}$ at $100\text{ pps}$ and $5\text{ V}$, though voltage droop below $5\text{ V}$ was flagged as a primary mechanical risk requiring loaded bench testing.

---

## 3. Session Logs & Record of Work

### 2026-09-13 (Sunday) — First In-Person Team Meeting & High-Level Design Lock-In

* **Objectives:** Define the core user problem, compare display and card-selection mechanisms, finalize the physical form factor, and divide the system into subsystems.
* **Record of Decisions & Design Trade-offs:**
  * **Display Mechanism Selection:** Compared RGB LEDs, small OLED/LCD screens, and electromechanical split-flap displays. Selected the **split-flap mechanism** because physical leaf rotation and the audible flap click passively capture attention across a room ($4\text{–}5\text{ m}$ target) without adding screen glare, while retaining its last visual state without continuous display backlight power.
  * **NFC Carrier & Slot Ergonomics:** Rejected loose cards resting on top of a flat reader pad (prone to accidental bumping or slot mix-ups). Designed a **vertical front-panel slot** per display (`Figure 2`) where a 3D-printed card carrier locks in with a press-to-release snap latch, keeping the tag stationary in front of an internal $13.56\text{ MHz}$ reader antenna while only a short project label protrudes below the display.
  * **Tag Metadata Boundary:** Decided that NFC tags (targeting NTAG215, $504\text{ bytes}$ user memory, $\le 400\text{ bytes}$ allocated) will store only non-secret locators (`project_key`, `context_head`, `schema_version`, integrity check) rather than raw credentials, transcripts, or source code.
  * **Visual Aids Created:** Authored the workstation concept illustration (`Figure 1`) and single-slot mechanical/NFC cross-section (`Figure 2`) for the proposal.

### 2026-09-15 (Tuesday) — First TA Meeting & Procurement Onboarding

* **Objectives:** Present the project concept to TA Duan Shiyuan, gather scoping feedback, and learn how to submit parts orders through the ECE 445 department system.
* **Record of Discussion & Takeaways:**
  * Walked TA Duan Shiyuan through the workstation workflow (`Figure 1`), the seven-subsystem architecture (`S1–S7`), and the cross-computer context handoff demonstration plan.
  * **TA Feedback:** Emphasized framing all performance metrics (`H1–H3`) in the proposal explicitly as unverified design targets rather than demonstrated results, bounding motor stall/heating risks, and specifying how power loss or stale mechanical states are communicated to the user (leading to the inclusion of a powered validity cue).
  * **Procurement Workflow:** Learned how to check and pull common passives/LEDs from ECE departmental stock, submit external vendor orders (DigiKey, Mouser, Amazon) through the course procurement system, and plan lead times for course-arranged PCB fabrication and campus 3D printing.

### 2026-09-16 (Wednesday) — Lab Soldering Assignment & SWD / J-Link Bring-Up

* **Objectives:** Complete the mandatory ECE 445 team soldering assignment during lab office hours and gain hands-on experience flashing and debugging a custom MCU PCB over SWD.
* **Setup & Execution:**
  * Soldered all surface-mount and through-hole components onto the assignment PCB during lab office hours, followed by visual inspection under magnification and multimeter continuity checks across power and ground rails prior to energizing.
  * Connected an **STM / J-Link debug probe** to the board's **Serial Wire Debug (SWD)** header (`3V3`, `SWDIO`, `SWCLK`, `GND`, `NRST`).
  * Flashed the test firmware binary, stepped through execution in the debugger, and verified live hardware control during the TA check-off demo.
* **Relevance to AgentDock:** Validated our team's ability to hand-assemble fine-pitch PCB components and established the exact SWD flashing and reset-recovery workflow that will be used on the custom STM32G431 mainboard (`S5`).

### 2026-09-17 (Thursday) — Power Budget Reconciliation, USB-C Feasibility & Proposal Finalization

* **Objectives:** Verify USB Type-C power delivery capabilities on modern host laptops, reconcile individual subsystem power budgets, and complete the Project Proposal document ahead of the Friday, September 18 deadline.
* **USB Type-C & USB-PD Research Findings:**
  * Researched voltage and current guarantees across **USB 2.0**, **USB Type-C Release 2.0**, and **USB Power Delivery (USB-PD)** specifications [2].
  * Confirmed that modern mid-to-high-end laptops and powered USB-C data hubs reliably advertise and supply **$5\text{ V} / 3.0\text{ A}$ ($15.0\text{ W}$)** via native Type-C Configuration Channel (`CC`) current advertisement (`Rp` pull-up), without requiring higher-voltage USB-PD negotiation ($9\text{ V}/15\text{ V}/20\text{ V}$) or an external DC wall adapter.
  * Locked in a **single-cable USB-C architecture** carrying both USB 2.0 Full-Speed data (`D+/D-`) and $5\text{ V}$ `VBUS` power, gated by sink-side $3.0\text{ A}$ source detection so high-current motor and NFC branches remain disabled on under-powered ports.
* **Reconciled System Power Budget (`10.0 W` Ceiling at `5 V` USB-C Input):**

| Subsystem / Branch | Allocated Ceiling (W) | Nominal Current @ 5.0 V (A) | Notes & Basis |
| :--- | :---: | :---: | :--- |
| **Motor & Driver Branches (`S6`, 3 slots)** | $2.0\text{ W}$ | $0.40\text{ A}$ | Covers $1.25\text{ W}$ nominal / $1.53\text{ W}$ max static coil load (`Eq. 2`) + driver drops |
| **NFC Subsystem (`S4`, 3 readers, 1 active RF)** | $4.5\text{ W}$ | $0.90\text{ A}$ | Conservative upper ceiling pending final reader IC selection |
| **MCU, USB & 3.3 V Regulation (`S5` / `S7`)** | $1.0\text{ W}$ | $0.20\text{ A}$ | STM32G4 core, USB FS transceiver, and LDO conversion overhead |
| **Sensors & Validity Indicators (`S6` / `S7`)** | $0.5\text{ W}$ | $0.10\text{ A}$ | Three home-position Hall sensors + powered validity LED |
| **Input Protection & Distribution Losses (`S7`)** | $0.5\text{ W}$ | $0.10\text{ A}$ | Reverse-blocking FET, eFuse, and branch load switches |
| **Unallocated Contingency** | $1.5\text{ W}$ | $0.30\text{ A}$ | Margin for transient spikes and unmodeled losses |
| **Total Reconciled Budget** | **$10.0\text{ W}$** | **$2.00\text{ A}$** | **$5.0\text{ W}$ ($1.0\text{ A}$) margin below $15.0\text{ W}$ ($5\text{ V} \times 3\text{ A}$) source** |

* **Proposal Finalization:** Integrated all subsystem requirements, tolerance calculations, ethical/safety analyses (IEEE Code of Ethics, UIUC DRS guidelines, IEC 62368-1, FCC 47 CFR 15.225), and `Figures 1–4` into the final Project Proposal (`Project No. 17`) for submission on September 18.

---

## 4. Next Steps (Week 2)

1. Select concrete parts for the v0.1.0 BOM—specifically the STM32G431 MCU package, MFRC522 reader modules + NTAG215 tags, `28BYJ-48` + `ULN2003` driver boards, Hall-effect home sensors, and USB-C protection/load-switch ICs.
2. Define the detailed 64-pin MCU interface map, shared SPI1 bus topology (with MISO tri-state isolation), and USB-C power-tree protection thresholds for the Design Document.
3. Acquire a `NUCLEO-G431KB` development board and MFRC522 breakout module to begin breadboard firmware bring-up.

---

## 5. References

1. G. Mark, D. Gudith, and U. Klocke, *"The Cost of Interrupted Work: More Speed and Stress,"* Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '08), 2008, pp. 107–110.
2. USB Implementers Forum, *"USB Type-C Cable and Connector Specification,"* Release 2.0, August 2019.
3. TT MOTOR (HK), *"TS-24BYJ48A-25 Stepping Motor Drawing JL-120-25A,"* Edition A, April 11, 2015.
4. NXP Semiconductors, *"NTAG 213/215/216 NFC Forum Type 2 Tag Compliant IC,"* Product Data Sheet, Rev. 3.2, June 2015.
5. Team 17 (A. Mohan, K. Wiszowaty, Z. Zeng), *"NFC Selector and Flip Display — Project Proposal for ECE 445,"* Revision Sept. 18, 2026 (`project-proposal-revision0918.docx`).