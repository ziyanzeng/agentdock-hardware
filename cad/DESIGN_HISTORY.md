# Mechanical design history

[完整中文版](DESIGN_HISTORY.zh-CN.md) · Reconstructed from preserved files on **2026-10-26**. Revision order is established by the named archives and addenda; this is not a fabricated cloud-version or timestamp history.

## 2026-10-31: A20 — Plate 02 print feedback and replacement mounts

Tom reported difficult support removal and fragile NFC pin roots after completing plate 02. The opposing clamp also blocked the RC522 rear header/solder area, while Hall recesses trapped support. A20 replaces only H-1/2/3, L-1/2/3, N-1/2/3 and P-1/2/3: **12 blue parts in one repair plate, estimated 4:30:59 / 61.71 g**. Reuse D-3, E-3 and R-1 from the completed plate 02. Plates 01 and 03 remain unchanged while printing; A19 orange 04/05 are also unchanged.

H's two pin roots join continuous ribs across the backplate, increasing the original 2×2 mm arms to 4.4×3.5 mm and 4.4×5 mm. The Ø2.4 mm pin axes, sockets and base-foot datums remain. Print pins upward, with removable support on the broad rear face. Each L rear wall gains an 18×26 mm side-open header relief, through 3.2 mm thickness; the PCB bottom shelf and both locating sockets remain.

N becomes a flat 2.5 mm C clamp with plain through holes and external screw heads; it prints without support. P loses its projecting top lip and opens its shelf screw-head seats to the edge. Keep the existing two M2×8 clamp screws and two M2×10 shelf screws per station. Clamp heads move 1.79 mm outward, retaining nominal 3.95 mm pilot engagement. The Hall PCB/package and magnet positions are unchanged.

The editable Bambu project contains 36 support blockers covering all 30 screw bores and six locating sockets. P uses manual support confined to 15 external regions; H/L retain accessible rear support. The actual sliced support paths clear the bores and six upward pins. Small horizontal bores may sag and can be drilled clear, as requested. Preserve these modifiers and orientations if reslicing. X1C / 0.4 mm / Generic PLA retains the existing uniform-speed settings; no print job was dispatched.

All other native solids and both FFC meshes remain unchanged. A19's 12 leaves per module, 30° indexing, 0.68 mm leaf thickness, lower vertical home leaf and 2° upper bias remain; physical Hall-window-to-displayed-home calibration is still required. The assembly still contains 88 printed pieces. This ZIP is a repair supplement, not a complete fresh-build set.

Fusion visual review, static interference, card withdrawal, native/private-cloud reopening and frozen-file identity pass digitally. Bambu Studio shows the final toolpath at 4 h 31 min and 61.71 g. A20 has not been physically printed: support release, pin strength, RC522 fit and Hall retention remain open. Digital checks do not establish reliable flip motion or powered homing.


## 2026-10-30: A19 — 12 leaves, gravity home and frozen print plates

A19 changes each display to 12 leaves and two 12-hole disks at 30° pitch. Leaves keep their 52×20.4 mm outline and grow from 0.50 to 0.68 mm (four printed layers). Three modules require 36 leaves; the complete assembly contains 88 printed parts. Each module has 12 cyclic states, six intended plus six reserved; artwork remains unassigned.

Home now relates the display to the magnetic index. With the magnet above the shaft and facing Hall, the upper display hinge is the frontmost hole (180° from +Y); the lower is the next downward hole (210°). Both disk D bores and the magnetic hub keep the same shaft key. The lower leaf hangs vertically. The upper leaf has a deliberate 2° forward bias against the revised G stop, avoiding an unstable exactly-upright pose and directing the release forward. The upper tip clears the stop after about 9.1° of the 30° advance. The two display surfaces are approximately upright, not exactly coplanar.

The magnet pocket, manufacturer 9098 magnet, Hall sensor and all PCB/FFC datums are unchanged. The round diametric magnet does not mechanically key its pole direction: orient S toward the +X Hall face and verify response before fixing it. A Hall threshold edge is not a unique mechanical home. Later powered setup must calibrate the Hall-window-center offset to this displayed pair, allow settling and verify the same artwork after a full turn. The 20/24/60 gears still give 3:1 reduction: 30° drum / 90° motor-output movement, nominally 1024 half-steps at 4096 per turn. Firmware was not changed.

The owner reports A18 plates 01 and 02 already printing. Their six source/project/sliced files and all 20 contained parts are frozen. Every blue part remains unchanged, so plate 03 is also reused byte-for-byte. The A19 ZIP contains only remaining 03–05: unchanged A18 blue 03 plus new A19 orange 04/05. Do not restart 01/02. If 03 is already printed, only print the orange pair. The whole assembly remains five plates, with blue separate from orange parts, leaves and NFC card halves.

Estimates: 01 14:01:54; 02 06:20:38; 03 07:15:55; 04 04:08:47; 05 01:50:38. Remaining 03–05 total 13:15:20; whole set 33:37:52 / 564.86 g. X1C / 0.4 mm / Generic PLA uses the existing uniform-speed profile: travel 180 mm/s, outer/inner/infill 110/140/140, first layer 15/20, 12 mm³/s flow cap. No printer job was dispatched by Codex.

The one-piece 246×158×57 mm base, front cover with exposed side paddles, open rear, F-to-D/E insertion joints and screw-mounted PCBs remain. RC522 retains the approved two-pin clamp and base-foot screws; NFC cards keep the centered 2 mm cavity and 0.64 mm skins. No new prototype was made.

Native and private Fusion reopening match (2215 solids and two FFC meshes). Static interference and a prescribed single-leaf forward fall against fixed solids pass. The falling sweep excludes the rotating disks and other moving leaves; upper-stack poses are clearance illustrations. This is not a contact/friction/multi-leaf dynamic simulation. Printed fits, adhesion, pole retention, Hall thresholds and reliable powered homing remain unverified; the next step is the owner's full unpowered laboratory assembly.


## 2026-10-30: A17 insertion beams; A18 open rear, eight states and color printing

A18 removes the rear cover B-2 and leaves the rear upper area open. The integral 246×158×57 mm base and front cover B-1 remain unchanged. B-1 retains its exposed upper side paddles: press inward about 1.2 mm, lift 20 mm and withdraw. No cover adhesive.

