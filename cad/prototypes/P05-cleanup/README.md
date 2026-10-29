> **Historical record: superseded on 2026-10-29 by [R31 A06](../../assemblies/R31-simple/README.md). Old print selections and wait-for-trial directions below no longer apply; no current prototype is selected.**

# P05 — two-plate X1 Carbon trial after design cleanup

[中文](README.zh-CN.md) · [Test record](TEST_RECORD.md) · [Source notices](SOURCE_NOTICES.md) · [Design review](../../DESIGN_RESET_REVIEW_2026-10-28.md)

**Print only the two selected plates below. Then test and stop for review.** This is one NFC latch and one button with its integrated support, not the whole dock. No physical fit, latch routing or electrical operation has passed yet. The button still has small moving parts; this trial must establish whether it is practical before any further design work.

## Take to the lab

| Plate | Ready-sliced file | Instances | Slicer estimate |
|---|---|---:|---:|
| 1 — NFC slot/card/release + two optional button springs | [NFC_X1C_PLA_04.gcode.3mf](print/NFC_X1C_PLA_04.gcode.3mf) | 6 | 21.46 g; 2 h 09 min 06 s |
| 2 — button, integral support, detector bridge, lid gauge | [B4_X_X1C_PLA_04.gcode.3mf](print/B4_X_X1C_PLA_04.gcode.3mf) | 19 | 53.36 g; 4 h 54 min 48 s |
| Total | Two batches, one of each | 25 | **74.82 g; 7 h 03 min 54 s** |

Editable Bambu projects: [NFC](projects/NFC_X1C_PLA_04.3mf), [button](projects/B4_X_X1C_PLA_04.3mf). The package also includes corresponding plain `.gcode` extracted byte-for-byte for an SD-card workflow. Use one file format per plate, not both. Do not use old P1S G-code or print every file in the repository.

**Conditions:** Bambu Lab X1 Carbon, 0.4 mm nozzle, PLA, Textured PEI Plate; 0.16 mm layers, 0.20 mm first layer, 4 requested walls, 25% gyroid, normal automatic support, 3 mm brim. The photo confirms X1 Carbon and its posted 0.4 mm setup. Confirm the actual spool and bed at the lab: color does not establish polymer. If different, open the editable project and re-slice with the correct material/bed/nozzle. Keep scale 100% and the supplied orientations. Use one available blue or orange filament per plate; no AMS color changes are required. Time/material are slicer estimates, excluding cleanup and assembly.

The integrated support is printed on its side. It needs support: about 70 min of the button plate estimate is support extrusion. The alternative Y orientation was worse (57.20 g / 5 h 13 min 41 s). Support can be approached from the frame's open sides in the nominal model; removal and surface quality remain physical tests. This is not a support-free or precision-free design. The one-piece flip-frame study is **not selected**, and no full-device two/three-plate claim has been established.

## What is in each plate

Plate 1 has N3_01 open-front slot, N3_02 card, N3_03 top-release latch and N3_04 root pin, plus S10/S14 alternative button return springs. Plate 2 has the following; repeated pins are already repeated in the project.

| Part | Quantity |
|---|---:|
| B4_01 integrated support/guide | 1 |
| B3_02 slider and 24 mm cap | 1 |
| B3_03 left/right keepers | 1 each |
| B3_04 follower arm; B3_05 follower tip | 1 each |
| B4_07 integral detector bridge | 1 |
| B3_08 independent switch overtravel guard | 1 |
| B3_09 nominal 1.2 mm return spring | 1 |
| B3_10 keeper pins | 4 |
| B3_11 return pins | 2 |
| B3_12 pivot pin | 1 |
| B3_13 guard pins | 2 |
| B4_14 4 mm lid aperture gauge, test only | 1 |

Bring the actual **NKK FB15ANEP4** with its M5 nut, four M2.5 × 20 detector screws, two insulated wires, a multimeter, calipers, a small file and a soft clamp/test fixture. Availability is not assumed. Without the switch, only mechanical screening is possible; electrical acceptance stays blank. No extra metal return spring is required. NFC electronics are optional for this mechanical trial; a thin tag is needed for a separate RF check. Two M3 fasteners can mount the NFC feet, or clamp them for the bench test.

## NFC assembly and operation

