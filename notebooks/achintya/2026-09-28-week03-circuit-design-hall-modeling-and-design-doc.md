# Week 03 — Preliminary Circuit Finalization, Hall Modeling, v1 BOM & Design Document

**Dates:** 2026-09-28 to 2026-10-04  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** Design Document Submitted (`2026-10-02`) & v1 Mainboard Baseline Frozen (`2026-09-29`)

---

## 1. Weekly Objectives

1. Complete the preliminary circuit design and component selection—specifically resolving the $5\text{ V}\to 3.3\text{ V}$ power-regulation path and Hall-effect sensor sensitivity choice.
2. Model magnetic flux drop-off and lateral trip width for our rotor magnet geometry to avoid mechanical collision or angular drift.
3. Support Ziyan in finalizing the custom mainboard PCB layout (`60 × 100 mm`) and compile the complete costed v1 Bill of Materials (BOM).
4. Complete all verification matrices, tolerance analyses, and schedule/cost sections for the October 2 **Design Document**.

---

## 2. Session Logs & Record of Work

### 2026-09-28 – 2026-09-29 — Preliminary Power Circuit Review, Hall Sensor Modeling & PCB Handoff

* **Objectives:** Compare $3.3\text{ V}$ regulation options, finalize discrete protection/switch part selections, and determine the optimal Hall-effect sensor sensitivity before PCB layout freeze.
* **Record of Work & Calculations:**
  * **Preliminary Power Topology Review (`Buck` vs. `LDO`):** Evaluated switching (`AP63203` / `TPS62160`) vs. linear (`LDL1117S33R` SOT-223) $3.3\text{ V}$ regulation in my preliminary circuit design. I recommended the **LDO-based path (`LDL1117S33R`)** for circuit simplicity, low noise, and hand-solderable SOT-223 packaging, while the team bounded its thermal envelope (`Equation 1`) to a provisional **$\le 0.20\text{ A}$ sustained $3.3\text{ V}$ load limit** (since an earlier $0.60\text{ A}$ planning allocation would exceed thermal limits).

#### Equation 1 — LDO Thermal Screening Model (`LDL1117S33R`)
Using $T_A = 40^\circ\text{C}$ internal enclosure ambient and $\theta_{JA} = 120^\circ\text{C/W}$ datasheet reference at stress input $V_{\text{in}} = 5.5\text{ V}$ and $I_{3\text{V}3} = 0.20\text{ A}$:

$$P_{\text{LDO}} = (V_{\text{in}} - 3.3\text{ V}) I_{3\text{V}3} = (5.5 - 3.3)\text{ V} \times 0.20\text{ A} = 0.44\text{ W} \quad \text{(Equation 1a)}$$

$$T_{J,\text{screen}} = T_A + \theta_{JA} P_{\text{LDO}} = 40^\circ\text{C} + (120^\circ\text{C/W})(0.44\text{ W}) = 92.8^\circ\text{C} < 100^\circ\text{C target} \quad \text{(Equation 1b)}$$

  * **Protection & Branch Switching Component Selection:** In my preliminary circuit architecture, I locked in the discrete $5\text{ V}$ input protection and rail-switching ICs going onto the custom PCB:
    * *Input ESD & Reverse Blocking:* `SMF6.0A-T13` TVS, `TPD2E2U06DRLR` USB/CC/Hall ESD arrays, and `LM74700QDBVTQ1` + `AO3404A` ideal-diode FET to block reverse current into the host laptop.
    * *Main Input eFuse:* `TPS259630DDAR` (`R39 = 464\,\Omega` 1% $\to \approx 1.97\text{ A}$ limit; `249k/100k` UVLO $\approx 4.19\text{ V}$; `374k/100k` OVLO $\approx 5.69\text{ V}$; `C16 = 220 nF` slew).
    * *Switched Branches:* `TPS2553DBVR-1` ($R_{42} = 26.1\text{ k}\Omega \to 0.989\text{ A}$ nominal limit, $C_{24} = 220\,\mu\text{F}$ bulk cap) for the three `ULN2003` motor headers (`J3–J5`, default OFF via $100\text{ k}\Omega$ pull-down), and `TPS22918DBVT` for the switched $3.3\text{ V}$ NFC rail (`J6–J8`, default OFF via $100\text{ k}\Omega$ pull-down).
    * *VBUS Digital Sense:* `47k/150k` divider into `SN74LVC1G17DBVT` Schmitt-trigger buffer (`U13`) driving `PA15`.

  * **Hall-Effect Sensor Sensitivity & Dipole Precision Modeling (`Equation 2`):**
    * The ECE Supply Store stocks the low-sensitivity `DRV5023BIQLPGMQ1` (`B_OP = 12.3 mT`) in-house. To verify whether in-house stock would survive 3D-printed mechanical play without colliding with the sensor housing, I modeled the on-axis and lateral magnetic flux drop-off for a $3\text{ mm}$ diameter $\times 1.5\text{ mm}$ thick neodymium disc magnet on a flip drum of radius $R = 25\text{ mm}$ at nominal axial air gap $z = 1.5\text{ mm}$ ($B_{\text{peak}} \approx 60\text{ mT}$):

