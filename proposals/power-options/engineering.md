# Engineering rationale and verification plan

[中文](engineering.zh-CN.md) · [Options](README.md) · [Part sources](procurement.md)

This is an engineering proposal, not measured hardware performance. Datasheet facts, assumptions and calculated estimates are separated below. The exact Mac/cord, purchased motor winding resistance, reader current and enclosure temperature remain unmeasured.

## Load basis and source permission

| Input | Basis |
|---|---|
| Three motors, two phases energized each | Required simultaneous motion; retain continuous holding until mechanical retention is proved |
| Motor resistance | 50 Ω ±7% at 25°C from the [saved ELEGOO 5 V family guide](../../components/datasheets/28BYJ48/ELEGOO_5V_motor_guide.docx); not this lot's measurement |
| Motor worst-case voltage for sizing | 5.5 V; conservative component envelope, not a claim that USB normally supplies 5.5 V |
| 3.3 V load budget | **Assumed 0.6 A**: MCU 0.15 A + three readers 0.30 A + Hall 0.03 A + LEDs/buffer 0.02 A + margin 0.10 A. These are allocations, not measured or guaranteed per-part maxima. |
| Conversion efficiency | 85% conservative planning assumption; 90% nominal comparison. Validate at actual load/input. |

`Rmin = 50 × 0.93 = 46.5 Ω`; `Imotors ≤ 3 × 2 × 5.5 / 46.5 = 0.710 A` before module LEDs. Ignoring Darlington drop deliberately overestimates coil current. Use **0.8 A motor-branch budget**, then verify cold windings, module LEDs, wiring and motion/hold waveforms. Subzero operation is not qualified by the 25°C resistance reference.

At 4.4 V protected input and 85% efficiency, A's logic input current is `3.3 × 0.6 / (4.4 × 0.85) = 0.529 A`. Total `0.8 + 0.529 + 0.05 = 1.379 A`; with 25% planning margin, **1.724 A**. B draws approximately the output current: `0.8 + 0.6 + 0.05 = 1.45 A`, or **1.813 A** with that margin. These are system budgets, not permission to draw that current.

