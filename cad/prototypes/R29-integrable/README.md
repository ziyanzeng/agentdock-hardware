# R29 — enclosure-sized latch trials

**2026-10-28: historical R29 instructions.** NFC motion interfaces are retained. Current integral button support, detector bridge, 4 mm lid gauge and X1 Carbon instructions are in [P05](../P05-cleanup/README.md). Do not use this page’s old P1S slicing, 3 mm gauge or retired guide attachment instructions.

[中文说明](README.zh-CN.md) · [Illustrated review](review.html) · [Verification state](STATUS.md)

**Experimental prototypes. Read STATUS.md before printing.** Geometry export, mesh checks, prescribed motion and physical function are separate gates. The untouched R26 assembly remains the whole-product baseline. These are editable Fusion direct B-Rep solids, with the generating dimensions retained in [the canonical script](../../tools/AgentDockCAD/AgentDockCAD.py), not a fully constrained feature timeline.

## Interfaces retained

| Item | Trial interface (mm) | Relation to R26 |
|---|---|---|
| Card | 42 × 45 × 4 | Original card outline and seated position |
| Card exposure / insertion | 12 / 33 relative to lid top Z71 | Unchanged |
| NFC slot | 56 maximum width; existing 46 mounting pitch | Replaces the R22 guide; same seated tag location |
| Button cap / lid opening | 24 × 24 × 6 / 24.8 square | Unchanged |
| Button total / stable travel | 8 / 5.5 | Within existing 6–10 total requirement |
| Button cap top | Z76 released; Z70.5 latched; Z68 full press | 3 mm lid occupies Z68–71 |
| Button core / flange width | 35 / 49 | No oversized 112 mm spring test board |
| Button depth incl. wire reserve | 47.3 | Spring arranged behind the guide |
| Test lid coupon | 56 × 48 × 3 | Represents a local lid patch, not additional installed volume |

World coordinates are X left/right, Y front/back, Z vertical. Slot centers are X60/180/300. N3 local coordinates map to `(cx+x, 86.3-z, 38+y)`; B3 to `(cx-x, 29+z, 35+y)`. Full source baseline and hashes are in the CAD registry.

The R29 integration candidate extends each NFC lid opening locally at X=cx+21.1…28.3, Y79.6…84.5 for the release paddle. Button mounting adds two 2.7 mm holes at X=cx±20, Y32. These explicit local interface changes require review; the trial is not claimed to fit an unchanged R26 lid. The released/pressed card and button envelopes must also be checked physically with the flip mechanism in place.

## N3 — open front, positive card latch, top release

Print one each of N3_01 through N3_04. The broad rear panel is stationary. Both side tongues enter grooves in the card edges; **no printed front plate covers the card face**. The card is orange in the render. The narrow right-hand arm is a replaceable printed spring latch. Its upper paddle moves outward approximately 2.2 mm; a stop limits motion to 2.6 mm. Hold that paddle out while withdrawing the card. A horizontal hook shoulder engages the card notch, so ordinary pulling is not the release method.

Assemble the latch root into the lower-right recess of the guide with the printed root pin. Check that the arm is free and returns without scraping. Mount the guide to the R22-equivalent fixture using two existing M3 fasteners and captive nuts at 46 mm pitch. In the independent trial, clamp/support the feet without bending the rear panel. Slide the card downward until its bottom stop seats; the ramp deflects the latch, then the hook enters the notch. The unloaded nominal vertical backlash at the shoulder is 0.4 mm. Do not adjust fit by forcing the arm beyond its stop.

The circular recess is on the **rear face toward the RC522**, nominal D25.4 × 0.4 deep, while the front face has a 34 × 8 × 0.4 paper-label recess. These are trial targets; measure the actual thin NFC sticker before bonding it. Check paper/adhesive thickness as well. The printed card is not an electronics model. Card print orientation puts the circular recess upward; the 8 mm underside label recess is a bridge to inspect in the slicer.

## B3 — compact push-push button with actual electrical detector

**Press the orange 24 × 24 mm cap from above, vertically toward the base.** The blue guide and lid coupon remain fixed. The printed return spring folds behind the guide. The cap, two columns and cam slider are one moving part. A pivoting printed follower tracks the cam groove; the latch branch's raised floor lifts the follower tip toward the NKK plunger. This attempts to distinguish the stable latched branch from simply holding the first press down.

Use the actual **NKK FB15ANEP4** NO, gold-contact momentary detector from the electrical baseline. The rendered body is derived from the [manufacturer drawing](../../references/NKK_FB.pdf), not a certified manufacturer STEP or a measured purchased part. Its own internal spring remains; no additional metal return spring is used in the printed mechanism. The NKK part, nut and wire reserves are reference bodies and are excluded from the print plates.

