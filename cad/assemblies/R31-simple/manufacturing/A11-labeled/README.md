# Team 17 · R31 A11 complete-device printing and dry assembly

[中文](README.zh-CN.md)

[Assembly ID key](ASSEMBLY_IDS.md): letters identify part families; slot components use suffixes 1/2/3.

Print **each of the 9 plates once** for **133 pieces**, including **46 major parts with 0.4 mm recessed alphanumeric IDs**. Estimated total **62 h 39 min 50 s, 1021.76 g**; have at least 1.1 kg Generic PLA. This labeled set replaces the A10 print package; do not print both.

Open the individual `.3mf` files in `projects/` in Bambu Studio: orientations, placement and faster settings are embedded. `print/` contains the corresponding sliced `.gcode.3mf` for the matching laboratory machine; `stl/` provides individual parts, and `parts.csv` maps Bambu object IDs to Fusion components. Projects and print files are two formats of the same set, not two sets to print. Keep 100% scale, existing positions and by-layer printing; do not auto-arrange or change to by-object printing.

Profile: **X1 Carbon, 0.4 mm nozzle, Generic PLA, Textured PEI plate**; nozzle 220°C, bed 55°C, 0.16 mm layers/0.20 mm first layer, four walls, 25% infill, five top and bottom layers. Use Normal 100% printer speed. Broad thin leaves lie flat without brims; other objects have 3 mm outer brims. Automatic support is enabled as a check, but all nine final slices contain zero support paths. Let the plate cool before removal; lift thin leaves gently without twisting their hinges. If the laboratory uses another plate/nozzle, select that actual configuration in the project and reslice.

Travel changes 300→400 mm/s, inner walls/internal solid infill 60→100, sparse infill 80→120; default acceleration 2000→4000, inner walls 3000, travel 5000→7000 mm/s². Preserve outer walls 40, top 35, first layer 20/infill30, bridges25 mm/s, outer acceleration1000; cooling/overhang slowdown and the **8 mm³/s** filament flow limit remain. Actual extrusion speeds are flow/cooling limited. Do not add Sport/Ludicrous multipliers. These choices protect surfaces and fits; physical print quality remains to be observed in the laboratory.

Packing reserves the front calibration strip, cutter exclusion and brim/object gaps. Four hundred deterministic trials produced nine plates. Under these orientations and rectangular clearances, required area is 472,531 mm² versus 468,288 mm² on eight beds, so nine reaches the lower bound for this policy; this is not a claim of global optimality under arbitrary shape nesting.

| Plate (once each) | Contents | Parts | Estimated time | PLA | Project |
|---|---|---:|---:|---:|---|
| 01 | Right integral base, control/top beams and guide 1 | 9 | 16 h 13 min 47 s | 290.07 g | [Team17_R31-A11_Plate01_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate01_QTY1_X1C_PLA_04.3mf) |
| 02 | Left integral base, guide 3 and 4 leaves | 7 | 13 h 51 min 06 s | 250.90 g | [Team17_R31-A11_Plate02_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate02_QTY1_X1C_PLA_04.3mf) |
| 03 | Frame plates, large/motor gears and control beam | 16 | 7 h 45 min 18 s | 121.39 g | [Team17_R31-A11_Plate03_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate03_QTY1_X1C_PLA_04.3mf) |
| 04 | All 3 NFC cards, guide 2, 15 leaves and small parts | 22 | 3 h 48 min 36 s | 49.95 g | [Team17_R31-A11_Plate04_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate04_QTY1_X1C_PLA_04.3mf) |
| 05 | Bottom beam, NFC fronts, drums, idlers and 13 leaves | 25 | 4 h 13 min 04 s | 56.92 g | [Team17_R31-A11_Plate05_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate05_QTY1_X1C_PLA_04.3mf) |
| 06 | Bottom beam, drums, driver pad and 16 leaves | 21 | 3 h 17 min 54 s | 41.72 g | [Team17_R31-A11_Plate06_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate06_QTY1_X1C_PLA_04.3mf) |
| 07 | Bottom beam, NFC front and 18 leaves | 20 | 3 h 04 min 07 s | 38.18 g | [Team17_R31-A11_Plate07_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate07_QTY1_X1C_PLA_04.3mf) |
| 08 | Front-right/rear-left covers, reader frame and 2 leaves | 6 | 5 h 07 min 53 s | 84.45 g | [Team17_R31-A11_Plate08_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate08_QTY1_X1C_PLA_04.3mf) |
| 09 | Front-left/rear-right covers, reader frames and 3 leaves | 7 | 5 h 18 min 05 s | 88.18 g | [Team17_R31-A11_Plate09_QTY1_X1C_PLA_04](projects/Team17_R31-A11_Plate09_QTY1_X1C_PLA_04.3mf) |

Print 01/02 first for the base, then 03 for frame/gears and 04 for NFC cards/guide; schedule the remaining plates around laboratory availability. One X1C requires nine runs; identical machines can run plates concurrently.

Dry assembly sequence:

1. Put both integral base halves on a flat surface and engage the short locators; dry-fit and inspect the seam/warpage before bonding.
2. Use component IDs to position the control beams, flip plates/columns and bottom beams. Omit PCBs, electronics and harnesses; fit covers last.
3. Fit NFC guides and trial-insert all three cards before bonding the front retainers. Face the circular pockets toward the reader; stickers are unnecessary for this assembly.
4. With actual shafts and bearings, install drums, gears, 72 leaves and top beams, then turn by hand. Without shafts/bearings, only static placement is possible; printed parts do not replace that hardware. Keep glue out of bearing rotating races, leaf hinges and moving clearances.
5. Fit the four flat covers last and inspect seating, card removal and overall structure. Keep the assembly removable initially; record part IDs, photos and gap measurements for issues. Keycaps remain deferred and are not part of these 133 pieces.

All three A11 cards are 32×60×3 mm with Ø26×2 mm recesses and 1 mm floors, printed pocket-up. Card envelopes, four-button level, integral base halves and PCB/FFC interfaces are preserved. A11 is saved locally and in private Fusion and was reopened for comparison.

P07 samples are withdrawn at the owner’s request; full-device dry assembly replaces that step. No remote print job was sent. Time/material/support figures are slicer results, not physical assembly or full-device functional acceptance.

![A11 assembly](guide-images/assembly-iso.png)

![2 mm NFC pocket](guide-images/nfc-pocket.png)

![Plate 01](guide-images/Plate01.png)

![Plate 02](guide-images/Plate02.png)

![Plate 03](guide-images/Plate03.png)

![Plate 04](guide-images/Plate04.png)

![Plate 05](guide-images/Plate05.png)

![Plate 06](guide-images/Plate06.png)

![Plate 07](guide-images/Plate07.png)

![Plate 08](guide-images/Plate08.png)

![Plate 09](guide-images/Plate09.png)
