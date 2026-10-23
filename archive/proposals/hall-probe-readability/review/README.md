# Hall probe schematic — readability improvement

[中文](README.zh-CN.md) · [Editable schematic](../hall_probe_readability_improvement.kicad_sch) · [Review project](../hall_probe_readability_improvement.kicad_pro) · [PDF](hall_probe_readability_improvement.pdf) · [Preview](preview.png) · [Verification](verification.json)

**P1-view-1, 2026-09-29.** A separate A4 review copy of the [original Hall probe schematic](../../../../pcb/hall_probe.kicad_sch). The original project and PCB remain unchanged and authoritative.

The single probe module contains two compact groups: the mainboard harness / external supply declarations, and the Hall sensor / local bypass. U1 and C1 share short direct supply and ground rails. Labels connect the groups without long loops. All ground annotations use standard `power:GND` symbols, including the sideways symbol at J1.2.

| Part | Reading guide |
|---|---|
| J1 | 1 = 3.3 V, 2 = GND, 3 = OUT; connect to mainboard J9, J10 or J11 |
| U1 | Existing DRV5023AJELPGMQ1: 1 = VCC, 2 = GND, 3 = OUT |
| C1 | Existing 100 nF bypass; mount beside U1 supply pins |
| PWR_FLAG | Existing ERC declarations for externally supplied rails; not physical parts or local regulators |

This design is reused for three identical heads. Mainboard pull-ups, series resistors, optional 1 nF filters and ESD remain on the mainboard. The sensor stays fixed near the mechanism; the magnet moves. The original marked-face / magnet orientation and the mechanical, connector and cable-test constraints still apply; see [remote sensor plan](../../../../docs/remote-sensors.md).

Native KiCad netlists retain the same **three networks and every component-pin connection**. Standard ground symbols rename local `/GND` to global `GND` in this copy; the other two names are unchanged. All three physical components, the five original symbol instances, values, footprints and UUIDs are preserved. Three ground symbols are added. Source and copy both report **0 ERC errors / 0 warnings**, with no ERC setting changes. The PDF and native KiCad view were visually checked; evidence is in [verification.json](verification.json).

Use this copy for review; **do not update the existing PCB from this separate review project**. Electrical changes belong in the authoritative original files. This presentation check does not qualify the candidate probe for fabrication.
