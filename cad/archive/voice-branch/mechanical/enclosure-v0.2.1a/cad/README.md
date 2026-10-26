# AgentDock R26 CAD review

[中文](README.zh-CN.md) · [Requirements package](../README.md)

**Independent R28 mechanical trials:** [illustrated guide](../prototypes/R28-spring-free/START-HERE.html). Two NFC retainers and two printed-return button comparisons, with F3D/STEP/STL/3MF. B1/B2 are oversized 112 × 86 mm bench fixtures, not integrated button designs. Physical cycling and enclosure fit remain unverified. R26 remains the assembly baseline.

**Current review: R26 — curved magnet caps, captive nuts and keyed potting volumes in all three slots.** [Design and validation](../inputs/r26-magnet-retention.md). Static, sampled rotation and service checks pass; Hall gaps remain1.7 mm and reading gaps4 mm. Adhesive/polarity qualification, remaining BOM sources, full flip action, selector mechanism and complete wiring remain open.

## Open these files

| Artifact | Purpose |
|---|---|
| [R26 Fusion archive](fusion/AgentDock_R26_Magnet_Retention_Review.f3d) | Three compact slots, 72 leaves, buried motors, offset-idler gears, Hall assemblies, shorter NFC cards, populated PCB geometry and four shell parts |
| [R26 STEP](fusion/AgentDock_R26_Magnet_Retention_Review.step.gz) | Interchange geometry |
| [Front](fusion/R26_front.png) · [Top](fusion/R26_top.png) · [Right](fusion/R26_right.png) · [Isometric](fusion/R26_iso.png) · [R20 single module](fusion/R20_single_module.png) · [Idler stack](fusion/R20_idler_stack.png) · [Drive side](fusion/R20_drive_side.png) | Native Fusion images |
| [R05 bilingual design addendum](../inputs/r05-compact-display.md) | Dimensions, calculation, clearances and evidence limits |
| [Single compact module](reference/iz2k-flip-clock/derived/module24_compact82x30_hall_r05.f3d) | Isolated module |
| [Parametric gear set](reference/iz2k-flip-clock/derived/R05_gearset_parametric.f3d) | Autodesk-generated native gear features |

The combined file uses direct B-Rep components, not a fully parametric product model. Reproduction code: [r26_magnet_retention.py](../tools/AgentDockR01/r26_magnet_retention.py), launched by the registered AgentDockR01 script. Cloud document identity is in [active-document evidence](fusion/r26-active-document.json); the local archive is the unambiguous review artifact.

## Dimensions and checked scope

The plastic base underside is Z=0; feet extend to −2. Lid top is Z=71, front reading-leaf lower edge Z=75, bridge top Z=146. Thus the exposed mechanism is **75 mm** high and desk-to-top height is **148 mm**, approximately 60 mm lower than R04. Leaf dimensions remain **82 × 30 × 0.5 mm**, 24 per module. Drum hinge circle is Ø13 and endplate Ø16. Hall moves with the drum and retains a nominal 1.7 mm magnet gap.

Motor and drum axes are at Y=127, Z=55.003/106.432. The idler moves to Y=144.547, Z=68.273. Module-1 gears **20/24/60 teeth** have center distances **22/42 mm** and retain **3:1** reduction. Rear leaf-sweep and idler-fastener passages are cut through both lid halves where needed, including the permanent lap.

NFC cards shorten to **42 × 45 × 4 mm**, exposing **12 mm**. Tag centers, inserted bottoms and latch notches remain in place; label recesses become **34 × 8 mm**. Approximately 8 mm of the central lower leaf can remain obscured in a straight front projection. Grip, label legibility, latch behavior and RF fit need physical checks.

