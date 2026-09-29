# Option B — LDL1117S33R LDO

[Comparison](../README.md) · [中文](README.zh-CN.md) · [BOM](BOM.md) · [Relayout](../relayout.md) · [Calculations](../engineering.md) · [Procurement](../procurement.md)

For an A2 schematic with compact local groups, short connections and MCU pin labels, open the independent [readability improvement view](review/readability_improvement/README.md) or its [PDF](review/readability_improvement/agentslot_g431_readability_improvement.pdf). The original schematic and PCB remain the design authority.

**Review model; not fabrication approved.** Independent baseline `64f5387`; current work on `modeling/two-power-options-leaded-protection-relayout`. The root board is unchanged.

Open [project](pcb/agentslot_g431.kicad_pro), [single-sheet schematic](pcb/agentslot_g431.kicad_sch), [PCB](pcb/agentslot_g431.kicad_pcb), [schematic plot](review/relayout/agentslot_g431.svg) or [front copper plot](review/relayout/pcb-front.svg).

- 39 added physical parts, 117 total; each added part has an exact MPN and DigiKey listing.
- 60 × 100 mm, four layers; four corner mounting holes, centered MCU/USB, motor harness headers at the right edge.
- Original functional R/C groups and baseline pad meanings retained, except previously documented U1 pin 51 VBUS detection.
- Current [ERC](review/relayout/erc.json), [DRC/parity](review/relayout/drc.json) and [bound snapshot](../verification.json) are authoritative. Earlier review files outside `relayout/` are historical.
- [Width audit](pcb/routing-policy.json) and [placement](placement.json) describe the final native design, not an idealized planning rectangle.

Conditional low-load comparison: initially ≤0.2 A sustained. It is not thermally equivalent to the 0.6 A buck option; measure worst-case temperature.

![Current native KiCad top render](review/relayout/pcb-render.png)

See [remaining gates](../relayout.md#remaining-gates). No production files or purchases are implied by native checks.
