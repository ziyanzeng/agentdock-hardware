# Team 17 · R31-A16 · Five-plate full assembly

[中文](README.zh-CN.md)

Print each plate once: **125 pieces / 5 plates**, estimated **35 h 54 min 54 s / 588.32 g**. A16 replaces the A14-S02 full-print set and retains the 246x158x57 mm integral base and recessed USB opening. The front cover’s upper-slot outer rails are removed. Its two upper spring paddles expose 12x3.6 mm pressure faces at the sides and remain flush with the cover top. Lower catches, base and rear cover remain unchanged from A15. Intended for laboratory dry assembly without electronics.

| Plate | Parts | Estimated time | PLA |
|---|---:|---:|---:|
| 01 | 9 | 14 h 20 min 08 s | 268.97 g |
| 02 | 19 | 8 h 02 min 50 s | 125.60 g |
| 03 | 41 | 4 h 43 min 14 s | 62.94 g |
| 04 | 5 | 5 h 45 min 01 s | 98.75 g |
| 05 | 51 | 3 h 03 min 41 s | 32.06 g |

Use `print/*.gcode.3mf` for the sliced set; open `projects/*.3mf` and reslice when changing machine/material. Both directories represent the same five plates. Use `stl/` for replacements and the [assembly key](ASSEMBLY_IDS.md).

Travel: 180 mm/s (was 400), acceleration 2500 mm/s² (was 7000); first-layer travel acceleration 500 (was 6000). Ordinary outer/inner/infill: 110/140/140 mm/s; solid infill 120 and top surfaces 80. First-layer wall/infill: 15/20; small perimeters 20 and bridges 25. Overhang slowdown and cooling remain. First-layer and detail speeds intentionally differ from ordinary infill.

X1 Carbon, 0.4 mm nozzle, Generic PLA, textured PEI, 0.16 mm layers / 0.20 mm first layer, 4 walls, 25% gyroid, 5 top/bottom layers, 220/55 °C, 12 mm³/s flow cap, normal 100% mode. Unknown PLA brand: these are slicer estimates and adhesion remains untested. Observation alone does not establish travel speed as the adhesion-failure cause. Clean the plate and run bed leveling. No print job was dispatched.

NFC: seat the RC522 bottom edge on L with the header orientation shown in the assembly. Pass H’s two Ø2.4 mm pins through the two header-end holes into L’s Ø3.0 mm receiving bores. No screw heads or adhesive at the antenna face. Fasten the two feet on each H/L with four M2.5x8 screws to the base, preventing separation. Cover underside fences only locate the guide; never bond the cover to H/L or the PCB. Remove cards, press the exposed upper paddles inward about 1.2 mm, raise the front cover about 20 mm and withdraw forward without unplugging readers. Reader service: unplug, undo four foot screws, lift the complete clamp, then separate H/L sideways.

The photo shows an asymmetric four-hole pattern. This model uses a nominal 60x40x1.6 mm PCB and reference hole pattern, with only the header-end pair (34 mm apart) used for retention. The owner’s actual lot is not dimensionally measured. Do not force the pins or glue the PCB; revise H/L if the actual pattern differs. Digital clearances do not validate physical fit or NFC performance.

Other PCBs: Main 4 M3x8; Voice 4 M2.5x8; four button boards 2 M2.5x8 each; three drivers 4 M2.5x8 each directly into base seats. Each Hall N/P pair uses 2 M2x8 clamp screws and 2 M2x10 screws into E. MIC uses 2 M2.5x8 to retain R. Hall/MIC boards without holes are held by screw-actuated edge frames: no PCB drilling or PCB adhesive. Totals: 4 M3x8, 38 M2.5x8, 6 M2x8, 6 M2x10. New head envelopes: M2.5 Ø4.5x2.5 mm; M2 Ø4x1.6 mm. Do not substitute larger heads.

Printed seats contain plain pilots: Ø2.50 for M3, Ø2.05 for M2.5, Ø1.60 for M2; tap and remove chips before installing electronics. Lower Main 0.9 mm to the right, slide left into the USB aperture, then fasten. C remains removable and unglued. Do not tighten screws into empty seats during dry assembly. Never glue cover to base.

Cards remain 32x58x3.28 mm with two 0.64 mm skins and a 2 mm internal cavity. Center the tag between opposing small pads and bond only the A/B perimeter. The side toward each reader remains open. Header, connector and wire-bend reservations retain their positions.

600 packing trials found five plates; global optimality is not proven. Non-leaf parts retain 3 mm brims; flat leaves have no brim. Remove the generated supports on exposed overhangs and inspect pins, receiving bores and screw seats before assembly; do not snap supports forcefully against pin roots.
