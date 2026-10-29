> **Historical record: superseded on 2026-10-29 by [R31 A06](assemblies/R31-simple/README.md). Old print selections and wait-for-trial directions below no longer apply; no current prototype is selected.**

# Design reset review — 2026-10-28

[中文](DESIGN_RESET_REVIEW_2026-10-28.zh-CN.md) · [44-requirement comparison](registry/2026-10-28-requirements-review.json)

**Decision: stop additive development. Remove unnecessary cable hardware, consolidate fixed supports, prepare the limited print trial, then stop.** This review precedes the cleanup build. It is not a physical acceptance or a new feature proposal.

## Basis and actual current state

The preserved [AD-MRS-001 Rev0.1](archive/voice-branch/mechanical/enclosure-v0.2.1a/documents/AD-MRS-001_Enclosure_Requirements_EN_Rev0.1.docx) contains 44 requirements and was a review draft, not an approved manufacturing release. The [later owner decisions](assemblies/R30-serviceable/REVIEW_2026-10-27.md) and the owner's October 28 corrections take precedence. The machine is now **X1 Carbon**, confirmed by the owner's photograph; the posted school guide specifies 0.4 mm. PLA and Textured PEI remain conditional, not established by filament color.

The last saved candidate is A41 (2,742 B-Rep bodies plus one cable reference mesh); A40 has 2,738. These counts include electronic packages and vendor fastener sub-bodies and must not be presented as printable part counts. A41 added two integral cable supports, two separate caps and two tie envelopes. Its earlier digital clearance checks did not establish a useful manufacturing benefit. The .6 mm tie envelope also was not a qualified supplier part. **Withdraw A41/P04 from the print selection rather than further developing them.** Preserve their archives as rejected history.

The enclosure remains 361.6 × 181.6 mm, with two base halves and four cover halves forming three service assemblies. Three separate flip modules, three selector modules, three NFC guides, three reader docks, three driver carriers and shared electronics occupy the base. Both covers are removable; the microphone stays on the front wall. The A40 optical deletion remains required: 13 optical components removed and five holes closed, with no external lamp circuit available.

## What went too far

| Current construction | Requirement actually served | Excess / practical cost | This cleanup decision |
|---|---|---|---|
| A41 ribbon posts, two caps and tie loops | CAB-03 asks for serviceable, unpinched wiring | Extra precision channels, consumables, threading and removal sequence before the real cable was fitted | Delete all dedicated A41 cable hardware; restore the A40 base surface |
| Two tall bridges plus one button guide per slot | CTL-01/02, PCB-04 require travel, support and access | Nine fixed prints and six screw/nut pairs connect parts that need not separate | Merge each three-part stationary support into one removable frame; fill obsolete fastening cavities |
| Two detector spacers plus detector plate per selector | CTL-02 protects the short-travel real switch | Nine fixed pieces to align; small holes and extra handling | Merge each three-piece detector bridge into one part, retaining its necessary removable attachment and switch access |
| Three separate display ledges bonded to cleats | MOT-02 and later owner 3–5 mm leaf-gap requirement | Three extra prints, alignment and glue operations | Merge each ledge into its existing flip frame, if a connected solid and accessible print orientation are verified |
| Former optical rods/windows/receivers | Rev0.1 OPT-01/03/04 | Optical material procurement, registration and five user-visible holes | Already deleted in A40; do not restore |
| Many sampled CAD poses and detailed references | VER-04 separates evidence classes | Numerical checks were allowed to substitute for practical assembly/printing judgement | Check only changed interfaces, retained motion and service access; let a small physical trial decide fit |

This was overengineering: individually modeled retention and service subassemblies accumulated without a sufficient part-count, print-orientation or handling-cost check. A geometrically clear path is not proof that the school can easily print, clean and assemble it.

## Complexity review and justified separations

| Family | Shape / printing concern | Disposition and reason |
|---|---|---|
| Shell halves | Large flat floors/plates with short joints and catches; warpage and brim occupancy matter | Keep the existing short, open joints. No new pin boss, long closed channel or cable feature. Whole 361.6 mm shell exceeds the 256 mm machine width. |
| Selector supports | Tall narrow columns, assembly flanges and nut pockets | Consolidate fixed pieces; remove unused fastener pockets. Check two sensible lying orientations and choose accessible support surfaces, not an arbitrary orientation sweep. |
| Selector moving core | Cam, follower, separate spring, keeper and small pins; current isolated kit has 21 printed instances including fixture | Retain the existing motion for a limited falsification test; merge only stationary detector pieces. Do not call this mechanism proven, elegant or production-ready. Reject forced/manual-steered motion; do not add compensating hardware. |
| NFC slot / release | Open front, thin replaceable flexure, edge grooves | Keep latch separately printable with bending in the layer plane; keep the face visible. Merging the flexure into the tall slot would worsen orientation and replacement. |
| Reader / driver docks | Thin edge clips and varying purchased module geometry | Keep removable for real board fit and access. Do not fuse unmeasured boards' clips into the whole base. No further docks or adjustment layers. |
| Flip frame / ledge | Tall side supports, bearing seats and horizontal ledge | Consolidate the fixed ledge; retain top/bearing covers so the drum and leaves can actually be inserted. Do not seal the shaft in a monolithic inaccessible frame. |
| Drive / Hall | Gears, idler, shaft, magnet and recessed side probe | Required moving/functional parts, not ornamental complexity. Keep their current geometry in this cleanup; actual fit and rotation still require testing. |
| MIC / PCB retention | Port, gasket, keeper and native PCB holes | Keep only existing functional retention and service access. No dedicated wire clamps or light-guide hardware. |

