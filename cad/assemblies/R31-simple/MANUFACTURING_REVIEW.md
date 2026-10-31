# R31 A19 · Twelve leaves and gravity home

[中文](MANUFACTURING_REVIEW.zh-CN.md)

A19 changes each display to 12 leaves and two 12-hole disks at 30° pitch. Leaves keep their 52×20.4 mm outline and grow from 0.50 to 0.68 mm (four printed layers). Three modules require 36 leaves; the complete assembly contains 88 printed parts. Each module has 12 cyclic states, six intended plus six reserved; artwork remains unassigned.

Home now relates the display to the magnetic index. With the magnet above the shaft and facing Hall, the upper display hinge is the frontmost hole (180° from +Y); the lower is the next downward hole (210°). Both disk D bores and the magnetic hub keep the same shaft key. The lower leaf hangs vertically. The upper leaf has a deliberate 2° forward bias against the revised G stop, avoiding an unstable exactly-upright pose and directing the release forward. The upper tip clears the stop after about 9.1° of the 30° advance. The two display surfaces are approximately upright, not exactly coplanar.

The magnet pocket, manufacturer 9098 magnet, Hall sensor and all PCB/FFC datums are unchanged. The round diametric magnet does not mechanically key its pole direction: orient S toward the +X Hall face and verify response before fixing it. A Hall threshold edge is not a unique mechanical home. Later powered setup must calibrate the Hall-window-center offset to this displayed pair, allow settling and verify the same artwork after a full turn. The 20/24/60 gears still give 3:1 reduction: 30° drum / 90° motor-output movement, nominally 1024 half-steps at 4096 per turn. Firmware was not changed.

The owner reports A18 plates 01 and 02 already printing. Their six source/project/sliced files and all 20 contained parts are frozen. Every blue part remains unchanged, so plate 03 is also reused byte-for-byte. The A19 ZIP contains only remaining 03–05: unchanged A18 blue 03 plus new A19 orange 04/05. Do not restart 01/02. If 03 is already printed, only print the orange pair. The whole assembly remains five plates, with blue separate from orange parts, leaves and NFC card halves.

Estimates: 01 14:01:54; 02 06:20:38; 03 07:15:55; 04 04:08:47; 05 01:50:38. Remaining 03–05 total 13:15:20; whole set 33:37:52 / 564.86 g. X1C / 0.4 mm / Generic PLA uses the existing uniform-speed profile: travel 180 mm/s, outer/inner/infill 110/140/140, first layer 15/20, 12 mm³/s flow cap. No printer job was dispatched by Codex.

The one-piece 246×158×57 mm base, front cover with exposed side paddles, open rear, F-to-D/E insertion joints and screw-mounted PCBs remain. RC522 retains the approved two-pin clamp and base-foot screws; NFC cards keep the centered 2 mm cavity and 0.64 mm skins. No new prototype was made.

Native and private Fusion reopening match (2215 solids and two FFC meshes). Static interference and a prescribed single-leaf forward fall against fixed solids pass. The falling sweep excludes the rotating disks and other moving leaves; upper-stack poses are clearance illustrations. This is not a contact/friction/multi-leaf dynamic simulation. Printed fits, adhesion, pole retention, Hall thresholds and reliable powered homing remain unverified; the next step is the owner's full unpowered laboratory assembly.

[Native](native/AgentDock_R31_A19_TwelveLeaf_GravityHome.f3d) · [Printing](manufacturing/A19-twelve-home/README.md) · [Geometry evidence](evidence/A19/)
