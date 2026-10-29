# R31 A06 — straight supports and recessed commercial controls

[中文](README.zh-CN.md) · [Native Fusion](native/AgentDock_R31_A06_PostsBeamsPanels.f3d) · [PCB handoff](../../../releases/r31-controls-2026-10-29/README.md) · [Private cloud index](../../CLOUD_INDEX.md)

A06 is the current complete-device **digital review candidate**. The R31 LED/latching-switch PCB package was completed first in KiCad; the whole CAD assembly then adopted those saved STEP interfaces. Three slot boards were subsequently lowered another 6 mm at the owner's request. No new prototype, print job, keycap, fabrication order or physical acceptance is included.

![Actual Fusion assembly](evidence/A06/assembly-iso-reviewed.png)

## What became simpler

The custom printed selector cams, return mechanisms, detector linkages, NFC catches, dovetails, stacked bearing clamps and magnet caps have been removed from this separate native copy. There is no hidden old assembly. The support system now uses straight columns, horizontal beams and flat plates, with small locating pins and adhesive fixation.

| Assembly | Current construction |
|---|---|
| Controls | Three straight 8 × 12 mm floor columns; two 17 × 10 mm horizontal beams and one flat seam splice. Boards bear directly on the beams, with switch-lead clearance holes and two locating pins each. The Master board uses one simple raised land integral to its beam. |
| Each flip display | One straight 3.8 × 48 mm vertical plate, one 3.85 × 20 mm vertical column, a bottom beam and a top beam. The top beam retains the functional leaf-release tongue and two locating pins. |
| Hall sensor | Flat windowed backing and one horizontal shelf. Sensor, magnet and axis positions are retained. |
| Magnetic index | Plain round D-bore hub with a rectangular magnet pocket. Bond the magnet in the pocket and the keyed hub to the shaft; separate cap and clamp hardware are removed. |
| Each NFC slot | Straight floor-to-slot back plate with parallel guide rails and a bottom stop, plus one flat front plate. A nominal 32 × 60 × 3 mm card lifts out vertically; no latch or installed NFC sticker is required now. |
| Electronics | Flat reader backings and driver pads; straight main/Voice PCB standoffs. The front-wall MIC keeper is open on its connector side. |
| Shell | Two flat floors, six flat wall pieces, four flat covers and a flat floor splice. No dovetails or hidden catches. |

The comparison classifies 156 old printed candidate bodies versus 143 now: 87 unchanged functional leaf/drum/gear bodies plus 56 new or replaced members, including the three simplified index hubs. Structural/card members fall from 66 to 53. Metal-component instances in the same audit fall from 119 to 36. These are CAD classifications, not a purchase BOM; supplier electronic model sub-bodies are not counted as physical parts. The 72 leaves, motors, shafts, bearings, 20/24/60 gearing and their necessary retained hardware keep their established geometry.

![Straight structure, actual Fusion view](evidence/A06/straight-structure.png)

## Three recessed slot switches

Slot centers remain X60/180/300, switch center Y42; top cover Z72 mm. PCB bottom moves from Z67.4 to **Z61.4 mm**. Its nominal 1.6 mm upper face is therefore 9 mm below the cover. The aligned TL2201 supplier STEP places the large switch body top at Z71.495, about 0.505 mm below the cover; only the upper plunger projects above it.

| Nominal relationship | Three slot panels | Master panel, unchanged |
|---|---:|---:|
| PCB bottom Z | 61.4 mm | 67.4 mm |
| PCB upper-face recess | 9.0 mm | 3.0 mm |
| Released tip above cover | 5.195 mm | 11.195 mm |
| Tip above cover after 2.88 mm maximum specified stroke | 2.315 mm | 8.315 mm |

Dimensions use the aligned native STEP and E-Switch drawing P010354 Rev H (8.5 mm body, 5.7 mm upper section, travel 2.50 ±0.38 mm). They are nominal geometry, not a completed tolerance stack. The 30.4 mm square openings remain for later keycap development. A future cap must conceal the base/PCB while preserving the full stroke and LED visibility; no cap geometry or print was made here.

