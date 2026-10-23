# PCB design sources — v0.1.0

[中文](../docs/zh/pcb.md) · [Main project](agentslot_g431.kicad_pro) · [Release](../releases/v0.1.0/README.md) · [Interfaces](../docs/interfaces.md)

The canonical mainboard is the selected **LDO design, 60 × 100 mm, four layers, 117 footprints**: 113 schematic footprints (including six test pads) and four board-only mounting holes. Future mainboard changes belong here. The previous partial R1 is recoverable from tag `r1-pre-power-tbd-20260928`; A/B studies under `proposals/` retain their historical context.

| Open in KiCad 10.0.6 | Purpose |
|---|---|
| [Main project](agentslot_g431.kicad_pro) | PCB-linked source schematic and board |
| [Compact schematic project](agentslot_g431_readability_improvement.kicad_pro) | Separate review copy with short local groups, labels and ground symbols |
| [Hall probe project](hall_probe.kicad_pro) | 12 × 18 mm, two layers; three physical copies |
| [Compact Hall view](../archive/proposals/hall-probe-readability/review/README.md) | Separate readable probe schematic and PDF |

Install standard KiCad symbol, footprint and 3D libraries. J2 uses the unchanged CAD-assignment `Connector_USB:USB_C_Receptacle_GCT_USB4085` footprint, selected USB4085-GF-A, not DNP. No custom USB footprint is needed. Project-local AgentDock and PowerProposal libraries provide Hall/power parts; their historical library names are retained for stable resolution.

J3–J5 lead to external motor driver boards, J6–J8 to external readers, and J9–J11 to Hall probes. A probe contains DRV5023AJELPGMQ1, 100 nF bypass and its three-pin header; pull-ups, series resistors, optional C12–C14 filters and protection remain on the mainboard. Exact harness procurement and mechanical orientation still need validation.

Save/close stale GUI buffers before external edits. Refill zones after copper changes, save, run `python3 tools/hw.py verify --record`, then `docs` and `check`. The two accepted USB silk-edge warnings remain active and visible. No manufacturing package or physical acceptance is implied by v0.1.0.
