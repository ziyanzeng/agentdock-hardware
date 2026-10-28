# Printability findings — A37 / P02

**2026-10-28 applicability update:** current revision is A43. [Review](../../DESIGN_RESET_REVIEW_2026-10-28.md) and [P05 trial](../../prototypes/P05-cleanup/README.md) control. Each guide/bridge set, detector/spacer set and ledge/frame set is consolidated. Six guide screw/nut pairs and retired cavities are removed. Their former separate-part/glue/lid-coupon instructions are superseded. No dedicated tie or FFC fixture remains. The versioned studies below remain references where unchanged, not the current print list.

[中文](PRINTABILITY.zh-CN.md)

Six rigid orientations of the unchanged A36/A37 frame were exported from Fusion and sliced with the same conditional P1S/PLA/0.4 settings. No scaling or remeshing repair was used.

| Orientation / 朝向 | h:mm | g | Support path min / 支撑刀路分钟 |
|---|---:|---:|---:|
| X_down | 8:29 | 106.95 | 247.9 |
| X_up | 7:35 | 94.54 | 198.8 |
| Y_down | 6:28 | 72.01 | 121.1 |
| Y_up | 5:28 | 58.34 | 61.8 |
| Z_down | 10:04 | 122.68 | 318.0 |
| Z_up | 6:25 | 70.38 | 117.6 |

Y_up (original +Y becomes print +Z) is the lowest-time/material study candidate; it lowers build height from 142.95 to 71.5 mm. Its lower initial contact area and support cleanup still need a physical trial. Estimated support feature time is not support-removal labor or an independent strength result. Axis names refer to the assembly coordinate system. These are single-frame estimates, not a complete device.

The first coupon exposed edge-only contacts in the inherited driver guides; full-base export found the same condition in selector floor stops. A37 adds 1.2 × 1.2 mm exterior-quadrant bridges at all 24 corners (Z2.9–5.7 driver, Z2.9–6.2 selector). No interior guide clearances change. Both base meshes now have zero non-manifold edges, consistent winding and one connected shell; 2,749 untouched body summaries match. 921 module/driver service poses and 408 selector poses against modified bases pass. No additional hardware/printed parts, and no full-shell slice.

Development evidence retains the Unicode inventory-read failure and a service-check grouping error: removed locking screws and stationary nuts had been included in the moving module after switching to the newer inventory. The helper now reads UTF-8 and excludes those separately handled items. Their source geometry was not moved to hide the finding.

The unchanged whole frame is still a complex one-piece part with bearing bores, overhangs and local supports. Do not call it support-free or fully printable merely because slicing succeeded. Whole-frame support access, dimensions, feet/warping, harnesses and final exterior details remain open. [P02 fit trial](../../prototypes/P02-flip-mount/README.md) checks the actual four-key pattern before committing to the whole shell. Its 56.75 g / 4 h 51 min plate is a cropped-interface screening trial, not the full flip mechanism.

Evidence: `evidence/A37/mesh-repair-qa.json`, `static-and-inheritance.json`, `selector-service.json`, `service.json`, `reopen.json`; six-orientation meshes/profiles/logs/toolpaths under `manufacturing/P02-frame-study/`. Bambu GUI preview timed out in the file picker and was normally closed; resolved toolpaths and exported pictures were inspected separately. No claim of a completed native support-preview review.

## P03 shell print process

[Six-part process plan](SHELL_PRINT_PLAN.md) selects Z-up parts and a 45° XY rear-right layout. Rear-right bed margin grows from 1.086 to 7.248 mm; front face-up printing avoids support inside the five optical bores. Eleven conditional slices pass digital checks. Six selected parts estimate 711.79 g / about 55 h. A37 geometry/native/cloud remain unchanged; adhesion, support cleanup, shell joints and physical assembly remain unqualified.
