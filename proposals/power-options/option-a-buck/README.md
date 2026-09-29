# Option A — AP63203WU-7

[Comparison](../README.md) · [中文](README.zh-CN.md) · [BOM](BOM.md) · [Calculations](../engineering.md) · [Procurement](../procurement.md)

**TA discussion draft; NOT FOR FABRICATION.** Independently based on frozen commit `64f5387`, not on the other option. Root `pcb/` is unchanged.

Open [project](pcb/agentslot_g431.kicad_pro), [single-sheet schematic](pcb/agentslot_g431.kicad_sch), [PCB](pcb/agentslot_g431.kicad_pcb), or [schematic SVG](review/agentslot_g431.svg). [Schematic GUI check](review/schematic-gui.png).

Recommended for the 0.6 A planning load because of lower dissipation. Includes 4.7 µH inductor, bootstrap capacitor and two 22 µF output capacitors. Stability, effective capacitance and switching-loop layout remain to be validated.

## Implementation checklist

- [x] Seven missing function blocks represented in schematic; 38 added physical parts.
- [x] PA15/pin 51 added for protected-VBUS presence; other baseline pad net meanings retained.
- [x] 50 × 100 mm, four-layer outline and baseline footprint positions retained.
- [x] New parts placed; local copper conflicts removed only in this proposal; routing attempted.
- [x] Native ERC: 0 findings. Schematic/PCB parity: 0 findings.
- [ ] Routing complete: **48 unconnected items remain**.
- [ ] DRC clean: **88 warnings**, primarily dangling copper and silk collisions; no new copper-clearance/courtyard errors in the recorded check.
- [ ] Restore opened baseline paths, optimize supply return/USB and resolve silk placement.
- [ ] Exact procurement, custom land/paste review, physical/thermal/source qualification.

Reports: [ERC](review/erc.json), [DRC](review/drc.json), [routing attempt](review/routing-progress.json), [baseline copper removed](review/removed-baseline-copper.json), [placement](placement.json). Global ignored checks and original individual exclusions were inherited, not added to hide new errors.

## Visual review

Opened with computer use in native KiCad. The GUI's **Unrouted 48** count matches the native report. Parts remain inside the board apart from the inherited intentional USB overhang; component text is crowded in the new power regions and must be cleaned. A missing 3D body is not evidence of clearance: local RPW/inductor models lack validated body geometry.

![Native KiCad PCB review](review/pcb-gui.png)

## Completion order after selection

1. Reserve proper local space for the regulator/input network, moving baseline parts if needed; do not assume an empty copper region is routing-free.
2. Complete power paths/planes and fine-pitch escapes, then EN/FAULT/PA15 and restored USB/motor/Hall/NFC paths.
3. Review return paths and waveform-sensitive routing; finish silk, native DRC/parity, pin mapping and assembly checks.
4. Perform bench tests and specific Mac/cable qualification from the shared engineering plan.

[3D GUI capture](review/pcb-3d-gui.png) shows standard bodies and the 8 mm motor bulk capacitor; U5 and L1 body models are absent.
