> **Historical record: superseded on 2026-10-29 by [R31 A06](../R31-simple/README.md). Old print selections and wait-for-trial directions below no longer apply; no current prototype is selected.**

# R30 — serviceable assembly, A43

**Current A43: bounded cleanup finished; stop design pending print feedback.** Dedicated FFC/tie hardware is removed. Merge guide/bridges, detector/spacers and ledge/flip frame; 17 fewer printed pieces and six fewer screw/nut pairs versus A41, with six retired cavities filled. 2,711 bodies + one reference mesh, no hidden old revisions. [Review](../../DESIGN_RESET_REVIEW_2026-10-28.md) · [Two-plate trial](../../prototypes/P05-cleanup/README.md). A40 and earlier sections below are historical evidence.

[中文](README.zh-CN.md) · [A43 native](native/AgentDock_R30_A43_PrintCleanSupports.f3d) · [Fusion cloud index](../../CLOUD_INDEX.md) · [Open mounting audit](MOUNTING_AUDIT.md)

**A40 removes all 13 optical components and seals the five cover holes. Board LEDs remain internal debug indicators; the selected circuit has no dedicated external lamp interface. Four M2.5×10 screws retain Voice A directly.** See [owner decision and circuit audit](INDICATOR_DECISION.md). The preserved A39 [MIC ribbon study](MIC_FFC_ROUTING.md) remains a single visible reference mesh, with actual engagement, bends and retention unqualified.

**A40 historical baseline: pinless shell joints, simpler flip supports, three-sided rear-cover support and a front-wall microphone. It is not a print release.** The current isolated print handoff is [P05 X1 Carbon](../../prototypes/P05-cleanup/README.md). The dated [owner review](REVIEW_2026-10-27.md) records the controlling decisions.

## A38 FFC entry clearance

The S2 front support column shifts outward while retaining its 5×3 mm section; relief stays open to the foot. The former 1.05 mm³ tail-envelope collision is removed. 136 module extraction poses with the straight cable reserve pass, with no added parts/fasteners; 2,750 other visible body summaries match. The disproved hidden S ribbon is removed from the copy. See [complete interface record](HARNESS_INTERFACES.md). Full cable shape, reduced front foot and actual operation remain unqualified.

## A37 joined guide corners and P02 trial

A separately renamed A36 copy repairs 24 edge-only contacts in the base guides in place. The 1.2×1.2 mm exterior corner fills preserve inner mating clearances. Both complete base meshes pass closed-edge, winding and single-connectivity checks; 2,749 untouched summaries match and the reopened model contains 2,751 visible bodies. This run checks 921 flip-service positions and 408 selector positions. The A37 archive is 18,374,600 bytes; historical designs remain separate files.

[P02](../../prototypes/P02-flip-mount/README.md) retains actual four-key spacing and the locking point, with two parts on one plate. Conditional PLA/0.4 mm slicing estimates 56.75 g and 4 h 51 min. Y-up uses the least material/time of six full-frame orientations, but support removal and frame strength remain unproven. See [printability study and limits](PRINTABILITY.md). This is not a whole-device print release.

## A36 flip base interface

The four bottom fasteners per module become four short locating keys and one top-access M3 locking screw. The foot clears the driver and existing base seam during a 7 mm rearward release. All three full modules can be removed in the nominal sequence while neighboring modules and drivers remain installed. 921 service poses, three tool envelopes and positive geometric constraints pass; the three frame solids match after removing their X offsets. 2,731 untouched body summaries remain equal; the reopened assembly has 2,751 visible bodies. See [assembly/printing notes](FLIP_MOUNTS.md), [foot detail](images/R30_A36_joint_exploded.png) and [evidence](evidence/A36/). Fit, stiffness, harnesses and print qualification remain open.

## A35 current geometry only

A35 removes superseded hidden assemblies from a separate A34 copy. File size falls from 36.26 MB to 19.06 MB; all 2,796 visible body summaries and the current MIC routing reserve are retained. The old files and the unsaved A15 review are separately preserved. This is file hygiene, with no mechanical redesign or new physical acceptance. See [cleanup and future workflow](REVISION_HYGIENE.md).

## A34 removable selectors and mainboard service

Six bridges now locate in open floor stops and are captured by the front cover; bridge-to-floor glue is retired. Four main M3 and six guide M2.5 screws have explicit envelopes and open nut channels. 870 service poses, 132 cover poses, 396 control poses, ten tool envelopes, ten nut-restraint checks and 519 optical-service compatibility poses pass nominal checks. Front-wall MIC interfaces remain. See [assembly/manufacturing notes](BOARD_SERVICE.md) and [A34 evidence](evidence/A34/); actual retention, harnesses and printing remain unqualified.

## A29 optics and Voice A retention

