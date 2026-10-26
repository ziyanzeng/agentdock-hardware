# NFC reset decision before fabrication

[中文](nfc-reset-decision.zh-CN.md) · [USB correction and current checks](README.md) · [LDO schematic](../../pcb/agentslot_g431.kicad_sch)

Reviewed 2026-09-29. **Retain the three push-pull MCU reset outputs and R24–R26 = 100 kΩ to ground. RST must be HIGH while reading. Do not treat the resistors as a guaranteed hardware reset during MCU high impedance.** No additional reset component or PCB net change is justified by the supplied guide. The following is a design review and pre-fabrication verification plan, not a report of physical measurements or implemented firmware.

## Evidence and applicability

The supplied [SunFounder guide, pp.3 and 6](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5531/4411_CN0090%20other%20related%20document%20%281%29.pdf) connects RST to a controllable host pin. Its external wiring drawings do not disclose the purchased HiLetgo B07VLDSYRW module's internal bias network. The HiLetgo product-page lookup did not provide a verifiable internal schematic. An unrelated RC522 board's resistor values are not evidence for these three modules.

The applicable IC limits are in [NXP MFRC522 rev.3.9](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf):

| Item | Datasheet requirement | Location |
| --- | --- | --- |
| Reset function | NRSTPD LOW: hard power-down; rising edge: reset release | Table 3, §8.6.1 |
| Reset pulse | LOW for at least 100 ns | §8.8.1 |
| Startup | Crystal startup plus 37.74 µs internal delay; crystal time is unspecified | §8.8.2 |
| Input levels | HIGH ≥0.7 × PVDD; LOW ≤0.3 × PVDD; leakage ±1 µA | Table 153 |
| Unpowered input limit | Most digital inputs limited to PVDD + 0.5 V maximum | Table 150 |
| Hard power-down outputs | Frozen levels; do not assume MISO becomes high impedance | §8.6.1 |

