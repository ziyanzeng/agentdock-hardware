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

## Incremental TA submission and board identification

On the owner's explicit instruction, added actual front silkscreen TEAM17 / B02 R31 / 20261029 to Voice A and TEAM17 B05 R31 to the new panel through KiCad. A stale open Voice A buffer carried older metadata and a displaced SLOT 1 label; after backing it up and closing that board, retained the new footer on the authoritative f11f9c0 source. Reopened it in KiCad and inspected the refreshed Gerber. Final full S-expression comparisons allow exactly the two requested text edits; no circuit, routing, drill, FFC or other native field changed.

[Current TA ZIP](../../submissions/Team17_R31_B02-QTY1_B05-QTY4_Controls_Incremental_20261029.zip) follows the prior nested fabrication-ZIP format: B02 Voice A R31 QTY1 and B05 latched-button/LED panel R31 QTY4. Mainboard, MIC-A, Hall and Voice C are excluded entirely. Reference PDFs/BOM/actual Gerber screenshots cover only the two included designs. All filenames identify team, board, revision, purpose and required quantity. No inferred gbrjob stack-up is included.

Fresh final CLI DRC: 0 geometry / 0 unconnected for both; original 9 Voice A and 4 panel explicit-NC parity warnings retained. All numbered pads match schematic netlists. Every non-front-silk Gerber/drill equals the previously reviewed output after export timestamps are removed. Inner and outer ZIP CRC and 18 packaged content hashes passed. Final source hashes are in SOURCE_AND_QUANTITY_MANIFEST.json. Earlier release exports/ZIPs remain historical snapshots. A06 mechanical source geometry is unaffected by these text changes. No TA message, order or printing was performed.


## A07/A08 print direction and base correction

The owner's final TA ZIP requirement is exactly two Gerber/drill ZIPs, with no TXT, PDF or explanatory files. The delivered outer ZIP follows that rule; references and hash records remain outside it. The earlier statement about 18 packaged hashes described the superseded larger wrapper.

Exported all 143 A06 printable native bodies and studied their orientations. Actual slicing showed support on upright idlers and drum gears. The idlers now lie flat. A07 removes the drum gears' outer clamp hubs and six fasteners while retaining teeth, D bores and bearing necks; adhesive supplies axial retention. The owner then rejected excessive base fragmentation. A08 restores two integral floor/wall/post base halves with two short locating bumps and a bonded middle seam, removing ten separate printed pieces: 133 remain.

The left/right envelopes are 182.9 × 181.6 × 68 mm and 180.7 × 181.6 × 68 mm. Upright local X1C/PLA/0.4 mm slices generate no support and estimate 235.05 g / 238.45 g. Unchanged parts retain their earlier geometry-bound slice records; all 133 current bodies have zero generated support paths. Bridging quality, bonds, D-bore fit and mechanical loads remain untested. No new prototype, real print, procurement or TA message occurred. Named A07/A08 local/cloud identities and reopen status are in the CAD registry.


## R31 wiring handoff

Read 60 pin pairs from the current saved mainboard, Voice A, MIC-A and panel PCBs into WIRING documents, a machine-readable map and an untested CSV. Two FFCs account for 40 pairs; four panel harnesses add 20. Preserve Voice pins 2/24 as NC and pin 14 as the intentional PRESENT_N ground strap. Panel wiring follows pin numbers rather than apparent left/right order. No PCB edit, repeated DRC or change to the pure Gerber TA ZIP occurred. Historical FFC candidates do not establish ordered specifications; the owner has been asked for actual MPN/length/contact-face data. Actual routing and continuity remain dependent on those specifications and hardware.


## A09 control leveling and FFC selection

The owner found the Master/voice button higher than the three selectors in A08. A09 lowers the entire Master PCB by 6 mm and removes its raised land from the right straight control beam. All four PCB bottoms are now Z61.4 mm; released switch tips are Z77.195 mm, 5.195 mm above the Z72 cover. Other geometry and all native PCB/FFC interfaces remain unchanged. Actual Fusion front and assembly views were inspected; changed-solid, travel and plug reserves are clear. The changed beam's local slice uses no support; the other 132 printed bodies inherit their prior records.

The separately named A09 native was saved locally and, after the owner's explicit destination approval, synchronized to private AgentDock → CAD Review → 01_Current_Assembly. Cloud v1 reports complete; a cloud reopen matches the local solid summaries and inherited mesh with no hidden geometry. The registry records SHA-256 and cloud identity. Review documents were closed.

