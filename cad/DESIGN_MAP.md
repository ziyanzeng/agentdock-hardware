# Current design map

[中文](DESIGN_MAP.zh-CN.md) · [A14 assembly](assemblies/R31-simple/README.md) · [History](DESIGN_HISTORY.md)

Current: **R31 A14**. The owner requests whole-device dry assembly, with no additional prototype samples.

| Area | Current decision | Remaining qualification |
|---|---|---|
| Body | 246 × 158 mm; one-piece base, two side-latched removable covers, cover Z61, frame top Z115 | Print warpage, clip retention and physical fit |
| Controls | Four unchanged R31 PCBs; bottom Z50.4, released tip Z66.195 | Keycaps later; loaded switch operation |
| NFC | Middle reads from front, outer readers from rear; open antenna-side guides; centered two-shell cards with 0.64 mm skins | Actual tag size and RF performance |
| Wiring | Right-angle RC522 headers, mating plugs and 8 mm bends included; developed main/MIC FFC routes | Actual connector and cable dimensions, engagement and continuity |
| Flip assembly | 52 × 20.4 mm leaves with preserved hinges, 74 mm shafts, scaled tooth fields with actual bores retained | Dynamic timing, mesh, fit, torque and wear |
| Support | Straight columns, beams and plates, integral locators; PCB screws and cover snaps | Strength and alignment |
| Electrical | R31 PCB/LED/latched-button upgrade unchanged; FFC positions on boards and pin meaning unchanged | Physical assembly, current and powered tests |
| Printing | 128 parts / 41 engraved major pieces / five X1C plates, Generic PLA, 0.4 mm nozzle | Owner prints and reports dry assembly |
| Storage | A14 local native and private Fusion; registry records actual sync state | Digital records do not imply manufacturing acceptance |

[Five-plate instructions and IDs](assemblies/R31-simple/manufacturing/A14-S02-speed/README.md). The existing [FFC selection](../releases/r31-controls-2026-10-29/FFC_SELECTION.md) remains unpurchased. Older assembly coordinates and print selections are historical, including A11. Start any later revision from the registry-selected A14 native.


A14 restores left/right quick-release clips on both covers, with no cover-to-base glue. USB uses a recessed close-fitting aperture. Main, Voice and all four button PCBs use printed edge stops and top screws into owner-tapped seats. The body remains 246x158 mm, with a 57 mm one-piece base, cover top Z61 and display frame top Z115.

Use 4 M3x8 screws for Main, 4 M2.5x8 for Voice and 2 M2.5x8 for each button PCB: 16 screws total. M3 pilots are Ø2.50 mm and M2.5 pilots Ø2.05 mm, through the printed seat. No threads or underside nuts are modeled. Clean/tap before electronics installation. Lower Main 0.9 mm to the right, slide left into the Type-C aperture, then fasten from above. C-1 remains unglued and removable.

S02 changes slice speeds on all five plates; native CAD remains A14. Total estimated time is 26 h 07 min, saving 11 h 29 min 30 s. Layer height, wall count, infill and placement are unchanged; physical finish remains unverified.
