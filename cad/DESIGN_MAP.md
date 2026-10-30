# Current design map

[中文](DESIGN_MAP.zh-CN.md) · [History](DESIGN_HISTORY.md) · [CAD management](README.md)

Current: **R31 A11** complete-device digital review candidate. [Native model and detailed evidence](assemblies/R31-simple/README.md). PCB upgrade and packaging preceded CAD simplification; the owner has replaced P07 samples with full-device dry assembly. The selected set has 133 parts on nine X1C plates. Older MRS/MDD documents and R30/P05 geometry are historical inputs, not current manufacturing drawings.

| Area | Current decision | Remaining qualification |
|---|---|---|
| Electronics | R31 Voice A and four 30 × 30 mm commercial-button panels; mainboard/MIC-A unchanged | Assembly, actual harnesses, firmware and powered tests |
| FFCs | Connectors unchanged; GCT 30-way 152 mm and 10-way 127 mm opposite-face cables selected, one each; route samples checked | Neither ordered; actual engagement, bends, retention, continuity and signals |
| Shell | 361.6 × 181.6 mm; two integral floor/wall/post halves with short locators and bonded middle seam; four flat covers; Z68–72 cover | Strength, glue choice, warpage and physical fits |
| Three slot controls | X60/180/300, Y42; PCB bottom Z61.4, top nominally 9 mm below cover; body top 0.505 mm below, released tip 5.195 mm above | Later keycaps must hide PCB/base while clearing full stroke and keeping LEDs visible |
| Master control | X229, Y42; PCB bottom Z61.4, level with all three slot controls; raised land removed | Later cap and user interaction |
| Support | Floor columns, horizontal beams, flat vertical plates; locating pins and glue | Bond strength, tall-plate stiffness and alignment |
| Flip display | 72 leaves and existing drum, 20/24/60 teeth, shafts, bearings and motor axes retained; drum clamp hubs removed; original release tongue retained | Coupled motion, timing, gear mesh, torque and endurance |
| Hall/index | Original sensor/magnet positions; flat backing/shelf and simple D-bore magnet hub | Actual field/threshold, glue retention and calibration |
| NFC | Straight guide plates, bottom stop; card 32 × 60 × 3 mm at Z26–86, lifts vertically; Ø26 × 2 mm reader-facing tag recess, 1 mm floor; no installed sticker needed now | Actual tag/reader RF, card fit and retention |
| Reader/driver | Flat reader backing and driver pads | Real board outline, antenna and adhesive compatibility |
| Microphone | Front-wall MIC-A and Ø2.5 port X241.8/Z21.5 retained; support opens left | Seals, acoustics and physical FFC routing |
| LEDs | Three Slot single LEDs plus Master dual LEDs: ROHM SMLMN2WB1CW1 0805, MOSFET drive, 3.3 kΩ | Actual brightness; conservative increment <10 mA fits extension allocation, old whole-device estimate remains unresolved |
| Current checks | Static changed-part interference, 15 rotary reserves, 3 card/4 cover sweeps, FFC/MIC reserves and 4 panel/harness envelopes pass | Checks are nominal and scoped; supplier internal overlaps and intentional release contact are excluded |
| Assembly IDs | 46 recessed IDs such as A-1; slot suffixes 1/2/3; 133 parts / 9 plates | Laboratory readability and assembly feedback |
| Storage | Named local A11 and private Fusion v1, reopened geometry summaries and mesh matched | No manufacturing acceptance implied |

[PCB handoff](../releases/r31-controls-2026-10-29/README.md) contains native projects, fabrication files, BOM variants, harness mapping and actual KiCad visual/check evidence. [A06 interface evidence](assemblies/R31-simple/evidence/A06/), [A07 gears](assemblies/R31-simple/evidence/A07/) and [A08 base](assemblies/R31-simple/evidence/A08/) contains native model identity, preserved construction/check sources, dimensions and actual Fusion views including button section.

P05/P06/P07 and older print packages are withdrawn from current selection. Use the [A11 full print plan](assemblies/R31-simple/manufacturing/A11-labeled/README.md). Keycaps remain deferred; no printer job was sent. Subsequent design work must use a separately named copy of A11 and preserve the digital/physical evidence boundary.

A09 lowers the complete recording/Master panel 6 mm and removes the raised beam land. All four PCB bottoms are Z61.4 and released switch tips Z77.195, projecting 5.195 mm above the cover. PCB sources, FFC connectors and integral base halves remain unchanged.
