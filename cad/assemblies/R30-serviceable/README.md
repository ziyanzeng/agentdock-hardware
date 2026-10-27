# R30 — serviceable assembly iteration

[中文](README.zh-CN.md) · [Latest native: A08](native/AgentDock_R30_A08_InterlockedShell.f3d) · [Fusion cloud index](../../CLOUD_INDEX.md) · [Mounting audit](MOUNTING_AUDIT.md)

**A08 implements the latest shell review. It is an engineering candidate, not a print or whole-product release.** The independently printable latch handoff remains [R29/S01](../../deliverables/AgentDock_R29_S01_P1S_PLA_04.zip). The [2026-10-27 review](REVIEW_2026-10-27.md) supersedes the earlier narrow rear cover, glue-dependent shell joints and front-facing catches.

## Shell and service changes

The rear cover now extends beneath the flip mechanisms. Its main tray occupies Z62–66; a raised rear band reaches Z72 outside the hanging-leaf envelope. Narrow, open-front slots clear the frame posts and transmission. The three existing frame-supported display ledges remain at Z71 with the nominal 4 mm front-leaf gap. The rear base wall is lowered locally to allow the tray to slide out. This is a stepped cover, not an extension of a flat Z72 plate through the hanging leaves.

The base and both covers now join by horizontal tenons in closed mortises. Four printed split cross-pins lock the base joint, and two lock each cover joint. Pin heads sit underneath; the split tip/barb seats in a counterbore. The pins' orange appearance identifies them in review views; it is not a required print color. Shell left/right seams do not require adhesive for height registration. Ordinary maintenance separates the front/rear covers from the base; each left/right pair stays joined.

Nominal tenon clearance is 0.20 mm per lateral side and 0.15 mm per vertical side; wall fingers use 0.25 mm vertical clearance. These fits allow some play and **do not promise a zero-height seam**. Assemble on a flat reference surface, measure flushness and loading behavior in print coupons, then tune the parameters. Pin deflection, insertion force, retention and fatigue are unqualified. Local reinforcement supports the closed sockets. The former base glue-lap cavities are filled; the two affected flip-module bores are restored to the prior countersink geometry.

Front cover: four 10 × 2 × 4 mm downward locating tongues enter open-top grooves in the front base wall. They locate the front edge without requiring a fore-aft slide through the installed button caps. Press the left/right side catches to release the cover. The rear cover uses two folded return-beam side catches at the rear, clear of the transmission; A06/A07's long side catch swept into an idler screw and was rejected.

Perimeter walls increase from 2.4 to 3.2 mm **outward**, preserving internal assembly datums. Overall shell XY becomes 361.6 × 181.6 mm; the floor remains 3 mm. Covers are 4 mm thick, with local reinforcement. The front cover and high rear band finish at Z72; mechanism total height is unchanged. Outer plan corners use R4, and 25 selected exposed edges across the six shell parts have native R0.8 fillets. Functional mating faces and latch shoulders retain their dimensions. The inherited USB wall aperture is preserved.

## Assembly and removal

1. Join each empty shell pair along X before installing internal components. Seat the tenons, align the faces on a flat fixture, then install the printed cross-pins. Base/front seam X121; rear seam X115. Do not split these joints during routine cover service.
2. Install and test base-mounted components. Keep all cover wiring absent or independently disconnectable; harness design remains open.
3. Front cover: lower the front tongues into their grooves, hold the side catches released and seat the cover; release the catches after seating.
4. Front removal: disconnect power, press both side catches inward approximately 1.4 mm, lift 9.5 mm, then slide forward to clear the installed selectors/cards.
5. Rear removal: press both rear side catches inward approximately 1.4 mm, lift 1.2 mm, then slide rearward. Flip mechanisms, ledges and the other cover stay installed in the checked configuration.

These are nominal CAD assembly paths. Warpage, loaded deflection, actual hand access, dirt, connector routing and material behavior are not included. Do not force an unqualified printed latch or lift the device by a cover/flip leaf.

## Evidence and iteration history

| Revision | Change and result |
|---|---|
| A01 | First front/rear cover: 34/132 removal poses collided. Rejected. |
| A02–A03 | Open mechanism wells and fixed display ledges; integrate R29 N3/B3 on six base-supported bridges. |
| A04 | Reinforced rear ribs and selector clearance/countersink holes. 524 cover and 546 control-surroundings poses clear. Narrow rear cover/glue joints/front catches later superseded by owner review. |
| A05 | Lower MIC-A by 12 mm; add carrier, retainers and direct bottom sound path. Axial probe clear; keeper tool access and flat printing remain open. |
| A06 | Wider stepped cover, mechanical seams, thicker walls/covers and rounding. Three static interference pairs and 23/132 colliding removal poses. Rejected. |
| A07 | Remove static conflicts. Rear long side catch still hits the idler screw in 8/132 removal poses. Rejected. |
| A08 | Rear catches moved to folded beams behind the transmission; former base adhesive voids filled. Changed-shell static check has zero intersections; 132 prescribed removal poses clear. Additional joint/release/reopen evidence is stored below. |

