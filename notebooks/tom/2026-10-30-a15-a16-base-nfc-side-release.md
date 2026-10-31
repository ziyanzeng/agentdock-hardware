# A15–A16: base NFC, exposed side release and print speed

[中文](2026-10-30-a15-a16-base-nfc-side-release.zh-CN.md)

Event and record date: 2026-10-30, America/Chicago. Tom specified mounting/service behavior and reported printing observations; Codex implemented CAD, slicing and software checks. Attendance, hours and measurements are not invented. Evidence classes: owner decision, digital implementation, software check.

A16 exposes the front cover’s two upper spring paddles at the left/right sides by removing the outer rails beside the long slots. Each pressure face is 12x3.6 mm, reaches the 246 mm outside envelope and remains flush with the cover top. Press the upper paddles inward about 1.2 mm, lift the front cover 20 mm and withdraw. The lower catches, base and rear cover retain A15 geometry; the rear cover retains its original release and 20 mm lift. The lower catches are not the finger-pressure surfaces. Force, retention and fatigue remain physically unmeasured.

A15's NFC retention remains: H has two Ø2.4 mm printed pins through the RC522 header-end holes, engaging L's Ø3 mm bores. L carries the PCB bottom edge. Four M2.5x8 screws attach each H/L pair to the base; the reader has no screw heads on its antenna face and no PCB adhesive. The cover only registers the guides; removing it does not require unplugging readers. The actual board lot is unmeasured; nominal 34 mm used-hole spacing is a fit assumption.

Main, Voice, four button panels, three driver boards, Hall frames and MIC keeper all use removable screws or screw-actuated edge clamps. Printed seats have plain pilot bores for owner tapping; no PCB drilling/glue. The PCB retention hardware totals 54 screws: 4 M3x8, 38 M2.5x8, 6 M2x8 and 6 M2x10. Three obsolete M carrier pads are removed.

The body remains 246x158x57 mm, cover and paddle tops Z61, display top Z115. USB retains its 4.6 mm recess and 9.6x4.1 mm opening. Four controls stay level; boards, FFC datums and pin meaning are unchanged. RC522 boards, right-angle headers and bend reserves remain buried at Z10–50. Cards retain 32x58x3.28 mm, centered tags, 0.64 mm skins and a 2 mm internal cavity.

The selected print set has 125 parts, 38 engraved major pieces, 72 leaves and 15 small drivetrain pieces on five X1C plates. Estimated total: **35 h 54 min 54 s / 588.32 g**. Travel is 180 mm/s with 2500 mm/s² acceleration; first-layer travel acceleration is 500. Ordinary outer/inner/infill speeds are 110/140/140 mm/s; first-layer wall/infill is 15/20. This narrows speed differences while retaining deliberate first-layer, bridge and small-feature slowdown. The owner's adhesion observation is not a confirmed diagnosis of its cause.

Digital evidence includes changed-solid interference, prescribed latch/removal travel, nominal finger-contact access, unchanged interfaces, manifold print meshes and bounded toolpaths without model warnings. Native archives were separately saved and reopened locally and in private Fusion. None of this establishes physical fit, adhesion, RF, audio, flip dynamics or powered acceptance. No printer job was sent.

Per-plate estimates: 14 h 20 min 08 s / 8 h 02 min 50 s / 4 h 43 min 14 s / 5 h 45 min 01 s / 3 h 03 min 41 s

Next: owner prints the whole set in Generic PLA at the laboratory, dry-assembles it, and reports pressure/retention, adhesion and actual RC522 hole fit.

[Native evidence](../../cad/assemblies/R31-simple/evidence/A16/) · [NFC mount assumptions](../../cad/assemblies/R31-simple/evidence/A15/nfc-mounts.json) · [Slices and hashes](../../cad/assemblies/R31-simple/manufacturing/A16-exposed-release/evidence/) · [Cloud map](../../cad/registry/fusion-cloud-map.json)