The [STM32G431 DS12589, Table 54](https://www.st.com/resource/en/datasheet/stm32g431k6.pdf) specifies CMOS VOH ≥ VDD − 0.4 V and VOL ≤0.4 V with VDD ≥2.7 V under its stated load conditions. The conservative 2 mA load envelope used below is no greater than even the table's FT_c condition; ordinary GPIO has an 8 mA condition. Total device current limits still apply.

## Calculation and resulting hardware decision

At nominal 3.3 V, the receiver requires ≥2.31 V for HIGH and ≤0.99 V for LOW. The MCU bounds are ≥2.90 V / ≤0.40 V: **0.59 V nominal static margin in either state**, before harness noise and ground displacement. This is a voltage-budget calculation, not a measured waveform. At the deliberately broad acceptance corners MCU=3.0 V / module=3.6 V, HIGH margin is still 2.60−2.52=0.08 V; such a small margin should not be used as the nominal design point. Both rails originate from the same LDO, with the NFC rail behind U8.

The existing pull-down costs 3.3/100,000 = **33 µA** when driven HIGH. Adding the IC's 1 µA worst-direction leakage gives about 34 µA before any module-specific load. The resistor therefore cannot hold a healthy push-pull output LOW. It provides a bias when no other pull exists, not a reset clamp.

Counterexample: a hypothetical module 10 kΩ pull-up and our 100 kΩ pull-down yield 3.3×100/(10+100)=3.0 V while the MCU is high impedance. That LOW-default claim would be false. With the MCU actively LOW, the same hypothetical pull-up draws only about 0.33 mA. **The 10 kΩ is illustrative, not an identified part on the purchased board.** Our design relies on active reset control and the NFC power-enable default, not on winning a passive resistor divider.

Keep R24–R26 fitted for this revision. Do not add an always-on 3.3 V pull-up: it would introduce a feed path into an unpowered reader. Do not strengthen the pull-down blindly. If pre-fabrication evidence reveals an unusual module reset circuit or unacceptable drive load, revise the bias/driver before release. The existing 0805 resistor footprints permit a value or DNP decision without a copper change; this is not a reason to defer that decision until boards arrive.

## Pin and harness contract

| Mainboard | MCU pin | Bias |
| --- | --- | --- |
| J6.7 `NFC1_RST_N` | PB10 / U1.30 | R24 |
| J7.7 `NFC2_RST_N` | PB11 / U1.33 | R25 |
| J8.7 `NFC3_RST_N` | PB12 / U1.34 | R26 |

Mainboard pins 1–8 are **3V3_NFC_RESERVED, GND, SCK, MOSI, raw MISO, CS, RST, IRQ**. Connect by signal name to each module's printed labels. This is **not a straight-through pin-order assumption**. Module RST reaches IC NRSTPD (IC pin 6); the mainboard reset is header pin 7. Three independent CS-gated U4 MISO buffers remain necessary; resetting one reader is not a substitute for bus isolation.

## Proposed firmware contract

1. Start with U8 OFF. Preload PB10/11/12 output data LOW, then configure push-pull outputs with no internal pull-up. Avoid an output-enable HIGH glitch. Keep SCK/MOSI/CS LOW or high impedance while the reader rail is OFF; disable pull-ups on module-facing inputs.
2. Enable U8 while keeping all resets LOW. After the module rail is stable, establish all CS HIGH/inactive. Hold reset LOW for **1 ms after rail stabilization**, a project choice far above 100 ns.
3. Raise one reset. Allow an initial **50 ms startup budget**, then read identification and test register read/write with bounded retries before RF initialization. Neither 50 ms nor a fixed sleep is a datasheet-guaranteed crystal-startup maximum. Record the observed worst case before release; a timeout must report an error, not silently continue.
4. Initialize each reader independently; keep only one RF field active during the initial three-reader test. LOW reset disables that reader; HIGH is maintained throughout normal reads. Begin SPI at the existing project target of 1 MHz.
5. Before power-off: stop SPI, disable RF, drive all resets LOW, park module-facing outputs LOW or high impedance, then turn U8 OFF. Confirm rail decay and signal levels. MCU reset also needs checking while the switched rail is decaying; passive RST LOW is not guaranteed during that interval.

## Close these checks before ordering the PCB

Use the **already purchased modules and a 3.3 V development board**, with the intended harness, 100 kΩ reset bias and equivalent MISO isolation. No custom mainboard is needed to settle these questions. A direct-wire single-reader experiment does not validate the three-reader buffer/power architecture.

| Check | Acceptance and record | Current evidence |
| --- | --- | --- |
| Received board identity / harness | Record photographs, markings and label-to-wire continuity for all three modules | Not recorded |
| Reset load and bias | Identify pull network by tracing/resistance checks with power removed; powered GPIO drive must meet the level limits at the module, with ≤2 mA steady drive load as this review's conservative bound | Not measured |
| Active reset | At nominal 3.3 V, LOW ≤0.4 V and HIGH ≥2.9 V at the module are practical targets; always satisfy 0.3/0.7 × actual module supply including noise. Observe ≥1 ms commanded pulse | Not measured |
| Startup / recovery | Log successful ID, register write/read and tag read; 100 cold cycles and 100 reset cycles per reader, no unexplained failure. This cycle count is a project screening criterion | Not run |
| Three-reader behavior | All three wired together with CS-gated MISO; each selects and reads independently, including one held in reset | Not run |
| Power switching / MCU reset | Prototype the U8-equivalent rail behavior; scope rail/RST/CS through cold start, shutdown and MCU reset. No sustained signal HIGH into a dead reader rail or unexplained rail lift | Not run |

**Design-level conclusion:** the current push-pull RST topology is compatible with the IC specifications; “RST must always be pulled LOW” is incorrect. **Release-level conclusion:** the exact purchased module bias, harness and startup behavior are still unmeasured. Settle those on existing hardware before fabrication, or obtain an exact vendor internal schematic. Do not mark them passed from ERC, DRC or this calculation.
