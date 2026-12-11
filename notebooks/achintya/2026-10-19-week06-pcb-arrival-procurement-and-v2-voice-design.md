# Week 06 — v1 PCB Arrival, Multi-Revision Procurement & v2 Voice Architecture

**Dates:** 2026-10-19 to 2026-10-25  
**Author:** Achintya Mohan (`mohan19`)  
**Team:** Team 17 — Achintya Mohan (`mohan19`), Kevin Wiszowaty (`kevinjw4`), Ziyan Zeng (`ziyanz6`)  
**Teaching Assistant:** Duan Shiyuan  
**Milestone:** v0.1.0b Mainboard Arrival (`2026-10-23`) & v0.2.0 Voice Architecture Design

---

## 1. Weekly Objectives

1. Expand and place E-Shop and DigiKey component orders at sufficient quantities to support both the v1 (`v0.1.0b`) mainboard assembly and upcoming v2 voice-extension hardware.
2. Receive the fabricated custom v1 (`v0.1.0b`) PCB and begin surface-mount assembly as components arrive.
3. Collaborate with the team to design the post-Design-Review **v2 (`v0.2.0`) slot-targeted voice extension**, including evaluating digital (`I²S`) vs. analog (`ADC`) microphone front-ends and deriving the governing filter, clock, and DMA buffer equations.

---

## 2. Session Logs & Record of Work

### 2026-10-19 – 2026-10-21 — Multi-Board Procurement Scaling (`~2×` E-Shop & Bulk DigiKey Orders)

* **Objectives:** Finalize component order quantities ahead of custom PCB delivery while building inventory margin for both the v1 mainboard and the planned v2 voice extension PCB.
* **Record of Work:**
  * **Procurement Scaling (Achintya):** Reviewing our v1 BOM alongside the team's plans for a v2 voice-extension revision, I placed roughly **$2\times$ quantities** for the ECE Supply Store E-Shop components and scaled up our external DigiKey order quantities—increasing passive and discrete volumes to **5-unit and 10-unit price breaks** where economical—so spare stock would cover assembly attrition on the v1 mainboard as well as reuse on the upcoming v2 voice PCB. The scaled DigiKey order totaled **\$43.88**, whereas the E-Shop submission—being a pure component request routed through the TA to the ECE Supply Store—did not include prices.
  * **Order Tracking (`Oct 20–21`):** Tracked incoming external DigiKey shipments—including the `$43.88` scaled parts order and the reconciled `Oct 20` Order `348739` / Department `264690` (`10` MPNs, `13` pieces, `$14.17` item subtotal)—while Ziyan audited BOM coverage across all `113` fitted positions on the v1 mainboard and Hall probes.

---

### 2026-10-22 – 2026-10-25 — v0.1.0b PCB Arrival & v2 (`v0.2.0`) Voice Extension Design

