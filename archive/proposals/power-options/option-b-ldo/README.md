# Option B — LDL1117S33R LDO

> Option B LDO was selected for v0.1.0 and copied into canonical `pcb/`. This directory preserves the comparison/review history; future mainboard edits use the root project. See [selected release](../../../../releases/v0.1.0/README.md).

[Comparison](../README.md) · [中文](README.zh-CN.md) · [BOM](BOM.md) · [Relayout](../relayout.md) · [Calculations](../engineering.md) · [Procurement](../procurement.md)

For an A2 schematic with compact local groups, short connections and MCU pin labels, open the independent [readability improvement view](review/readability_improvement/README.md) or its [PDF](review/usb-layout-improvement/agentslot_g431_readability_improvement.pdf). The original schematic and PCB remain the design authority.

[USB layout correction (2026-09-29)](review/usb-layout-improvement/README.md): main-path skew is now **0.041 mm**, without serpentine routing. DRC: 0 errors / 0 unconnected / 0 parity findings. CC retains internal Rd. See the [NFC reset decision and pre-fabrication checks](review/usb-layout-improvement/nfc-reset-decision.md) for the active GPIO sequence and calculated margins.

**Review model; not fabrication approved.** Independent baseline `64f5387`; current work on `modeling/two-power-options-leaded-protection-relayout`. The root board is unchanged.

Open [project](pcb/agentslot_g431.kicad_pro), [single-sheet schematic](pcb/agentslot_g431.kicad_sch), [PCB](pcb/agentslot_g431.kicad_pcb), [current annotated review schematic](review/usb-layout-improvement/agentslot_g431_readability_improvement.svg) or [USB copper detail](review/usb-layout-improvement/usb-routing-layers.png).

- 39 added physical parts, 117 total; each added part has an exact MPN and DigiKey listing.
- 60 × 100 mm, four layers; four corner mounting holes, centered MCU/USB, motor harness headers at the right edge.
- Original functional R/C groups and baseline pad meanings retained, except previously documented U1 pin 51 VBUS detection.
- Current [ERC](review/usb-layout-improvement/erc-source.json), [DRC/parity](review/usb-layout-improvement/drc.json) and [bound snapshot](review/usb-layout-improvement/verification.json) cover this revision. Earlier `relayout/` reports/renders and `../verification.json` remain historical snapshots.
- [Width audit](pcb/routing-policy.json) and [placement](placement.json) describe the final native design, not an idealized planning rectangle.

Conditional low-load comparison: initially ≤0.2 A sustained. It is not thermally equivalent to the 0.6 A buck option; measure worst-case temperature.

Historical overall placement render; U9/C29 and USB copper have since moved as documented above.

![Earlier native KiCad top render](review/relayout/pcb-render.png)

See [remaining gates](../relayout.md#remaining-gates). No production files or purchases are implied by native checks.
