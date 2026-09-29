# Option B — LDL1117S33R

[Comparison](../README.md) · [中文](README.zh-CN.md) · [BOM](BOM.md) · [Calculations](../engineering.md) · [Procurement](../procurement.md)

**TA discussion draft; NOT FOR FABRICATION.** Independently based on frozen commit `64f5387`, not on the other option. Root `pcb/` is unchanged.

Open [project](pcb/agentslot_g431.kicad_pro), [single-sheet schematic](pcb/agentslot_g431.kicad_sch), [PCB](pcb/agentslot_g431.kicad_pcb), or [schematic SVG](review/agentslot_g431.svg). [Schematic GUI check](review/schematic-gui.png).

Conditional low-load comparison, initially ≤0.2 A sustained 3.3 V load with thermal testing. At 0.6 A its 1.02–1.32 W dissipation is not approved. SOT-223 tab is 3.3 V output; dedicated thermal design remains unfinished.

## Implementation checklist

- [x] Seven missing function blocks represented in schematic; 35 added physical parts.
- [x] PA15/pin 51 added for protected-VBUS presence; other baseline pad net meanings retained.
- [x] 50 × 100 mm, four-layer outline and baseline footprint positions retained.
- [x] New parts placed; local copper conflicts removed only in this proposal; routing attempted.
- [x] Native ERC: 0 findings. Schematic/PCB parity: 0 findings.
- [ ] Routing complete: **42 unconnected items remain**.
- [ ] DRC clean: **90 warnings**, primarily dangling copper and silk collisions; no new copper-clearance/courtyard errors in the recorded check.
- [ ] Restore opened baseline paths, optimize supply return/USB and resolve silk placement.
- [ ] Exact procurement, custom land/paste review, physical/thermal/source qualification.

Reports: [ERC](review/erc.json), [DRC](review/drc.json), [routing attempt](review/routing-progress.json), [baseline copper removed](review/removed-baseline-copper.json), [placement](placement.json). Global ignored checks and original individual exclusions were inherited, not added to hide new errors.

## Visual review

Opened with computer use in native KiCad. The GUI's **Unrouted 42** count matches the native report. Parts remain inside the board apart from the inherited intentional USB overhang; component text is crowded in the new power regions and must be cleaned. A missing 3D body is not evidence of clearance: local RPW/inductor models lack validated body geometry.

![Native KiCad PCB review](review/pcb-gui.png)

## Completion order after selection

1. Reserve proper local space for the regulator/input network, moving baseline parts if needed; do not assume an empty copper region is routing-free.
2. Complete power paths/planes and fine-pitch escapes, then EN/FAULT/PA15 and restored USB/motor/Hall/NFC paths.
3. Review return paths and waveform-sensitive routing; finish silk, native DRC/parity, pin mapping and assembly checks.
4. Perform bench tests and specific Mac/cable qualification from the shared engineering plan.