* **Objectives:** Inspect the incoming bare v1 PCB, begin assembly, and establish the electrical architecture and mathematical models for the v2 voice extension.
* **Record of Work & Calculations:**
  * **v0.1.0b Mainboard Arrival (`2026-10-23`):** The fabricated $60 \times 100\text{ mm}$ 4-layer LDO mainboards (silkscreen `Team 17 V0.1.0b 20260929`) arrived, and hand-soldering began with available parts while precision low-tolerance SMD passives remained in transit.
  * **Team v2 Voice Interaction Decisions:** Building on the Design Review feedback to deepen our hardware contribution, the team converged on a modular **slot-scoped voice capture** architecture (`v0.2.0`):
    * Offload audio circuitry, Hall connectors, status LEDs, and physical user-selection controls onto an interchangeable daughterboard linked to a unified $60 \times 100\text{ mm}$ mainboard over a **30-conductor shielded FFC** (`Molex 0150200323`, $0.5\text{ mm}$ pitch, into bottom-contact `Hirose FH12`), preserving the mainboard's core MCU, USB, eFuse, motor, and NFC paths.
    * Keep one shared microphone (`30\text{–}80\text{ cm}$ desk operating distance) and computer-side speech-to-text (`STT`) over the existing single USB-C cable; physically latching slot selectors allow multi-target utterances while freezing the selected target set once recording starts and pausing active motor stepping (maintaining holding current) during capture.
    * Compare two alternative daughterboard topologies (swapped only when unpowered) for engineering evaluation:
      1. **Voice A (`v0.2.1a` — Digital `I²S`):** A $60 \times 60\text{ mm}$ 4-layer daughterboard + $15 \times 20\text{ mm}$ 2-layer microphone carrier (`MIC-A`, 10-way $30\text{ mm}$ FFC with interleaved ground lines) hosting a `PUI Audio DMM-4026-B-I2S-R` digital MEMS microphone powered by a dedicated ultra-low-noise `TI TPS7A2433DBVR` $3.3\text{ V}$ LDO into STM32 `I²S2` (`PF0/PF1/PB15`) via DMA.
      2. **Voice C (`v0.2.1b` — Analog `ADC`):** A $60 \times 100\text{ mm}$ 4-layer board interfacing an electret capsule (`AOM-5024L-HD-R`) through a `MAX9814ETD+T` AGC preamp ($40\text{ dB}$ initial gain, `1:500` attack/release) and a 4th-order Sallen–Key low-pass filter (`TI TLV9062`) into `ADC2_IN17` (`PA4`) at $48\text{ ksample/s}$.
  * **Governing Mathematical Models (Team Modeling & Acoustic Verification Bounds):** Working with the team on the v2 electrical specifications, we derived and checked the filter corners, crystal-less `I²S` clock synthesis, and `SRAM1` DMA budgets (`Equations 1–3`):

#### Equation 1 — Voice C 4th-Order Sallen–Key Low-Pass Filter
Each unity-gain Sallen–Key section obeys:

$$H(s) = \frac{1}{1 + s C_g(R_1 + R_2) + s^2 R_1 R_2 C_f C_g} \quad \text{(Equation 1a)}$$

With Section 1 ($R_1 = R_2 = 6.49\text{ k}\Omega$, $C_f = 3.9\text{ nF}$, $C_g = 3.3\text{ nF}$) and Section 2 ($R_1 = R_2 = 9.09\text{ k}\Omega$, $C_f = 6.8\text{ nF}$, $C_g = 1.0\text{ nF}$):

$$Q_1 = \frac{\sqrt{R_1 R_2 C_f C_g}}{C_g (R_1 + R_2)} \approx 0.544, \qquad Q_2 \approx 1.304 \quad \text{(Equation 1b)}$$

Combined with the $100\,\Omega$ output isolation resistor and $1\text{ k}\Omega / 1\text{ nF}$ ADC anti-aliasing filter, the nominal cutoff is $f_{-3\text{dB}} = 6.778\text{ kHz}$ ($6.366\text{–}7.206\text{ kHz}$ across all $256$ corners with $1\%$ resistors and $5\%$ `C0G` capacitors) with $-44.07\text{ dB}$ attenuation at the $24\text{ kHz}$ Nyquist boundary.

#### Equation 2 — Voice A Crystal-Less `I²S` PLL & Prescaler Synthesis
To synthesize an exact $48.0\text{ kHz}$ audio frame clock ($f_{\text{BCLK}} = 64 \times 48\text{ kHz} = 3.072\text{ MHz}$) from the internal `HSI16` ($16\text{ MHz}$) oscillator while `HSI48 + CRS` handles USB FS:

$$f_{\text{VCO}} = 16\text{ MHz} \times \frac{96}{5} = 307.2\text{ MHz}, \qquad f_{\text{SYSCLK}} = f_{\text{I2S\_CLK}} = \frac{307.2\text{ MHz}}{4} = 76.8\text{ MHz} \quad \text{(Equation 2a)}$$

$$f_{\text{BCLK}} = \frac{76.8\text{ MHz}}{(2 \times \text{I2SDIV}) + \text{ODD}} = \frac{76.8\text{ MHz}}{(2 \times 12) + 1} = \frac{76.8\text{ MHz}}{25} = 3.072\text{ MHz} \implies f_s = 48.000\text{ kHz} \quad \text{(Equation 2b)}$$

#### Equation 3 — `SRAM1` DMA Buffer & Power Allocations
* **Voice A DMA Footprint (`16 KB` `SRAM1` at `0x20000000`):** Two ping-pong $256$-frame stereo buffers ($4{,}096\text{ B}$) + two mono 32-bit unpack buffers ($2{,}048\text{ B}$) + $512\text{ B}$ USB CDC staging = **$6{,}656\text{ B}$ ($40.6\%$ of `SRAM1`)**, giving $5.33\text{ ms}$ ($\sim 409{,}600$ CPU cycles at $76.8\text{ MHz}$) per half-buffer interrupt.
* **Voice C DMA Footprint:** Two $512$-sample 16-bit ADC buffers + staging = **$2{,}560\text{ B}$ ($15.6\%$ of `SRAM1`)**.
* **Audio Budget:** Reserved $80\text{ mA}$ at $5\text{ V}$ ($0.4\text{ W}$; estimated $67\text{ mA}$ for Voice A, $75\text{ mA}$ for Voice C) powered through the dedicated `TPS7A2433` audio LDO.
* *(Status Note: Ziyan completed the KiCad schematics/layouts and BOM reconciliation for the v2 branch `hw/v0.2.0-voice`; all v2 audio boards remain digital design work awaiting future fabrication.)*

---

## 3. Next Steps (Week 7)

1. Continue hand-soldering the `v0.1.0b` mainboard as the backlogged precision SMD passives arrive.
2. Author and unit-test the USB CDC communication stack and framing layer targeting the 64-pin `STM32G431RBT6` while PCB assembly finishes.
3. Support initial 3D-printed enclosure and card-slot fit iterations to verify connector clearance and physical assembly tolerances.

---

## 4. References

1. Analog Devices, *"MAX9814 Microphone Amplifier with AGC and Low-Noise Microphone Bias,"* Data Sheet 19-4234, Rev. 3, 2018.
2. Texas Instruments, *"TLV906x 10-MHz, RRIO, Operational Amplifiers,"* Data Sheet SBOS865D, Oct. 2018.
3. PUI Audio, *"DMM-4026-B-I2S-R Digital Bottom Port MEMS Microphone,"* Data Sheet, 2021.
4. Texas Instruments, *"TPS7A24 200-mA, 18-V, Ultra-Low-IQ LDO Linear Voltage Regulator,"* Data Sheet SBVS331C, Jan. 2020.
5. Team 17, *"Procurement Reconciliation & v0.2.0 Voice Design Review (`2026-10-21` / `2026-10-23`),"* `agentdock-hardware`.