A single solid spanning the whole dock would exceed the bed and trap the mainboard beneath the selector supports. **The simplification unit is a removable one-piece support per slot, not an unserviceable single-piece entire dock.** Combining geometry is accepted only if it reduces handling without closing electronics, wire or tool paths. These are design decisions, not claims that the resulting print has already succeeded.

## Requirements reconciliation

- Retain CFG-01/02, PCB-01..04, NFC-01..04, MOT-01..04 and CTL-01..03 functions. No card/drum confusion, no removed drum/motor, no switch used as the 8 mm hard stop.
- OPT-01/03/04 and OI-11 are superseded by the owner's no-light-guide instruction. OPT-02 expands to all board LEDs being internal debug indicators.
- AUD-02's original 30 mm MIC FFC does not fit the current front-wall position. Cable choice/contact mapping remains an open electrical/mechanical interface; holders cannot solve reach.
- CAB-03 requires avoiding cable damage and preserving service access, not a separate printed fixture for every cable.
- JNT-01..04 have later owner-authorized changes: independent front/rear covers and short pinless joints. Preserve those, not the obsolete glue-only or pin-locked variants.
- MFG-01 changes from P1S to X1 Carbon; MFG-02 material uncertainty remains. MFG-01/02 now control the cleanup: inspect support access, part regularity, bed layout and batch count before selecting trials.
- VER-02/03 formal document/drawing gates were not fully closed by the many 3D iterations. This review does not retroactively claim their acceptance. VER-04 physical tests remain open.

The machine-readable appendix retains all 44 original statements and their disposition; this review does not rewrite the historical MRS.

## Bounded execution and stop condition

1. Copy the current native to a separately named cleanup file; preserve source/cloud history. Delete A41 cable additions and consolidate the fixed pieces listed above, without new latches or features.
2. Check connected solids, changed-part interference, existing button travel, module/cover removal and practical print orientation. If consolidation makes support cleanup inaccessible, keep that interface separate and record why.
3. Prepare tomorrow's **NFC latch, button/electrical linkage and one integrated-support trial**. Nest parts on shared plates, aiming for two or three necessary batches. Optional spring variants are alternatives, not a requirement to print every past experiment.
4. Report actual plate contents, estimated material/time and hardware needed using X1 Carbon profiles. Old P1S G-code and withdrawn P04 are excluded. Do not promise two or three plates for the entire device without a complete nesting check.
5. Save native files locally and privately in Fusion, commit/push the existing CAD branch, give the selected package and test sheet, **then stop design work pending physical feedback**.

No new electrical interface, cable clip, adjustable mechanism or unrelated geometry is authorized by this cleanup list. Whole-device printing is not the next-day trial. Fit, automatic push-push routing, fatigue, NFC, acoustics and temperature are unmeasured.

## Completed cleanup and print selection — 2026-10-28

The final current candidate is **A43**, a separately named native with no hidden historical assemblies. A42 removed A41's cable hardware and consolidated fixed supports; A43 only filled six retired internal screw cavities found during mesh review. Its external interfaces are unchanged from A42. The first union attempt exposed a 0.2 mm former glue gap; it was corrected at the existing ledge cleats, not with another bracket. Failed/intermediate evidence is retained.

| Scope | Before → after | Consequence |
|---|---|---|
| Fixed selector guide + two bridges, three slots | 9 → 3 printed parts | Six fewer prints and six fewer screw/nut pairs |
| Detector plate + two spacers, three slots | 9 → 3 printed parts | Six fewer prints; independent plate/spacer adjustment is removed and real-switch fit is a trial gate |
| Fixed display ledges + flip frames | 6 → 3 printed parts | Three fewer prints and no ledge alignment/gluing operation |
| A41 cable caps | 2 → 0 printed parts | No dedicated tie/FFC structure; two nonprintable tie reserves also removed |
| Total saved versus A41 | **17 printed pieces + 6 screw/nut pairs** | Does not count electronic package bodies as printable parts |

A43 has 2,711 visible B-Rep bodies and one unchanged MIC routing reference mesh. Changed-material clearance, the inherited 81-point selector strokes and 96-position module removal per slot passed in A42; A43 fills only internal retired cavities. Native export/reopen and private cloud reopen match; documents were closed after verification. These checks do not establish force, real cable reach, assembly or manufacturing acceptance.

[P05](prototypes/P05-cleanup/README.md) selects **two X1 Carbon / PLA / 0.4 mm / Textured PEI trial plates**, 74.82 g and 7 h 03 min 54 s estimated. One NFC set plus two spare spring variants occupy plate 1; one button including integral support and real-switch interface occupies plate 2. The selected button kit is 19 instances versus 21 before the detector consolidation. Small pins, cam routing, flexures and support cleanup remain explicit rejection criteria. Its integrated support still consumes support material (about 70 min of support extrusion); fewer parts is not automatically a support-free print.

The alternative support orientation and one-piece flip-frame slicing study remain evidence only. P04 and all old P1S G-code are excluded from this handoff. **No whole-device two/three-plate claim is made.** Original 44 requirement IDs and nine later addenda are retained separately in the comparison. Formal MDD/2D release and physical qualification remain open. Work stops after this selected handoff pending the owner's physical results; no further geometry is planned.
