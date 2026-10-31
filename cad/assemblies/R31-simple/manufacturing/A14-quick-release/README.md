# Team 17 · R31-A14 · Five-plate full assembly

[中文](README.zh-CN.md)

Print each of the five plates once: 128 parts total. Predicted **37 h 36 min 34 s / 561.05 g**, compared with A11 at nine plates / 62 h 39 min 50 s / 1021.76 g. This set is for laboratory dry assembly without electronics; no preliminary sample is required.

| Plate | Parts | Predicted time | PLA |
|---|---:|---:|---:|
| 01 | 8 | 17 h 38 min 21 s | 278.75 g |
| 02 | 8 | 7 h 45 min 36 s | 121.63 g |
| 03 | 44 | 2 h 51 min 22 s | 29.16 g |
| 04 | 22 | 6 h 27 min 20 s | 99.83 g |
| 05 | 46 | 2 h 53 min 55 s | 31.68 g |

Open the corresponding `print/*.gcode.3mf` in Bambu Studio to inspect the sliced file. To change material or machine settings, open `projects/*.3mf` and reslice. These are two representations of the same five plates, not ten print jobs. `stl/` supports individual replacements. See [assembly IDs](ASSEMBLY_IDS.md).

Profile: X1 Carbon, 0.4 mm nozzle, Generic PLA, textured PEI, 0.16 mm layers / 0.20 mm first layer, 4 walls, 25% infill, 5 top/bottom layers, 220/55 °C and 8 mm³/s flow cap. Travel 400 mm/s, inner walls 100 and sparse infill 120; outer walls remain 40, top 35, first layer 20 and bridge 25 mm/s. Small-perimeter/overhang slowdown and 8-second cooling remain. Use normal 100% printer speed. Brand is unknown and times are slicer estimates.

Layout includes 3 mm brims for non-leaf parts, spacing, the front-left exclusion and calibration strip. The 246 mm base spans about 251.83 mm in the sliced brim on plate 1. Plain tapping pilots replace nut pockets; small opening roofs and clip lips use short bridges. Five plates were found by 600 packing trials, not a proof of global optimality. All five slices have no model warnings. Only plate 2 generates supports under four outward C-1 locating shelves; remove these from the open outer edge before assembly. Cover clips have no generated supports; short bridges remain. Reslice and review after any automatic rearrangement.

PCB fasteners: Main 4 M3x8; Voice 4 M2.5x8; each of four button PCBs 2 M2.5x8, 16 screws total. These boards use no nuts or glue. Base/C-1 bores are plain tapping pilots: Ø2.50 mm for M3 and Ø2.05 mm for M2.5, running through the printed seat with no modeled thread. Clean/tap before installing electronics. Lower Main 0.9 mm to the right of its final position, slide it left so USB enters the recessed aperture, then fasten from above. Register other PCBs against their printed stops and fasten from above. Do not tighten screws into empty seats during the electronics-free assembly. C-1 remains removable and unglued.

B-1/B-2 each have LEFT and RIGHT integral clips, with none on the front/back walls. NEVER glue covers to the base. Align the guides and press down to engage. Remove cards, press each clip inward about 1.2 mm through the side windows, and lift one side at a time. Disconnect reader harnesses first; lift B-1 with its H/L carriers/readers about 60 mm before withdrawing forward. Lift B-2 about 20 mm before withdrawing rearward. USB has a 4.6 mm recessed face and 9.6x4.1 mm aperture, with nominal 14x8 mm plug-overmold clearance. The actual cable is unmeasured.

Cards: 32x58 mm outline with a 12 mm exposed grip; each shell has a 0.64 mm skin and 1 mm recess, creating a 2 mm internal cavity and 3.28 mm overall thickness. Place the nominal Ø25.4 mm / up-to-0.6 mm tag between the four opposing edge pads, align A/B locating bumps, and bond around the perimeter. Do not adhere the tag to either exterior skin. Actual tag dimensions are unmeasured; leave an empty trial card unbonded.

Digital checks do not establish physical fit or NFC reading performance. No print job was sent.
