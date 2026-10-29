# R31 controls PCB handoff — 29 October 2026

[中文](README.zh-CN.md)

**Current TA submission:** [Team17 R31 incremental ZIP](../../submissions/Team17_R31_B02-QTY1_B05-QTY4_Controls_Incremental_20261029.zip). It contains only B02 Voice A ×1 and B05 button/LED panel ×4. Both native boards and exported silkscreens carry TEAM17, board ID and R31. The older full/source ZIPs in this directory are retained as pre-label historical snapshots; use the linked incremental ZIP for this submission.

This package replaces the printed latch mechanism with commercial TL2201EEYA switches and adds five white SMD status LEDs on four identical panel PCBs. It contains the saved KiCad 10.0.6 sources, fabrication outputs, assembly BOM, PDFs, STEP models and actual digital review evidence. It is ready for TA review; no order, fabrication, soldering, physical test or complete enclosure acceptance is recorded.

See the [controls/indicator contract](INTERACTION.md) for LED timing, contact/Schmitt polarity, frozen recording targets and manual restart. These are firmware acceptance requirements, not passed physical tests.

## Boards to make

| Board | Bare-board quantity per device | Dimensions | Construction | Fabrication archive |
|---|---:|---|---|---|
| Voice A R31 | 1 | 60 × 60 mm | 4 copper layers, 1.6 mm FR-4 | `voice-a-fabrication.zip` |
| R31 panel | 4 | 30 × 30 mm | 2 copper layers, 1.6 mm FR-4 | `panel-fabrication.zip` |

Voice A copper order is F.Cu / GND / Power_Signals / B.Cu. Panel order is F.Cu / B.Cu. Gerbers and separate plated/non-plated Excellon drill files are included. Drill maps and reports are in `fabrication/`. Use the manufacturer's normal stack-up consistent with the specified layer count and finished thickness; no controlled-impedance requirement is introduced. Quantity in this table means installed boards per device; supplier minimum order quantities are separate.

Mainboard and MIC-A are included in the native source archive only as unchanged interface references. They are not new boards to order in this package. Their PCB, schematic and project hashes match the Prototype 2 source commit `03ce694616a7f1f797079bf53010b97a1a297e06`. Every FFC connector's location, orientation and pin meaning is preserved. The current Voice A footer is **TEAM17 / B02 R31 / 20261029**; the panel legend is **TEAM17 B05 R31**. These two text changes preserve every other native PCB field. The incremental manifest records the final source hashes and fresh CLI checks. The exports and archives in this directory retain their earlier snapshot; their review hashes do not identify the later silkscreen edit.

## Assemble and wire

Use [ASSEMBLY_BOM.md](ASSEMBLY_BOM.md), not the fully populated default panel image, to choose populations. Three Slot panels omit **D2, Q2, R2, R4, R6**. One Master panel fits both channels. This yields **five white LEDs and four latching switches**, not eight LEDs. Every panel's J1 header is mounted on the **back**; all other fitted components are on the front. Voice A headers are on the front.

| Pin number, matched end to end | Panel J1 | Voice A J5 / J6 / J7 | Voice A J8, Master |
|---:|---|---|---|
| 1 | GND | GND | GND |
| 2 | KEY_CONTACT | KEY1 / KEY2 / KEY3 contact | KEY4 contact |
| 3 | 5V_LED | 5V_PROTECTED | 5V_PROTECTED |
| 4 | LED_A_EN | SLOT1 / SLOT2 / SLOT3 LED | POWER_LED_EN |
| 5 | LED_B_EN | GND (unused channel) | REC_LED |

Use four pin-to-same-pin five-conductor harnesses. These are separate from the retained FFCs. Determine orientation from the **square pin-1 pad**, not the apparent left-to-right direction when a board is flipped. Panel pin 1 is at PCB coordinates (70.08, 77) mm; viewed from the component side, pins run right to left. Check harness continuity before applying power. No cable purchase or finished harness is included in the board BOM.