- [A08 design parameters](evidence/A08/design.json), [native body inventory](evidence/A08/output-inventory.json), [executed generator](evidence/A08/generator.py).
- [Raw changed-shell intersections](evidence/A08/static-intersections.json), [132 removal poses](evidence/A08/cover-removal.json). Each pose checks both cover halves and their pins against all other visible bodies; the other cover remains installed. These are discrete prescribed poses, not a continuous deformation/dynamics proof.
- [Joint insertion](evidence/A08/joint-insertion.json), [latch release](evidence/A08/latch-release.json), [control swept envelopes](evidence/A08/control-sweeps.json), [verification status](evidence/A08/verification-status.json).
- [Local reopen](evidence/A08/reopen.json), [cloud reopen](evidence/A08/cloud-reopen.json), [cloud/source map](../../registry/fusion-cloud-map.json). Native direct B-Rep files are editable; they are not a fully constrained feature timeline.

The final [verification summary](evidence/A08/verification-summary.json) records 183 clear joint insertion poses and 60 clear prescribed latch-release shapes. The conservative button swept boxes hit the covers; refined [actual-solid checks](evidence/A08/control-motion.json) resolve that finding: 546 button/card positions are clear against current surroundings. Both raw reports remain. Local/cloud reopen summaries match all 2,793 visible bodies.

The inherited R29 free spring/hook overlaps remain a preload representation, not a solved deformed state. Zero changed-shell interference is not a claim that every inherited assembly or electrical interface has passed.

![A08 assembly](images/R30_A08_assembly.png)

[Top](images/R30_A08_top.png) · [Shell only](images/R30_A08_shell.png) · [Widened rear cover](images/R30_A08_rear_cover.png). These are native Fusion review views, not manufacturing drawings.

## Remaining work and fabrication boundary

A05's MIC-A underside is nominally Z5; its 2 mm carrier/floor channel aligns with the 0.5 mm PCB hole. The 0.4 mm axial probe is clear. The locating underside is not yet flat for printing, and the left keeper's vertical screwdriver path is obstructed by the middle selector bridge. The 30 mm FFC routing/reach and AD-ICD-FFC-001 contact mapping remain unresolved. No electrical baseline was altered.

REC-to-SW4 linkage, five complete optical paths, reader/driver retention, real harnesses, remaining hardware/tool access and further fastener reduction remain in the mounting audit. Modified frames/support bonds still need manufacturing and strength checks. Keep the true supplier/lot/PCB uncertainties visible.

The largest main shell piece is 245.5 mm wide before orientation, brim and supports. Nominal P1S dimensions alone do not qualify a print. The stepped rear cover, enclosed mortises, split pins and flexures require a deliberate orientation/support review and fit coupons. Wall thickness alone does not make every overhang printable. No A08 STL/G-code or whole-shell slicing release is issued. R29/S01 remains the conditional PLA/0.4 isolated trial package.

## Reproduction and storage

`r29_r30_shell_build` builds A08 from the cloud-version-guarded A05 archive; it refuses to overwrite an existing A08 native. Exact earlier generators remain in their evidence directories. `r29_r30_shell_check` reopens A08, checks interfaces, compares local/cloud summaries and closes its documents. `r29_cloud_sync` synchronizes the maintained named revisions to the existing private project.

Use the long-lived `cad/mechanical-design` branch. Save, verify and close temporary designs; preserve a user-open review document. Update the paired records and catalog, then commit/push only the CAD scope under the user's standing normal-push authorization. Git/LFS and Fusion cloud have separate recorded verification; neither establishes physical acceptance.

## Latest owner correction: accessible pinless joints and simpler flip frames

M30-U06 supersedes the A08 joint implementation: no separate round locking pins, drilled locking bosses, or long enclosed grooves. Use two short end mating segments with an open middle, generous entry relief, exposed surfaces for hand filing/sanding, and optional glue access. Dovetail/tongue-and-groove or integral elastic retention are acceptable directions; dimensions and assembly paths must be verified. A08 remains a saved, geometrically checked historical candidate, not an accepted joint design.

M30-U07 records the owner's TA review: simplify the flip mechanism's top retainer, stacked side brackets and slotted adjustment plates; reduce unusual printed shapes, separate structural pieces, fasteners and assembly interfaces. Preserve required moving parts, display area/height, embedded side Hall sensing, transmission function and independent cover removal. Any merged frame must still admit drum/leaf assembly and allow hand finishing of bearing and mating surfaces.
