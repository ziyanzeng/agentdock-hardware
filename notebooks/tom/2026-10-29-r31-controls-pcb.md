# 2026-10-29 — R31 controls PCB and native visual review

[中文](2026-10-29-r31-controls-pcb.zh-CN.md)

- Event date: 2026-10-29, America/Chicago; active chat and saved tool evidence.
- Recorded on: 2026-10-29.
- Contributions: Tom set the scope and corrected the workflow; Codex implemented, inspected and packaged the digital changes. No other person's attendance, labor hours or measurements are inferred.
- Evidence: owner decision, native implementation, calculation and digital checks. No physical test.

## Objective and decisions

Prioritize only LED/commercial-latching-button PCB changes, package for TA, then simplify the complete assembly into straight posts/beams/plates. Preserve all FFC positions/orientations/pin meanings and unrelated circuits. No further prototype work before whole CAD simplification. P06 is withdrawn; P05's physical feedback was negative. RC522/NFC are in hand; FFCs are not reported received. White LEDs must be simple DigiKey SMD parts with compatible drive and modest load.

## Completed PCB work

Created the R31 native set from Prototype 2 source commit 03ce694616a7f1f797079bf53010b97a1a297e06. Mainboard and MIC-A native PCB/schematic/project hashes match that source. Four identical 30 mm panels use TL2201EEYA, ROHM SMLMN2WB1CW1 and AO3400A. Three panels fit one LED channel; the master fits two. Voice A J5–J8 become five-pin interfaces, R33 adds power-indicator drive, duplicate local indicators and REC switch are removed; RC/Schmitt, reset/debug, Hall/audio and FFC circuits remain.

Used native KiCad GUI through computer use to edit placements, resolve routing, correct switch STEP orientation, synchronize schematic metadata, correct silkscreen and review 3D faces. Exported Gerbers were loaded and inspected layer by layer in native Gerber Viewer. Fixed two schematic label overlaps in the GUI and changed assembly exports to black and white for legibility.

[TA handoff package and bilingual instructions](../../releases/r31-controls-2026-10-29/README.md) include fabrication archives, native sources, BOM variants, pin-to-pin harness mapping, PDFs, STEP and evidence. Four archives passed CRC checks; 63 package content hashes matched. This records packaging, not sending to the TA, ordering or fabrication.

## Verification and limits

KiCad 10.0.6: both GUI DRC reports show 0 geometric violations, 0 unconnected and 0 schematic parity; ERC reports 0 violations with four inherited ignored categories. Raw CLI parity reports retain 4 panel /9 Voice A warnings, each mapped to an explicit no-connect pin. All 33 panel and 218 Voice A numbered pins match the independently exported schematic netlists. No DRC exclusions were added. Native inputs and raw reports are hash-recorded; no claim of fully clean CLI parity is made.

Five LEDs draw about 3.18 mA nominal. A 6 V/Vf=0/−1% resistance screen plus gate loading bounds the increment below 10 mA. Added to the existing A-path 67 mA planning estimate, <77 mA stays below its 80 mA allocation. This is a calculation, not a whole-device power measurement; brightness, switch fit, FFC/harness continuity and firmware behavior remain untested.

## Completed whole-device simplification and button recess

Built R31 A01–A06 from separate copies of A43; A06 is selected. Custom printed cam buttons, catches, dovetails and stacked clamps were replaced by straight columns/beams/plates, simple locators and adhesive while preserving necessary flip/drivetrain geometry. Structural/card candidates fall from 66 to 53 and metal-component instances from 119 to 36; these are not electronic purchase counts.

Tom’s latest request lowers the three slot PCBs another 6 mm, placing their upper faces 9 mm below the cover. The large switch body is about 0.505 mm below the top; the released tip projects about 5.195 mm and remains about 2.315 mm above after maximum 2.88 mm nominal stroke. Master height is retained; keycaps are deferred. Actual Fusion section, assembly and structure views were inspected.

A06 changed-solid static checks find zero intersections. Fifteen motion reserves, three card/four cover withdrawals, four FFC tail/finger reserves, 976 inflated MIC-route boxes and four panel/plug envelopes pass. Intentional release-tongue contact and supplier internal overlaps are outside that scope; full mechanism motion and physical acceptance are not inferred. All six named native revisions were saved locally and to private Fusion. Current A06 v1 reopened with equal solid summaries and mesh, no hidden old geometry; all review documents were then closed.

This digital iteration is complete. Physical qualification, keycaps, adhesive strength, complete FFC/harness installation, RF/audio and measured power remain subsequent work. No new prototype/slicing/printing, TA message or fabrication occurred. The generic repository `tools/hw.py check` still reports older root status-document/verification-evidence drift, recorded separately from R31 checks; unrelated baselines were not regenerated to suppress it.

## Sources

- [Native scope/connectivity evidence](../../validation/r31/native-scope-and-connectivity.json)
- [Visual and exported-file review](../../releases/r31-controls-2026-10-29/visual-review.json)
- [Power/drive evidence](../../releases/r31-controls-2026-10-29/ENGINEERING.md)
- [Current CAD scope](../../cad/assemblies/R31-simple/README.md)
