# R30 serviceable assembly iteration

[中文](2026-10-27-r30-serviceable-iteration.zh-CN.md)

- Event and recording date: 2026-10-27, America/Chicago; Fusion run evidence records UTC.
- Direction: Tom requested fewer screws, practical mounting/assembly, independently removable front/rear covers, better FDM manufacture and modest edge treatment. Tom also authorized a conditional PLA/0.4 mm prototype slice while school consumables remain unknown.
- Contributions: Codex generated/reviewed native Fusion candidates and records. No human physical measurements or tests are asserted.
- Evidence classes: implementation, nominal CAD calculation, software checks; no physical acceptance.

The prior R26 whole-device review and R29 N3/B3 prototypes remain preserved. Before generating new designs, one modified open Fusion document was exported with a hash and then closed. Its 2,740 visible-body bounds matched the archived R26; this does not prove identical internal topology. All later build and read-only documents were closed after exports/checks.

R30 A01 replaced the old lid with four pieces forming independently removable front/rear covers. The first removal check found 34 colliding samples out of 132: rear hanging leaves extend below the front display edge, and the latch downstand needs more lift. A02 opened the wells and added frame-supported display ledges at Z71, retaining a 4 mm front gap. A03 integrated R29 controls on six base-mounted button bridges. A04 moved the rear seam to X128 to avoid a 0.2 mm fragment, added 3 mm rear ribs, changed the rear lift to 8 mm and made the button mounting holes clearance/countersunk so the removable cover does not carry them.

A04 has 2,778 visible bodies, all mapped to 22 mounting-review families. 524 prescribed cover positions and 546 control-versus-surroundings positions were clear. Three inherited 9 mm³ undeformed spring/hook overlaps remain in the raw report. Reopening the saved native matched body count, bounds, volume and solid/lump summaries; this is not exact topological equivalence or physical validation. The new catches have only an elementary strain estimate, not a qualified material/force/fatigue model.

The full task is unfinished: microphone support/sound path, REC-to-SW4 linkage, continuous optical channels, driver/reader retention, actual harness and fastener access, further screw reduction and whole-part print checks remain explicit. These were not hidden by the passing cover test. No R30 slicing or whole-product fabrication release was made.

The existing R29/S01 delivery was rechecked: ZIP CRC and all 114 payload hashes passed, SHA-256 `6f3c3c31e7185fe3805a73f4fba4634f46f747b154fcbb98b82956f0cfbe211b`. Its four conditional P1S/PLA/0.4/Textured-PEI plates remain the isolated print handoff (estimated 45.25 g, 4 h 55 min). At that A04 build checkpoint, no printer was connected/started, electrical source changed or Git remote written; the later authorized storage synchronization is recorded below.

Records: [candidate](../../cad/assemblies/R30-serviceable/README.md), [mounting audit and next work](../../cad/assemblies/R30-serviceable/MOUNTING_AUDIT.md), [design history](../../cad/DESIGN_HISTORY.md), [R29 print instructions](../../cad/prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.md). All revisions, rejected geometry, executed-source snapshots, actual checks and review views reside under `cad/`; current assumptions are not backdated into old reports.

## Later storage synchronization and branch clarification

Tom required both Git tracking/remote synchronization and native Fusion cloud review access, then explicitly authorized normal CAD-branch pushes. He requested a versionless long-lived branch rather than a branch per iteration. Renamed the same local branch to `cad/mechanical-design`; interrupted the old-name push before it created a remote ref. Successfully pushed history through `926cc69` and 575 LFS objects to the existing SSH remote. No main-branch merge or force push occurred.

Synchronized 71 named native archives to the existing private Fusion project `AgentDock/CAD Review`, retaining all earlier root-level cloud documents. Recovery/cache/live-session duplicates remain preserved in Git and outside routine cloud navigation. A read-only cloud description setter failed on the first small upload; it was removed, the recorded cloud ID was reused, and no duplicate was created. A historical same-name source/reference pair was preserved in separate folders after a duplicate guard stopped the batch. Both diagnostic records remain in `cad/registry`.

A04, N3 and B3 were reopened from cloud and compared with their local archives: 2,778 / 3 / 18 visible bodies respectively, matching names, bounds, volume and solid/lump summaries. This proves neither full topology identity nor physical function. Temporary check documents were closed; the A04 document Tom had opened for review was preserved (one open document). All 71 local input hashes were checked when generating the bilingual cloud index.

The [sync policy](../../cad/SYNC_POLICY.md), [review index](../../cad/CLOUD_INDEX.md), [cloud mapping](../../cad/registry/fusion-cloud-map.json) and CAD-specific continuation rules establish the dual-save workflow. This session changed storage/history, not the A04 model. [REC/MIC research](../../cad/assemblies/R30-serviceable/CONTROL_INTERFACE_STUDY.md) records exact source/native inputs and unresolved next-iteration choices; no A05 build, R30 slice or physical test is claimed. Repository integrity passed after index generation; acceptance remains review-only.

## Later A05–A08 mechanical work and owner review

Built and saved A05 with a low MIC carrier/direct underside acoustic channel. Its axial probe is clear; the raw two screw/pilot overlaps are recorded. Left-keeper tool access, support underside printing, sound sealing and FFC electrical/routing issues remain open. The owner then requested fuller rear coverage, mechanically interlocking base/cover seams, thicker walls, side catches plus front locating tongues, and rounded large shell parts. These supersede conflicting A04 decisions (M30-U01–U05).

A06/A07 preserve the unsuccessful long rear-catch designs: A06 had three static pairs and 23/132 colliding removal poses; A07 cleared static checks but had eight removal poses hitting the idler screw. A08 moves the rear catch to a folded beam behind the transmission and removes buried adhesive-lap voids. Walls are 3.2 mm outward, covers 4 mm; the shell is 361.6×181.6 mm. The lower rear tray is Z62–66; front/rear prescribed lift is 9.5/1.2 mm. Eight printed cross-pins lock three left/right shell joints. R4 plan corners and 25 R0.8 exposed-edge fillets were created in Fusion.

A08 evidence: zero changed-shell static intersections; 132 clear cover-removal poses, 183 clear joint-insertion poses and 60 clear prescribed release shapes. A conservative swept box flagged the three selectors, so actual solids were checked at 546 combined button/card positions against current surroundings; all clear. Both coarse and refined results are retained. This does not simulate spring force, material fatigue, complete flip dynamics or physical fit.

All 75 maintained named native archives now have completed Fusion cloud records. A08 local/cloud reopening matches 2,793 visible-body summaries. Its working/build/check documents were closed; the single user-open A08 review remains. One interrupted A06 build was archived locally before retry after an API argument-type error. Models, generators, raw evidence, bilingual current records and historical reasons are under cad/. The whole mechanical objective is still open; no R30 slice, print run, electrical change or physical acceptance is claimed. Normal Git synchronization continues on the authorized cad/mechanical-design branch.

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
