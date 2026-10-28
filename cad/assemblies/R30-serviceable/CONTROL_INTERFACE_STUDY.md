# REC and microphone interfaces — current design study

**2026-10-28 applicability update:** current revision is A43. [Review](../../DESIGN_RESET_REVIEW_2026-10-28.md) and [P05 trial](../../prototypes/P05-cleanup/README.md) control. Each guide/bridge set, detector/spacer set and ledge/frame set is consolidated. Six guide screw/nut pairs and retired cavities are removed. Their former separate-part/glue/lid-coupon instructions are superseded. No dedicated tie or FFC fixture remains. The versioned studies below remain references where unchanged, not the current print list.

[中文](CONTROL_INTERFACE_STUDY.zh-CN.md) · [Mounting audit](MOUNTING_AUDIT.md)

Updated 2026-10-27 against A19. The front-wall microphone is retained from A15. A19 adds a base-supported momentary REC module using the existing Voice A J8 remote input. It is an engineering review candidate, not a print or electrical-function release.

## REC electrical choice and mechanical implementation

The native Voice A PCB confirms J8 pad 1 `/KEY4_CONTACT` and pad 2 `/GND`, electrically parallel to the corresponding SW4 terminals. J8 is optional DNP. A19 proposes **one additional E-Switch TL1105AF100Q below the existing REC cap**, retaining onboard SW4. It uses the existing RC/Schmitt input and record semantics; no PCB, net, BOM, firmware or purchase was changed. The source footprint excerpts and hashes are in [electrical-interface.json](evidence/A19/electrical-interface.json). Two insulated wires are proposed at the existing J8 holes; detailed routing, a service disconnect, solder protection and strain relief remain open. Do not treat a DNP header as populated.

The [exact manufacturer drawing record](../../archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r16-tactile-switches.md), J100019 rev B, gives a 6×6 mm housing, 5 mm support-to-actuator height and 0.25±0.10 mm travel. The 100±50 gf operating force is not an overload rating. A19 retains the unmodified supplier variant-group solid and places its two actual underside support faces on printed shelves. AD-ICD-SW-001 remains open for the two onboard switches' bowed-lead insertion; adding the remote switch does not close it. Manufacturer [TL1105 series information](https://www.e-switch.com/product/tl1105-series-through-hole-tactile-switch/) supports the product family; exact-part dimensions follow the archived drawing.

| Feature | Nominal design, mm | Qualification still needed |
|---|---|---|
| Button face | Axis X229/Y35, D12, top Z75; 0.5 mm top chamfer | Fit, surface finish, visible travel and feel |
| Added switch | Support Z59.05, actuator top Z64.05, original solid shifted (44.75, −15.75, 45.45) | Actual seating, lead form, contact point and return force |
| Support | 24×24 module outer frame at X217–241/Y23–47/Z52–62.2, joined into the existing central-right B3 bridge | Bridge stiffness, print orientation, supports and connection to base |
| Guide | One removable keeper, D8.8 bore for D8 stem; lower internal D12.8 cavity for D12 cup | Clearance after printing, friction and off-center presses |
| Retention | Two integral keeper arms, prescribed release 2.3; switch clips release 0.7 | Material strain, force, fatigue and support cleanup; prescribed shapes are not FEA |
| Independent stops | Two M3×12 screws/nuts at X229/Y28 and 42; head top Z60.75, cap flange bottom Z61 | Calibrate against actual contact closure; anti-drift locking and allowable load remain open |
| Nut access | Short outward-open channels, width 5.9, height 2.8; nuts AF5.5×2.4 rotated 30° | Printed fit and restraint strength; no long closed channel |

The integrated support replaces one existing bridge instead of adding a separate floor tower. Besides that modified print, the module adds a keeper and replaces the old cap, plus one switch and two screw/nut pairs. The existing top-panel opening and all other controls remain unchanged. Return relies on the switch's internal dome; no added coil spring is modeled. Cap mass/friction and reliable return must be tested.

The separate **B3 selector remains the long-travel latched button with NKK detection**. REC is a short-travel momentary control. This change does not replace B3 or claim B3 latch/continuity acceptance.

