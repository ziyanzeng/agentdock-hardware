# Design progress — R1 review

[中文](zh/design-review.md) · [Home](../README.md)

2026-09-27

**Editable review iteration; not ready for fabrication or powered operation.** The power path and several interfaces are intentionally incomplete because exact parts are unconfirmed.

| Module | Drawn / recorded | Remaining |
|---|---|---|
| MCU / decoupling | U1 + C1–C10; all 64 MCU pins documented; supply/ground nets and clock policy drawn. | External power source and real startup validation remain pending. |
| Motor control | Two ULN2003A functions, 12 phase-control GPIOs, 12 input pull-downs and logical motor harnesses drawn. | Exact SOIC MPN, keyed motor connectors, winding order, current/thermal tests and final high-current routes remain pending. |
| SWD / reset / boot | Custom J1 1×5; SWDIO/SWCLK/NRST/VTref/GND; reset RC and BOOT0 pull-down drawn. | Physical debugger adapter and reset-button MPN remain pending. |
| USB-C | USB4085 footprint from prior assignment, USB data pins and separate CC1/CC2 + DBCC nets drawn; J2 marked candidate/DNP. | Exact connector confirmation, ESD/TVS, VBUS sense, source-current qualification and controlled-impedance routing remain pending. |
| NFC | SPI1, three independent CS/reset/IRQ interfaces, CS pull-ups and reader-specific raw MISO nets drawn. | Buffer exact MPN/package, reader power switch and physical connector order pending; raw MISO nets remain separate. |
| Power / Hall / mechanics | Supply names, reserved enable/fault/Hall GPIOs and missing-block notes recorded. | No LDO, load switch, Hall sensor, final bulk capacitor, final enclosure or assembly model has been selected. |

## Verification

- KiCad 10.0.6; one A2 sheet divided into six regions. 39 symbols; 37 footprints; 343 track segments; 73 vias.
- Native **Update PCB from Schematic** imported 33 footprints with 0 errors and 0 warnings; four proposed M3 holes are board-only. Generic J3–J8 harnesses are excluded from PCB pending exact connectors.
- ERC: **2 errors + 13 warnings**. Undriven 3V3/GND power inputs and reserved/unfinished single-label signals are retained, not hidden by false power flags or exclusions. See [ERC report](../validation/erc_current.rpt).
- Latest native DRC: **0 violations; 0 unconnected items; 0 schematic parity issues**. Types: 0. See [DRC report](../validation/drc_routed.json). These counts cover only imported items; omitted power/connector/buffer blocks are not counted as missing PCB connections.
- No fabrication files have been released. A clean partial-board DRC would not validate missing circuits, USB signal integrity, current capacity or mechanics.

## Remaining imported-board connections

These are unfinished routing tasks, separate from pending part selection.

None reported by KiCad for the imported subset.


## Layout limits

Four copper layers; provisional 50 × 100 mm outline with four M3 holes. F.Cu and B.Cu carry signals; In1 is GND; In2 carries a continuous 3V3 plane. Refill zones after edits. The outline and hole positions are engineering placeholders pending enclosure dimensions. The GND return plane must remain continuous under USB. No impedance-controlled stackup has been specified, USB D+/D− are not yet a released matched pair, and motor power/return widths require the measured current budget. The old assignment USB footprint needs a 0.15 mm local pad clearance; all other clearances retain the project rule. Confirm fabrication support rather than assuming the school’s nominal 6 mil rule accepts 0.15 mm.

## Work method and reproducibility

The project was opened and inspected with native Mac computer use; schematic-to-PCB transfer used KiCad’s GUI. Native KiCad file generation and pcbnew were used for bulk placement/routing, followed by local offline Freerouting 2.4.1, explicit power-plane connections, and actual KiCad ERC/DRC. Freerouting ran from a temporary runtime with analytics and API services disabled. `tools/hw.py verify --record` checks current evidence. Historical one-shot generators are retained locally in ignored `.local/legacy-tools/`; they must not overwrite later manual edits. Save/reload in KiCad after external file edits to avoid overwriting newer files with a stale editor buffer.


## Next steps, in order

1. Freeze USB connector suffix, SOIC driver MPN, 3.3 V regulator, motor/NFC switches, Hall sensor, MISO buffer and all keyed connectors. Verify school stock and actual delivery; update both BOM versions.
2. Bench-test one motor/driver/home-sensor path and one NFC reader; measure winding order/current, ULN voltage drop, reader power and MISO behavior. Run this in parallel with PCB work because the quoted board lead time extends beyond the breadboard demo.
3. Complete power startup/inrush/3 A qualification, protection and connector pinout; add the missing schematic blocks and their exact footprints. Resolve ERC without masking real faults.
4. Reconcile enclosure, module dimensions and manufacturer four-layer stackup; reroute USB and high-current loops, place decoupling directly at supply pins, finish all copper and review return paths.
5. Run ERC, schematic/PCB parity and DRC; inspect 3D fit and independent pin-by-pin review. Only then prepare Gerber/drill/assembly/BOM release package.

Planning dates reported by the user: review Tuesday **2026-09-29 16:00–18:00**; first PCB order cutoff Wednesday **2026-09-30 16:45**. If parts or review are not closed, retain this as R1 and escalate the schedule rather than submit an incomplete board.

## Coverage and 3D evidence

The R1 native CLI DRC reported 0 violations, 0 unconnected items and 0 schematic parity issues; the GUI layout and 3D view were inspected. Five KiCad default advisory categories remain disabled: missing courtyard, track endpoint not centered on via, tuning-profile geometry, symbol footprint-filter mismatch, and footprint type/pad-type mismatch. No per-item DRC exclusions were added. These defaults and manufacturing rules still need review before release.

The R1 native 3D Viewer was inspected, including the DNP USB candidate. [R1 STEP assembly](../mechanical/agentslot_g431_R1_placement.step) is a provisional board/package placement model, not the finished enclosure, external motor or reader assembly.

Key corrections: reserve PB4/PB6 for UCPD instead of motor phases; PA11 is D− and PA12 is D+; US5881 requires at least 3.5 V and is not a direct 3.3 V choice. Confirmed interface functions do not establish exact package/connector MPNs.

Offline routing reference: [official Freerouting CLI documentation](https://github.com/freerouting/freerouting/blob/master/docs/command_line_arguments.md). Temporary tool/runtime files were kept outside the project under `/tmp/`; no system Java installation was made.

## R1 change record

2026-09-27: changed the PCB outline from 100 × 100 mm to 50 × 100 mm and rearranged/rerouted the imported subset. J2 was rotated to face outward and aligned using the library PCB-edge guide; the body overhang is approximately 2.51 mm. A local USB footprint removes off-board silk without changing pads or electrical numbering. Native DRC/parity is 0/0/0; ERC remains 2 errors and 13 warnings. GUI layout and 3D package placement were inspected. The partial layout leaves space for missing blocks but does not prove they will fit without another iteration.