1. Remove brim/support without thinning the latch or card grooves. The front face stays open. Fit the latch root into the slot's lower-right recess and install N3_04. Clamp the mounting feet without bending the back panel.
2. Slide the 42 × 45 × 4 mm card downward to the bottom stop. The hook must catch its notch automatically. The seated target is 33 mm insertion and 12 mm exposed relative to the historical Z71 datum; the current 4 mm cover has Z72 top, reducing exposure to 11 mm. This bench trial checks the unchanged card/slot interfaces, not the full cover or reader dock.
3. Move the upper release paddle outward about 2.2 mm; its stop is at 2.6 mm. Hold it out and withdraw the card. Ordinary axial pulling must not be the release method. Do not bend the slot wall to help it release.
4. The rear circular recess toward the reader is nominal Ø25.4 × 0.4 mm; the opposite paper-label recess is 34 × 8 × 0.4 mm. Measure the real thin sticker/adhesive before attaching it. These recess dimensions are trial targets, not supplier measurements.

## Button assembly and operation

**Press the orange square cap downward. The blue frame stays fixed.** The tall part is the actual per-slot support that bridges over electronics, not an oversized spring fixture. The fixed three-piece support and three-piece detector mount have each become one part. The moving core is unchanged.

![Button and integral support](images/P05_button_assembly.png)

1. Clean the integral frame's support contact surfaces, rails and accessible openings. Seat its four feet on a flat fixture without twisting it. Fit B3_02; first check free 8 mm travel and that the guide stop carries the bottoming force. Add the two keepers with four B3_10 pins.
2. Install the follower arm with B3_12, then the separate B3_05 tip: narrow end in the cam groove, collar above the arm, upper tip toward the NKK plunger. Fit the overtravel guard with its two B3_13 pins. The arm must pivot and flex without manual steering.
3. Install **one** spring using two B3_11 pins, engaging its output tab with the slider's rear hook. Start with B3_09 (1.2 mm); S10 (1.0) and S14 (1.4) are alternatives. About 2 mm initial spring deflection is nominal. Do not stack springs or assume a force rating.
4. Install the actual NKK through the detector bridge's 5.3 mm opening, using its M5 nut; plunger toward the follower, terminals outward. Attach with four M2.5 × 20 screws. Existing 2.0 mm pilot holes remain experimental: dry-fit, avoid splitting, and record any hand finishing. **The merged bridge no longer has independent plate-to-spacer adjustment.** If the real switch cannot actuate before the guard, record failure; do not remove the guard or add hardware during this trial.
5. The loose B4_14 gauge represents the current 4 mm cover and 24.8 mm opening. Support its underside at assembly Z68 (top Z72); the guide top is Z67.7, leaving a nominal 0.3 mm gap. Align the opening with the cap. Do not bolt the gauge to the retired Y32 pilots or force it onto the guide. The original R29 3 mm lid coupon and its two lid screws are superseded.
6. Connect the two switch terminals to a multimeter with the electronics unpowered/disconnected. Test first press/hold = open, release into latch = closed, second press/release = open and fully raised. Measure the real switch's actuation/release thresholds and guard clearance. Nominal detector allocation is 1.3 mm depression with a 1.4 mm guard, not a validated tolerance margin. The NKK must never carry the button's 8 mm hard-stop load.

Nominal cap top is Z76 released, Z70.5 latched and Z68 fully pressed: 8 mm total stroke and 5.5 mm visible stable difference. With the current Z72 cover it is recessed 1.5 mm when latched. Check real fingertip access through the gauge. Only after mechanical/contact review would the dry contact connect to existing J5/J6/J7 (pin 1 KEYn_CONTACT, pin 2 GND); no PCB or firmware change is included here.

## Record results and stop

Use [TEST_RECORD.md](TEST_RECORD.md): support-removal time, assembly time, finishing locations, failure cycles, travel, contact state and photos matter as much as whether it moves once. Start with 20 slow cycles, then 100 if successful, plus 1 h/24 h latched dwell. Manual follower steering, switch bottoming, broken pins, inaccessible cleanup or extensive fitting are failures to report. Do not add compensating brackets or catches. The next action is review of these observations.

Native files: [A43 button assembly](native/AgentDock_P05_A43_ButtonAssembly.f3d), [A43 print parts](native/AgentDock_P05_A43_PrintParts.f3d), [unchanged NFC assembly](../R29-integrable/native/N3_assembly.f3d). The print-parts native includes unselected study alternatives; use the selected projects above for printing. The assembly view omits unplaced printed pins; the 19-instance plate includes all pins. Models are editable direct B-Rep with preserved generator source, not a fully constrained feature timeline. Private Fusion copies are indexed in [CLOUD_INDEX](../../CLOUD_INDEX.md).

[Digital slice checks](evidence/toolpath-qa.json), [mesh checks](evidence/mesh-qa.json) and [selection](evidence/print-selection.json) record what was checked. Actual extrusion-layer images were reviewed; no Bambu Studio interactive preview completion is claimed. No printer was started. Physical validation remains **false**.