The [Mac specification](https://support.apple.com/en-us/121553) identifies Thunderbolt 5 ports; it does not guarantee this USB 2.0 device a 3 A contract. Preserve existing STM32 UCPD CC/dead-battery wiring; do not add duplicate Rd resistors. Boot MCU at a low-power setting with both high-load switches OFF. Respect USB default/enumerated limits until valid Type-C current advertisement or a verified **5 V / 3 A PD contract** permits full load. Do not request higher PD voltage. If only 1.5 A is available, full-load mode is inhibited pending a measured lower-load operating policy. Permission removal/suspend must promptly disable high loads. Firmware is not implemented in this hardware study.

## Common power path

```mermaid
flowchart LR
  USB[USB-C VBUS] --> EF[TPS259470L eFuse]
  USB --- TVS[SMF6.0A TVS to GND]
  EF --> P[5V_PROTECTED]
  P --> REG[AP63203 buck / LDL1117 LDO]
  P --> MS[TPS2553-1 motor switch]
  MS --> BULK[220 uF + three external drivers]
  REG --> LOGIC[3V3_LOGIC: MCU / Hall]
  LOGIC --> NS[TPS22918 NFC switch]
  NS --> READERS[Three readers + MISO buffer]
  P --> DET[Divider + Schmitt buffer to PA15]
```

### Input eFuse and TVS

U5 **TPS259470LRPWR**, latch-off variant, provides current/OV cutoff, controlled startup and reverse-current blocking. R39 = 1.65 kΩ ±1% selects approximately 2.02 A nominal; the datasheet example spans about 1.8–2.2 A. Thus the source qualification must exceed the maximum protection threshold; this is not a 1.5 A-source policy.

R35/R36 = 249 kΩ/100 kΩ and R37/R38 = 374 kΩ/100 kΩ give approximately 4.19 V UVLO and 5.69 V OVLO using 1.2 V nominal comparator reference. Include comparator and resistor tolerances: roughly 4.07–4.33 V and 5.52–5.89 V for the review envelope; exact rising/falling corners and cable drop must be checked against the current datasheet. Falling hysteresis is separate. C16 = 10 nF gives roughly 0.2 V/ms output rise, about 25 ms to 5 V. ITIMER is open for the fastest fault response; AUXOFF is unused. FLT_N is wired-OR with the motor fault and pulled to logic 3.3 V by 10 kΩ. This reports a fault but cannot identify which switch caused it. U5 EN is set by the input divider, so a latched input fault removes MCU power; recovery requires removing/reapplying input or an external enable reset. MCU firmware can cycle U7, but cannot clear a latched U5 through this wiring.

D5 **SMF6.0A-T13**: 6 V stand-off, quoted maximum pulse clamp 10.3 V. U5's 23 V input rating provides voltage headroom for that specified pulse; parasitic overshoot and actual energy remain untested. This TVS is not designed to absorb sustained 9/12/20 V. It does not make a wrongly negotiated higher-voltage contract safe. Only 1 µF is placed directly on raw VBUS, ahead of the controlled-ramp switch; downstream and module capacitance still need an inrush test. OV recovery behavior can differ from overcurrent latch-off and must be exercised.

### Motor switch and bulk capacitor

U7 **TPS2553DBVR-1** uses R42 = 26.1 kΩ ±1%: calculated current-limit minimum/typical/maximum about **0.908 / 0.989 / 1.081 A** from the manufacturer's equations. R41 = 100 kΩ keeps EN low on reset; a fault is latched until explicitly cleared with an enable cycle. Do not automatically retry indefinitely.

C24 **EEE-FK1A221P**, 220 µF ±20%, 10 V, **8 × 6.2 mm**: with motors de-energized, worst simplified charging time is `264 µF × 5.5 V / 0.908 A = 1.60 ms`, below the switch's 5 ms minimum overcurrent deglitch interval. This ignores parasitic/transient details, so it is a screening calculation, not a guarantee. Wait 20 ms after enabling the motor rail before driving coils. At maximum branch limit plus A's budgeted logic input, total is about `1.081 + 0.529 + 0.05 = 1.66 A`, below the eFuse's 1.8 A example minimum.

For a 0.2 A, 0.2 ms deficit, minimum C = 176 µF gives `ΔV = IΔt/C = 0.227 V`, **plus ESR drop**. The capacitor does not supply steady motor current. Panasonic's 100 kHz impedance/ripple values are not direct low-frequency motor-waveform guarantees. A 1000 µF part could take >6 ms at the same limit and risk latch-off during charging; therefore “larger” is not automatically better. Verify motor-rail droop and reset behavior under all-three phase changes.

### NFC power and signal sequencing

U8 **TPS22918DBVT**, R43 = 100 kΩ default OFF; C26 = 4.7 nF sets an approximately 8–9 ms typical 10–90% rise at 3.3 V. R44 = 100 Ω in the QOD path permits discharge; for an assumed total 100 µF reader capacitance and approximately 25 Ω internal discharge resistance, 90→10% time is about `2.2 × 125 Ω × 100 µF = 27.5 ms`. Actual module capacitors must be measured.

This is one shared NFC rail for all three readers and U4. Before OFF, drive CS/SCK/MOSI/RST low or make them Hi-Z as appropriate; a high driven pin can power a dead reader through its input protection. U4's Ioff only addresses its own pins, not every reader input. After ON wait 30 ms, reset/init readers, and use one RF field at a time initially to assess mutual interference. Current budgeting still assumes all three boards are powered.

### ESD and VBUS presence

U9/U10 **TPD2E2U06DCKR** protect USB D+/D− and CC; U11/U12 protect the three Hall raw signals (one channel unused). Keep connector-to-clamp and clamp-to-ground paths short. These are ESD shunts; there is **no dedicated CC DC short-to-VBUS controller**, and no claim of system ESD compliance. NFC/motor cable conductors do not each receive a clamp in this proposal; TA review must decide the required external-harness test/protection scope.

U13 **SN74LVC1G17DBVT**, powered by 3.3 V, buffers **protected VBUS** into newly assigned **PA15, U1 pin 51**. R45/R46 = 47 kΩ/150 kΩ: ratio 0.7614, about 3.81 V at 5 V; U13 tolerates input up to 5.5 V even though its supply is 3.3 V. With 1% resistors and the 5.89 V upper review envelope, input is below 4.51 V. At 4.07 V and worst 5 µA input leakage, the lower estimate remains about 2.90 V. This exceeds even the datasheet's 4.5 V-supply 2.74 V positive threshold value; interpolation over our actual 3.3 V supply range and startup still merit validation. C30 = 1 nF gives about 35.8 µs nominal RC. The buffer's Ioff avoids the direct-divider back-power problem when its supply is off. It is a digital presence indication, **not VBUS ADC measurement, CC current detection or early guaranteed power-fail warning**. No other MCU assignment changes.

## Option A — preferred conversion

U6 AP63203WU-7 has fixed 3.3 V feedback, 2 A nominal output capability; our target is 0.6 A. C19 = 10 µF/16 V X7R, C20 = 100 nF bootstrap, L1 = **SRP4020TA-4R7M**, C21+C22 = 2 × 22 µF/16 V X5R. Datasheet typical application uses 3.9 µH; **4.7 µH is a deliberate candidate substitution** that must pass stability/transient checks.

At 5.5 V, fmin = 0.9 MHz and Lmin = 3.76 µH, `ΔIL = 3.3 × (1−3.3/5.5)/(3.76µH × 0.9MHz) ≈ 0.390 A`; nominal 0.6 A load gives about 0.795 A peak before transient allowance. The chosen inductor's 3.5 A saturation rating exceeds the regulator's quoted 3.1 A maximum peak limit, but its 2.6 A RMS rating still requires fault/temperature review. Ratings have specific datasheet test conditions.

At 0.6 A, output power is 1.98 W. Assumed 90%/85% efficiency implies conversion loss **0.220/0.349 W**, including losses already represented by efficiency; do not add inductor loss again. This thermal benefit motivates A. Confirm MLCC effective capacitance after DC bias, tolerance and temperature; nominal 44 µF alone is insufficient evidence. Input capacitor current loop and FB sense connection at output capacitor must be redesigned compactly before calling the PCB complete. The present autorouted SW/FB geometry is not a layout endorsement.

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
4. Finish routes and restore opened baseline networks; verify USB geometry, ground return, buck loop/FB and LDO thermal copper if B is chosen. Fix active DRC/unconnected warnings; rerun parity and pin invariants.
5. Independently review RPW land/paste geometry, BOM/ratings, effective capacitance, power-up firmware and mechanical fit. Only after electrical, physical and team release checks should fabrication outputs be created.
