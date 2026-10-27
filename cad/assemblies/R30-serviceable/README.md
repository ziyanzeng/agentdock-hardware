# R30 — serviceable assembly iteration

[中文](README.zh-CN.md) · [Mounting audit](MOUNTING_AUDIT.md) · [Current native candidate](native/AgentDock_R30_A04_CoverStudy.f3d)

**A04 is a partial engineering candidate, not a whole-product release or a print selection.** The whole assembly simplification objective remains open. R26 is preserved as the prior review baseline. For isolated latch printing use the unchanged [R29/S01 conditional package](../../deliverables/AgentDock_R29_S01_P1S_PLA_04.zip).

## What changed

The front and rear covers are now separate removable assemblies. Each consists of two printed pieces permanently joined with a locating lap and adhesive: four main cover pieces total. Ten former lid screw-boss positions are removed; four printed release catches replace the proposed lid fastening. The front joint remains at X121 mm; the rear joint moves to X128 mm so it does not split a narrow structural rib. Nominal glue clearance is 0.3 mm; the lap overlaps 13 mm. Adhesive selection and bond strength remain unqualified.

Rear hanging leaves reach below the visible front leaf. A01 consequently collided during removal. A02 opens the mechanism wells and adds three **fixed, frame-supported display ledges**, each 84 × 17 × 3 mm with top Z71. Their front-display gap remains nominally 4 mm. These ledges stay with the mechanisms when a cover is removed. Each rests over two 6 × 17 mm overlap regions with a 0.2 mm proposed adhesive layer. A04 adds 3 mm wide, 7.2 mm deep rear-cover ribs and moves the rear glue seam away from the rib. Ledge bonding, root loads and print orientation of the modified frames need validation.

A03 integrates the enclosure-sized R29 N3 card latches and B3 push-push selectors at the original three slot locations. Six new rigid button side bridges reach the base floor; the removable front cover carries no selector attachment. A04 changes only each B3 guide's mounting holes to D2.7 clearance plus a nominal D5 countersink. Two proposed M2.5 × 8 flat-head screws per selector fix it to the bridge's D2 trial pilots, with heads below Z68. Exact screw-head dimensions and pilot fit are open. Each bridge has two keyed glue feet, a 0.2 mm bond gap and 1 mm deep floor pockets leaving 2 mm of the floor. Internal B3 cam, spring and detector interfaces remain R29 trial geometry.

The shell remains 360 × 180 mm, base top Z68, cover top Z71. Three slot centers remain X60/180/300. Cards remain 42 × 45 × 4 mm, 12 mm exposed. Button cap 24 × 24 mm, total stroke 8 mm and stable height change 5.5 mm are retained. No electrical source or BOM meaning was changed.

## Nominal removal sequence

1. Disconnect power. Do not support or carry the product by a cover or flip leaf.
2. Release both catches of the chosen cover approximately 1.6 mm inward. Each cover has two catches, one per printed half.
3. Front cover: lift 9.5 mm vertically, then translate forward (negative Y) until clear. Cards and selectors stay installed in the sampled check.
4. Rear cover: lift 8 mm vertically to clear the downstands/ribs, then translate rearward (positive Y) until clear. The other cover, all flip mechanisms and display ledges remain installed.
5. Reverse the sequence while manually holding the catches released; confirm full seating before release. Do not use a tool to force a catch past its nominal travel.

This is a prescribed nominal path, not an actual hand-access or flexure-force test. The numerical path uses a released catch shape; it does not prove the transition from the rest shape, force, fatigue or accidental-release resistance.

## Evidence and revision history

| Revision | Change and observed result |
|---|---|
| A01 | First four-piece front/rear cover. 34 of 132 sampled removal poses intersected rear hanging leaves or the rear base wall. Rejected; native and raw results retained. |
| A02 | Open mechanism wells, separate fixed display ledges, 4 mm rear lift. 132 removal poses clear with the other cover present. |
| A03 | Integrate N3/B3; add base-supported button bridges. 132 removal poses clear. Three inherited 9 mm³ free-spring/hook overlaps remain explicitly recorded. |
| A04 | Strengthen rear comb fingers; move rear seam to X128; rear lift 8 mm; guide clearance/countersink; finer checks. 524 cover poses and 546 control-versus-surroundings poses clear. |