A17 changes F-1/F-2/F-3 from butt joints to 3.5 mm end tenons in D/E through mortises. Tenons are 3×5 mm and holes 3.3×5.3 mm, with 0.15 mm clearance per face. F rises 1.2 mm to retain a 1.05 mm lower web. Assemble D/F/shaft/leaves/E/G outside the base, then secure the frame feet using the existing method. The six F joints use no adhesive; the completed frame spacing captures them. Update the nine D/E/F parts together.

Each display now contains eight leaves and two eight-hole disks at 45° pitch. Three displays use 24 leaves instead of 72. N double-sided leaves create N cyclic display states, each composed from adjacent leaves. Eight positions allow six intended states plus two reserves; artwork remains unassigned. The 20/24/60-tooth gears, D-shaped bores, shafts, motors and PCB interfaces are unchanged. Each state requires 45° drum / 135° motor-output travel; nominally 1536 half-steps at 4096 half-steps per motor turn. Firmware was not changed. Loaded flip dynamics and homing phase still require calibration.

NFC remains base-mounted with two Ø2.4 mm printed pins through the header-end holes into L's Ø3 mm bores, a bottom shelf and four M2.5×8 foot screws per H/L pair. The nominal 34 mm used-hole spacing is not measured on the actual board lot. Other PCBs retain screw or screw-actuated edge-clamp mounting; 54 retention screws total. Plain pilot holes are owner-tapped. Cards retain 32×58×3.28 mm, 0.64 mm skins and a 2 mm centered-tag cavity. FFC, header/wiring reserves, button heights and the recessed USB interface are unchanged.

The selected set is 76 printed pieces, including 37 engraved major parts, 24 leaves and 15 small drivetrain pieces. Plates 1–3 are blue; plates 4–5 combine orange parts, all flip leaves and NFC card halves. Every plate uses one color. X1C / 0.4 mm / Generic PLA retains A16's uniform-speed profile, 0.16 mm layers and 12 mm³/s flow cap. Total estimate: **32 h 38 min 43 s / 550.02 g**; no printer job was sent.

Fusion visual review, native/cloud reopening, unchanged-interface checks, six eight-hole disks, eight unique leaf angles per module, F insertion checks and slicer bounds pass. All five slices have zero model warnings. These are digital results, not physical fit, adhesion, strength, RF/audio or powered acceptance. The owner will dry-assemble the full print in the laboratory.


## 2026-10-30: A16 exposed side pressure faces; A15 base-mounted NFC

A16 exposes the front cover’s two upper spring paddles at the left/right sides by removing the outer rails beside the long slots. Each pressure face is 12x3.6 mm, reaches the 246 mm outside envelope and remains flush with the cover top. Press the upper paddles inward about 1.2 mm, lift the front cover 20 mm and withdraw. The lower catches, base and rear cover retain A15 geometry; the rear cover retains its original release and 20 mm lift. The lower catches are not the finger-pressure surfaces. Force, retention and fatigue remain physically unmeasured.

A15 first completed two-pin/bottom-shelf reader capture, screwed base feet and cover-only registration, plus reversible driver/Hall/MIC retention. A16 changes only the front cover’s upper paddles for direct finger access; electronics and NFC mounting remain. A14-S02 and A15 slices are historical; A16 is selected. The speed revision responds to owner observation without claiming tested adhesion.

## 2026-10-30: A14 — side clips, recessed USB and tapped PCB seats

A14 restores left/right quick-release clips on both covers, with no cover-to-base glue. USB uses a recessed close-fitting aperture. Main, Voice and all four button PCBs use printed edge stops and top screws into owner-tapped seats. The body remains 246x158 mm, with a 57 mm one-piece base, cover top Z61 and display frame top Z115.

Use 4 M3x8 screws for Main, 4 M2.5x8 for Voice and 2 M2.5x8 for each button PCB: 16 screws total. M3 pilots are Ø2.50 mm and M2.5 pilots Ø2.05 mm, through the printed seat. No threads or underside nuts are modeled. Clean/tap before electronics installation. Lower Main 0.9 mm to the right, slide left into the Type-C aperture, then fasten from above. C-1 remains unglued and removable.

## 2026-10-30: A13 — enclosed NFC and serviceable PCBs

The owner rejected exposed RC522 boards and requested more width instead of vertical overlap. A13 is 246×158 mm, with the display group rearward by 34 mm and readers fully below the cover. Main/Voice mount by removable M3/M2.5 through-bolts and underside nuts; C-1 lifts out. Cards grow to 32×58 mm, retaining centered tags and 12 mm grips. The set remains 128 parts / five plates. A12 is preserved history.

## 2026-10-30: A12 historical iteration

A12 reduces length to 246 mm, restores a one-piece base, raises the straight frames, staggers horizontal RC522 reading sides, and centers the NFC tag in two bonded card shells. The 128-part set occupies five plates. A11 and earlier dimensions, counts and print selections below are historical. See the [current design map](DESIGN_MAP.md).

## Previous A11 design branch

**R31 A11 was the previous complete-device digital review candidate. LED/commercial-latching-button PCBs were completed and packaged first; CAD then changed to straight columns, beams and plates. All four control boards now share the recessed height. Keycaps are deferred. P05/P06 and older print selections are withdrawn; no new prototype was released.**

Original MRS/MDD files, the old website and the revision descriptions below are preserved history, not current manufacturing drawings. Start at the [design map](DESIGN_MAP.md) and [R31 A11](assemblies/R31-simple/README.md).

A07 removes outer drum-gear clamp hubs and six fasteners while preserving teeth and inner bearing necks. The owner then rejected a base assembled from separate plates. A08 restores two integral floor/wall/post halves, located by two short bumps and bonded along the middle seam, removing ten printed pieces. The 361.6 × 181.6 mm whole base exceeds the X1C bed; each half fits.

## Why the main directions changed

1. **Real mechanism instead of display envelopes.** The user rejected the original two-leaf placeholder. The unavailable MakerWorld source was explicitly replaced by the preserved iz2k/flip-clock source, with drum, leaves, axles, motor and transmission. This is a derivative, not a claim to reproduce MakerWorld 908946.
2. **Display area within a compact height.** R03 widened leaves; R04 increased leaf and drum height together, producing an unacceptable tall structure. R05 retained 82 × 30 mm leaves, restored a compact drum and moved the idler rearward. The front reading leaf now targets a 4 mm lid gap; the card exposes 12 mm.
3. **Hall position follows the drum.** The sensor belongs at each drum's side. A vertical PCB, 90° formed leads and recessed carrier preserve display width. Package acquisition, physical retention and service access were treated separately.
4. **A latched electrical state needs latch-aware sensing.** R27 found that the earlier slider-only ramp could signal selection while the first press was merely held down. B3 drives the NKK detector from the cam's latch branch. Automatic routing and contacts still need real tests.
5. **A useful trial must fit the product.** The R28 112 × 86 mm button fixtures were too large for adoption. R29 returns to the real 24 mm cap, 8 mm stroke, real card size and product mounting interfaces. The NFC trial now has a deliberate top release rather than pull-through retention.