[Static module evidence](reference/iz2k-flip-clock/derived/r05-static-qa.json) checks 77 visible bodies with no intersections above 0.005 mm³. [Gear evidence](reference/iz2k-flip-clock/derived/r05-gear-cycle-qa.json) samples 37 phases over one tooth cycle with zero reported overlap. [Reopened assembly evidence](fusion/r05-reopen-qa.json) confirms 72 leaves and three 4 mm gaps, with no reported new-module/card-to-rest intersections (234 against 1131 visible bodies). These checks do not cover every non-module pair or prove dynamic leaf release. The first shoulder/lid conflicts and their correction are preserved under `evidence/superseded-progress/`.

## Provenance and outstanding work

The original [HTML visualization](../visualization/agentdock-enclosure-review.html) remains byte-identical with CSP and sandbox; SHA-256 `14a33021cd38f9640c4ed3906098e44858f14a9c1226767ef6e80d16e3674203`.

PCB solids are imported from the current KiCad exports: mainboard 704, Voice A 349 and MIC-A 36 B-Rep bodies (geometry counts, not component counts). [Coverage evidence](evidence/fitted-cad-coverage.json) records 182 fitted instances / 51 MPNs using 27 native package models; these are not 51 separately verified manufacturer CAD files.

The complete mechanism source is [iz2k/flip-clock](https://github.com/iz2k/flip-clock), commit `02f817494826135370f09070afe1a68fa1b2915c`, retained with provenance under `reference/iz2k-flip-clock/`. It is an explicit substitute for unavailable MakerWorld 908946 files. R05 is a substantial derivative, and its motor reference is not authenticated as the purchased ELEGOO lot.

Four exact Hirose STEP instances now replace the generic connector geometry. [R07 reopening evidence](fusion/r07-reopen-qa.json) confirms 4 mm reading gaps, 72 leaves and no reported connector-to-rest intersections. The selected Type A cable pairing has an unresolved pin-order conflict; see [R07](../inputs/r07-exact-connectors.md). R06 integrates three copies of the public ULN2003 reference (16 solids each) and five-solid nominal NKK derivatives. The ULN2003 reference is not authenticated against the purchased ELEGOO board, and the NKK derivative is not factory CAD. The RC522 FreeCAD candidate contains only a sketch. [R06 check evidence](fusion/r06-reopen-qa.json) reports no new interface/carrier/bracket intersections and no collisions in 51 selector poses; physical and latch verification remain open. [Driver detail](fusion/R06_driver_detail.png) · [Selector detail](fusion/R06_selector_detail.png).

Full flip release/stop action, torque and temperature, printed fit, axial retention, bearing/fastener stacks, motor/bridge clamp qualification, printed-frame strength, Hall forming and retention, push-push mechanisms, card-latch life, microphone seal, optical routing and complete cable/connector/service envelopes remain unfinished or unqualified. No static export establishes physical acceptance.

Rev 0.1 Word/PDF requirements remain historical drafts. Editable trace data now has 53 requirements. R03/R04 addenda are retained; [R05](../inputs/r05-compact-display.md) governs current height and transmission. Previous entry-point documents and their hashes are preserved in the R05 notebook and superseded-progress folder.

R08 adds 91 vendor bodies across 17 fitted component instances. [Reopening evidence](fusion/r08-reopen-qa.json) reports no new-to-rest intersections; two capacitor-internal overlaps exactly match its unaltered source. The 4 mm gaps and 12 mm NFC exposures remain. [PCB detail](fusion/R08_pcb_detail.png) · [Full requirement audit](evidence/r08-completion-audit.json). Exact manufacturer CAD coverage and the complete initial assembly goal remain unfinished.

R09 archive reopening checks nine microphone bodies against 1492 other visible bodies with no reported intersection above 0.005 mm³. The sound-port center aligns, six pads differ by at most 0.005 mm per axis, and 72 leaves, three 4 mm reading gaps and three 12 mm NFC exposures remain. [QA](fusion/r09-reopen-qa.json) · [Procurement evidence](evidence/mic-digikey-availability-2026-10-25.json).

R10 reopening checks 774 new resistor bodies against 1415 other visible bodies, with no intersections above 0.005 mm³ or check errors. All 86 placements match the native PCB reference coordinates, rotation and seating plane; 72 leaves, three 4 mm gaps and three 12 mm NFC exposures remain. [QA](fusion/r10-reopen-qa.json) · [Main](fusion/R10_main_detail.png) · [Voice A](fusion/R10_voice_detail.png) · [Source records](evidence/r10-passive-downloads.json).

R11 archive reopening verifies 56 new bodies against 2182 others, seven native placements and 48 lead-bottom projections onto PCB pads. No intersections above 0.005 mm³ or calculation errors were reported. This projection check does not certify solder joints. [QA](fusion/r11-reopen-qa.json) · [Main](fusion/R11_main_detail.png) · [Voice A](fusion/R11_voice_detail.png) · [TI batch status](evidence/r11-ti-batch-status.json).

R12 replaces three nominal Hall heads with exact TI-linked package bodies and formed-lead derivatives. Reopening checks 12 new bodies against 2226 others with no reported intersections above 0.005 mm³, nine actual lead sections aligned to native holes, and three measured 1.7 mm magnet gaps. Tolerance, forming, retention and magnetic validation remain open. [QA](fusion/r12-reopen-qa.json) · [Hall detail](fusion/R12_hall_detail.png) · [Hall top](fusion/R12_hall_top.png) · [Module cutaway](fusion/R12_module_cutaway.png) · [TI batch status](evidence/r12-ti-batch-status.json).

R13 reopening checks 57 new bodies against 2226 others, with zero reported cross-component intersections above 0.005 mm³. All nine printed parts have one connected lump. Cover and populated probe extraction were sampled every 0.5 mm over 8 mm in all three slots; 12 tool envelopes pass on removed modules. Side tools conflict with adjacent slots in the assembled device. Source screw overlaps are retained and matched within 0.001 mm³ numerical tolerance. Forming, adjustment travel, clamp load, printing and magnetic performance remain unqualified. [QA](fusion/r13-reopen-qa.json) · [Hall open](fusion/R13_hall_open.png) · [Hall closed](fusion/R13_hall_closed.png) · [Single module](fusion/R13_single_module.png) · [R13 completion audit](evidence/r13-completion-audit.json).

R14 reopens 68 new vendor bodies against 2277 others; all six placements and 60 lead-bottom projections pass, with no intersections above 0.005 mm³ or check errors. Source internal overlap checks pass. This does not verify soldering or maximum package tolerances. [QA](fusion/r14-reopen-qa.json) · [Main](fusion/R14_main_detail.png) · [Voice A](fusion/R14_voice_detail.png) · [TI batch](evidence/r14-ti-batch-status.json) · [R14 completion audit](evidence/r14-completion-audit.json).

R15 reopens 124 new KEMET source solids against 2314 others; all 31 placements, source overlap comparisons and compact invariants pass. The repeated Hall extraction/capture/tool criteria pass. Maximum package sizes are distinguished from nominal source dimensions elsewhere. [QA](fusion/r15-reopen-qa.json) · [Main](fusion/R15_main_detail.png) · [Voice A](fusion/R15_voice_detail.png) · [Voice A](fusion/R16_voice_detail.png) · [Switch section](fusion/R16_SW4_hole_section.png) · [R15 completion audit](evidence/r15-completion-audit.json).

R16 source geometry is unchanged. Reopening checks two new solids against 2436 others; positions, heights, source volumes and compact invariants pass. Eight full-thickness lead-hole checks fail. Eighteen reported body-pair intersections are localized to the same lower-hole issue (two substrate and sixteen copper pairs); no other new intersection or check error was reported. Factory free-state leads may require insertion deformation, which is unverified. No PCB change, procurement or fit acceptance is implied. [QA](fusion/r16-reopen-qa.json) · [Open interface and closure](../inputs/r16-tactile-switches.md) · [R16 completion audit](evidence/r16-completion-audit.json).

R17 reopens 65 new/modified solids against 2427 others without reported intersections above 0.005 mm³ or Boolean errors. Three frames and two base pieces are each one connected solid. Twelve tool-shank envelopes, 204 nut-loading positions and twelve head-seating checks pass; Hall extraction passes 102 sampled positions. Source-internal screw overlaps are retained. These are nominal geometry checks, not printed fit, clamp force, thread engagement or whole-module removal acceptance. [QA](fusion/r17-reopen-qa.json) · [Addendum](../inputs/r17-frame-fastening.md) · [Current completion audit](evidence/r17-completion-audit.json).

R18 reopens 60 new/modified solids against 2486 other visible solids with no new cross-component intersections above 0.005 mm³ or Boolean errors. All six printed frame/bridge bodies are connected. Twelve source-preservation checks return zero symmetric-difference volume; 300 screw-extraction poses, 204 nut-extraction poses, twelve driver-shank and twelve head-seating checks pass. Motor access is on a removed module; bridge access is in the full assembly. Compact display dimensions and Hall service/capture checks pass. Physical preload, tolerance, strength and full module/lid removal remain unqualified. [QA](fusion/r18-reopen-qa.json) · [Addendum](../inputs/r18-mechanism-retention.md) · [Current completion audit](evidence/r18-completion-audit.json).

R19 reopens 125 new/modified bodies against 2493 others, with no reported new intersections above 0.005 mm³ or Boolean errors. All 29 printed parts are connected; 18 supplier screw groups have zero bidirectional Boolean residual. The removed-module scope passes 402 service/tool/contact records, 10 retention-contact checks and 72 output-rotation angles. Rotation excludes freely hinged leaves and meshing companion gears, so complete dynamics are not verified. Full-assembly Hall extraction failures are retained; removed-module extraction passes. Actual bearing tolerances, materials, clamping forces and complete assembly remain open. [QA](fusion/r19-reopen-qa.json) · [Addendum](../inputs/r19-shaft-bearing-retention.md) · [Current completion audit](evidence/r19-completion-audit.json).


R20 checks27 new/modified bodies against2609 others, twelve unchanged source groups, six connected printed bodies,155 service/tool samples, seven load-path/stop checks and111 coupled gear poses. Three supplier screw/nut thread-representation overlaps remain explicitly recorded; no unexplained new interference is reported. The sleeve is drawing-derived. Physical tolerances, centering, wear, locking and whole-device service remain open. [QA](fusion/r20-reopen-qa.json) · [Addendum / 补充](../inputs/r20-idler-support.md) · [Audit / 审计](evidence/r20-completion-audit.json).


R21 reopens16 active USB source pins against2620 other visible bodies without reported intersections or errors. All16 original pin solids are unchanged and fit their nativeØ0.40 mm drills throughout the1.6 mm board. The native shell/internals remain; the repaired source shell is a hidden comparison because its first hybrid integration conflicted with native internals. [QA](fusion/r21-reopen-qa.json) · [Addendum / 补充](../inputs/r21-usb-source-review.md) · [Audit / 审计](evidence/r21-completion-audit.json).


R26:21 new/modified bodies versus2719 others; no cross-component overlap above0.005 mm³,6 connected printed parts,9 unchanged screw solids,72 rotation samples,285 service/tool samples and12 contact probes pass. [QA](fusion/r26-reopen-qa.json) · [Closed magnet cap](fusion/R26_magnet_closed.png) · [Cap removed](fusion/R26_magnet_open.png) · [Current requirement audit](evidence/r26-completion-audit.json). Complete-model and physical acceptance remain open.


R27 is a separate [selector source study](../inputs/r27-selector-source-study.md), with six downloaded parts and four prescribed native poses. **R26 remains the assembly baseline.** AD-ICD-VOC-001 records that the existing R06 ramp can indicate selection before latching; source acquisition does not close the latch-state interface. [Updated audit](evidence/r27-source-study-audit.json).
