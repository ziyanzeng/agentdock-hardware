# PCB design sources

[中文](../docs/zh/pcb.md) · [Open project](agentslot_g431.kicad_pro) · [Interface contract](../docs/interfaces.md)

Open the project in KiCad 10.0.6. The schematic is one A2 sheet divided into six functional regions. The R1 board is a 50 × 100 mm, four-layer partial layout. Standard KiCad symbol/footprint/model libraries are required. J2 uses `Connector_USB:USB_C_Receptacle_GCT_USB4085`, exactly the library footprint used by CAD-assignment; no custom USB library is required.

The source basename is intentionally retained. R1 has 44 footprints (40 from the schematic and four board-only holes), including six bare test pads. J3–J5 are six-pin external motor-module headers; only J6–J8 remain excluded pending selection. J2 is selected USB4085-GF-A, not DNP; the standard footprint is retained without geometry edits. The USB body extends about 2.51 mm beyond the substrate.

Use [current evidence](../validation/README.md), [design constraints](../docs/design-review.md) and [status](../STATUS.md). Refill zones in KiCad after real copper changes, then save and run native verification. Coordinate concurrent file edits through Issues. This directory contains no fabrication release package.

[Track widths and test points](../docs/routing-widths.md) define actual copper and narrow pad escapes. The former `AgentDock.pretty` and `fp-lib-table` were removed. Two standard USB outline-silk segments cross the board edge and are individually excluded with user-approved comments; all copper checks, unconnected items and schematic parity pass. The upstream library copy under components is reference material.