## Revision index

All links in the table lead to the original detailed addendum or retained experiment. Each addendum links its native models, source provenance and scoped checks. Package substitutions below refer to mechanical representations, not electrical BOM substitutions.

| Revision | Change and reason | Status / remaining limitation |
|---|---|---|
| [R01](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r01-review-corrections-2026-10-25.md) | Initial enclosure review; user required complete drum, buried motor, transmission and drum-side Hall geometry. | Placeholder mechanism rejected. Two timestamped R01 natives retained. |
| R02 | No independently named R02 release found in the imported native registry. | Do not infer a missing approval or create a fabricated revision. |
| [R03](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r03-wide-display-recessed-hall.md) | Widen 24 source leaves to 82 mm; recess vertical Hall PCB and form its leads 90°. | Width target and nominal 1.7 mm magnetic gap; physical forming/sensing open. |
| [R04](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r04-tall-display-transmission.md) | 30 mm leaves, larger drum, 20/60/60 gears and 3:1 reduction. | Excessive height rejected; height/transmission superseded by R05. |
| [R05](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r05-compact-display.md) | 4 mm front-leaf gap, 75 mm exposed mechanism; 42×45×4 card with 12 mm exposure; rear-offset 20/24/60 gears. | Current compact geometry direction; complete flip dynamics remain unverified. |
| [R06](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r06-external-boards-controls.md) | Public ULN2003 board geometry and NKK detector/bracket; 24 mm selector cap and 8 mm travel. | External-board lot and detector geometry are references; slider-only sensing later found insufficient. |
| [R07](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r07-exact-connectors.md) | Exact Hirose 30/10-way FFC connector geometry replaces generic bodies. | Connector source does not close FFC mapping, bend or service access. |
| [R08](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r08-vendor-pcb-parts.md) | Manufacturer headers and Panasonic bulk-capacitor package. | Rigid native-PCB placement; not received-part measurement. |
| [R09](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r09-microphone-procurement.md) | Exact PUI digital microphone representation; record prompt DigiKey procurement requirement. | Stock observation is historical, not current availability or receipt. |
| [R10](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r10-vendor-resistors.md) | Manufacturer-linked RC0805 geometry at 86 fitted references. | Shared package source, not 86 unique measured parts. |
| [R11](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r11-ti-packages.md) | First four TI-linked package sources at seven placements. | Exact MPN and family-package evidence distinguished. |
| [R12](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r12-ti-hall.md) | Exact DRV5023 package; retain package/lead roots and model custom bent lead tails. | Custom forming is not factory qualification. |
| [R13](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r13-hall-retention.md) | Connected recessed carriage, rear cover, shelf, screws/nuts and extraction channel. | Proposed hardware and magnetic/print fits remain open. |
| [R14](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r14-ti-completion.md) | Complete eleven-part TI download batch with six more sources. | Carrier-equivalent and family-package references remain explicitly classified. |
| [R15](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r15-kemet-capacitors.md) | Seven KEMET maximum-size models at 31 placements. | Height differs by exact MPN; not one universal 0805 height. |
| [R16](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r16-tactile-switches.md) | E-Switch recording/reset switch geometry and insertion review. | Lead-to-board fit finding remains open; fused STEP cannot simulate travel. |
| [R17](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r17-frame-fastening.md) | Join each frame into a connected printed body; add bottom-access M3 base fastening. | Nominal geometry; complete frame orientation/strength unqualified. |
| [R18](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r18-mechanism-retention.md) | Motor-ear supports/bolts and top bridge fastening. | Purchased motor-lot fit and assembly process remain open. |
| [R19](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r19-shaft-bearing-retention.md) | D-shaft target, bearing shoulders/caps and axial retention. | Shaft manufacture, bearing source and worst-case fit remain open. |
| [R20](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r20-idler-support.md) | Replace shoulder placeholder with screw, washers, sleeve and nut stack. | Sleeve/bore fit, friction and locking still need trials. |
| [R21](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r21-usb-source-review.md) | USB public-source comparison; retain complete KiCad body, use source pin tails only. | Hybrid body overlap rejected; public shell remains reference-only. |
| [R22](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r22-card-retention.md) | Anchored card guides, cantilever detents, bottom stop and M3 feet. | Pull-through retention superseded for the trial by R29 positive top-release latch. |
| [R23](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r23-st-package-review.md) | ST-linked MCU package integration with dimensional/pad comparison. | Source height/lead-width deviations retained as unresolved; not silently accepted. |
| [R24](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r24-reader-envelope.md) | Correct reader reserve from 40×47 to 40×60 mm. | 4 mm depth, actual antenna, holes and mated connector remain unmeasured. |
| [R25](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r25-magnet-source.md) | Manufacturer-generated 9098 magnet model, Ø3×2.5, diametric magnetization. | Pole fixation and N35/N35SH source discrepancy remain open. |
| [R26](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r26-magnet-retention.md) | Curved removable magnet cap, captive nut and keyed adhesive well; service pose checks. | Current whole-device review baseline; glue/material/field/complete motion unqualified. |
| [R27](archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r27-selector-source-study.md) | Study JoelG cardioid source; identify first-held-press false-selection problem. | Research only; source is too large, scaling alone destroys printable features. |
| [R28](archive/voice-branch/mechanical/enclosure-v0.2.1a/prototypes/R28-spring-free/START-HERE.html) | Two card retainers and two printed-return button bench trials. | Oversized 112×86 button fixtures; historical, not product-fit candidates. |
| [R29](prototypes/R29-integrable/README.md) | N3 open-front top-release card guide; B3 35 mm core, 24 mm cap, 8 mm stroke and latch-branch NKK linkage; 1.0/1.2/1.4 mm springs. | Digital checks passed; automatic mechanism, electrical thresholds and lifetime await physical tests. |
| [R29/S01](prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.md) | Official Bambu Studio conditional P1S/PLA/0.4 slicing; reverse N3 latch to put its long arm on bed; add necessary supports, slow small-feature process. | Sliced candidate, not physical acceptance. Actual spool, nozzle and Textured PEI bed must match. |

## R29 rejected iterations and corrections