The owner corrected the earlier FFC inventory assumption: neither cable is ordered, and selection must follow the design. Selected GCT 05-30-D-0152-A-4-06-4-G (30-way, 152 mm) and 05-10-D-0127-A-4-06-4-G (10-way, 127 mm), one each; both use opposite-face gold contacts and 0.5 mm pitch. Live DigiKey prices were $2.54/$1.51 and stock 480/387. Main-route native checks clear four external-length samples 141/143/147/151 mm; the 155 mm sample collides with a beam and is rejected. A coarse-box front-wall false positive resolves with a finer conservative grid. Nonlocal strip self-clearance passes. MIC retains the existing 115–127 mm study. Insertion, R2 mm main-cable bending, retention and actual electrical signals remain physical qualifications. No order, new prototype, print or TA message occurred; the pure Gerber ZIP is unchanged.

[Selection and sources](../../releases/r31-controls-2026-10-29/FFC_SELECTION.md) · [Current A09 native evidence](../../cad/assemblies/R31-simple/evidence/A09/) · [Main FFC H04 evidence](../../cad/assemblies/R31-simple/evidence/H04/)


## Small validation preparation after A09

After confirming per-part structural decisions, orientations and slice records for all 133 current printed bodies, extracted eight P07 specimens directly from A09: complete straight NFC guide/front/plain card; actual selector-to-post floor/post and beam sections; a loose cover-aperture gauge; and two floor-seam pieces with one locator. No full-assembly or PCB change and no reuse of withdrawn P06 switch/through-hole LED assumptions. Native solids, cross-component clearance and local reopen summaries pass; isolated views were inspected.

Two plates use the unchanged A09 X1C/PLA/0.4 mm/0.16 mm/four-wall process. Support remains enabled but both produce zero Support paths and no warnings: NFC 19.0 g/5640 s, panel/bond 32.11 g/10644 s. The loose cover must be held at its independent datum, not rested on the PCB. Local seam and beam specimens do not establish whole-device strength. All 11 CSV cases are untested; tag installation remains deferred at the owner's request. No print job, purchase or TA message was sent. Physical work requires actual prints/components; slicing is not a substitute.

[P07 files and instructions](../../cad/prototypes/P07-a09-fit/README.md)

P07 private Fusion v1 completed and reopened with matching local/cloud solid summaries and mesh; all review documents closed. The two-plate fit ZIP contains 26 files, with its content hashes outside the archive in the P07 evidence directory.

## P07 laboratory printing arrangement — 2026-10-29

The owner confirmed: “我在实验室打印并反馈结果” (I will print in the laboratory and report the results). The owner will operate the laboratory printer and provide physical feedback. The existing P07 ZIP remains the handoff; no remote print is requested. This records an arrangement, not a completed print or test. All 11 cases remain untested pending actual results. After feedback arrives, reconcile measured fit and assembly observations into the current A09 design.

## 2026-10-29 — A10 full-device printing replaces P07

The owner cancels fit samples and requests whole-device printing for dry assembly without electronics, using Generic PLA of unknown brand. A10 separately copies A09 and cuts three Ø26 × 2 mm reader-facing tag recesses, with 1 mm remaining floors; card envelopes and every other body/mesh remain unchanged. A dirty A09 session was preserved independently before its geometry was compared. A10 local and private Fusion v1 reopened with matching solid summaries/mesh and no hidden historical assembly.

Nine X1C/0.4 mm/Textured PEI plates contain all 133 printed parts exactly once. Four hundred packing trials reserve brim margins, the cutter region and the front calibration strip; nine is the rectangular-clearance area lower bound under these selected orientations. Actual native Bambu views prompted correction of an earlier front-strip layout before delivery. Final slices produce zero support paths and no warnings. Moderate inner/infill/travel acceleration increases retain exterior/first-layer/bridge speeds, cooling and an 8 mm³/s flow limit: 224448 s / 1020.60 g versus 283264 s with old speeds, a 20.76% reduction. No remote job, purchase or physical pass occurred. [Selected handoff](../../cad/assemblies/R31-simple/manufacturing/A10-full/README.md).

The previous P07 laboratory arrangement is superseded by this full-set handoff. The owner will print and report assembly feedback; actual shafts/bearings are required to assess flip movement. Existing PCB/FFC files and the incremental TA ZIP are untouched.

## 2026-10-29 — A11 assembly IDs

A11 adds 0.4 mm recessed alphanumeric IDs to 46 major pieces. Slot suffixes 1/2/3 mean left/middle/right when viewed from the front. Outer envelopes, locating geometry, four-button level, PCB/FFC interfaces and 2 mm NFC pockets remain. The other 87 meshes are unchanged (72 thin leaves and 15 smaller drivetrain pieces). The complete set still has 133 parts on nine plates: 62 h 39 min 50 s / 1021.76 g predicted, 19 min 02 s more than A10. All slices have zero support paths and warnings. Local and private Fusion v1 reopened successfully; no physical acceptance or print job is recorded.