Five floating stubs are replaced by straight clear rods, three short receivers sharing PCB mounting holes and five short front-cover windows. Air gaps separate the cover from long rods. All four board fixations are modeled. 519 service poses, 132 cover poses and 396 control poses pass; front-wall MIC and cable reserve remain intact. Optical/printed performance and actual plugs remain unqualified. See [optical assembly notes](OPTICAL_MOUNTS.md) and [A29 evidence](evidence/A29/).

## A25 reader docks

Three independent frames now attach to the N3 legs through short sideways dovetails; short edge guides and a top flexure retain each nominal reader. No fasteners are added. The front cover limits dock lift; PCB-only service removes that cover, while whole-dock service removes both covers and uses a short rearward step. Flip modules stay installed. The N3 rear print plane is retained.

The 40×60 outline comes from the indexed HiLetgo page; **1.6 mm board thickness and connector/component reserves are assumptions**. Actual lot fit and RF alignment remain open. See [reader assembly/printing notes](READER_MOUNTS.md) and [A25 evidence](evidence/A25/). A22–A24 preserve interference and print-orientation development.

## A21 driver retention

Three driver carriers now locate against open base L stops and two printed release arms; rear lips and front flexures retain each PCB. This removes dependence on 24 previously proposed screw positions without adding separate locking pins. The reference electronic modules shift rigidly 2 mm forward; correspondence to the actual ELEGOO lot remains open. A20's roots/locators hit flip feet and remain rejected history; A21 moves the roots rearward and restores the foot stations.

699 service positions, 41 prescribed release states, 132 cover positions and nine plug reserves are clear. With the rear cover removed and leads disconnected, the front cover and flips can stay installed during carrier or PCB removal. Native Boolean differences show additions only at Y147.4–177.2, with no original front-wall material removed; 2,704 other inherited body summaries are unchanged. See [driver assembly/printing requirements](DRIVER_MOUNTS.md), [installed view](images/R30_A21_driver_installed.png) and [A21 raw checks](evidence/A21/). Actual plug/hand access, print orientation/supports and clip life remain unaccepted.

## A19 REC module

Existing J8 accepts a momentary contact parallel to onboard SW4. A19 adds the same TL1105AF100Q below the original cap, integrates its support into an existing B3 bridge, and adds a removable guide plus two independent adjustable stops. The long-travel latched B3 remains unchanged. A17's inward nut removal collided; A18's outward slots allowed service but not anti-rotation; A19 corrects them with 5.9 mm short channels and hex nuts rotated 30°.

Static checks, 205 service positions, 546 B3/N3 positions, 132 cover positions, two tool corridors and the MIC spare-loop volume are clear. Stops and nut restraint have nominal geometric evidence only. 2,749 inherited bodies, including the entire front-wall MIC, are unchanged; local reopen matches 2,757 body summaries. Harness/disconnect/strain relief, travel/locking/return calibration and printed tests remain open. No circuit or purchase changed; no whole-device print release. See [control interfaces and assembly sequence](CONTROL_INTERFACE_STUDY.md) and [A19 raw evidence](evidence/A19/).

## A16 Hall service correction

A conservative wrench check exposed an A14/A15 access collision despite clear static nut placement. A16 adds a short rear-open anti-rotation nut slot to each existing frame and a rear fence to its existing keeper; no parts or fasteners are added. The M3 nut is rigidly rotated 30° so its two flats face the 5.9 mm channel walls. The channel is 3.1 mm thick and open toward +Y. Loosen the one screw from +X, remove the keeper toward +X, then withdraw the nut toward +Y. Lateral service requires the single-slot module to be removed; this does not claim in-place access between neighboring modules.

Changed-part static checks, 369 sampled screw/keeper/nut extraction poses, six driver envelopes and 132 cover positions are clear. 183 whole-Hall payload positions are also clear; 2,742 inherited bodies remain unchanged. Nut rotation meets a wall at sampled ±9°. See [A16 detailed checks](evidence/A16/) for anti-rotation, Hall payload extraction and inherited-geometry comparison. Printed tolerance, torque/creep strength, actual tools and full module removal remain unqualified. Front-wall MIC geometry is inherited unchanged.

[Closed keeper](images/R30_A16_Hall_captive_nut.png) · [Open nut channel](images/R30_A16_Hall_slot_open.png).

A16 diagonal-linkage envelopes remain historical; A19 selects the J8 remote-switch candidate above.


## Current mechanical arrangement