SW1 is TL2201EEYA: released contact 2–1, latched contact 2–3. Pin 2 is the input, pin 3 is ground, and pins 1/4/5/6 are intentionally unconnected. Install according to the vendor drawing and pin numbering; the ribs face the panel's negative-X side. The installed LED cathodes are D1 pad 1 on the left and D2 pad 1 on the right in the component-side view. Q1/Q2 are AO3400A, pin 1 gate / 2 source / 3 drain.

The four-page assembly PDFs are F.Fab, B.Fab, F.Silkscreen and B.Silkscreen, all viewed from the top (back layers are not mirrored). Page 3 is the clearest reference locator. Bottom-side orientation is also shown in the native 3D images. STEP exports use board coordinate (50, 50) mm as their XY origin and are for the subsequent full CAD revision, not a print package.

## What changed and what passed

Voice A J5–J8 become five-pin remote-panel interfaces; R33 supplies the power-indicator gate; the former four local indicators/series resistors and duplicate REC switch are removed. The existing input RC/Schmitt circuitry, reset, debug LEDs, Hall/audio circuits and FFC interfaces are retained. R19 moves locally to clear J8. Detailed drive and power calculations are in [ENGINEERING.md](ENGINEERING.md).

Both native boards were opened, edited and visually reviewed in KiCad PCB Editor and 3D Viewer using computer use. The exported Gerbers were separately loaded into Gerber Viewer: all copper layers, front/back mask, silk, board outlines and both drill sets were reviewed. The six switch pins and the back-mounted header were checked in 3D. The vendor switch model's rotation was corrected in KiCad so that its six leads align with its footprint. A SLOT 1 silk overlap was corrected in KiCad. PDF outputs were rendered and inspected; panel label collisions and low-contrast assembly plots were corrected.

| Check | Panel | Voice A |
|---|---:|---:|
| ERC reported violations | 0 | 0 |
| Native GUI DRC violations / unrouted / parity | 0 / 0 / 0 | 0 / 0 / 0 |
| CLI geometric DRC / unrouted | 0 / 0 | 0 / 0 |
| Raw CLI schematic-parity warnings | 4 | 9 |
| Numbered pins matched against exported schematic netlist | 33 | 218 |

The CLI parity warnings are preserved, not suppressed: panel SW1 pins 1/4/5/6; Voice A J1 pins 2/24, U2 pins 10/12, U4 pins 1/2 and U5 pins 1/2/5. Each is explicitly marked no-connect in the schematic and has the corresponding matching PCB net. The GUI comparison reports zero; the independent exported-netlist comparison confirms every numbered pad's connection. This is a CLI/GUI discrepancy with these intentionally unused pins, not a claim that the CLI report is clean. The exact tool cause has not been demonstrated. No DRC exclusions were added. The inherited ERC ignored categories are single-global-label, four-way-junction, simulation-model and footprint-filter checks; no new ignored categories were added.

`validation/` retains the raw results and native 3D images. `visual-review.json` records the reviewed files; `native-inputs.sha256.json` identifies the saved native inputs and `SHA256SUMS.json` identifies package contents. The final panel schematic refresh changes label font sizes only; the exported electrical net membership and both PCB hashes were verified unchanged.

## Open the editable design

For current editable sources, open repository `pcb/r31/panel/panel.kicad_pro` or `pcb/r31/voice-a/voice-a.kicad_pro` in KiCad 10.0.6 with the standard KiCad libraries installed. The older `AgentDock-R31-native-source.zip` predates the Team17/B02/B05 silkscreen update. Project-local custom libraries and vendor model/datasheet dependencies are bundled. Do not open a loose PCB in a different project's context. Native sources take precedence over pictures.

Digital checks do not establish button fit, LED brightness, harness correctness, FFC continuity, power under firmware load or manufacturing yield. Five LEDs fit the existing extension planning budget by calculation; the whole device still requires physical current measurement. Continue the complete CAD revision using straight posts, beams and plates before any further prototype work.

The [current pin-by-pin wiring table](WIRING.md) covers both FFCs and all four five-conductor panel harnesses. The owner confirms neither FFC is ordered; [selected DigiKey parts](FFC_SELECTION.md) are now recorded. Physical results remain unconfirmed. This assembly reference is outside the pure Gerber TA ZIP.
