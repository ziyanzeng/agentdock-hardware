# Option A — TPS62160DGKT buck

[Comparison](../README.md) · [中文](README.zh-CN.md) · [BOM](BOM.md) · [Relayout](../relayout.md) · [Calculations](../engineering.md) · [Procurement](../procurement.md)

**Review model; not fabrication approved.** Independent baseline `64f5387`; current work on `modeling/two-power-options-leaded-protection-relayout`. The root board is unchanged.

Open [project](pcb/agentslot_g431.kicad_pro), [single-sheet schematic](pcb/agentslot_g431.kicad_sch), [PCB](pcb/agentslot_g431.kicad_pcb), [schematic plot](review/relayout/agentslot_g431.svg) or [front copper plot](review/relayout/pcb-front.svg).

- 44 added physical parts, 122 total; each added part has an exact MPN and DigiKey listing.
- 60 × 100 mm, four layers; four corner mounting holes, centered MCU/USB, motor harness headers at the right edge.
- Original functional R/C groups and baseline pad meanings retained, except previously documented U1 pin 51 VBUS detection.
- Current [ERC](review/relayout/erc.json), [DRC/parity](review/relayout/drc.json) and [bound snapshot](../verification.json) are authoritative. Earlier review files outside `relayout/` are historical.
- [Width audit](pcb/routing-policy.json) and [placement](placement.json) describe the final native design, not an idealized planning rectangle.

Preferred 0.6 A planning option; independently review the hot loop, feedback return and effective capacitance. L1 has no validated manufacturer 3D body; inspect its 2D courtyard and datasheet.

![Current native KiCad top render](review/relayout/pcb-render.png)

See [remaining gates](../relayout.md#remaining-gates). No production files or purchases are implied by native checks.