The [first review](archive/r29-first-review/), [second review](archive/r29-second-review/STATUS.md), [third review](archive/r29-third-review/STATUS.md) and [mesh review](archive/r29-mesh-review/STATUS.md) remain intact. They are not print selections.

- Early integration reviews found fastening/clearance problems. The second review exposed foot cavities refilled by a later Boolean union and a button flange/keeper overlap.
- The next review found nut corners and screw tips interfering. Nut pockets were rotated 30° and clearance depth increased; mounting datums stayed fixed.
- The 1.0 mm spring had a tangent root/boss contact producing a non-manifold edge. A solid fixed-root web corrected all three variants without changing free beam runs.
- The final R29 native checks sampled 81 slider, 105 prescribed follower and 91 card positions. The documented 9 mm³ free-spring/hook overlap is preload representation, not a deformed-spring simulation.
- S01's first slicing pass then exposed the N3 arm's 0.3 mm underside offset. Rotating that part 180° about X in the print input eliminated the suspended arm without changing its CAD shape. The guide's undercuts require removable support. Slicer evidence is kept separately from native geometry evidence.

## Preservation and future revision rules

The 2026-10-26 recovery preserved 210 automatic-recovery files and 36 native cache files. The subsequent responsive Fusion session exported and closed all 153 then-open documents; five later work documents were also archived/closed. The [live index](archive/live-session-2026-10-26/index.html) contains 158 exports, while the separate [recovery registry](archive/2026-10-26-fusion-recovery/registry.json) contains 246 files. These counts are different collections, not 404 accepted designs. SHA/ZIP checks establish file integrity, not geometry acceptance.

Use a new `Rxx` directory for changed mechanism geometry; use a new `Sxx` under its `slicing/` for changed orientation/material/nozzle/process. Record parent revision, reason, changed interfaces, source hashes, checks and unresolved physical tests. Keep failed trials with a rejection note. Never overwrite an accepted trial or promote a numerically later filename automatically. Preserve native Fusion files and close documents immediately after verified save/export. Git LFS tracks binary history; local commit does not imply a remote backup or push.

## R30 A01–A04 — independent covers and base-supported controls

On 2026-10-27, A01 exposed rear-leaf/base collisions (34/132 samples). A02 added open wells and fixed display ledges; A03 integrated R29 controls and base bridges. A04 moved the rear seam off a thin fragment, added ribs, increased rear lift and changed selector mount clearances. 524 cover and 546 control-surroundings positions were clear; the inherited free-spring/preload overlaps remain explicit. The saved native was reopened and its 2,778-body summary matched. The [revision record](assemblies/R30-serviceable/README.md) preserves failed versions and source snapshots. Whole-assembly simplification, remaining floating controls, harnesses and manufacturing checks are still open. No R30 print release.

## 2026-10-27 — persistent CAD branch and dual storage

The user required ordinary iterations to remain on one branch, with commits tracking versions. The CAD branch was renamed to `cad/mechanical-design`; only major design divergence should create another branch. Its first successful remote push retained the existing history through `926cc69`. The interrupted old-name push created no remote version-named branch.

The user also required native models in both Git and Fusion cloud. The [dual-save policy](SYNC_POLICY.md), [cloud index](CLOUD_INDEX.md) and source-hash/cloud-ID map make this explicit. The existing AgentDock project is reused; older root-level designs are preserved. No assembly geometry or physical acceptance changed as a result of storage synchronization. [REC/MIC input research](assemblies/R30-serviceable/CONTROL_INTERFACE_STUDY.md) records the next mechanical work; A04 was the latest native candidate at that storage checkpoint; A05–A08 follow below.

## 2026-10-27 — A05–A08 microphone and shell review

A05 lowers the digital microphone and models a short floor sound channel. The axial probe is clear; left-keeper tool access, underside print orientation, acoustics and FFC issues remain open. The owner then requested rear coverage below the flips, interlocking shell seams independent of adhesive thickness, thicker walls/covers, front-cover side catches and rounding. M30-U01–U05 supersede conflicting A04 shell decisions.

A06 introduced the stepped rear cover and mechanical seams, but had three static interference pairs and 23/132 colliding removal positions. A07 cleared static checks; the long rear catch still swept into the idler screw at 8/132 positions. A08 uses folded rear catches behind the transmission, fills historical base adhesive voids and restores two affected mounting bores. Changed-shell static checks and 132 prescribed removal poses are clear, as are 183 left/right joint insertion poses. Every native candidate, executed source, raw collision result and screenshot is preserved.

The [current A08 record](assemblies/R30-serviceable/README.md) states final interface checks and fabrication limits. R29/S01 remains unchanged; whole-device mounting, slicing and physical acceptance are incomplete. Ordinary revisions continue on `cad/mechanical-design` and in the existing private Fusion project.

## Latest owner correction: accessible pinless joints and simpler flip frames

M30-U06 supersedes the A08 joint implementation: no separate round locking pins, drilled locking bosses, or long enclosed grooves. Use two short end mating segments with an open middle, generous entry relief, exposed surfaces for hand filing/sanding, and optional glue access. Dovetail/tongue-and-groove or integral elastic retention are acceptable directions; dimensions and assembly paths must be verified. A08 remains a saved, geometrically checked historical candidate, not an accepted joint design.

M30-U07 records the owner's TA review: simplify the flip mechanism's top retainer, stacked side brackets and slotted adjustment plates; reduce unusual printed shapes, separate structural pieces, fasteners and assembly interfaces. Preserve required moving parts, display area/height, embedded side Hall sensing, transmission function and independent cover removal. Any merged frame must still admit drum/leaf assembly and allow hand finishing of bearing and mating surfaces.

## A09–A15 continuation — pinless shell, simplified flip support and front-wall MIC

M30-U08 adds left/right/rear support for the rear cover and flush Z72 exposed rims. A09–A11 preserve failed dovetail/withdrawal trials. A12 clears static and cover checks but fails released base/rear joint insertion. Four inherited electronic bodies appear additionally on native reopen; common geometry matches, additional-body checks are clear, and the visibility cause is not established. A13 moves the base station to Y23, rear seam to X112.5 and rear latch to Y145, opens 2.6 mm under the seam flexures, and merges Hall carriers into the frames. Three real conflict types per slot were corrected in A14.

