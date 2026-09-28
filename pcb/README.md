# PCB design sources

[中文](../docs/zh/pcb.md) · [Open project](agentslot_g431.kicad_pro) · [Interface contract](../docs/interfaces.md)

Open the project in KiCad 10.0.6. The schematic is one A2 sheet divided into six functional regions. The R1 board is a 50 × 100 mm, four-layer partial layout. Standard symbol/footprint/model libraries and the adjacent project-local `AgentDock.pretty` library are required. `fp-lib-table` uses `${KIPRJMOD}`; no user home path is needed.

The source basename is intentionally retained. R1 has 37 footprints (33 imported and four board-only holes). Generic logical connectors J3–J8 remain excluded pending physical selection. J2 is a USB4085 candidate/DNP; its local footprint removes off-board silk without altering pads. The USB body extends about 2.51 mm beyond the substrate.

Use [current evidence](../validation/README.md), [design constraints](../docs/design-review.md) and [status](../STATUS.md). Refill zones in KiCad after real copper changes, then save and run native verification. Coordinate concurrent file edits through Issues. This directory contains no fabrication release package.
