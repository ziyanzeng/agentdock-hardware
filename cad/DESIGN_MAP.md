# Current design map

[中文](DESIGN_MAP.zh-CN.md) · [A12 assembly](assemblies/R31-simple/README.md) · [History](DESIGN_HISTORY.md)

Current: **R31 A12**. The owner requests whole-device dry assembly, with no additional prototype samples.

| Area | Current decision | Remaining qualification |
|---|---|---|
| Body | 246 × 124 mm; one-piece base, two flat covers, cover Z61, frame top Z115 | Print warpage, glue and physical fit |
| Controls | Four unchanged R31 PCBs; bottom Z50.4, released tip Z66.195 | Keycaps later; loaded switch operation |
| NFC | Middle reads from front, outer readers from rear; open antenna-side guides; centered two-shell cards with 0.64 mm skins | Actual tag size and RF performance |
| Wiring | Right-angle RC522 headers, mating plugs and 8 mm bends included; developed main/MIC FFC routes | Actual connector and cable dimensions, engagement and continuity |
| Flip assembly | 52 × 20.4 mm leaves with preserved hinges, 74 mm shafts, scaled tooth fields with actual bores retained | Dynamic timing, mesh, fit, torque and wear |
| Support | Straight columns, beams and plates, integral locators, adhesive | Strength and alignment |
| Electrical | R31 PCB/LED/latched-button upgrade unchanged; FFC positions on boards and pin meaning unchanged | Physical assembly, current and powered tests |
| Printing | 128 parts / 41 engraved major pieces / five X1C plates, Generic PLA, 0.4 mm nozzle | Owner prints and reports dry assembly |
| Storage | A12 local native and private Fusion; registry records actual sync state | Digital records do not imply manufacturing acceptance |

[Five-plate instructions and IDs](assemblies/R31-simple/manufacturing/A12-compact/README.md). The existing [FFC selection](../releases/r31-controls-2026-10-29/FFC_SELECTION.md) remains unpurchased. Older assembly coordinates and print selections are historical, including A11. Start any later revision from the registry-selected A12 native.