A14 has two short open-ended dovetails at each shell seam, five integral retaining shoulders and zero separate shell pins. Each Hall frame/carrier/keeper set changes from three to two prints and eight to two fasteners; three slots therefore remove three prints and eighteen fasteners. A flat top bridge retains the original leaf-contact tongue. The saved source/native and raw copied-screw internal overlaps are retained. 183 seam-insertion poses, 60 release shapes, 132 cover poses and 546 actual N3/B3 positions pass their documented checks. Local/cloud geometry summaries match; physical fit, flexure life, complete flip motion and Hall tooling/gap remain open.

M30-U09 was revised by the owner during work: the proposed top-panel microphone mount was withdrawn in favor of a base-front-wall mount. No top-mounted native revision was produced. A15 rotates the MIC electronics rigidly to face the Ø2.5 front aperture at X241.8/Z21.5; the original floor hole/pockets are filled. A sealed 3.8 mm route, wall-integrated guides, one flat keeper, soft edge pads and two M3 screw/nut pairs are modeled. Covers no longer require a MIC disconnect. Four staged service operations (164 poses), driver access, 132 cover poses and 546 control poses versus the new mount are clear. The original disconnected-keeper attempt and coarse service/probe failures are preserved; a Ø0.4 PCB-path gauge and Ø0.2 native-package gauge explain the actual Ø0.25 source-model port.

The 30 mm FFC cannot reach. A 76±3 mm 10-way candidate has a 51.43 mm corridor, provisional 8 mm insertion budget and at least 13.57 mm nominal minimum-length slack; a separate free loop volume is reserved. Cable type/contact mapping, twist, engagement, strain relief and longer-cable I²S remain unaccepted under AD-ICD-FFC-001. No BOM, net mapping, print package or physical acceptance is changed. Native A15 and paired current records are maintained under cad/; normal CAD-only Git/LFS push and private Fusion synchronization continue on the same branch/project.

## A16 continuation — Hall nut service and REC space study

Native A15 checks exposed a conservative 9 mm wrench-head collision at all three Hall nuts. A16 replaces the wrench-held interface with a short rear-open anti-rotation slot (5.9 mm high, 3.1 mm thick) in each existing frame and a retaining fence on each existing keeper. The same M3 nut is rotated 30°; no new print or fastener is added. No electrical, sensor/magnet, front-wall MIC or shell datum is moved.

All changed-part static checks, 369 screw/keeper/nut extraction poses, 183 Hall-payload extraction poses, six driver envelopes and 132 cover poses are clear. Each 33-body Hall payload withdraws rigidly after removing its keeper and unplugging its harness; module isolation is required. The nut first meets a slot wall at the sampled ±9° orientation and cannot rotate continuously to the next hex orientation when its axis is held by the screw. This verifies interference-based restraint, not torque strength. Retained-body comparison confirms 2,742 A15 bodies unchanged; local reopen has 2,751 bodies and an equal geometry summary.

REC remains unimplemented. Temporary native probes show candidate diagonal lever bands and input/output posts clear; the first support bar hits three J6/J7 pin bodies. The study now distinguishes a possible 0.2 ideal displacement ratio from safe switch travel, and records the unresolved installed switch height, guide, return, stop and plug access. The former A04 microphone directions in CONTROL_INTERFACE_STUDY are superseded by A15's actual front-wall design.

The A16 native, source, images and raw evidence are maintained under cad/ and synchronized to private Fusion. Normal Git/LFS push uses the existing cad/mechanical-design authorization. No R30 slicing, print, physical force/fit test, purchase or electrical source change occurred in this continuation. R29/S01 remains the conditional print handoff; the whole mounting objective remains open.

## 2026-10-27 — A17–A19 remote REC and retained front-wall MIC

The board's existing optional J8 is parallel to SW4. A19 uses an additional same-model TL1105AF100Q directly below the original cap, keeps onboard SW4, integrates the support into an existing B3 bridge, and adds a removable guide plus two independent M3 adjustable stops. No electrical source, BOM or purchase changed; final two-wire harness, disconnect, insulation and strain relief remain open. B3 remains the separate long-travel latched selector.

A17's inward nut withdrawal hit supports at 3.3 mm. A18 corrected the withdrawal direction but its 6.4 mm channel could let the nut rotate. A19 uses outward-open 5.9×2.8 mm channels with the hex rotated 30°; nominal ±9° fixed-axis samples contact the walls. The switch-release check was also corrected to keep the printed beam root fixed. Earlier natives, construction failure and raw results are preserved.

A19 static checks, five service stages ×41 positions, 546 control positions, 132 cover positions, two D6×40 tool envelopes and MIC slack volume are clear. At nominal 0.25 mm travel the cap contacts the fused vendor actuator reference; raw penetration remains recorded, not accepted as actuator simulation. At 0.30 mm both separate stop heads obstruct the flange. Stop calibration/anti-drift, spring return, printed force/fit/fatigue and electrical continuity remain unaccepted. All 2,749 retained bodies, including front-wall MIC and the A16 Hall mounts, have unchanged geometry summaries. Local and private-cloud reopen each match 2,757 visible bodies; this is not full topology proof.

The user's modified A15 review was separately archived before work and left open without overwriting its cloud model. Build/check documents were closed as each finished. A17/A18 are history, A19 the selected review candidate; Git/LFS and private AgentDock/CAD Review keep all three. No R30 slice/print release was made; R29/S01 remains the conditional isolated trial package.

## 2026-10-27 — A20/A21 open driver retention

A21 replaces the proposed four carrier screws and four PCB screws per driver with printed base release arms/open L stops and carrier rear lips/front flexures. It adds no separate fastening parts; 24 proposed positions are retired, not 24 physically installed screws removed. The 16 public reference solids per driver shift forward 2 mm without scaling/trimming. Actual ELEGOO lot correspondence remains open.

A20's clip roots/front locators intersected the flip feet by 108 mm³ per slot in Y139–147/Z3–6. Its rejected native and intersection bounds remain preserved. A21 restores carrier feet to Y152/169, anchors clips at the rear and adjusts board supports independently. Static checks, 699 carrier/PCB service positions, 41 prescribed release states, 132 cover positions and nine provisional plug reserves pass. The front cover/flips remain installed in service checks; rear cover and driver leads are removed/disconnected. Release geometry is not FEA or a force/life test.

Native Boolean differences show zero original base material removed and additions confined to Y147.4–177.2; front-wall MIC interfaces remain intact. 2,704 other body summaries are unchanged. The local A21 has 2,757 visible bodies. User review A15 stays open; all our build/check documents close after use. Current source, two native revisions, images and paired installation notes are retained under cad/. Git/LFS and private Fusion use the existing branch/project. No electrical/BOM/procurement, R29 print package or physical acceptance changed. Reader retention, optics, final harnesses and whole-product manufacturing checks remain open.


