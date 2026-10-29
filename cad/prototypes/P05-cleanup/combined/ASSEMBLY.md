# A43 trial assembly instructions

[Print instructions](README.md) · [Test record](TEST_RECORD.md)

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
