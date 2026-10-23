> Historical proposal: superseded for implementation by [Prototype 2](../../../pcb/prototype2/README.md). Earlier direct-button GPIO, ADC and connector candidates are not the current 30-way expander-based interface.

# Voice control extension: preliminary alternatives

[中文](README.zh-CN.md) · [Current interfaces](../../../docs/interfaces.md)

2026-10-21. Requirements confirmed over three discussion rounds; architecture and parts are **candidates for user review**. No schematic, PCB layout, fabrication order or firmware has been changed for this extension. Quantities below are planning estimates, not an order-ready BOM. Three slots remain the scope.

## Confirmed interaction

- Three mechanically latching slot buttons retain a visible pressed/released position. Several slots can be selected and receive the same dictated instruction.
- One separate momentary record/stop button starts and ends a complete utterance. Slot selection alone does not start recording under this final interaction decision.
- One shared device microphone, 30–80 cm speaking distance. The computer stores audio, performs speech-to-text and handles any spoken response. No dock speaker is required.
- Record start freezes the selected slot set. A debounced selection change during recording blocks automatic submission and requires confirmation; restoring the original selection must not silently clear that condition.
- One external USB-C cable. Two main PCBs connected internally; microphone placement follows acoustic and enclosure tests.
- Motor movement may pause while recording. Pausing steps and switching off coils are different: retain holding torque until the mechanism proves safe unpowered.

Proposed behavior for review: refuse record start with no selected slot or missing host; show a dedicated recording indicator; on a target change retain the clip but require host confirmation; bind targets to slot plus current agent/session identity so card replacement cannot redirect an in-progress command. Stop recording before computer playback to avoid transcribing the response. USB loss/reset clears the recording state even though mechanical selectors remain latched. These edge behaviors are proposals, not previously confirmed decisions.

## Common front-panel circuit

| Part / starting value | Qty | Role and design notes |
|---|---:|---|
| E-Switch **TL2201EEYA** | 3 | Through-hole DPDT On-On latching switch. One pole gives slot state; second pole can drive a selection indicator or remain unused. Cap and enclosure travel remain to select. Do not carry microphone audio through these switches. |
| E-Switch **TL1105AF100Q** | 1 | Separate momentary record/stop switch; new unit, not reuse of the fitted mainboard reset switch. |
| TI **SN74LVC14ADR**, SOIC-14 | 1 | Six Schmitt inverters, four channels for button conditioning. Tie unused inputs to a defined level. Firmware accounts for inversion. |
| 10k 0805 pull-up + 1k 0805 contact-series resistor + 1uF X7R capacitor | 4 sets | Initial asymmetric RC debounce/filter network into Schmitt inputs; final values checked against thresholds, contact current and measured bounce. Require about 20 ms stable state in firmware. |
| **LTST-C170KGKT** + 1k resistor | 1 mandatory, 3 optional | Dedicated recording lamp; optional selected-slot lamps. Recording and selected states must remain distinct. Final brightness/current checked on enclosure. |
| TI **TLV75533PDBVR** + input/output capacitors | 1 + 2–3 | Separate 3.3V voice rail from protected 5V, initially 1uF X7R input/output plus local bulk as needed. Do not parallel its output with the existing LDL1117 rail. Recalculate thermal and startup load. |
| 100nF X7R local bypass | 2–4 | One at each added IC supply plus microphone as required. |
| Hirose **FH12-16S-0.5SH(55)** | 2 | One 16-position, 0.5 mm connector per main PCB; 0.3 mm FFC, bottom contact. Exact FFC length and same/opposite-contact orientation await mechanical design. |
| ESD/series damping/test points | about 4–10 positions | Fit protection where signals are exposed; provision 22–47 ohm damping candidates on clocks, 0-ohm options and ground/power/audio test points. These are not all mandatory populated parts. |

