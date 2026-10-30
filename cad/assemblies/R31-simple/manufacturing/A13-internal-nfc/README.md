# Team 17 · R31-A13 · Five-plate full assembly

[中文](README.zh-CN.md)

Print each of the five plates once: 128 parts total. Predicted **36 h 55 min 48 s / 555.64 g**, compared with A11 at nine plates / 62 h 39 min 50 s / 1021.76 g. This set is for laboratory dry assembly without electronics; no preliminary sample is required.

| Plate | Parts | Predicted time | PLA |
|---|---:|---:|---:|
| 01 | 8 | 17 h 29 min 13 s | 276.71 g |
| 02 | 8 | 7 h 15 min 22 s | 118.23 g |
| 03 | 43 | 2 h 58 min 26 s | 34.25 g |
| 04 | 47 | 2 h 53 min 27 s | 29.33 g |
| 05 | 22 | 6 h 19 min 20 s | 97.12 g |

Open the corresponding `print/*.gcode.3mf` in Bambu Studio to inspect the sliced file. To change material or machine settings, open `projects/*.3mf` and reslice. These are two representations of the same five plates, not ten print jobs. `stl/` supports individual replacements. See [assembly IDs](ASSEMBLY_IDS.md).

Profile: X1 Carbon, 0.4 mm nozzle, Generic PLA, textured PEI, 0.16 mm layers / 0.20 mm first layer, 4 walls, 25% infill, 5 top/bottom layers, 220/55 °C and 8 mm³/s flow cap. Travel 400 mm/s, inner walls 100 and sparse infill 120; outer walls remain 40, top 35, first layer 20 and bridge 25 mm/s. Small-perimeter/overhang slowdown and 8-second cooling remain. Use normal 100% printer speed. Brand is unknown and times are slicer estimates.

Layout includes 3 mm brims for non-leaf parts, spacing, the front-left exclusion and calibration strip. The 246 mm base spans 252 mm with brim on plate 1. Support is disabled only for the base: its nut pockets use short bridges, keeping those pockets accessible. Five plates were found by 600 packing trials, not a proof of global optimality. All five slices have zero warnings and zero generated support paths; bridges still exist. Reslice and review after any automatic rearrangement.

Insert four M3 and four M2.5 nuts into the underside hex pockets and hold them while starting the screws. Main PCB: 4 M3x12 pan-head machine screws. Voice PCB: 4 M2.5x14. Do not tighten these without the PCBs during the electronics-free trial. C-1 uses locating bumps and MUST remain unglued. Remove the cover, disconnect the controls and lift C-1 to extract either PCB vertically. Dry-fit the D/E/F/G display frames before bonding fixed faces. Locate H/L guides and reader backings at the cover underside: all readers lie inside the box at Z10–50, below the cover underside Z57. Middle reader is in front of its card, outer readers behind. Fit B-1/B-2 covers and the three cards last. Leave service interfaces, card halves and future electronics seats unbonded during this dry assembly.

Cards: 32x58 mm outline with a 12 mm exposed grip; each shell has a 0.64 mm skin and 1 mm recess, creating a 2 mm internal cavity and 3.28 mm overall thickness. Place the nominal Ø25.4 mm / up-to-0.6 mm tag between the four opposing edge pads, align A/B locating bumps, and bond around the perimeter. Do not adhere the tag to either exterior skin. Actual tag dimensions are unmeasured; leave an empty trial card unbonded.

Digital checks do not establish physical fit or NFC reading performance. No print job was sent.