A04 checks include 81 button positions per slot (0–8 mm in 0.1 mm increments) and 101 card withdrawal positions per slot (0–50 mm in 0.5 mm increments). Same-mechanism internals are excluded from the surroundings check; R29's separate internal tests and physical branch-routing test still apply. The raw static report retains one 9 mm³ **undeformed spring/preload representation** overlap per selector. It is not a simulated assembled spring and is not silently classified as a clear assembly.

- [Saved-input inventory](evidence/input-inventory.json) records 2,740 visible baseline bodies and the R26 SHA-256.
- [Output inventory](evidence/output-inventory.json) and [mounting inventory](evidence/mounting-inventory.json) cover 2,778 visible A04 bodies in 22 review families. Inventory coverage does not close the mounting audit.
- [Cover motion](evidence/cover-removal-qa.json), [control surroundings](evidence/control-surroundings-qa.json), [raw intersections](evidence/static-intersections.json) and [reopen check](evidence/reopen-qa.json) preserve actual results.
- [A01](evidence/A01/), [A02](evidence/A02/) and [A03](evidence/A03/) retain the earlier executed generators and evidence. [A04 generator](evidence/A04/generator.py) is the exact build-source snapshot.
- [Session preservation](evidence/session-preservation.json) records the one previously open modified R26 document exported before closure. Its 2,740 visible-body bounds matched the archived baseline; this is not proof that all internal topology was identical.

![A04 assembly](images/R30_A04_cover_study.png)

[Top](images/R30_A04_top.png) · [Front](images/R30_A04_front.png) · [Side](images/R30_A04_side.png) · [Internal supports](images/R30_A04_internal_mounts.png). These are native Fusion review views, not dimensioned manufacturing drawings.

## Manufacturing and acceptance limits

The catch beam is 26 × 1.2 × 3 mm. The elementary small-deflection cantilever estimate at 1.6 mm release is `1.5 × 1.2 × 1.6 / 26² = 0.00426` outer-fiber strain. This is an analytical screening value, **not** a PLA allowable, FDM anisotropic analysis, force prediction or fatigue result. Actual resin, layer direction, root geometry, temperature and dwell remain test variables.

The largest front-cover half is 238.7 mm wide. That fits within the nominal P1S dimension, but skirt/support/keep-out occupancy must still be sliced and checked. Cover orientation is upper face toward the bed; underside laps and latch shoulders may need removable support. Bridge candidates can lie on their outer X face; ledges can lie flat. Modified flip frames still need an orientation/support review. No R30 sliced file is supplied while these and the mounting issues remain open.

First close the [mounting audit](MOUNTING_AUDIT.md): microphone support/acoustic route, recording-button linkage, five complete optical channels, driver/reader retention, actual harness routes, hardware access and remaining fastener reduction. Then repeat checks with all final mounts, add catch/glue coupons and slice a separate R30 trial revision. Whole-product, continuous flip kinematics, thermal, NFC, acoustics and physical fit remain unaccepted.

## Reproduction and session policy

Run the canonical Fusion script inside Fusion. `r29_r30_capture` preserves and closes open design documents; `r29_r30_build` builds the current candidate; `r29_r30_verify` reopens the saved A04 and renders review views. The current script registration bridges these operations from the voice worktree. Archive an iteration before rerunning a changed generator. `python3 cad/tools/audit_r30.py` regenerates the body-to-audit-family mapping. `python3 cad/tools/catalog.py --write` records deliberate updates; `--check` verifies the manifest.

Native files are direct B-Rep designs, not a fully constrained feature timeline. Export locally, verify, then close every design used; reopen only when needed. Local Git/LFS history is not a remote upload. No push or printer run was performed.