## Assembly, adjustment and service

1. Install the modified base bridge before obstructing PCBs. Slide the front stop nut inward from −Y and the rear nut inward from +Y. Engage the two stop screws from above. Keep the open channels accessible.
2. Prewire and insulate the remote switch, engage its two support shelves and printed clips, and route the harness through the side opening. The final wire/disconnect design must be completed before this becomes an executable assembly instruction.
3. Assemble the cap into the keeper, lower both over the switch and engage the keeper arms. Cap and switch are supported by the base, not the removable panel.
4. With the real switch and printed parts, measure the rest position, contact closure, reset and maximum stroke. Set the independent stops accordingly; nominal 0.25 mm is not a universal safe limit across the specified ±0.10 mm travel tolerance. M3 pitch 0.5 mm means one tenth turn changes height by 0.05 mm. Establish a locking method and verify no drift before use; CAD screw threads are not modeled.
5. For service, remove the front cover, release the keeper arms, lift keeper/cap 26 mm, disconnect the harness, release the switch clips and lift the switch 16 mm. Stop screws withdraw upward 22 mm; nuts withdraw outward 12 mm through their short slots. These are sampled clearance paths, not verified hand/tool forces.

## Evidence and rejected iterations

A17 cleared static placement but inward nut withdrawal hit switch supports at 3.3 mm. A18 opened those slots outward and passed service, but its 6.4 mm channel could allow full nut rotation. A19 narrows the channel to 5.9 mm and rotates the hex 30°; fixed-axis ±9° samples meet its walls. Both earlier natives and raw checks are preserved, not promoted.

[A19 evidence](evidence/A19/) records: no changed-part static intersections; five service stages ×41 poses; 546 B3/N3 positions; 132 cover positions; two D6×40 driver corridors; clear MIC FFC spare volume; and a local reopen with 2,757 matching visible bodies. All 2,749 inherited bodies except the intentionally replaced cap/bridge retain their names/bounds/volume/solid/lump summaries, including the entire front-wall MIC. No exact topology proof is claimed.

Twenty-six cap positions over 0–0.25 mm have no non-switch collisions. The fused vendor actuator cannot depress independently, so its raw contact penetration is retained and is **not** an actuation simulation. At 0.30 mm the flange intersects both independent stop heads, establishing nominal stop geometry only. Actual switch overload, electrical continuity, print tolerance, latch life, force and adjustment locking remain unqualified. No R30 toolpath or print release was produced.

[Complete module](images/R30_A19_REC_module.png) · [Keeper/cap removed](images/R30_A19_REC_open.png).

## Selected microphone direction

The owner withdrew top-panel mounting and selected **base front-wall mounting**. A15 implements MIC-A in the XZ plane, original bottom port facing −Y; sound axis X241.8/Z21.5, external aperture D2.5, 0.6 mm compressed gasket, PCB bare acoustic face Y3. The wall-to-board route is 3.8 mm. One removable keeper, four soft edge pads and two M3 screw/nut pairs retain the board. Covers remove without unplugging MIC. A16's retained-body comparison verifies these 2,742 unchanged bodies, including the entire MIC assembly.

The original 30 mm FFC does not reach. A15 proposes a 76±3 mm, 10-way, 0.5 mm-pitch FFC and records a 51.43 mm route, provisional 8 mm insertion allowance and spare-loop space. **AD-ICD-FFC-001 contact mapping, connector insertion, bend/twist, strain relief and I²S behavior remain unqualified.** Type A/B or opposite-side cable naming must not replace actual contact-side and pin-to-pin verification. BOM/electrical meaning is unchanged.

See [A15 implementation and evidence](README.md) and [FFC route study](evidence/A15/ffc-route-study.json). The manufacturer's [MEMS application guide](https://puiaudio.com/wp-content/uploads/2022/08/Wide-BandMEMSMicrophonesApplicationGuide.pdf) supports a short sealed sound path; geometric clearance does not prove acoustic response, dust protection or vibration isolation. No underside or top-panel alternative is currently selected.