$$B(r) = B_{\text{peak}}\left(1 + \left(\frac{r}{z}\right)^2\right)^{-1.5} \implies r = z\sqrt{\left(\frac{B_{\text{peak}}}{B_{\text{OP}}}\right)^{2/3} - 1}, \qquad \Theta_{\text{window}} = \frac{2r}{R} \times \frac{180^\circ}{\pi} \quad \text{(Equation 2)}$$

| Variant (`DRV5023` Family) | Typical $B_{\text{OP}}$ | Safe Air-Gap Window | Lateral Trip Width ($2r$) | Angular Window ($\Theta_{\text{window}}$) | Engineering Assessment |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`BA / BI` (ECE Store Stock)** | $12.3\text{ mT}$ | $1.0\text{–}2.5\text{ mm}$ | $4.1\text{ mm}$ | $\sim 9.4^\circ$ | Sharpest precision ($\pm 1$ step), but tight gap creates unacceptable mechanical collision risk. |
| **`AJ / TA` (**Selected**)** | **$6.9\text{ mT}$** | **$1.5\text{–}3.2\text{ mm}$** | **$5.4\text{ mm}$** | **$\sim 12.4^\circ$** | **Optimal balance:** forgiving print clearance with steep enough gradient for dependable homing. |
| **`FA` (High-Sensitivity)** | $3.0\text{ mT}$ | $2.0\text{–}4.2\text{ mm}$ | $7.6\text{ mm}$ | $\sim 17.4^\circ$ | Wide fringing envelope introduces severe angular ambiguity and temperature drift. |

  * **Team Decision:** Based on my flux modeling and tolerance analysis, the team elected to forgo the in-house ECE store `BI` stock and procure the mid-sensitivity **`DRV5023AJELPGMQ1`** (`TO-92-3`, $6.9\text{ mT}$ threshold) paired with radial `3 mm × 2.5 mm` diametric magnets (`9098`).
  * **Mainboard PCB Layout (`2026-09-29`):** Using my finalized component list and preliminary circuit connections, Ziyan completed the custom PCB layout—expanding the board from $50 \times 100\text{ mm}$ to **$60 \times 100\text{ mm}$ (4 copper layers, 117 footprints)**—and promoted the LDO mainboard plus three $12 \times 18\text{ mm}$ remote Hall-probe boards to the **`v0.1.0`** baseline (`31328a9`), including length-matched USB `D+/D−` routing and `100 kΩ` pull-downs on the RC522 `RST_N` lines.

---

### 2026-09-30 – 2026-10-02 — Complete v1 BOM Compilation & Design Document Submission

