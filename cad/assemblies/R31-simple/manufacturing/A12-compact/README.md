# Team 17 · R31-A12 · Five-plate full assembly

[中文](README.zh-CN.md)

Print each of the five plates once: 128 parts total. Predicted **32 h 36 min 08 s / 480.07 g**, compared with A11 at nine plates / 62 h 39 min 50 s / 1021.76 g. This set is for laboratory dry assembly without electronics; no preliminary sample is required.

| Plate | Parts | Predicted time | PLA |
|---|---:|---:|---:|
| 01 | 8 | 16 h 03 min 55 s | 254.50 g |
| 02 | 14 | 7 h 16 min 00 s | 113.08 g |
| 03 | 26 | 1 h 53 min 58 s | 19.09 g |
| 04 | 36 | 4 h 38 min 00 s | 63.68 g |
| 05 | 44 | 2 h 44 min 15 s | 29.72 g |

Open the corresponding `print/*.gcode.3mf` in Bambu Studio to inspect the sliced file. To change material or machine settings, open `projects/*.3mf` and reslice. These are two representations of the same five plates, not ten print jobs. `stl/` supports individual replacements. See [assembly IDs](ASSEMBLY_IDS.md).

Profile: X1 Carbon, 0.4 mm nozzle, Generic PLA, textured PEI, 0.16 mm layers / 0.20 mm first layer, 4 walls, 25% infill, 5 top/bottom layers, 220/55 °C and 8 mm³/s flow cap. Travel 400 mm/s, inner walls 100 and sparse infill 120; outer walls remain 40, top 35, first layer 20 and bridge 25 mm/s. Small-perimeter/overhang slowdown and 8-second cooling remain. Use normal 100% printer speed. Brand is unknown and times are slicer estimates.

Layout includes 3 mm brims for non-leaf parts, spacing, the front-left exclusion and calibration strip. The 246 mm base spans 252 mm with brim and shares its plate with the front cover. Five plates were found by 600 packing trials, not a proof of global optimality. All five slices have zero warnings and zero generated support paths; bridges still exist. Reslice and review after any automatic rearrangement.

Dry-assembly order: seat C-1 and the three D/E/F/G frame sets on A-1. Check alignment before bonding fixed faces. Locate H/L guides and reader backings using the cover openings: middle reader in front of its card, outer readers behind. Fit B-1/B-2 covers and the three cards last. Leave service interfaces, card halves and future electronics seats unbonded during this dry assembly.

Cards: each shell has a 0.64 mm skin and 1 mm recess, creating a 2 mm internal cavity and 3.28 mm overall thickness. Place the nominal Ø25.4 mm / up-to-0.6 mm tag between the four opposing edge pads, align A/B locating bumps, and bond around the perimeter. Do not adhere the tag to either exterior skin. Actual tag dimensions are unmeasured; leave an empty trial card unbonded.

Digital checks do not establish physical fit or NFC reading performance. No print job was sent.
