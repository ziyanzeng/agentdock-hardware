# P02 — four-key flip-module mounting trial

[中文](README.zh-CN.md)

This is a **flip-module base-joint coupon**, not an NFC latch or voice selector. Two actual-scale cropped parts preserve all four key locations and the rear locking point from A37. The complete drum/motor/Hall assembly remains in the separate whole-device native.

## Print inputs

- Editable project: [P02_P1S_PLA_04.3mf](projects/P02_P1S_PLA_04.3mf).
- Conditional print file: [P02_P1S_PLA_04.gcode.3mf](print/P02_P1S_PLA_04.gcode.3mf).
- Native assembly and print layout: [native/](native/); separate millimetre meshes: [stl/](stl/).
- P1S, PLA, 0.4 mm nozzle, textured PEI bed, 0.16 mm layer height, four walls, 25% gyroid, normal support and 3 mm brim. Actual school spool/nozzle/bed are still unconfirmed: use the editable project and re-slice if they differ. No printer was contacted or started.
- One plate, two parts; slicer estimate **56.75 g and 4 h 51 min**. The base lies flat; the foot is rotated 90 degrees about X, matching the full-frame Y-up study orientation. Do not rotate or scale it when assessing this orientation. One filament is sufficient; orange/blue native colors distinguish parts only.

The preview below is the **print arrangement**, not their assembled orientation. The orange upright part is a cropped frame foot, not a push button.

![Print arrangement](images/P02_print_layout.png)

## Fit trial

Use one nominal M3×10 90-degree flat-head screw and one M3 nut (nominal AF5.5 × 2.4 mm), matching the current model. These are existing nominal hardware inputs, not measured school stock.

1. Cool the parts and remove brim/support. Clean the four short receiver openings, the screw recess and the front-open nut channel. Record which faces needed filing; do not sand away the seating surfaces indiscriminately. No glue for the initial trial.
2. Place the base flat. Load the nut from the front of its open channel. The frame foot's single locking ear points toward the rear locking land.
3. Align the foot **7 mm behind** its seated location, lower all four keys into the open entries, and slide it forward 7 mm. Confirm all four keys enter together. Do not pull a binding joint together with the screw.
4. Hand-start the screw from above and tighten only enough to seat the parts. No qualified torque is available. Stop if the nut turns, material cracks, or the ear visibly bends.
5. Check seating at all four locations, rocking under light hand loading, screw access and reverse removal. Remove the screw, slide rearward 7 mm and lift. Repeat 20 cycles as a screening test, checking damage at 1/5/20; this is not a lifetime qualification.
6. Record the result in [TEST_RECORD](TEST_RECORD.md), including material, nozzle, orientation, dimensional corrections, filing and photographs. Record unmeasured force/torque as unmeasured.

The guide corner repair is incorporated. The cropped base retains neighboring driver stops and short wall remnants for provenance; its cut edges are not final exterior surfaces. This coupon does **not** qualify the complete frame's stiffness, upper-bearing support cleanup, motor vibration, long-term creep, full-base warping, wiring or cover removal. Screening observations cannot be promoted to whole-product acceptance.

## Evidence and revision history

The A36 coupon failed the closed-mesh check; its native files, STL and source are preserved in `rejected-A36/` and are not print inputs. The full-base audit then found 24 diagonal edge-only guide contacts. A37 joins their exterior corners without reducing mating clearances. Both full base meshes and the new coupon meshes pass closed-edge/winding/connectivity checks. These checks are not a global self-intersection scan or a physical trial.

The active coupon's two separate native files were reopened with two visible components each. Toolpath checks validate the two objects, resolved profile, G-code MD5, extrusion-width bed bounds and the excluded corner. The slicer returned no slicing warnings. Native pictures and actual layer SVGs are in `images/` and `evidence/`. Read `evidence/design.json`, `mesh-qa.json` and `toolpath-qa.json` for source hashes and scope.