Reference basis: [TL2201 configuration](https://www.e-switch.com/product/tl2201-series-subminiature-pushbutton-switch/), [exact switch drawing](https://configured-product-images.s3.amazonaws.com/2D/specs/TL2201EEYA.pdf), [Schmitt family](https://www.ti.com/lit/ds/scas285z/scas285z.pdf), [LDO](https://www.ti.com/lit/ds/symlink/tlv755p.pdf), [FFC connector](https://www.hirose.com/product/p/CL0586-0531-4-55). TL1105AF100Q and the LED follow existing project selections; this does not establish new stock.

## A. Digital microphone into the existing G431 — first prototype candidate

Path: microphone → I2S/DMA on G431 → framed PCM over the existing USB connection → host audio buffer → STT → selected agents.

Add **PUI DMM-4026-B-I2S-R x1**, 100nF + 1uF bypass, channel-select strap, two source-series clock resistors and an optional data-series footprint. The microphone includes conversion/filtering; it needs no MAX9814 or separate audio ADC. Budget roughly 6–9 audio-specific fitted/support positions beyond the common circuit. A remote microphone carrier would be an additional small PCB, not part of a strict two-PCB count.

The microphone datasheet specifies 24-bit I2S words with 18-bit precision, 1.5–3.6V supply and normal input clock 2.048–4.096MHz. Initial timing target: 48k frames/s, two 32-bit slots, 3.072MHz BCLK, extract the populated slot. Do not assume direct 16k/64-clock operation: 1.024MHz is below the stated normal range. Downsample on the host, or validate a firmware decimator. The same datasheet has a broader timing-table maximum; use the conservative normal-mode range pending clarification. [PUI datasheet](https://puiaudio.com/file/specs-DMM-4026-B-I2S-R.pdf)

Candidate native-pin changes, not yet a pin assignment: **PF0 / I2S2_WS**, **PF1 / I2S2_CK**, **PB15 / I2S2_SD**. PF0/PF1 are currently NC; using them prevents using those pins for an HSE crystal. PB15 currently serves NFC3_IRQ, so move that input to currently unused PC15, retaining EXTI15 for NFC while PB15 becomes audio data. PC13, PC14, PD2 and PB3 can then be reviewed for the four button inputs, PC12 for recording LED; PB3 requires JTAG release while retaining SWD. Poll button states after hardware conditioning: PC13/PC14/PD2 would otherwise conflict with existing PB13/PB14/PA2 EXTI lines. Audio clock generation/tolerance, DMA allocation and actual MCU package must be checked before drawing. PF1 is not an I2C2 clock pin. [ST G431 datasheet, pin/AF tables](https://www.st.com/resource/en/datasheet/stm32g431r8.pdf), [existing net map](../../../docs/interfaces.md)

Suggested 16-way allocation: protected 5V x2, GND x6, BCLK, WS, SD, SLOT1, SLOT2, SLOT3, RECORD, REC_LED. Ground placement separates clocks from controls. Power pins carry only the voice board, not motor current. Cable length and signal quality remain unvalidated.

**Tradeoff:** smallest audio circuit and no USB hub; educational work lies in acquisition, clocking, DMA, buffering and interference measurement. It couples audio firmware to the existing motor/NFC firmware. A framed PCM stream is not automatically an operating-system microphone: implement host ingestion, or separately budget USB Audio Class plus control firmware. This is the leading candidate if a brief acquisition prototype succeeds.

## B. Dedicated USB audio codec behind an internal hub

Path: external USB-C → **Microchip USB2422/MJ** hub → two internal USB devices: G431 control and **TI PCM2912APJTR** audio. Analog microphone → codec. This still uses one external cable.

| Additional part block | Approx. quantity | Function |
|---|---:|---|
| **PCM2912APJTR**, TQFP-32 | 1 | Mono microphone ADC, microphone bias/gain, USB audio engine. No MCU audio packet implementation. |
| **PUI AOM-5024L-HD-R** electret capsule | 1 | Wired microphone can be mounted away from both PCBs; 2.2k bias resistor and AC coupling provisioned, actual bias operating point checked. |
| 6MHz crystal + load caps | 1 + 2 | Codec clock; choose crystal MPN/load after reference-circuit check. |
| Codec support capacitors/resistors/straps | about 15–25 | Start from TI Fig. 37: 1uF, 3.3uF, 100nF, small RF caps and gain/mute/power straps. Review unused headphone outputs instead of copying unnecessary output loads. |
| **USB2422/MJ**, SQFN-24 | 1 | Two-port USB hub; configure actual bus power and non-removable devices. |
| 24MHz crystal + loads, bias resistor, reset/strap and bypass network | about 10–16 | Hub support; follow Microchip reference design. SMBus setup may be required for the chosen power descriptors. |
| **TPS2052BDR** dual USB power switch, provisional | 1 + setting/support parts | Candidate downstream power/overcurrent control; validate enable polarity and limits against the hub. It does not grant additional upstream current. |
| USB ESD + internal USB interconnects | about 2–4 packages plus cable | Budget protection and controlled differential paths. Prefer a short USB-rated twisted/shielded pair for board-to-board USB; the control/power FFC remains separate unless its impedance is engineered. |

[TI codec/reference circuit](https://www.ti.com/lit/pdf/sles230), [Microchip hub/reference](https://ww1.microchip.com/downloads/en/devicedoc/00001726b.pdf), [microphone](https://puiaudio.com/file/specs-AOM-5024L-HD-R.pdf), [power switch](https://www.ti.com/product/TPS2052B).

**Tradeoff:** audio enumeration and sample transport are handled by the codec, reducing G431 audio work; the computer sees control and audio as separate devices. The costs are two new major ICs, two crystals, more passives, hub configuration and more USB/power verification. QFN hub assembly is harder. Existing mainboard D+/D− currently connect directly to G431: they cannot be paralleled with the codec. The new connector/hub location needs a deliberate reroute. Keep the one upstream Type-C attach/current-detection path; do not add duplicate Rd terminations.

Power is a selection gate: a hub does not increase the current available from the computer, and a bus-powered USB 2.0 topology may constrain downstream-device declarations. Reconcile upstream Type-C permission, hub/codec descriptors, suspend, motor peaks and inrush before choosing this route. A separate voice LDO protects the old 3.3V thermal budget but does not solve total USB power. Codec/headphone capability does not add a speaker to scope.

## C. Analog front end into the G431 ADC

Path: **AOM-5024L-HD-R x1 → MAX9814ETD+ x1 → analog low-pass/buffer → G431 ADC/DMA → existing USB → host**.

Plan a 2.2k microphone bias resistor; input coupling capacitor; MAX9814 supply/bias decoupling, AGC timing capacitor, threshold divider and gain/attack-release straps (about 8–12 passives). Add **TLV9062IDR x1** as an optional low-noise buffer/two-pole active low-pass stage, with about 4–6 R/C positions. Initial design target is 6–7kHz passband for 16k sample/s; final filter order/values and rejection need calculation. Provide ADC input series resistance, defined DC bias and a clamp strategy consistent with 0–3.3V input. MAX9814 output is biased; do not blindly AC-couple it into an unbiased ADC pin. [MAX9814](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX9814.pdf), [TLV9062](https://www.ti.com/product/TLV9062).

**PF0 / ADC1_IN10** is a currently NC analog-input candidate, avoiding the need to reclaim a motor output. This sacrifices PF0 HSE use; verify input sampling-time/source-impedance requirements. Keep the small microphone-level analog path short and shielded; put amplification near the capsule if it is remote. [ST pin table](https://www.st.com/resource/en/datasheet/stm32g431r8.pdf)

**Tradeoff:** substantial analog work—bias, gain, filtering, ADC/reference noise and measured transfer response—and no hub. It has the greatest analog noise/clipping/calibration exposure. MCU ADC words placed in a 16-bit container do not become 16-bit audio resolution. MAX9814 AGC may amplify room noise or pump between phrases; start with its lowest 40dB gain option and measure. Favor this route only if analog design is an explicit project learning objective.

## Comparison and acceptance proposal

| Dimension | A: I2S + G431 | B: hub + USB codec | C: analog + G431 |
|---|---|---|---|
| Audio hardware burden | Low–medium | Highest | Medium |
| New MCU audio firmware | High | Low | High |
| Existing mainboard changes | Pin reroute + FFC | USB topology + power/FFC | ADC input + FFC |
| Main risk | Clock/DMA/USB scheduling | USB power/topology, assembly | Analog noise/gain/filtering |
| Strongest justification | Acquisition and integrated firmware | Dedicated audio subsystem | Analog sensing circuit design |

At 48k mono/16-bit, payload is 96kB/s; at 16k it is 32kB/s. A 60-second 16k clip is 1.92MB. G431 has 32KB SRAM, so stream audio continuously into host storage while recording and submit the complete clip to STT after stop. Do not store an entire utterance in MCU RAM. Packet sequence, overflow reporting and timestamps are needed for A/C. Available flash/RAM/USB endpoints must be measured in the actual firmware build; raw bus bandwidth alone is not an acceptance test.

Proposed bench targets, for user/TA review: all seven nonempty slot masks route correctly; 100 button cycles produce no duplicate record transitions; zero unintended submission after target change/USB loss; 60 seconds without missing audio blocks; at 30/50/80cm, at least 18 of 20 agreed commands retain the intended meaning using a fixed STT configuration. Compare motors stationary/holding/moving and computer playback. Check microphone startup and mechanical click noise before displaying RECORDING. Measure 5V/3.3V current, droop and temperature in the final power topology. These targets are not achieved results or course-approved criteria.

Recommendation: prove A's microphone-to-host path first, keep B as the standard USB-audio alternative, and retain C for an analog-heavy direction. Confirm with the professor that the measured sensing, conditioning, interfaces and verification satisfy the requested hardware contribution; extra IC count alone cannot establish that. Microphone placement should be tried at the upper/front enclosure face with an acoustic opening and mechanical isolation, away from motor frames and hard button mounting. A remote digital microphone requires a carrier/FFC; the electret capsule in B/C can use wires while keeping two principal PCBs.

No live distributor quote or inventory reservation was performed for this proposal. Popular ICS-43434 is excluded from new-design recommendations because [TDK's product page marks it EOL](https://www.invensense.tdk.com/en-us/products/microphone/ics-43434). All exact order suffixes, footprint pins, caps, crystals, FFC and power limits still need final schematic review after architecture approval.
