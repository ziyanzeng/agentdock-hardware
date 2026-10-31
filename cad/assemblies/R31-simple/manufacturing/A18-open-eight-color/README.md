# Team 17 · R31-A18 · Five-plate color-separated full assembly

[中文](README.zh-CN.md)

**76 pieces / 5 plates; 37 engraved major parts. 32 h 38 min 43 s / 550.02 g.**

Print each plate once for laboratory dry assembly without electronics. Use `print/*.gcode.3mf`; change machine/material through `projects/*.3mf` and reslice.

| Plate | Color | Parts | Estimated time | PLA |
|---|---|---:|---:|---:|
| 01 | Blue | 5 | 14 h 01 min 54 s | 264.75 g |
| 02 | Blue | 15 | 6 h 20 min 38 s | 96.42 g |
| 03 | Blue | 5 | 7 h 15 min 55 s | 127.39 g |
| 04 | Orange | 37 | 4 h 08 min 40 s | 54.19 g |
| 05 | Orange | 14 | 0 h 51 min 36 s | 7.27 g |

The rear cover B-2 is removed; the rear upper area is open. The one-piece base and front cover B-1 retain their geometry. Its upper side paddles remain exposed: press inward about 1.2 mm, raise the cover 20 mm and withdraw. Never bond the cover to the base or to the NFC frames.

Each display now has eight leaves and two eight-hole disks, with 45° hinge spacing. Three displays require 24 leaves total, reduced from 72. Twenty-four leaves formerly meant 24 states per display: opposite faces of adjacent leaves form the two halves of a state. Eight leaves provide six intended states and two reserved positions. Faces remain blank for later labels; the final six artwork labels are not assigned here.

Blue plates contain every blue Fusion print part. Orange plates combine the orange Fusion parts, all 24 flip leaves and six NFC card halves. Each plate uses one PLA color; change filament between batches. Do not print both the project and sliced file: they describe the same plate. The filenames include Team17, revision, plate number, color and QTY1.

F-1/F-2/F-3 have 3.5 mm end tenons engaging D/E through mortises. Tenons are 3x5 mm, holes 3.3x5.3 mm, clearance 0.15 mm per face with tapered leads. Assemble outside the base: F into D, fit shaft/leaves, slide E onto shaft and opposite tenon, then fit G. Install the complete frame and secure its feet by the existing method. The six F joints need no adhesive; frame spacing captures the slip-fit joints. Update all nine D/E/F pieces together. Do not force F between fixed side plates.

The 20/24/60-tooth gear train and shaft interfaces are unchanged. A state now advances the drum 45° and motor output 135°. At a nominal 4096 half-steps/motor turn, this is 1536 half-steps/state before calibration. Firmware is not modified; homing phase, leaf release, loaded motion and state accuracy require later calibration. CAD display poses do not simulate gravity or guarantee flip dynamics.

NFC: seat RC522 on the L bottom shelf. Insert H’s two Ø2.4 mm pins through the two header-end holes into L’s Ø3 mm receiving bores. Fasten each H/L pair to the base with four M2.5x8 screws. The PCB has no adhesive or antenna-face screw heads. Cover fences only locate the assembly. Nominal used-hole spacing is 34 mm; the actual reader lot remains unmeasured. Keep the right-angle header and cable-bend spaces clear.

PCB hardware: Main 4 M3x8; Voice 4 M2.5x8; four button boards 2 M2.5x8 each; three drivers 4 M2.5x8 each; NFC frame feet 12 M2.5x8; MIC clamp 2 M2.5x8. Each Hall frame uses 2 M2x8 and 2 M2x10. Total 54 screws. Plain pilots are Ø2.50/2.05/1.60 mm for owner tapping to M3/M2.5/M2. Tap and clean before installing boards. Main lowers 0.9 mm right of its final position, then slides left into the recessed USB aperture. C stays removable. During dry assembly, do not tighten screws against absent PCBs.

NFC cards remain 32x58x3.28 mm, with two 0.64 mm skins and a 2 mm internal cavity. Place the tag centrally between the small opposing pads and bond only the shell perimeter. Both halves print with outside faces on the bed and recesses upward. The reader-facing guide remains open.

Use X1 Carbon, 0.4 mm nozzle, Generic PLA, textured PEI, normal 100% speed. Layers 0.16 mm, first layer 0.20 mm; four walls, 25% gyroid, five top/bottom layers, 220/55 °C and 12 mm³/s flow cap. Travel 180 mm/s and 2500 mm/s²; first-layer travel acceleration 500. Outer/inner/infill 110/140/140 mm/s, first-layer wall/infill 15/20, small perimeters 20, bridge 25. The A16 uniform-speed profile is retained.

Packing uses 600 trials per color. With the chosen rectangular envelopes, brims and support margins, blue needs at least three plates and orange at least two by area; five was achieved. This is not a global optimum over all orientations or nesting methods. Non-leaf parts retain 3 mm brims. Review and remove the visible supports without damaging pins. Printed fit, bed adhesion, fatigue, RF/audio and powered operation remain unverified. No print job was sent.

[Assembly IDs](ASSEMBLY_IDS.md) · [Part list](PARTS.csv)
