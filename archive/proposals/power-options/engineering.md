# Engineering rationale and verification plan

[中文](engineering.zh-CN.md) · [Options](README.md) · [Part sources](procurement.md)

This is an engineering proposal, not measured hardware performance. Datasheet facts, assumptions and calculated estimates are separated below. The exact Mac/cord, purchased motor winding resistance, reader current and enclosure temperature remain unmeasured.

## Load basis and source permission

| Input | Basis |
|---|---|
| Three motors, two phases energized each | Required simultaneous motion; retain continuous holding until mechanical retention is proved |
| Motor resistance | 50 Ω ±7% at 25°C from the [saved ELEGOO 5 V family guide](../../../components/datasheets/28BYJ48/ELEGOO_5V_motor_guide.docx); not this lot's measurement |
| Motor worst-case voltage for sizing | 5.5 V; conservative component envelope, not a claim that USB normally supplies 5.5 V |
| 3.3 V load budget | **Assumed 0.6 A**: MCU 0.15 A + three readers 0.30 A + Hall 0.03 A + LEDs/buffer 0.02 A + margin 0.10 A. These are allocations, not measured or guaranteed per-part maxima. |
| Conversion efficiency | 85% conservative planning assumption; 90% nominal comparison. Validate at actual load/input. |

`Rmin = 50 × 0.93 = 46.5 Ω`; `Imotors ≤ 3 × 2 × 5.5 / 46.5 = 0.710 A` before module LEDs. Ignoring Darlington drop deliberately overestimates coil current. Use **0.8 A motor-branch budget**, then verify cold windings, module LEDs, wiring and motion/hold waveforms. Subzero operation is not qualified by the 25°C resistance reference.

At 4.4 V protected input and 85% efficiency, A's logic input current is `3.3 × 0.6 / (4.4 × 0.85) = 0.529 A`. Total `0.8 + 0.529 + 0.05 = 1.379 A`; with 25% planning margin, **1.724 A**. B draws approximately the output current: `0.8 + 0.6 + 0.05 = 1.45 A`, or **1.813 A** with that margin. These are system budgets, not permission to draw that current.