- Six main shell prints form three service assemblies: joined base, joined front cover and joined rear cover. Each seam has two short open-ended dovetail stations; the middle remains open for finishing and optional glue. Five integral snap shoulders retain the three joints. There are no separate shell locking pins. Base/front seams are X121; rear seam is X112.5. Nominal seam gap is 0.3 mm; receiver length is 8.7 mm, bottom gap 0.45 mm and sloped-face normal clearance about 0.318 mm. These targets need printed coupons, not an assumption of zero seam step.
- Walls are 3.2 mm, covers 4 mm, floor 3 mm; outer XY is 361.6×181.6 mm. R4 outer plan corners and selected R0.8 exposed edges remain. The front cover, rear raised band and both exposed side rims finish at Z72. The side-rim undersides bear on the left/right wall tops at Z68; the rear skirt bears on the rear wall at Z61.7. Only the functional interior tray remains lower, Z62–66, to clear hanging leaves.
- Front locating tongues enter top-open front-wall grooves; retention is at the left/right catches. Prescribed removal is catch release 1.4 mm, lift 9.5 mm, then forward withdrawal. Rear removal is release 1.4 mm, lift 1.2 mm, then rearward withdrawal. The other cover and flip modules stay installed in the checked poses. Left/right seams stay joined during service.
- Each flip frame now incorporates its Hall carrier. The separate Hall keeper uses one M3 screw/nut instead of four screw/nut pairs. Across three slots this removes three independent structural prints and eighteen Hall fasteners. The top bridge is a flat bar retaining the original leaf-contact tongue; the oval pull ring and grooved rails are removed. Drum, leaves, motor, transmission, sensing position and overall mechanism height are retained. Magnetic-gap adjustment slots were removed, so actual gap qualification is still required; module removal is required for lateral Hall service.

## Front-wall microphone — latest owner direction

The owner first proposed top-panel mounting, then replaced that instruction with **front-wall mounting to keep cover service independent**. No top-mounted revision was built. A15 rotates all MIC-A native electronics rigidly into the XZ plane, with the original bottom port facing forward. It does not mirror or scale the PCB or microphone.

The microphone board occupies X227.8–247.8, Z14–29; its bare acoustic face is Y3. The sound axis is X241.8/Z21.5. A Ø2.5 mm front-wall opening with an exterior lead-in aligns with the Ø0.5 mm PCB aperture. The wall/gasket route to the PCB is 3.8 mm. A nominal Ø6/Ø2.5, 0.6 mm compressed gasket seals the short path. Four 0.3 mm compressed edge pads and one open, flat-print keeper retain the PCB; two M3×8 screws and openly accessible M3 nuts fasten it to wall-integrated bosses. These hardware bodies are dimension-derived references. The source PCB substrate is 1.51 mm versus the nominal 1.6 mm board; actual gasket/pad preload and PCB tolerance must be measured.

The floor port and old MIC carrier/pockets are removed from the active design. The top panel has no microphone opening. Both covers can be removed without unplugging the microphone. To service the MIC itself: remove the front cover, remove the two screws, withdraw the keeper/pads, disconnect its FFC, then withdraw the board inward. Nuts can slide to the right through the open channels. The keeper's rear Y10 face is the proposed print-bed face; posts face upward.

The 30 mm baseline FFC is unsuitable. H01 rejects the old S ribbon as a realizable flat-cable shape; the 51.43 mm centerline and 13.57 mm spare calculation do not prove reach. A38 removes that hidden reserve. A39 advances a 127±4 mm gold/opposite-face cable candidate with a developed 115–127 mm external route. Actual continuity, engagement, bending and strain relief remain open. See [route evidence](MIC_FFC_ROUTING.md).

