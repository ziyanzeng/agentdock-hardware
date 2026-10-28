# Flip-module base joint — A36

[中文](FLIP_MOUNTS.zh-CN.md) · [Current assembly](README.md) · [Evidence](evidence/A36/)

Status: native-verified review candidate; private Fusion cloud v1 reopened and matched to the local archive. Git records this change on `cad/mechanical-design`. This is not a print release. The parent is the clean A35 archive, copied and renamed before in-place edits. No earlier assembly is hidden inside the new document.

## Problem and resulting interface

The inherited frame used four bottom-access M3 screw/nut pairs per slot. A full-module removal probe also found that its broad rear foot passed underneath the driver carrier and PCB; simply lifting the assembled frame intersected them. Local Hall-service and cover checks had not established whole-module extraction.

Each frame now uses four short dovetail keys on the base and one rear, top-access M3×10 locking screw with an open captive nut. Across three slots the base joints use three screws and three nuts instead of twelve each, removing eighteen separate hardware pieces without adding a printed part. Other motor, bearing, Hall, bridge and circuit-board fasteners are unchanged.

The foot is opened behind its central cross member to clear the driver during rearward travel and lift. Its outer rear corners clear the existing base seam; the left underside has an inclined relief instead of an abrupt shelf. The frame's drum, shaft, gearing, motor, leaf-contact tongue, bearing and Hall geometry above the edited foot region is retained. The frame and base component identities are preserved; their `modified_revision` attribute records A36.

## Nominal interface dimensions

Coordinates use the existing global millimetre datums. Add X offsets 0/120/240 for the three slots.

| Item | Nominal design value |
|---|---|
| Key axes X | 22.55 and 108.55 |
| Key rows Y | 103 and 135 |
| Key length along Y | 6 |
| Key profile | Z2.9–7.4; width 5.2 at root and 9 at top |
| Receiver | 8.5 long; 6.4 roof engagement length; open lead-in |
| Receiver wall/roof | 2.4 minimum at widest groove / 2.7 roof, except thicker locking-foot overlap |
| Nominal clearance | 0.4 above key; approximately 0.34–0.50 horizontal per sloping side |
| Rear entry | Large through opening, open toward the foot edge for filing |
| Unlock translation | 7 rearward, then lift |
| Screw axis | X22.55, Y165 |
| Nut | Existing nominal M3 AF5.5×2.4, Z4–6.4; 5.9-wide × 2.7-high front-open channel |
| Base locking land | Z9.5; frame underside seats at the same nominal height |
| Locking ear top | Z12.8; source screw head remains recessed |
| Driver clearance cutout | 64 wide, Y127.5–147.1, in the low foot |

These are fit targets, not measured P1S capability. The two sloped profiles have clearance, not a forced wedge fit. Dry-fit and dress the short exposed faces; do not use the screw to pull a binding frame into position. Positive key contact at a sampled 1 mm uplift only proves a geometric stop, not acceptable stiffness or low play under load. The rear screw supplies clamping; printed rocking, preload, creep and torque remain tests.

## Assembly and service

1. Join the base halves and verify their seam on a flat surface. Load each locking nut from the front of its short open channel before installing the corresponding module.
2. Assemble and bench-check each flip mechanism independently. Keep its motor and Hall leads disconnected during insertion.
3. With both covers removed, lower the module 7 mm behind its seated position, align the four keys with their entries, then slide forward 7 mm onto the floor seating surfaces. Do not force or hammer it.
4. Install its single top-access locking screw. Verify four-key engagement, free drum movement and stable seating before connecting the leads and fitting the independent covers.
5. For removal, disconnect that module's motor/Hall leads and remove both covers. Remove its locking screw from above, slide the intact module rearward 7 mm, lift clear, then withdraw rearward. Adjacent flip modules and the driver board/carrier remain installed in the nominal checked sequence.
6. Nut replacement follows module removal: slide the nut forward 10 mm, then lift it out. There is no need to work against the rear wall. Driver-carrier service still requires its two existing release arms to be opened before lifting.

The sampled full-module route lifts 80 mm and then retreats another 120 mm to place the bottom above the enclosure. These are clearance demonstrations, not mandatory hand trajectories. A proposed D6×150 straight driver envelope is checked above each locking head; actual driver/handle and hand access are not measured. Thread helix/turning is not simulated by the axial screw withdrawal check.

## Manufacturing and validation

The base keys are short exposed surfaces with slopes rather than buried long grooves. Their root is continuous with the floor. Receiver mouths and nut channels are open for a flat file. The full frame is still one existing complex printed part: this change does not resolve every upper bearing bore, overhang or print orientation. Local supports may be needed below the locking-ear overhang and groove roof; access for cleanup is open. Do not infer a support-free print from the assembly checks.

Before full-shell printing, use an actual-scale interface coupon to measure entry, 7 mm sliding effort, rocking, screw/nut fit and release. Then test the complete module under realistic handling and motor duty. Record material, nozzle, orientation, support removal, dimensional corrections, preload, permanent set and repeated cycles. No adhesive is required by this base-joint concept. R29/S01 remains the separate conditional N3/B3 trial package; no new whole-enclosure slice is released here.

Development evidence retains the earlier collisions: a covered rear key and screw-tip depth; rear-wall interference with a 9 mm slide; driver overlap and both sides of the base-seam latch. The final checks must use the latest run ID/source hash, not stale passing artifacts from a previous attempt. Original and rejected native files remain separate history.

## Verified scope

All 921 sampled service poses pass, with three D6 tool envelopes, geometric uplift/forward/rearward constraints and 21 fixed-axis nut-rotation samples. 2,731 untouched body summaries remain equal; local reopen has 2,751 equal visible bodies. Boolean differences after removing X offsets show the same frame solid in all three slots. Changed material stays at or below Z12.8, below all cover bodies and their inherited upward/horizontal service routes. These are nominal solid checks, not continuous swept collision proof, structural analysis, print qualification or wire/hand verification.