![Native Fusion section at Y42](evidence/A06/button-native-section-2.png)

## Electrical interfaces retained

The assembly uses the checked R31 Voice A STEP at its original board datum and four R31 panel STEPs with the actual Slot/Master populations. Mainboard and MIC-A native files, all FFC coordinates/rotations/pin assignments and unrelated circuitry are unchanged. The first control column moves to X126–134 to clear Main J13; the MIC support opens on the left to clear its cable and finger space. No connector was moved to accommodate the frame.

Three Slot panels fit one LED each; Master fits two. The white LED is the DigiKey-listed ROHM SMLMN2WB1CW1 0805 with AO3400A low-side drive and 3.3 kΩ limiting. The five LEDs add under 10 mA in the documented conservative screening and fit the existing 80 mA extension planning allocation. See the [power evidence](../../../releases/r31-controls-2026-10-29/ENGINEERING.md) for assumptions and the unresolved old whole-device load estimate.

## Checks actually performed

KiCad PCB Editor, 3D Viewer and Gerber Viewer were operated through computer use for the electrical package. Fusion was also operated through computer use; native scripts created the separate revisions, tested real B-Reps and produced the actual views above. The assembled view, front/rear internal views, straight-member view and native button-center section were visually inspected.

A06 [evidence](evidence/A06/) records:

- Zero intersections above 0.0001 mm³ between changed solids and retained solids, and between separate changed components. Supplier overlaps inside one imported PCB component are outside that structural comparison.
- Fifteen full cylindrical motion-space checks against changed geometry pass. The original leaf-release tongue is intentionally excluded from the free-rotation envelope; coupled leaf timing, gear meshing, forces and wear remain unqualified.
- Three continuous 100 mm card withdrawals and four continuous 150 mm cover lifts pass nominal solid checks. Adhesive must first be released; this is not bond-removal or service-force qualification.
- All four FFC straight-tail reserves and four historical finger-space reserves are clear. The 115/119/123/127 mm MIC route candidates clear changed structure in 976 inflated patch boxes. Full main/Voice cable routing and actual cable compatibility remain open.
- Four switch envelopes and four downward plug/wire reserves pass. Actual female housings, harness cut lengths and loaded switch behavior are not yet qualified.
- Untouched body summaries and inherited mesh geometry remain equal; all new structural members are solid and connected. No unregistered hidden geometry remains.

[Recess dimensions](evidence/A06/button-recess.json), [check status](evidence/A06/review-status.json), [actual PCB placements](evidence/A06/pcb-imports.json), [construction source snapshot](evidence/A06/executed-builder.py) and [native export identity](evidence/A06/export.json) make the review reproducible. Local/cloud reopen status is recorded separately in the cloud registry; upload alone is not verification.

## Assembly intent and limits

Use the flat members as individually accessible parts. Assemble the floor/wall shell, place the board standoffs and control beams, locate the flip bearings and drivetrain on their original axes, then fit the top beams and Hall backings. Keep the top covers removable during wiring. Adhesive belongs on stationary seating surfaces and bearing outer races only; avoid the rotating races, pins, FFC actuators, microphone port and reader antenna faces. Establish the shaft and sensor alignment before bonding. Bonded supports replace the earlier tool-free service mechanisms; removal may require releasing a bond.

The design remains a nominal CAD candidate. Adhesive choice/strength, tall-plate stiffness, print tolerances, bearing/shaft manufacture, flip behavior, Hall sensing, actual FFC/harness installation, LED brightness, RF/audio and measured whole-device power are not physical passes. No slicing or print package was produced. Keycaps are explicitly deferred to the next design step.

## Preserved iteration record

A01 exposed plate/motor, column/leaf and magnet-cap collisions. A02 corrected static interference. A03 consolidated supports but exposed cover/beam and retained index-clamp collisions. A04 removed those conflicts; connector-space review then found two blocked FFC exits. A05 clears those exits. A06 incorporates the owner's deeper three-slot PCB placement. Every named native and executed source is retained outside the current assembly. Earlier P05 physical feedback was negative; P06 is a withdrawn preliminary study and must not be treated as a current prototype instruction.