1. Fit the orange slider into the blue guide and verify 8 mm free travel before installing other parts. The guide's lower stop must take the bottoming load. Fit the two side keepers with four printed keeper pins. Install the 3 mm lid coupon to the guide flanges using two M2.5 × 6 screws into the trial printed pilots. Verify that the cap clears the 24.8 mm opening at every height.
2. Fit the follower arm on its pivot using the printed pivot pin. Fit the separate follower tip through its small hole: the narrow tip enters the cam groove, the collar is above it, and the upper tip faces the detector. Fit the overtravel guard and its two pins. Confirm that the follower can sweep sideways and flex normally without binding.
3. Fit one return spring behind the guide with two printed return pins. The output tab engages the slider's rear hook. The model shows the free spring shape; assembling it requires approximately 2 mm initial deflection. Use S10 (1.0 mm), B3_09 (1.2 mm) or S14 (1.4 mm), **one at a time**. Compare return reliability, force and creep; these thicknesses are experimental options, not validated force ratings.
4. Fit the NKK through the 5.3 mm hole in the 2 mm detector plate. Its plunger faces the follower tip, terminals face outward. Use its actual M5 nut. Four M2.5 × 20 screws attach this plate to the guide standoffs. Dry fit screws to the 2.0 mm pilots; do not split printed posts. The exact purchased bushing, terminal, nut and wire dimensions remain a measurement gate.
5. Connect two insulated wires to the switch terminals with strain relief. Test continuity with the device unpowered and disconnected. Only after the mechanical and continuity tests pass, connect the dry contact to the corresponding existing J5/J6/J7: pin 1 KEYn_CONTACT, pin 2 GND. Do not inject a supply voltage. Retain the existing input conditioning and debounce.

The nominal NKK drawing gives 1.1 mm pretravel and 0.57 mm overtravel. The trial targets 1.3 mm plunger depression in the latched branch and a separate follower guard at 1.4 mm. These are nominal geometric allocations, **not a proven tolerance margin**: measure the real switch's actuation/release points, free stem height and guard position. If the contact threshold cannot be reached before the guard, revise/shim the detector mount and record the change. Do not remove the guard to obtain contact. The electrical switch must never become the button's 8 mm end stop.

## Print assumptions and checks

The school printer is Bambu P1S; available colors are blue/orange. The actual polymer/nozzle remain unconfirmed. The user authorized a **conditional PLA / 0.4 mm** trial; [S01](slicing/S01-P1S-PLA-04/README.md) now supplies four sliced outputs and editable projects, additionally assuming Textured PEI Plate. Match the actual spool, nozzle and bed or re-slice. Earlier generic `plates/` files contain geometry only.

Use S01's print orientations and supported profiles. Its N3 latch is flipped from the generic layout to put the long arm on the bed. The button slider is cap-down; flexures bend in the print plane. Inspect/remove supports at guides and overhangs without scarring functional surfaces. Do not scale to fix fit. At 0.16 mm layers with Arachne, the actual 1.0 mm spring has two widened paths and the 1.2/1.4 mm springs have three; requested wall count is not actual path count. These are conditional trial settings, not physical manufacturing acceptance.

All free-body pins appear separately in the print layout; assembly preview hides unplaced spare pins. Display colors denote function and do not require yellow/gray filament. Use the available blue/orange material and label the samples. The 1.0/1.2/1.4 spring comparison is valid only when polymer, orientation and slicing are otherwise identical.

## Physical test protocol

Record material/nozzle/layer settings, actual clearances, spring version, measured forces, travel, contact state, photos and failures. Start with 20 slow cycles. If these pass, perform 100 cycles and repeat the measurements, plus 1 h and 24 h locked dwell. This is prototype screening, not a service-life qualification.

| Test | Acceptance for the next design review |
|---|---|
| NFC insertion | Seats at the defined stop and catches automatically; no front cover; mechanism remains visible |
| NFC retention | Cannot be withdrawn by ordinary axial handling without operating release; record retention force rather than inventing a product load |
| NFC release | Top paddle alone disengages the hook before its stop; card withdraws without needing to flex the slot wall |
| NFC repeatability | Same seating height within proposed ±0.5 mm test limit; no permanent arm set or cracks after dwell/cycles |
| Button first press | Full 8 mm travel; while held on first-press branch, contact remains open |
| Button latch | Release after first press holds approximately 5.5 mm below released position and contact closes |
| Button second press | Unlocks, returns fully after release and contact opens; no manual follower steering allowed |
| Linkage separation | Stops/guard carry overtravel; no switch bottoming or terminal/wire collision |
| Branch ambiguity | Slow, fast and off-center presses do not select the wrong route or create a false stable electrical state |
| Printed spring | Returns the cap with the real NKK load; no rub, fracture or unacceptable creep after 24 h |
| Mounted assembly | Fits the actual lid and adjacent mechanisms, permits wires and assembly tools, and survives cover removal |

The prescribed CAD follower path does not prove automatic routing, return force, friction, fatigue, printed-pin retention or electrical thresholds. If manual steering is needed, B3 fails the push-push test even if all solid models are collision-free. Record every failed sample; do not integrate a prototype until both its geometric interfaces and physical tests are reviewed.

## Files and reproduction

`native/` contains assembly/print-layout F3D and assembly STEP; `stl/` contains individual printable parts; `plates/` contains generic 3MF; `images/` contains Fusion renders; `evidence/` contains dimensions, placement and measured digital checks. R29_R26_fit_review.f3d, when present, is a candidate derivative with the explicit lid edits, not a replacement baseline.

Use the canonical Fusion entrypoint. Commands: `r29_nfc`, `r29_button`, `r29_build`, `r29_check`, `r29_finish` (generate both, check, card sweep, spring variants, views). Re-running overwrites this working revision; archive/revise before modifying an accepted prototype. Afterwards run `python3 cad/tools/package_r29.py` and the catalog checks. Keep rejected results with a status note, and do not infer current acceptance from a stale QA file.

[Source notices / 来源及许可](SOURCE_NOTICES.md)