## 2026-10-27 — A22–A25 nominal reader docks

A25 adds three independent reader frames, short sideways dovetails on the existing N3 legs, two short guide stations per edge and a manually released printed top hook. No fasteners are added. The front cover limits dock lift. PCB-only service keeps the rear cover installed; whole-dock service removes both covers, lifts 11 mm, retreats 6 mm, then lifts clear. All flip modules remain installed. This preserves the original N3 rear print plane; no old N3 material is removed.

A22 had pocket refill, PCB and rear-tray intersections; A23 cleared static checks; A24 passed service checks but added rear tabs outside the N3 print plane. A25 relocates those tabs sideways. Each native/source/evidence remains history. The new 40×60×1.6 PCB is a nominal interface, with assumed thickness and edge/component/header keepouts, not an authenticated HiLetgo board. The older 4 mm reserve remains hidden history. Actual antenna alignment, board fit and powered RF remain open.

A25 passes installed static checks, 825 service positions, 63 release states, 132 cover poses, 153 card positions and nine provisional reserves. 2,751 inherited summaries are unchanged; local reopen matches 2,760 solids. Each N3 pair of tabs adds 125.44 mm³ within the original rear plane. These are nominal CAD results, not FEA, print/fit/life or electrical tests. Source, paired service/printing notes and images are under cad/. The private Fusion and authorized Git/LFS branch retain all revisions; our documents close after use, and the user's A15 review is preserved. No R30 slicing or print release; R29/S01 remains the conditional trial package. Optics, actual harnesses and whole-product manufacture remain required.

## 2026-10-27 — A26–A29 optical mounting; front-wall MIC retained

A29 replaces five floating LED stubs with five clear straight rods, three printed receivers sharing Voice A mounting holes, and five short cover windows separated by air gaps. The long rods stay with the base. Existing D1/D2/D3/D4/D7 mapping is retained; D5/D6 and mainboard diagnostics remain hidden. The windows move to Y69 behind the central selector; identification and seated visibility need review. Four Voice board screws/open nut channels are now represented. Stock is a dimensional acrylic candidate; exact adhesive and optical qualification remain open, with no purchase or electrical/BOM change.

A26 collided with components/support/heads; A27 with headers. A28 was static-clear but its crossbar was rejected during service planning. A29 separates the crossbar; first two service attempts exposed button/header collisions. The final sequence loosens the screw5, lifts8, offsets VALID left3 or rear-right2.8 rearward, lifts70 total and withdraws110 forward. Earlier native/source/check evidence is preserved.

A29 passes static checks, 519 service positions, 132 covers, 396 control positions, four tool reserves and five maximum-rod envelopes. The 2,753 inherited summaries match; local reopen has 2,776 equal summaries. Base Boolean changes are confined to Voice mounting bosses; front-wall MIC geometry and FFC spare space remain unchanged. This does not validate whole-board harness service, actual keys/rotation, nut insertion/restraint, adhesive, optical efficiency, printed fit or structural life.

Native files, paired optical assembly notes and evidence are retained under cad/, with Git/LFS and private Fusion dual storage. Our documents close after use while the user's modified A15 review is preserved. No R30 slicing/print release was made; R29/S01 is unchanged. The whole mounting/manufacturability goal remains open.

## 2026-10-27 — A30–A34 mainboard service and removable selector supports

A34 replaces six planned glued bridges with removable modules using 3.2-high open floor stops, 0.3 side clearance and front-cover capture. Old shallow keys/narrow pockets are retired; feet bear directly on the floor. Six M2.5×10 flat-head/nut guide fixations move to Y14. Four M3×8 mainboard pairs use open nut channels: (103,15) leftward, three rearward. No print count increase; NKK/latch travel and front-wall MIC stay unchanged.

A30 collided with keepers/spacers/guides, A31 with springs. A32 passed static/module extraction but failed two front nut paths. A33 introduced broad stops and rearward nuts; one path still crossed the base dovetail. A34 moves that nut left, retaining the seam. Failed natives, sources and checks remain preserved.

A34 passes static, 870 service positions, ten tool envelopes, ten fixed-axis nut-restraint checks, three cover captures, 132 cover poses, 396 control poses and 519 inherited optical-service compatibility positions. 2,765 retained body summaries are unchanged; local reopen matches 2,796. Base differences remain in low mounts/stops and outside the MIC region. Helical thread withdrawal, worst-case retention/tolerances, print strength, real plugs/hands, continuous sweeps and physical acceptance are not proven.

Natives, paired BOARD_SERVICE notes, source hashes and rejected/passing evidence are under cad/. A34 is selected; R29/S01 remains the unchanged conditional isolated trial package. No R30 slice or electrical/procurement change. Our Fusion work documents close after use while the modified user A15 review remains. The whole objective stays open.

Storage verification: all five new A30–A34 natives completed private Fusion upload/processing, bringing the index to 101. A34 cloud v1 matches 2,796 local visible geometry summaries. Only the user A15 document remains after checks. Actual acoustics, harness and print qualification remain unaccepted.

## 2026-10-27 — A35 separate revision files, current geometry only

Owner review exposed hidden historical components accumulating inside successor archives. A35 cleans a separate A34 copy: 723 → 499 root occurrences, 2,337 → 1,466 total occurrences, 36,255,760 → 19,058,294 bytes. All 2,796 visible body summaries and the current MIC routing reserve remain equal, including after native reopen. Historical files are untouched; the modified A15 review was exported and checked separately before all documents closed. No mechanical geometry or physical status changed.

Future iterations copy and rename the current file first, then replace parts in place. The new helper rejects unregistered hidden geometry; the canonical entrypoint disables old append-and-hide builders. Historical component labels may remain on current parts. See cad/assemblies/R30-serviceable/REVISION_HYGIENE.md and A35 evidence. This does not establish a measured frame-rate improvement or a print release.

Storage verification: A35 and the preserved A15 review both completed private Fusion processing; the index now has 103 native files. A35 cloud v1 was reopened and matches all 2,796 local visible body summaries. The copy/rename/in-place replacement and hidden-history rejection check passed; no test revision was saved. All working documents are closed.

## 2026-10-27 — A36 top-service flip-module base joint