The short sealed route follows the direction of [PUI's application guide, pp. 3–4](https://puiaudio.com/wp-content/uploads/2022/08/Wide-BandMEMSMicrophonesApplicationGuide.pdf). Its performance is not established by CAD. Dust protection, sealing, button/motor noise and acoustic response remain physical tests.

## Verified evidence and limits

| Check | Result and scope |
|---|---|
| A14 shell/flip static | No cross-component intersections involving changed parts. Raw report retains 15 overlaps internal to the three copied, four-body vendor screw groups. |
| A14 seams/catches/covers | 183 released-joint insertion poses, 60 prescribed side-catch release shapes and 132 cover-removal poses clear. Prescribed deformation is not FEA or fatigue testing. |
| A14 reopen | Build/local/cloud visible geometry summaries match. The four-extra-body visibility discrepancy belongs to A12 and remains preserved in that revision’s reconciliation record. |
| A15 static | Zero changed-part intersections, including relocated MIC electronics. |
| A15 acoustic | Ø0.4 probe clears wall/gasket/PCB; Ø0.2 probe clears the native MEMS port. Native circular edges measure that port as Ø0.25. The original Ø0.4 full-depth probe correctly hit the smaller package aperture and is retained as a diagnostic, not suppressed. |
| A15 service | Four stages ×41 positions clear, including screw withdrawal, keeper/pads, PCB extraction and lateral nut removal. Two Ø6×55 mm driver corridors clear with front cover removed. |
| A15 covers/controls | 132 cover poses and 546 actual N3/B3 control poses clear against A15 changed parts. Covers do not carry the microphone. |
| A15 FFC space | Sampled 6×1 mm corridor and spare-loop box do not intersect installed mechanical bodies. Connector engagement/contact identity are excluded and remain unqualified. |
| A15 native reopen | Visible body name/bounds/volume/solid/lump summary matches the saved build; cloud comparison is recorded separately in the registry. |

[A14 evidence](evidence/A14/) · [A15 design](evidence/A15/design.json) · [A15 raw static](evidence/A15/static-intersections.json) · [Staged acoustic check](evidence/A15/acoustic-staged-check.json) · [Staged service](evidence/A15/service-staged-check.json) · [FFC study](evidence/A15/ffc-route-study.json) · [Verification status](evidence/A15/verification-status.json).

![Front-wall mount, inside](images/R30_A15_frontwall_inside.png)

[Outside sound hole](images/R30_A15_frontwall_outside.png) · [Whole assembly](images/R30_A15_assembly.png) · [Simplified flip module](images/R30_A14_flip_module.png) · [Rear cover and side rims](images/R30_A14_rear_cover.png). Native review views are not manufacturing drawings.

## Preserved iteration record

| Revision | Reason/result |
|---|---|
| A01–A04 | Independent front/rear covers and base-supported R29 controls; early collisions corrected. Later narrow tray/glue seams/front catches superseded. |
| A05 | Bottom-mounted microphone trial; now superseded by front-wall mounting. |
| A06–A08 | Wider rear tray, thicker shell, rounding and side catches. A08's separate locking pins were rejected by owner. |
| A09 | First short pinless joints and side rims; base joint and rear withdrawal conflicts. |
| A10–A11 | Rear joints repositioned; rear web or idler conflicts remain. |
| A12 | Static/covers clear; released base/rear seam insertion still collides. Four extra inherited bodies observed on reopen; raw reconciliation retained. |
| A13 | Move base/rear joints, enlarge beam underside access and simplify flip supports; three real conflict types per slot found. |
| A14 | Correct bridge-seat relief, Hall nut height and countersink. Cross-part static, seam/release and cover checks clear. |
| A15 | Front-wall MIC, sealed floor hole, open keeper, separate service and FFC space study. First disconnected keeper construction and coarse service/probe failures retained; connected native and refined staged checks saved. |
| A16 | Short captive Hall nut slot and keeper fence correct tool/nut service; front-wall MIC retained. |
| A17 | Introduce J8 remote REC; static clear but inward nut extraction hits supports. |
| A18 | Outward nut withdrawal clears service; channel too wide for anti-rotation. |
| A19 | Narrow channel to 5.9, rotate hex 30°, add tool/restraint checks; selected review candidate. |
| A20 | Clip roots/front stops intersect flip feet by 108 mm³ per slot; rejected native retained. |
| A21 | Restore Y152/169 feet, move roots rearward and PCB supports forward; open driver retainers without separate fasteners. |

## Open work and storage

The whole mounting/manufacturing objective remains open: REC harness/calibration; optical material/adhesive/brightness and printed qualification; reader retention and driver lot/print qualification; actual harnesses/contact mapping; Hall tooling and magnetic-gap tests; complete flip dynamics; orientation/support removal; joint stiffness/fit/fatigue; thermal, RF and acoustic tests. The largest right rear panel extends about 248 mm along X before brim/support/orientation allowances, so it is not automatically qualified for a nominal 256 mm bed. P03 supplies conditional shell slices and bed-margin studies; whole-device print release remains open. R29/S01 is unchanged.

`r29_r30_shell_build/check` maintain A14 and refuse native overwrite. `r29_r30_frontmic_build/check` maintain A15 from the hash/cloud-version-guarded A14 parent. Exact executed sources, failed attempts and raw checks are retained by revision. Models are native direct B-Rep, not a fully constrained parametric timeline. Save/verify/close each temporary document. Maintain Git/LFS on `cad/mechanical-design` and completed private Fusion records in `AgentDock/CAD Review`; ordinary pushes have standing user authorization. Neither synchronization nor CAD checks establish physical acceptance.

## P03 shell print process

[Six-part process plan](SHELL_PRINT_PLAN.md) selects Z-up parts and a 45° XY rear-right layout. Rear-right bed margin grows from 1.086 to 7.248 mm; front face-up printing avoids support inside the five optical bores. Eleven conditional slices pass digital checks. Six selected parts estimate 711.79 g / about 55 h. A37 geometry/native/cloud remain unchanged; adhesion, support cleanup, shell joints and physical assembly remain unqualified.