The [Mac specification](https://support.apple.com/en-us/121553) identifies Thunderbolt 5 ports; it does not guarantee this USB 2.0 device a 3 A contract. Preserve existing STM32 UCPD CC/dead-battery wiring; do not add duplicate Rd resistors. Boot MCU at a low-power setting with both high-load switches OFF. Respect USB default/enumerated limits until valid Type-C current advertisement or a verified **5 V / 3 A PD contract** permits full load. Do not request higher PD voltage. If only 1.5 A is available, full-load mode is inhibited pending a measured lower-load operating policy. Permission removal/suspend must promptly disable high loads. Firmware is not implemented in this hardware study.

## Common power path

```mermaid
flowchart LR
  USB[USB-C VBUS] --> ID[LM74700 + AO3404A ideal diode]
  ID --> EF[TPS259630 eFuse]
  USB --- TVS[SMF6.0A TVS to GND]
  EF --> P[5V_PROTECTED]
  P --> REG[TPS62160 buck / LDL1117 LDO]
  P --> MS[TPS2553-1 motor switch]
  MS --> BULK[220 uF + three external drivers]
  REG --> LOGIC[3V3_LOGIC: MCU / Hall]
  LOGIC --> NS[TPS22918 NFC switch]
  NS --> READERS[Three readers + MISO buffer]
  P --> DET[Divider + Schmitt buffer to PA15]
```

### Input eFuse and TVS

U5 **TPS259630DDAR** is the latch-off, adjustable-OVLO member in an 8-pin SOIC PowerPAD package. All eight perimeter pins have externally visible gull-wing leads. The bottom GND thermal pad remains hidden: it must be soldered, with the standard thermal-via land pattern and an independently reviewed stencil. This replaces the 2 × 2 mm RPW package; it is not a pin-compatible IC substitution. [TI TPS2596 datasheet](https://www.ti.com/lit/ds/symlink/tps2596.pdf).

TPS259630 does not provide the old IC's active reverse-current blocking. U14 **LM74700QDBVTQ1** and Q1 **AO3404A** restore that function before U5. Q1 pin 2/source connects to `VBUS_RAW`; pin 3/drain to `VBUS_IDEAL`; pin 1/gate to U14 GATE. U14 ANODE and EN sense raw VBUS; CATHODE senses VBUS_IDEAL. C31 = 100 nF is between VCAP and ANODE, not ground. C32 = 100 nF bypasses the ideal-diode output / eFuse input. The Q1 body diode conducts toward the load; controlled turn-off opposes current returning to the Mac. Both U14 and Q1 have exposed SOT-23 leads. [TI LM74700](https://www.ti.com/lit/ds/symlink/lm74700-q1.pdf), [AOS AO3404A](https://www.aosmd.com/sites/default/files/res/datasheets/AO3404A.pdf).

R39 = **464 Ω ±1%** replaces the old 1.65 kΩ value. The first-order current-limit estimate is `0.6 V / (656 µA/A × 464 Ω) ≈ 1.97 A`; the manufacturer's nonlinear equation / specified test points govern final limits. The resistor minimum is 459.36 Ω, above the 453 Ω recommended minimum. Using ±10.4% plus 1% resistor tolerance as a screening envelope gives approximately **1.75–2.20 A**, not a measured or guaranteed board trip range. The old 1.65 kΩ setting must not be reused. A's budgeted 1.38 A is below this envelope; the motor-limit plus logic estimate is about 1.66 A, leaving limited worst-case selectivity margin. Validate startup and simultaneous switching. Source permission must cover the upper protection threshold; a 1.5 A advertisement is insufficient for this full-load policy.

R35/R36 = 249 kΩ/100 kΩ and R37/R38 = 374 kΩ/100 kΩ give nominal UVLO **4.188 V** and OVLO **5.688 V** using 1.2 V references, now sensing VBUS_IDEAL. Comparator tolerance, hysteresis, resistor tolerances, cable and ideal-diode drops must be included in bench threshold tests; do not reuse the old IC's corner limits as a TPS2596 guarantee. C16 is changed to **220 nF**: `dV/dt ≈ 20.93 × 2.11 µA / 220 nF = 0.201 V/ms`, about **24.9 ms** to 5 V. Fault output remains wired-OR with the motor fault and pulled up through R40. A latched input fault removes MCU power and requires unplug/replug or an external EN reset; MCU firmware cannot clear U5 in this wiring. The TPS2596 latch follows thermal shutdown during sustained current limiting; it is not identical to the old fast-breaker behavior.

D5 **SMF6.0A-T13** has 6 V stand-off and a quoted 10.3 V pulse clamp, below U5's 21 V absolute-maximum input. It is not designed to absorb sustained higher PD voltages. This remains a **5 V-only USB-C** design. Raw VBUS has 1 µF plus charge-pump/sense capacitance ahead of soft-start; actual inrush and reverse leakage must be tested. As a screening thermal estimate at 1.4 A, Q1 at 25 mΩ dissipates about 49 mW and U5 at 89 mΩ typical about 174 mW; hot resistance and the actual board, not these room-temperature estimates, determine junction temperature.

### Motor switch and bulk capacitor

U7 **TPS2553DBVR-1** uses R42 = 26.1 kΩ ±1%: calculated current-limit minimum/typical/maximum about **0.908 / 0.989 / 1.081 A** from the manufacturer's equations. R41 = 100 kΩ keeps EN low on reset; a fault is latched until explicitly cleared with an enable cycle. Do not automatically retry indefinitely.

C24 **EEE-FK1A221P**, 220 µF ±20%, 10 V, **8 × 6.2 mm**: with motors de-energized, worst simplified charging time is `264 µF × 5.5 V / 0.908 A = 1.60 ms`, below the switch's 5 ms minimum overcurrent deglitch interval. This ignores parasitic/transient details, so it is a screening calculation, not a guarantee. Wait 20 ms after enabling the motor rail before driving coils. At maximum branch limit plus A's budgeted logic input, total is about `1.081 + 0.529 + 0.05 = 1.66 A`, below the new eFuse's roughly 1.75 A screening lower bound; limited margin still requires measured selectivity checks.

For a 0.2 A, 0.2 ms deficit, minimum C = 176 µF gives `ΔV = IΔt/C = 0.227 V`, **plus ESR drop**. The capacitor does not supply steady motor current. Panasonic's 100 kHz impedance/ripple values are not direct low-frequency motor-waveform guarantees. A 1000 µF part could take >6 ms at the same limit and risk latch-off during charging; therefore “larger” is not automatically better. Verify motor-rail droop and reset behavior under all-three phase changes.

### NFC power and signal sequencing

U8 **TPS22918DBVT**, R43 = 100 kΩ default OFF; C26 = 4.7 nF sets an approximately 8–9 ms typical 10–90% rise at 3.3 V. R44 = 100 Ω in the QOD path permits discharge; for an assumed total 100 µF reader capacitance and approximately 25 Ω internal discharge resistance, 90→10% time is about `2.2 × 125 Ω × 100 µF = 27.5 ms`. Actual module capacitors must be measured.

This is one shared NFC rail for all three readers and U4. Before OFF, drive CS/SCK/MOSI/RST low or make them Hi-Z as appropriate; a high driven pin can power a dead reader through its input protection. U4's Ioff only addresses its own pins, not every reader input. After ON wait 30 ms, reset/init readers, and use one RF field at a time initially to assess mutual interference. Current budgeting still assumes all three boards are powered.

### ESD and VBUS presence

U9/U10 **TPD2E2U06DRLR** protect USB D+/D− and CC; U11/U12 protect the three Hall raw signals (one channel unused). Keep connector-to-clamp and clamp-to-ground paths short. These are ESD shunts; there is **no dedicated CC DC short-to-VBUS controller**, and no claim of system ESD compliance. NFC/motor cable conductors do not each receive a clamp in this proposal; TA review must decide the required external-harness test/protection scope.

U13 **SN74LVC1G17DBVT**, powered by 3.3 V, buffers **protected VBUS** into newly assigned **PA15, U1 pin 51**. R45/R46 = 47 kΩ/150 kΩ: ratio 0.7614, about 3.81 V at 5 V; U13 tolerates input up to 5.5 V even though its supply is 3.3 V. With 1% resistors and the 5.89 V upper review envelope, input is below 4.51 V. At 4.07 V and worst 5 µA input leakage, the lower estimate remains about 2.90 V. This exceeds even the datasheet's 4.5 V-supply 2.74 V positive threshold value; interpolation over our actual 3.3 V supply range and startup still merit validation. C30 = 1 nF gives about 35.8 µs nominal RC. The buffer's Ioff avoids the direct-divider back-power problem when its supply is off. It is a digital presence indication, **not VBUS ADC measurement, CC current detection or early guaranteed power-fail warning**. No other MCU assignment changes.

## Option A — preferred conversion

U6 **TPS62160DGKT** supplies the same nominal 3.3 V system rail from a 3–17 V input, with a 1 A output rating. The **DGK VSSOP-8** has exposed gull-wing leads and no hidden exposed pad; do not substitute the DSG WSON version. This is a redesigned functional replacement for unavailable AP63203, **not a drop-in footprint/pin replacement**. [TI TPS62160 datasheet](https://www.ti.com/lit/ds/symlink/tps62160.pdf).

R47/R48 = **49.9 kΩ / 16 kΩ**, so `Vout = 0.8 × (1 + 49.9/16) = 3.295 V`. Feedback-divider current is approximately 50 µA; 1% resistor tolerance alone yields about 3.246–3.346 V, before IC regulation error and FB leakage. VOS senses the output rail; FB connects to the divider midpoint. PG is explicitly unused. C19 remains 10 µF X7R. C20 is now **100 nF VIN-to-GND bypass**, not a bootstrap capacitor. L1 changes to **SRP4020TA-2R2M, 2.2 µH**, in the same family footprint, because the TI LC table supports 2.2 µH with 22/47 µF. C21+C22 remain 2 × 22 µF nominal; effective capacitance must be evaluated after bias and tolerance.

At 5.5 V, nominal 2.25 MHz and Lmin = 1.76 µH, `ΔIL ≈ 3.3 × (1−3.3/5.5)/(1.76µH × 2.25MHz) = 0.333 A`; at 0.6 A load, peak is approximately 0.767 A. This is a **nominal-frequency illustration**, not a guaranteed worst-case ripple bound. The inductor's 6 A saturation / 4 A RMS ratings exceed the datasheet's 2.45 A maximum limit specified at 12 V / 25°C; current-limit and thermal behavior at our actual input still need validation. [Bourns SRP4020TA](https://www.bourns.com/pdfs/SRP4020TA.pdf).

At 0.6 A, output power is 1.98 W. Assumed 90%/85% efficiency implies **0.220/0.349 W** conversion loss; these are planning assumptions, not measured TPS62160 efficiency. Do not add inductor loss again to an efficiency-based total. Keep SW short between pin 7 and L1; keep VIN bypass and PGND close; sense VOS/FB from the output capacitor side and keep the FB loop away from SW. A native connectivity pass does not validate switching stability, ripple, EMI or thermal behavior.

## Option B — conditional conversion

U6 LDL1117S33R, SOT-223 with **tab = output 3.3 V**, plus 10 µF input and 22 µF output. At 0.6 A: `(5−3.3)×0.6 = 1.02 W`; at 5.5 V: **1.32 W**. Using the datasheet's 120°C/W reference-board thermal resistance gives 122/158°C rise, not acceptable at 40°C ambient. PCB-specific copper can improve this, but no thermal claim is established by a footprint.

At 40°C ambient and 125°C junction ceiling, required thermal resistance is ≤83°C/W at 5 V or ≤64°C/W at 5.5 V. A more conservative 100°C target at 5.5 V requires ≤45°C/W. At 0.2 A/5.5 V, loss is 0.44 W and the same reference estimate is 93°C junction. Thus start considering B only when measured sustained 3.3 V load is ≤0.2 A, and still verify enclosure temperature, output-capacitor stability and transient current. The current PCB has no validated thermal spreader. The LDO cannot be justified merely by its “1.2 A” current rating.

## Hall circuit and mechanics retained from the baseline

Three remote **DRV5023AJELPGMQ1** heads, each powered from logic 3.3 V and with 100 nF local decoupling. TO-92 pinout is VCC=1, GND=2, open-drain OUT=3; verify orientation from the exact package drawing. Mainboard J9/J10/J11 are 3.3 V/GND/RAW; 4.7 kΩ pulls each output to 3.3 V, then 220 Ω goes to PA0/PA1/PA2. Optional 1 nF filter capacitors remain DNP pending waveform checks. Added Hall ESD shunts sit on the cable/raw side. Datasheet: [TI DRV5023-Q1](https://www.ti.com/lit/ds/symlink/drv5023-q1.pdf).

One magnet marks one unique mechanical home per slot. Startup may rotate until the Hall transition, then apply calibrated step offsets. This supports recovery after power loss but neither identifies every page while stationary nor supplies holding torque. Magnet polarity/gap, mounting orientation, homing speed, timeout and back-driving under flap load must be tested. Retain energized holding in the power budget until a detent/retention mechanism proves power-off stability.

## Bench and PCB acceptance sequence

1. Measure cold winding resistance, phase/hold current, each reader and full logic current, module capacitance and chosen C-to-C cable drop.
2. On protected bench hardware evaluate regulator output, startup, eFuse thresholds, both load switches, controlled overload/short, power-off leakage and latch reset. Capture waveforms; do not start fault injection on the Mac.
3. Establish actual 3 A advertisement/5 V contract on the specific Mac port in both cable orientations, battery/charger conditions, sleep/wake and reconnect. Inhibit full-load mode when permission is absent.
4. Review the completed routing and any explicitly reported opens; verify USB geometry, ground return, buck loop/FB and LDO thermal copper if B is chosen. Fix active DRC/unconnected warnings; rerun parity and pin invariants.
5. Independently review DDA thermal-pad/stencil geometry, BOM/ratings, effective capacitance, power-up firmware and mechanical fit. Only after electrical, physical and team release checks should fabrication outputs be created.