The full-module probe found that the old frame foot intersected the driver carrier/PCB when lifted. A36 replaces twelve bottom-access screw/nut pairs with three top-access pairs and four short base keys per slot, without increasing printed-part count. Feet are opened around the driver and relieved around both sides of the existing base seam. The release path is rearward 7 mm then upward; nut withdrawal is forward. Receiver walls are 2.4 and roofs 2.7 mm nominal. Upper mechanism, leaf gap, front MIC and other fitted geometry remain.

Four rejected independent natives retain static key/tip-depth and rear-wall/driver/seam collisions. The passing run checks 921 service positions, three tools, positive geometric constraints and fixed-axis nut restraint. 2,731 untouched body summaries match; local reopen has 2,751 visible bodies. Slot-frame Boolean differences after translation are zero. Changes remain below Z12.8, leaving the inherited cover routes unchanged. This does not establish physical rocking/stiffness, clamp torque, print/support quality, actual hands/wires or a continuous sweep.

A36 starts from a separately renamed A35 copy and replaces native bodies in place; removed hardware is deleted from the copy. Old/rejected designs are separate files. Paired FLIP_MOUNTS notes and local detail views are under cad/. No whole-shell print release or electrical/BOM change; R29/S01 remains the isolated trial package. Further harness, manufacturing, exterior-detail and physical validation work remains; the overall goal stays open.

Storage verification: A36 and four rejected development archives completed private Fusion processing, bringing the index to 108. A36 cloud v1 was reopened and matched all 2,751 local visible body summaries; all working documents were closed. The new native is 18,508,174 bytes and contains only current geometry plus the registered MIC routing reference. Git remote synchronization is checked after the scoped commit.

## 2026-10-27 — A37 guide continuity and P02 manufacturing trial

The full-frame study slices six orientations using the existing conditional P1S/PLA/0.4 mm setup. Y-up estimates 58.34 g / 5 h 28 min versus Z-up 70.38 g / 6 h 26 min. This is a digital comparison, not a qualified orientation: full-frame support cleanup, bearing surfaces, strength and school material remain open. Native Bambu preview did not complete; selected actual G-code layer SVGs were inspected instead, without claiming a full support preview.

The first A36 mounting coupon failed manifold-edge QA. Full-base inspection identified 24 diagonal edge-only contacts in driver guides and selector floor stops. A37 fills the exterior quadrant of each corner with 1.2×1.2 mm material, preserving inner mating clearances. Only the two base bodies change; 2,749 untouched summaries match. Both complete base meshes are closed, consistently wound and connected; no global triangle self-intersection scan is claimed. Static checks, 921 flip-service and 408 selector positions pass. Local reopen matches 2,751 visible bodies. The first partial repair and a service-payload grouping failure are retained with native/source/evidence; both were corrected before current selection.

P02 extracts two actual-size cropped parts from A37, preserving all four locating keys and the single M3 lock. Assembly and print-layout natives are separate. One conditional plate estimates 56.75 g / 4 h 51 min; mesh, profiles, object count, bed exclusion, extrusion-width bounds and G-code MD5 checks pass. The portable package and paired blank TEST_RECORD remain explicitly unprinted. P02 tests the base joint, not NFC/selector or complete frame strength. R29/S01 remains the N3/B3 package. No printer was contacted or started.

A37 begins as a separately renamed A36 copy and replaces bodies in place. It is 18,374,600 bytes; rejected and historical geometry stays in separate archives. All seven new natives completed private Fusion processing, bringing the index to 115. A37 and both active P02 cloud v1 files were reopened and matched their local summaries; no work documents remain open. Sources, QA, conditional package and paired notes are under cad/. The broad goal, full-shell manufacturing, actual harnesses and physical acceptance remain open; no electrical/procurement changes are included.

## 2026-10-27 — P03 full-shell process study; A37 geometry unchanged

All six shell parts were exported at full scale in ten flat orientations; a further rear-right 45-degree XY placement was added. Current native SHA remains cf4996e5e32e04dafb5debbd699be209bb610625e944798b87d55486c082607f. Source/private-cloud version was checked before both export runs. Scratch documents were closed; no additional maintained Fusion revision or embedded assembly was created. The initial rear-cover volume-estimate assertion and partial exports are preserved. Inverse rigid-transform Boolean differences are zero; all eleven meshes pass edge/winding/connectivity/bounds checks.

The P1S/PLA/0.4 mm conditional study found 1.086 mm finite-width bed margin for an axis-aligned 248 mm rear-right cover. The unchanged part rotated 45 degrees raises it to 7.248 mm, adding 0.77 g / 150 s. Face-down front-right slicing places support in all five optical counterbores; face-up has zero support contacts in those panel-thickness envelopes. Both front halves are selected face-up for access and matching visible finish. Other parts are Z-up. Six selected plates estimate 711.79 g and 198,003 s (about 55 h), excluding all mechanisms/electronics and physical cleanup.

All eleven slices pass CRC/MD5, configured profiles, object count, bed/exclusion and finite-width extrusion bounds, without slicer warnings. Selected native images and actual-layer SVGs were visually reviewed. This is not a complete native support-preview inspection, startup-path validation, physical adhesion/warping/cleanup test or manufacturing release. Paired SHELL_PRINT_PLAN and blank P03 TEST_RECORD document the choice and remaining gates. Shell joint/catch coupons, full-frame cleanup, actual wiring, cosmetic details and physical validation remain required; the overall goal is active. R29/S01 and P02 handoff packages are unchanged. No printer was contacted or started.

## 2026-10-27 — A38 FFC access and support clearance

Read-only extraction verifies three PCB hashes and 19 connectors, records 40 FFC pin pairs and 20 harness links including REC J8. Same-face cables with identical bottom-contact connectors retain a predicted reversal hazard; gold/opposite-face 0150200324/0150200100 are candidates only. No circuit/BOM change or procurement acceptance. The old MIC S surface has local edge/center ratios about 0.835–1.173, so its centerline cannot establish realizable unstretched ribbon reach.

Fusion probes found the Voice J1 tail intersecting the S2 front-left support. A38 modifies that support in place in a renamed A37 copy; the column remains 15 mm², front foot contact reduces 32 to 20 mm², and nominal tail gap is 0.5 mm. Static and 136 complete-module extraction samples pass; 2,750 unchanged summaries match and 2,751 visible bodies reopen. Sixty-four disproved hidden reference bodies are removed from A38, with prior originals preserved. The exported support is a closed connected mesh; no global self-intersection or physical-strength acceptance. The first test incorrectly retained the right front cover; its failed evidence and independent native remain.

