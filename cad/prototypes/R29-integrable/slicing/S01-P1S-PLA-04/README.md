# S01 — conditional print trial

[中文](README.zh-CN.md) · [Assembly instructions](../../README.md) · [Illustrated mechanisms](../../review.html) · [Test record](../../TEST_RECORD.md)

**Prepared for Bambu P1S, standard 0.4 mm nozzle, Generic PLA and Textured PEI Plate.** The user authorized this conditional combination; the school's actual spool/nozzle are still unknown, and the bed is an additional assumption. Check all three before using the sliced files. If any differs, open the editable project, select the actual equipment/material/bed and re-slice as S02. Do not scale parts to fix fit. This package has been sliced and digitally checked, but has not been physically printed or qualified.

## Select a plate

| Plate | Contents | Instances | Estimated time | Estimated material |
|---|---|---:|---:|---:|
| [N3](print/N3_P1S_PLA_04.gcode.3mf) | Open-front NFC slot, card, top-release latch and pin | 4 | 1 h 35 m 34 s | 16.68 g |
| [B3](print/B3_P1S_PLA_04.gcode.3mf) | Complete printed button kit, lid coupon, pins and nominal 1.2 mm spring | 21 | 2 h 35 m 26 s | 23.86 g |
| [S10](print/S10_P1S_PLA_04.gcode.3mf) | Optional 1.0 mm return spring | 1 | 20 m 55 s | 2.15 g |
| [S14](print/S14_P1S_PLA_04.gcode.3mf) | Optional 1.4 mm return spring | 1 | 23 m 06 s | 2.56 g |

All four total approximately **4 h 55 m / 45.25 g**, including slicer-estimated preparation and support. Values are from exported slice metadata; the UI rounds/recomputes displayed estimates slightly differently. They are not measured machine time. Print N3 and B3 first, then compare the optional springs if useful; install only one spring at a time.

`print/*.gcode.3mf` embeds the actual machine G-code. `projects/*.3mf` holds the same parts and saved settings for editing/re-slicing; it is not the sliced file. `inputs/` is the reproducible geometry input. Earlier `../../plates/` files are generic geometry only. The curated delivery ZIP contains the four selected print files, editable projects, individual STL, assembly views and instructions; rejected passes are excluded.

Each plate is single-material. Blue or orange may be used; colors in assembly views denote functions, not required filament colors. Use the same spool and settings for all three spring thickness comparisons. The real NKK FB15ANEP4, its nut, screws and wires are not printed; the full assembly guide lists them.

## Process and orientation

| Parameter | S01 setting |
|---|---|
| Layer / first layer | 0.16 / 0.20 mm |
| Wall generation / requested loops | Arachne / 4; actual thin sections may fit fewer paths |
| Top / bottom / infill | 5 / 5 layers; 25% gyroid |
| Outer / inner wall speed | 40 / 60 mm/s; small perimeters slowed |
| Bridge speed / maximum volumetric flow | 25 mm/s / 8 mm³/s |
| Nozzle / textured bed | 220 / 55 °C |
| Auxiliary fan | Off |
| Brim / separation / elephant-foot compensation | 3 / 0.15 / 0.15 mm |
| N3/B3 supports | Normal automatic, bridges excluded; top/bottom Z gap 0.16, XY gap 0.35 mm |
| S10/S14 supports | Off |

Official P1S start/end routines remain unchanged. Fixed part placement avoids the bed exclusion zone. Flexure bending occurs in the printing plane. The N3 latch is reversed 180° about X from the generic R29 layout so its long arm and root both touch the bed; no native geometry or STL shape changed. The button slider is cap-down. Small pins are upright with brims. N3 guide undercuts and B3 overhangs receive removable supports.

After cooling, remove brims and supports before fitting. Support the thick root while cleaning a spring; do not lever against a thin beam. Remove residue from card grooves, the card's underside label bridge, slider guide and cam/contact surfaces. Check that the follower tip and pin splits survived printing. Reject cracked, fused or badly scarred parts; forcing them together invalidates the test. Support accessibility and actual surface quality remain physical checks, despite the absence of slicer warnings.

## Verification and use

All four outputs passed ZIP CRC, embedded G-code MD5, 4/21/1/1 instance count, printer/material/nozzle/bed settings, build-area and extrusion-path checks. No final slicing warnings were emitted. N3 and B3 outputs were reopened in Bambu Studio Preview. See [toolpath QA](evidence/toolpath-qa.json) and [B3 UI evidence](evidence/B3-slicer-preview.png).

Actual toolpaths at Z0.84 mm show: N3 arm and B3's 1.2 mm beam have three paths; S10 has two approximately 0.517 mm widened outer paths; S14 has two approximately 0.42 mm outer paths and a 0.629 mm inner path. Each of the three spring runs was checked. The N3 arm also has continuous first-layer material. Four requested walls do **not** mean four walls fit inside a 1 mm beam. Selected layer SVGs in `evidence/` show extrusion geometry, not force/strain predictions.

Open a selected sliced file in Bambu Studio and review it against the actual machine before transferring through the school's normal print process. No printer has been connected or commanded by this task. For mechanical assembly and electrical checks follow the [R29 instructions](../../README.md), then complete the [test record](../../TEST_RECORD.md): 20 slow cycles, 100 cycles, 1 h/24 h dwell, release/retention force and actual switch continuity. Manual help to route the B3 follower is a failed push-push test.

## Reproduction and provenance

Slicer: [official Bambu Studio 2.8.2.61](https://github.com/bambulab/BambuStudio/releases/tag/v02.08.02.61). [Official CLI usage](https://github.com/bambulab/BambuStudio/wiki/Command-Line-Usage). Installed DMG SHA-256 and every source preset hash are in [profile provenance](evidence/profile-provenance.json). Profiles recursively flatten official inheritance/includes; overrides are recorded explicitly. Commands and per-plate CLI outputs are preserved in `evidence/`; first rejected slices are historical evidence only.

From the repository root, use `python3 cad/tools/prepare_s01_profiles.py`, `python3 cad/tools/prepare_s01_plates.py`, `python3 cad/tools/slice_s01.py`, then `python3 cad/tools/check_s01_toolpaths.py`. These regenerate this working slicing revision: preserve any accepted output before rerunning. Geometry changes require a new R revision; settings/orientation changes after acceptance require S02. Keep the current native Fusion archives unchanged for a slicing-only change.
