# Team 17 · R31-A14-S02 · Five-plate full assembly

[中文](README.zh-CN.md)

All five plates have revised speeds. Print each once: 128 parts, estimated **26 h 07 min 04 s / 561.05 g**, saving **11 h 29 min 30 s (30.6%)**. These slices supersede the original A14 five-plate set; CAD remains A14.

| Plate | Parts | Original | S02 | Saved | PLA |
|---|---:|---:|---:|---:|---:|
| 01 | 8 | 17 h 38 min 21 s | 11 h 17 min 22 s | 6 h 20 min 59 s | 278.75 g |
| 02 | 8 | 7 h 45 min 36 s | 5 h 41 min 20 s | 2 h 04 min 16 s | 121.63 g |
| 03 | 44 | 2 h 51 min 22 s | 2 h 13 min 49 s | 0 h 37 min 33 s | 29.16 g |
| 04 | 22 | 6 h 27 min 20 s | 4 h 44 min 11 s | 1 h 43 min 09 s | 99.83 g |
| 05 | 46 | 2 h 53 min 55 s | 2 h 10 min 22 s | 0 h 43 min 33 s | 31.68 g |

Open the corresponding `print/*.gcode.3mf` in Bambu Studio to inspect the sliced file. To change material or machine settings, open `projects/*.3mf` and reslice. These are two representations of the same five plates, not ten print jobs. `stl/` supports individual replacements. See [assembly IDs](ASSEMBLY_IDS.md).

Profile: X1 Carbon, 0.4 mm nozzle, Generic PLA, textured PEI. Retained: 0.16 mm layers, 0.20 mm first layer, 4 walls, 25% infill, 5 top/bottom layers and 220/55 °C. Ordinary outer walls 40→100 mm/s; inner walls/solid infill 100→200; sparse infill 120→200; top surfaces 35→80. Volumetric limit 8→12 mm³/s follows the ordinary PLA base preset, not a high-speed PLA preset. Small perimeters stay at 20 mm/s; first layer 20, first-layer infill 30, bridges 25, overhang slowdown and 8-second cooling remain. Acceleration: normal 6000, inner 5000, outer 2500 mm/s². Travel remains 400 mm/s. Use normal 100% printer mode; do not stack Sport/Ludicrous multipliers. Surface finish and actual flow capability of the unknown PLA brand remain untested.

Flow reference: [Bambu Studio PLA base profile](https://raw.githubusercontent.com/bambulab/BambuStudio/master/resources/profiles/BBL/filament/fdm_filament_pla.json).

Layout includes 3 mm brims for non-leaf parts, spacing, the front-left exclusion and calibration strip. The 246 mm base spans about 251.83 mm in the sliced brim on plate 1. Plain tapping pilots replace nut pockets; small opening roofs and clip lips use short bridges. Five plates were found by 600 packing trials, not a proof of global optimality. All five slices have no model warnings. Only plate 2 generates supports under four outward C-1 locating shelves; remove these from the open outer edge before assembly. Cover clips have no generated supports; short bridges remain. Reslice and review after any automatic rearrangement.

PCB fasteners: Main 4 M3x8; Voice 4 M2.5x8; each of four button PCBs 2 M2.5x8, 16 screws total. These boards use no nuts or glue. Base/C-1 bores are plain tapping pilots: Ø2.50 mm for M3 and Ø2.05 mm for M2.5, running through the printed seat with no modeled thread. Clean/tap before installing electronics. Lower Main 0.9 mm to the right of its final position, slide it left so USB enters the recessed aperture, then fasten from above. Register other PCBs against their printed stops and fasten from above. Do not tighten screws into empty seats during the electronics-free assembly. C-1 remains removable and unglued.

B-1/B-2 each have LEFT and RIGHT integral clips, with none on the front/back walls. NEVER glue covers to the base. Align the guides and press down to engage. Remove cards, press each clip inward about 1.2 mm through the side windows, and lift one side at a time. Disconnect reader harnesses first; lift B-1 with its H/L carriers/readers about 60 mm before withdrawing forward. Lift B-2 about 20 mm before withdrawing rearward. USB has a 4.6 mm recessed face and 9.6x4.1 mm aperture, with nominal 14x8 mm plug-overmold clearance. The actual cable is unmeasured.

Cards: 32x58 mm outline with a 12 mm exposed grip; each shell has a 0.64 mm skin and 1 mm recess, creating a 2 mm internal cavity and 3.28 mm overall thickness. Place the nominal Ø25.4 mm / up-to-0.6 mm tag between the four opposing edge pads, align A/B locating bumps, and bond around the perimeter. Do not adhere the tag to either exterior skin. Actual tag dimensions are unmeasured; leave an empty trial card unbonded.

Digital checks do not establish physical fit or NFC reading performance. No print job was sent.
