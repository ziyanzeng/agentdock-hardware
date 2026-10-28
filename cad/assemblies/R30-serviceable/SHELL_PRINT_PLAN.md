# Six shell parts — P03 process study

**Historical study, excluded from this handoff.** School machine is now confirmed X1 Carbon; do not directly print these A37/P1S toolpaths. A43 is current, and only [P05 two-plate trials](../../prototypes/P05-cleanup/README.md) are selected. No whole-device two/three-plate claim.

[中文](SHELL_PRINT_PLAN.zh-CN.md) · [Current assembly](README.md) · [Printability](PRINTABILITY.md)

**A40 update:** the front-right cover now has no optical bores. Its P03 mesh/toolpath below is obsolete for that part; regenerate it from A40 before printing. The following process results describe A37 geometry only. [Change record](INDICATOR_DECISION.md).

**This is a process candidate for nominal A37 geometry, not a whole-device manufacturing release.** All six parts export as closed connected meshes. Ten flat orientations and a further 45-degree rear-right placement were sliced. Geometry is unchanged and unscaled; the A37 local/private Fusion archive remains unchanged. Scratch export documents are closed; process derivatives are tracked in Git.

Conditions remain P1S, Generic PLA, 0.4 mm nozzle, textured PEI, 0.16 mm layers, four walls, 25% gyroid, normal automatic support and 3 mm outer brim. Actual school spool/nozzle/bed remain unconfirmed. No printer was contacted or started.

## Selection and cost

| Part | Orientation | Estimated mass | Estimated time | Minimum finite-width bed margin |
|---|---|---:|---:|---:|
| [Base left](manufacturing/P03-shell-study/sliced-study/BASE_L_Z_up_study.gcode.3mf) | Assembly Z up | 182.61 g | 13 h 57 min | 31.466 mm |
| [Base right](manufacturing/P03-shell-study/sliced-study/BASE_R_Z_up_study.gcode.3mf) | Assembly Z up | 301.62 g | 22 h 37 min | 4.609 mm |
| [Front cover left](manufacturing/P03-shell-study/sliced-study/FRONT_L_Z_up_study.gcode.3mf) | Assembly Z up | 41.17 g | 3 h 24 min | 56.551 mm |
| [Front cover right](manufacturing/P03-shell-study/sliced-study/FRONT_R_Z_up_study.gcode.3mf) | Assembly Z up | 75.05 g | 6 h 01 min | 4.609 mm |
| [Rear cover left](manufacturing/P03-shell-study/sliced-study/REAR_L_Z_up_study.gcode.3mf) | Assembly Z up | 36.76 g | 3 h 03 min | 59.437 mm |
| [Rear cover right](manufacturing/P03-shell-diagonal/sliced-study/REAR_R_Z_up_R45_study.gcode.3mf) | Assembly Z up; 45° in XY | 74.58 g | 5 h 56 min | 7.248 mm |

Six plates total approximately **711.79 g / 55 h 00 min**, for shell parts only. Mechanisms, electronics, optics, failed prints, manual cleanup and assembly are additional. Each plate can use one color. Slicer estimates do not establish actual school queue or completion time.

- Rear-right length is 248 mm. Axis-aligned finite-width brim/support margin is only 1.086 mm; a 45-degree XY rotation raises it to 7.248 mm for about 0.77 g / 150 s extra. The part and its joint remain unchanged.
- Front-cover face-down printing uses less material but places support in all five 3.8 mm optical counterbores of the right half, at print Z0.2–3.08 mm. Face-up has zero support contacts in the conservative bore envelopes within panel thickness. Both front halves use face-up to retain a consistent visible surface process. Minimum material is not the sole selection criterion.
- Face-up rear covers still need support below their trays; first-layer model contact is mainly near the skirt. Adhesion, warping and support removal remain actual-print tests despite warning-free slicing.

## Evidence and scope

[Selected process and hashes](manufacturing/P03-shell-study/evidence/selected-process.json), [ten-orientation QA](manufacturing/P03-shell-study/evidence/toolpath-qa.json), [diagonal QA](manufacturing/P03-shell-diagonal/evidence/toolpath-qa.json), [optical-bore support comparison](manufacturing/P03-shell-study/evidence/window-support-qa.json). True-scale STL, millimetre input 3MF, resolved profiles, sliced files, logs, images and actual-layer SVGs are preserved in these directories. Partial/failed exports remain in attempt01 and are not current inputs.

All eleven slices pass CRC, G-code MD5, selected-profile, single-object, bed and exclusion checks with no slicer warnings. Bounds include model, support and brim line widths, but not startup purge/wipe actions before CHANGE_LAYER. Closed edges, winding, connectivity and mesh bounds pass; this is not a global self-intersection scan or mechanical proof.

The initial strict volume-equality assertion stopped on an inverted rear cover: native volume estimates differed by at most about 0.014 mm³. The diagnostic is preserved. Subsequent inverse-rigid-transform Boolean differences are zero in both directions; mesh volumes differ from native values by under 0.004%. No geometry was scaled to hide the discrepancy, and the original archive was not modified.

## Remaining print and assembly checks

1. Confirm material, nozzle and bed; re-slice if any differs. Do not directly run this study's G-code under a different setup.
2. Complete existing N3/B3 and P02 isolated trials before consuming full-shell material. Shell dovetails, catches and seam flushness still need their own coupons; P02 does not test shell seams.
3. Cool before removal; remove support/brim and record corner lift, diagonals and seam step. Dry-fit first; do not force an interfering joint together with glue or screws.
4. Inspect underside supports, short dovetails, open nut channels and catch roots. Do not indiscriminately enlarge optical holes, locating or bearing surfaces. Actual optical bore/window fit still needs measurement.
5. In the assembled shell check three-sided rear support, independent front/rear removal, leaf bottom gap, cover capture of selectors, front-wall microphone path and real harnesses. Cleanup and warping can change fit; CAD service poses do not prove actual serviceability.

[Unfilled trial record](manufacturing/P03-shell-study/TEST_RECORD.md). No physical print, adhesive, catch-life or closed thermal result exists for this study.
