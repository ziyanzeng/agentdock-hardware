# Design progress — R1 review

> Historical R1/pre-power decision record. The selected current board is [v0.1.0 LDO](../releases/v0.1.0/README.md), 60 × 100 mm, with power/protection/VBUS circuitry included. Earlier missing-circuit lists, dimensions and exports below describe their dated stage; physical validation/procurement obligations still apply.

[中文](zh/design-review.md) · [Home](../README.md) · [Detailed sensor implementation](sensor-implementation.md)

2026-09-28. **Editable review iteration; not ready for fabrication or powered operation.** NFC, Hall and simple peripherals are implemented in this iteration. Regulator, power switches, protection, bulk and VBUS detection remain deferred to the team by user decision.

| Module | Drawn and placed | Remaining |
|---|---|---|
| MCU / debug | STM32G431RBT6, C1–C11, SWD, BOOT0, reset RC, SW1 candidate | Startup and debugger-adapter tests |
| Motors | Three six-pin J3–J5 interfaces to external ULN2003 modules, phase pull-downs, 1 mm bus | Header rating, module polarity, 3.3 V drive and simultaneous move/hold tests |
| USB | Selected USB4085-GF-A with standard assignment footprint, data/CC/DBCC, six square test pads | Current qualification, protection, VBUS sense and impedance review |
| NFC | J6–J8, U4 SN74LVC125AD candidate MISO buffer, C15, CS pull-ups on reader rail, reset/raw-MISO pull-downs | Supply source/switch, connector MPNs, cross-wired harness and three-reader RF/bus tests |
| Hall | J9–J11, 4.7k pull-ups, 220Ω series resistors, DNP 1nF filters; separate 12×18mm probe design | Keyed connector choice, magnetic gap, mount, cable immunity and homing tests |
| Indicators | Four 0805 SMD diagnostic LED candidates with 1k resistors; external validity LED via R34/J12 | Exact LED MPN/source, brightness, panel LED and firmware |
| Power / mechanics | Named rails and reserved control signals; board/package STEP candidates | Complete supply/protection, manufacturer stackup, enclosure and measured fit |

## Current verification

- KiCad 10.0.6, one A2 main schematic with seven functional regions. Main PCB: 78 footprints, 1176 segments, 235 vias; 50×100mm and four copper layers. No logical connectors are excluded from the PCB.
- Main ERC: **3 errors + 3 warnings**. Missing rail sources and the remaining unused control labels stay visible. No fake mainboard supply flags or new exclusions hide these findings.
- Main DRC: **0 active findings, 0 unconnected, 0 schematic parity issues**. The two previously user-approved USB silk-edge exclusions remain recorded.
- Hall probe: **0 ERC errors, 0 ERC warnings, 0 DRC findings, 0 unconnected, 0 parity issues**. Eight physical pads, the two-layer outline and signal/supply widths are checked separately.
- [Verification record](../validation/verification.json) binds both boards to hashes and native reports. Width/pin/outline checks pass only for the circuit that exists. No physical tests or fabrication release have occurred.

## Layout and review scope

F.Cu/B.Cu carry signals. In1 remains the ground reference plane. In2 contains the logic copper zone plus explicit reader-power and signal routes; it is not an uninterrupted solid 3.3V plane. Review the final stackup and current/return paths before release. USB uses the assignment footprint's 0.15mm local pad clearance; other clearances retain the project rules.

To complete the new MCU connections, the user explicitly authorized local rework. MCU-side portions of M2_IN1–M2_IN4, M3_IN1, NFC2_IRQ_N and NFC3_RST_N were rerouted, with one local ground-via connection moved. Pin functions, connectors, USB copper, board dimensions and the width policy were retained. [Copper change evidence](../validation/existing-copper-preservation.json) records the bounded changes. All connections are evaluated by current native DRC/parity, not by router completion messages.

Native computer use inspected the one-sheet schematic, mainboard layout and 3D view, plus the remote probe layout and 3D view. [Mainboard view](assets/mainboard-sensors-3d.png) and [probe view](assets/hall-probe-3d.png) show candidate library geometry, not measured mechanical fit. Standard LED models may display a different colour from the selected candidate. DNP filter models can remain visible in review views.

## Next steps

1. Team selection of regulator, motor/NFC switches, protection, bulk and VBUS detection. Verify the actual Mac/cable's available current and simultaneous three-motor load before PCB order.
2. Freeze connector MPNs and mating harnesses; record school pickup/delivery separately from candidates. NFC headers require cross-wiring by module labels.
3. Bench-test one reader and Hall/motor path, then all three channels. Calibrate one unique home magnet and startup homing followed by step-count positioning.
4. Close enclosure/stackup/USB impedance and current/thermal review; complete the missing power schematic and PCB; rerun checks and independent pin review before any fabrication output.

User planning dates: review on 2026-09-29, 16:00–18:00; first PCB order cutoff 2026-09-30, 16:45. An incomplete design remains a review revision even if a calendar deadline arrives.

## History and method

Earlier R1 iterations reduced the substrate from 100×100mm to 50×100mm, replaced onboard drivers with external-module headers, implemented 1/0.5/0.25mm widths, and restored the unmodified assignment USB footprint with six 4×4mm square probe pads. Historical checks are identified in [validation](../validation/README.md).

Native KiCad files and pcbnew support placement and copper edits; KiCad GUI transferred the schematic to PCB. Offline router output was checked and corrected using native ERC/DRC, not accepted as electrical proof. Existing disabled advisory categories are documented in the validation guide. Local scratch scripts stay ignored; archived one-shot generators must not overwrite manual edits.


The later user-requested R3–R14 placement is now a 3-column × 4-row array, with M1/M2/M3 headings. Its height drops from about 38mm to 11mm; individual 100k 0805 parts and pin assignments are unchanged. Related motor traces and ground stubs were rerouted and old tails removed. The closest left-edge track/via copper is 0.526mm inside Edge.Cuts. Obsolete reservation annotations were removed. See the [native layout screenshot](assets/mainboard-array-layout.png) and [placement details](sensor-implementation.md#motor-pull-down-placement).


The subsequent 0805 LED and central U4/peripheral revision uses three explicit power placement allowances and straighter mixed-layer routing. See [current layout scope and tradeoffs](sensor-implementation.md#central-layout-and-power-placement-allowance) and [Power_Signals view](assets/mainboard-power-signals.png).
