# Option B — LDL1117S33R

[Comparison](../README.md) · [中文](README.zh-CN.md) · [BOM](BOM.md) · [60 mm changes](../routing-60mm.md) · [Calculations](../engineering.md) · [Procurement](../procurement.md)

**Routing complete; TA review required before fabrication.** Independently based on frozen commit `64f5387`. The root `pcb/` remains unchanged; the earlier 50 mm proposal is in commit `f738acc`.

Open [project](pcb/agentslot_g431.kicad_pro), [single-sheet schematic](pcb/agentslot_g431.kicad_sch), [PCB](pcb/agentslot_g431.kicad_pcb), [schematic SVG](review/agentslot_g431.svg) or [current copper/silk plot](review/pcb-60mm-front.svg).

Low-load alternative: initially ≤0.2 A continuous, subject to thermal testing. 0.6 A dissipates 1.02–1.32 W and is not qualified; the SOT-223 tab is 3.3 V output.

## Implementation checklist

- [x] Seven proposed function blocks in the schematic; 35 added physical parts.
- [x] PA15/pin 51 used for protected-VBUS presence; all other baseline pad meanings retained.
- [x] 60 × 100 mm, four layers; original 78 footprint positions retained.
- [x] All intended nets routed; native unconnected count **0**.
- [x] ERC **0**; parity **0**; DRC errors **0**; only **2 previously approved USB silk/edge warnings**.
- [x] Ground fill remains one connected polygon after two local low-speed signal bridges.
- [ ] TA review of the 5.718 mm BOOT0 and 5.201 mm VBUS-detect In1 crossings, power/USB returns and package escapes.
- [ ] Procurement, custom land/paste review, physical/thermal/source qualification and 60 mm mechanical acceptance.
- [ ] Complete native GUI review; computer-use attempts timed out this revision.

Reports: [ERC](review/erc.json), [DRC](review/drc.json), [snapshot hashes](../verification.json), [width policy](pcb/routing-policy.json), [placement](placement.json). Individual routing/import/removal records are in `review/`; failed candidates are not accepted electrical evidence. No new DRC exclusions hide added circuits.

## Current visual evidence

The following is a **KiCad CLI render of the 60 mm native board**, inspected for placement and silk readability. It is not a screenshot of a successful GUI session. Earlier `pcb-gui.png` / `pcb-3d-gui.png` images show the historical 50 mm state and are not current validation. U5 lacks a validated body model; absence does not establish clearance.

![Current 60 mm KiCad render](review/pcb-60mm-render.png)

See the [shared acceptance gates](../routing-60mm.md#what-routing-completion-does-not-establish) before promoting this proposal or generating production files.