* **Objectives:** Compile the complete costed v1 BOM, reconcile initial part purchases, update motion models for the selected `28BYJ-48` gearbox, and submit the Design Document.
* **Record of Work:**
  * **Complete v1 BOM Compilation (Team from Achintya's Component List):** Starting from my component list, the team drafted the complete 54-line costed v1 BOM covering all semiconductors, precision 1% resistors, X7R/C0G capacitors, Würth headers, external `28BYJ-48` + `ULN2003` kits, HiLetgo `RC522` kits, `DRV5023AJ` Hall sensors, magnets, `NTAG215` inlays, and 4-layer PCB fabrication (`$146.02` allocated device use / `$247.66` whole-pack procurement / `$338.98` including shipping & tax reserves, plus `$36,000` estimated 288-hour team labor).
  * **Initial Long-Lead Purchases Logged (Team):** Confirmed early team orders/allocations for core modules and silicon: `2× STM32G431RBT6`, `5× 28BYJ-48 + ULN2003` pairs, `3× RC522` modules, `5× DRV5023AJ` sensors, `10×` radial magnets, and `1× NUCLEO-G431` development board (noting `G431RB` availability needs to be checked).
  * **Updated Motion Timing (`28BYJ-48`, `1:64` Nominal Gearbox):** Collaborating with the team, we replaced the proposal's `1:25` motor math with the purchased `28BYJ-48` family parameters ($50\,\Omega \pm 7\%$ winding, $\approx 4{,}096\text{ half-steps/rev}$) [1]. For a five-state ($72^\circ$) display, the worst-case 4-state move is $\lceil 4{,}096 \times 4/5 \rceil = 3{,}277$ half-steps. At $100\text{ pps}$, travel alone takes $32.77\text{ s}$ (failing `H2`); raising the candidate step rate to **$300\text{ pps}$** yields:

$$T_{\text{total}} = T_{\text{host}} + \frac{N_{\text{move}}}{f_{\text{step}}} + T_{\text{ramp}} + T_{\text{settle}} = 0.35 + \frac{3{,}277}{300} + 0.20 + 1.00 = 12.47\text{ s} < 15.0\text{ s (`H2`)} \quad \text{(Equation 3)}$$

  * **Design Document Submission (`2026-10-02`):** Working together across all sections, the team finalized and submitted the **ECE 445 Design Document** defining all 29 subsystem verification procedures (`S1-R1` through `S7-R5`), the $320 \times 100 \times 100\text{ mm}$ provisional enclosure envelope, and the weekly integration schedule.

---

## 3. Next Steps (Week 4)

1. Present the custom mainboard schematic, shared SPI MISO isolation architecture, power-tree protection, and v1 BOM at the **Design Review** and incorporate TA/faculty feedback.
2. Cross-check every v1 BOM line against the ECE Supply Store SMD inventory and external distributors (DigiKey) to prepare our component orders ahead of PCB fabrication delivery.
3. Acquire an STM32G4 Nucleo evaluation board (`NUCLEO-G431RB` or a pin-compatible alternative if out of stock) and an `MFRC522` breakout module to begin breadboard firmware bring-up.

---

## 4. References

1. ELEGOO, *"5V Stepper Motor 28BYJ-48 and ULN2003 Driver Board User Manual,"* Shenzhen, China, 2020.
2. Texas Instruments, *"DRV5023-Q1 Automotive Digital-Switch Hall Effect Sensor,"* Data Sheet SLVSCQ8J, Dec. 2020.
3. STMicroelectronics, *"LDL1117 1.2 A High PSRR Low-Dropout Linear Voltage Regulator,"* Data Sheet DS12022, Rev. 7, Nov. 2020.
4. Texas Instruments, *"TPS2596xx 2.7-V to 19-V, 0.13-A to 2-A eFuse with Integrated FET,"* Data Sheet SLVSEZ6A, June 2020.
5. Team 17 (A. Mohan, K. Wiszowaty, Z. Zeng), *"AgentDock — ECE 445 Design Document,"* Oct. 2, 2026.
