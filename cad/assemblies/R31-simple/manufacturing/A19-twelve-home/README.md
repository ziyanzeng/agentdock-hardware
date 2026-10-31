# Team 17 · R31-A19 · Remaining plates 03–05

[中文](README.zh-CN.md)

The full assembly remains 5 plates / 88 parts; this ZIP contains the remaining 3 plates / 68 parts.

Remaining estimate: 13 h 15 min 20 s.

| 盘号 / Plate | 版本 / Revision | 颜色 / Color | 件数 / Parts | 预计 / Estimate | PLA |
|---|---|---|---:|---|---:|
| 01 | A18 原样 | Blue | 5 | 14 h 01 min 54 s | 264.75 g |
| 02 | A18 原样 | Blue | 15 | 6 h 20 min 38 s | 96.42 g |
| 03 | A18 原样 | Blue | 5 | 7 h 15 min 55 s | 127.39 g |
| 04 | A19 | Orange | 35 | 4 h 08 min 47 s | 57.28 g |
| 05 | A19 | Orange | 28 | 1 h 50 min 38 s | 19.02 g |

Continue A18 plates 01 and 02 already printing. Their six original files and all 20 contained parts are unchanged. Plate 03 also remains byte-for-byte A18; it is included here for convenience. Replace only the old orange plates 04 and 05 with these A19 files. The ZIP contains no 01/02 files. If 03 has already been printed, only print the two orange files. Do not print both a project and its sliced file.

Each module uses 12 leaves and two 12-hole disks, 30° apart: 36 leaves total across three modules. Each module has 12 cyclic states, with six intended states plus six reserved positions; artwork is still blank. Leaves retain the 52×20.4 mm outline and are thickened from 0.50 to 0.68 mm, four layers at 0.20+3×0.16 mm. Their 0.50×0.68 mm pivot ears fit the nominal Ø1.20 mm holes. Minimum modeled gap between adjacent hanging leaves is 0.191 mm; printed fit remains to be checked.

Home is defined mechanically: the magnet is above the shaft and faces the unchanged Hall sensor; the upper displayed leaf hinge is at the frontmost hole (180° from +Y), and the lower displayed hinge is the next hole down (210°). D-shaped disk and magnet-hub bores preserve their relative phase. The lower display leaf hangs vertically. The upper display leaf rests against the new G catch with a deliberate 2° forward bias so gravity sends it forward, avoiding the unstable exactly-upright position. Upper/lower faces are approximately upright but not precisely coplanar.

At home, install the lower half of the HOME artwork on the hanging leaf and the upper half on the leaf held by G; install the remaining artwork in the forward sequence. Viewed from +X, motion increases atan2(Z−84.4,Y−128), moving the front hinge downward. The calculated upper tip clears the catch after approximately 9.1° of the 30° advance. A prescribed single-leaf forward fall was checked against fixed solids in all three modules; this is a geometric clearance sweep, not a friction/contact or multi-leaf dynamic simulation. Other upper stack poses are clearance illustrations.

Do not equate the first Hall edge with display home. The 9098 magnet is diametrically magnetized; its round geometry does not key its pole direction. Orient the S pole toward the +X Hall face and retain it in the existing pocket only after checking sensor response. Find the Hall active-window center in the intended direction and calibrate the offset to the above mechanical home, including settling time. Confirm the same displayed state after a complete revolution. The 20/24/60 gears are unchanged: 30° drum means 90° motor-output travel, nominally 1024 half-steps at 4096/turn; actual gearbox ratio and backlash need calibration. Firmware was not changed.

All blue parts, all PCB/FFC/magnet/Hall datums, the one-piece base, front cover and exposed side paddles are unchanged. The rear remains open. F beams still insert into D/E mortises; no adhesive at those six joints. Other PCB mounts retain screws, with the existing two-pin RC522 clamp exception. NFC cards retain their centered 2 mm tag cavity and 0.64 mm skins.

Use X1 Carbon / 0.4 mm / Generic PLA / textured PEI / 100% normal speed. The uniform A16 profile is retained: 0.16 mm layer, 0.20 mm first layer, 4 walls, 25% gyroid, 220/55°C, 12 mm³/s flow cap. Travel 180 mm/s / 2500 mm/s²; first-layer travel acceleration 500; outer/inner/infill 110/140/140 mm/s, first wall/infill 15/20. The two orange plates remain separate from blue; no printer job was dispatched.

The digital review covers native/cloud identity, frozen part preservation, static interference, a scoped forward-fall sweep and sliced output. It does not establish reliable powered homing, multi-leaf motion, printed hole fit, adhesion or magnetic sensing. The owner will perform full unpowered assembly in the laboratory.

![Home](images/A19-home-front.png)

[装配编号 / Assembly IDs](ASSEMBLY_IDS.md) · [PARTS.csv](PARTS.csv)
