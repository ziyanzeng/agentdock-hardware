# PCB design sources

[中文](../docs/zh/pcb.md) · [Mainboard project](agentslot_g431.kicad_pro) · [Hall probe project](hall_probe.kicad_pro) · [Interface contract](../docs/interfaces.md)

Open with KiCad 10.0.6 and its standard symbol, footprint and 3D libraries. The main schematic is one A2 sheet with seven functional regions. The mainboard is a 50×100mm four-layer review design with 78 footprints: 74 schematic footprints and four board-only holes. J3–J5 connect external motor drivers; J6–J8 connect external NFC readers; J9–J11 connect remote Hall heads. No logical connector is excluded from PCB placement.

J2 uses the unmodified `Connector_USB:USB_C_Receptacle_GCT_USB4085` from CAD-assignment. USB4085-GF-A is selected, not DNP; its body extends about 2.51mm beyond the substrate. No custom USB footprint library is used. The project-local `AgentDock.kicad_sym` and `sym-lib-table` only supply the exact Hall symbol.

`hall_probe` is a separate 12×18mm two-layer candidate, copied three times in the assembly. It contains the purchased DRV5023AJELPGMQ1, 100nF bypass and a three-pin candidate header. Mainboard pull-ups and series/filter components stay on the mainboard. Pin order, magnetic orientation and assembly limits are in the [implementation record](../docs/sensor-implementation.md).

For compact short-wire groups and standard ground symbols, open the independent [Hall probe readability view](../proposals/hall-probe-readability/review/README.md). It preserves the original connections and does not replace the PCB's source schematic.

Use [current checks](../validation/README.md), [design progress](../docs/design-review.md) and [width policy](../docs/routing-widths.md). Refill zones after copper changes, save and run `python3 tools/hw.py verify --record`. Close/reload GUI buffers around external edits. Two user-approved standard USB silk-edge exclusions remain individually documented; other findings must remain visible. Power selection and physical validation are incomplete. No fabrication release package is present.