Current native is 18,260,051 bytes; work documents close after use. Complete cable shape, engagement/bending/strain relief, real support/interfaces and acoustics remain unqualified; the whole objective stays open with no new print release. See cad/assemblies/R30-serviceable/HARNESS_INTERFACES.md.

## 2026-10-27–28 — A39 developed MIC route; A40 optical subsystem retired

A39 copies and renames A38, retaining every existing solid and adding one 2,880-node reference mesh. Developable cylindrical folds replace the rejected S-surface assumption. The initial tight return fails conservative self-clearance; a wider route passes the 115–127 mm external-length envelope, 136 S2 service samples and 704 control/cover samples. A 131 mm external route fails support clearance. Molex 0150200104, 127±4 mm opposite-face gold FFC, is only a candidate: engagement, radius, physical retention, continuity, actual stock and all remaining harnesses are open. An initial mesh-inventory API error and rejected native are preserved independently. [Routing record](assemblies/R30-serviceable/MIC_FFC_ROUTING.md).

The owner then rejects light pipes and requires onboard LEDs to be internal debug only. Fresh current-board netlists/PCB pads show no dedicated external lamp interface; historical main J12 was removed from the modular design. A40 independently copies A39, deletes 5 rods / 5 windows / 3 receivers, fills 5 cover holes and lowers 3 screws so Voice A uses four direct M2.5×10 fasteners. All 2,734 untouched body summaries and the reference mesh match. Changed static geometry, five aperture probes, 66 cover-addition positions and 100 screw-extraction positions pass. [Decision and limits](assemblies/R30-serviceable/INDICATOR_DECISION.md).

A40 is 18,251,705 bytes: 2,738 B-Rep bodies plus one reference mesh, no hidden history. Local/private Fusion v1 reopen matches. A38/A39 modified review sessions were independently preserved, hashed and synchronized, not silently merged. Normal work stays on cad/mechanical-design; no embedded past assembly is retained. P03's old right-front-cover slice is obsolete for A40; R29/S01 and P02 remain unchanged. Digital checks do not close physical, wiring, acoustic, thermal or whole-device print acceptance.

## H03 — placement study without a new assembly, 2026-10-28

[Recorded orientation and route results](assemblies/R30-serviceable/HARNESS_INTERFACES.md#h03-continuation--orientation-study-2026-10-28): complete Voice PCB quarter turns clear static solids but do not resolve the two FFC routes. A40 remains current; no rotated native or longer cable was promoted. The current assembly sequence also removes its stale optical step. All probe documents were closed.

## 2026-10-28 — bounded cleanup after review

[Review](DESIGN_RESET_REVIEW_2026-10-28.md) compares original requirements and actual construction and acknowledges excessive fixed parts/fixtures. Withdraw A41 cable clips. A42 merges per-slot supports, detector bridges and display ledges, saving 17 printed pieces and six screw/nut pairs. A43 only fills six retired internal cavities. P05 selects NFC and button on two X1 Carbon plates (74.82 g / 7 h 03 min 54 s), excluding full-frame studies, P1S and P04. Native revisions remain separate, with no hidden historical assemblies in the current file. Physical acceptance remains open.

## 2026-10-29 — R31 A01–A06

At the owner’s direction, PCB upgrades preceded mechanical work; all FFC interfaces and mainboard/MIC-A were preserved. Real KiCad editing, DRC, 3D and Gerber inspection produced a package for the user to forward to the TA. A01–A05 successively resolved straight-plate/motor/leaf, beam/cover, old index-clamp and FFC access conflicts. A06 lowers three slot PCB bottoms from Z67.4 to Z61.4 mm, retaining Master height. Actual Fusion section analysis confirms the large switch body below the cover, released tip about 5.2 mm above it and about 2.3 mm above after maximum nominal stroke.

A06 native static and scoped motion/access checks pass. Cloud v1 reopened with matching solid summaries and mesh, without hidden historical geometry. Necessary flip/drivetrain geometry is retained; locating pins and glue replace complex retention. See [R31 explanation and evidence](assemblies/R31-simple/README.md). Physical strength/fits, FFCs, RF/audio, brightness, power and keycaps remain subsequent work. No new prototype or print was made.

A09 lowers the complete recording/Master panel 6 mm and removes the raised beam land. All four PCB bottoms are Z61.4 and released switch tips Z77.195, projecting 5.195 mm above the cover. PCB sources, FFC connectors and integral base halves remain unchanged.

## 2026-10-29 — A10 full-device printing replaces P07

The owner cancels fit samples and requests whole-device printing for dry assembly without electronics, using Generic PLA of unknown brand. A10 separately copies A09 and cuts three Ø26 × 2 mm reader-facing tag recesses, with 1 mm remaining floors; card envelopes and every other body/mesh remain unchanged. A dirty A09 session was preserved independently before its geometry was compared. A10 local and private Fusion v1 reopened with matching solid summaries/mesh and no hidden historical assembly.

Nine X1C/0.4 mm/Textured PEI plates contain all 133 printed parts exactly once. Four hundred packing trials reserve brim margins, the cutter region and the front calibration strip; nine is the rectangular-clearance area lower bound under these selected orientations. Actual native Bambu views prompted correction of an earlier front-strip layout before delivery. Final slices produce zero support paths and no warnings. Moderate inner/infill/travel acceleration increases retain exterior/first-layer/bridge speeds, cooling and an 8 mm³/s flow limit: 224448 s / 1020.60 g versus 283264 s with old speeds, a 20.76% reduction. No remote job, purchase or physical pass occurred. [Selected handoff](assemblies/R31-simple/manufacturing/A10-full/README.md).

## 2026-10-29 — A11 assembly IDs

A11 adds 0.4 mm recessed alphanumeric IDs to 46 major pieces. Slot suffixes 1/2/3 mean left/middle/right when viewed from the front. Outer envelopes, locating geometry, four-button level, PCB/FFC interfaces and 2 mm NFC pockets remain. The other 87 meshes are unchanged (72 thin leaves and 15 smaller drivetrain pieces). The complete set still has 133 parts on nine plates: 62 h 39 min 50 s / 1021.76 g predicted, 19 min 02 s more than A10. All slices have zero support paths and warnings. Local and private Fusion v1 reopened successfully; no physical acceptance or print job is recorded.

## 2026-10-30 — A14 S02 slicing speeds

All five plates use revised speeds with A14 geometry, structural settings and packing retained. Estimated 37:36:34 → 26:07:04, still 561.05 g; [current printing guide](assemblies/R31-simple/manufacturing/A14-S02-speed/README.md). No physical validation.
