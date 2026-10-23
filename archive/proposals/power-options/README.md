# Two power options — leaded packages and 60 × 100 mm relayout

> Option B LDO was selected for v0.1.0 and copied into canonical `pcb/`. This directory preserves the comparison/review history; future mainboard edits use the root project. See [selected release](../../../releases/v0.1.0/README.md).

[中文快速检查](README.zh-CN.md) · [Layout review](relayout.md) · [Calculations](engineering.md) · [DigiKey audit](procurement.md) · [Baseline omissions](../../TBD.md)

**Option A is the preferred direction; Option B is a lower-load thermal comparison. Both are review models, not fabrication-approved boards.** Work is isolated on `modeling/two-power-options-leaded-protection-relayout`.

The frozen root `pcb/` is unchanged at **64f5387**, tag [r1-pre-power-tbd-20260928](https://github.com/ziyanzeng/agentdock-hardware/tree/r1-pre-power-tbd-20260928). Both options descend independently from that baseline. This branch continues the earlier 60 mm proposal commit `5bac4c6`, replacing its right-hand extension layout with a whole-board placement and routing revision. It does not promote a proposal into the baseline.

| | [A — TPS62160 buck](option-a-buck/README.md) | [B — LDL1117 LDO](option-b-ldo/README.md) |
|---|---|---|
| Nominal 3.3 V budget | 0.6 A, to be measured | Initially ≤0.2 A, thermal qualification required |
| Regulator package | DGK VSSOP-8, visible leads, no bottom thermal pad | SOT-223, visible leads and output tab |
| Added physical parts | 44; total 122 | 39; total 117 |
| Estimated conversion loss at 0.6 A | 0.22–0.35 W assuming 90–85% efficiency | 1.02 W at 5 V; 1.32 W at 5.5 V |
| Board | 60 × 100 mm, four layers | Same geometry and functional groups |
| Common input protection | TPS259630DDAR + LM74700QDBVTQ1 + AO3404A | Same |
| Intended outcome | TA review and bench prototype | Compare only if actual sustained load is small |

TPS259630 has eight visible SOIC leads **and a hidden bottom thermal pad that must be soldered**. A separate ideal-diode stage restores reverse blocking. TPS62160 replaces unavailable AP63203 through a circuit and footprint redesign; it is **not a pin-compatible substitution**. [Design reasoning](engineering.md).

## Start here

1. Read [the placement changes and acceptance gates](relayout.md).
2. Open the [A project](option-a-buck/pcb/agentslot_g431.kicad_pro) or [B project](option-b-ldo/pcb/agentslot_g431.kicad_pro). Each contains one schematic sheet with functional modules and its own PCB.
3. Compare [A BOM](option-a-buck/BOM.md) / [B BOM](option-b-ldo/BOM.md). Every added reference has an exact MPN and DigiKey link. These are proposed parts, not purchase confirmations; stock evidence includes cached pages.
4. Check [current native results and file hashes](verification.json) and each option's `review/relayout/`. Earlier `review/*60*` images/reports describe the previous placement and are historical.
5. Record the TA's decision before any baseline promotion or production export.

## TA decisions

- [ ] Approve the buck direction and measure MCU + three NFC readers + Hall load.
- [ ] Review input UV/OV/current thresholds, default-off sequencing, fault latching and short-circuit tests.
- [ ] Review USB-C **5 V / 3 A source qualification** and permission-loss firmware. A fixed protection limit does not grant permission to draw that current from a Mac.
- [ ] Review buck hot loop/FB sensing, return paths, fine-pitch escapes, thermal-pad stencil and effective MLCC capacitance.
- [ ] Freeze baseline LED/header/mating-harness part numbers, verify sellers and refresh DigiKey availability before ordering.
- [ ] Measure mechanical back-driving/holding torque and decide whether the flip mechanism needs a detent. Hall homing cannot provide holding force.

## Agent and contributor interface

- Native authority for this study: `option-*/pcb/`; exact parts: `new-parts.json`; current placement: `placement.json`.
- Current check evidence: `option-*/review/relayout/`, bound by `verification.json`.
- Sources: [manifest](sources/manifest.json), [procurement observations](procurement-evidence.json), manufacturer PDFs. Copyright remains with publishers.
- Read-only checks: `python3 proposals/power-options/tools/check_snapshot.py`, then `python3 tools/hw.py check`.
- `tools/model_two_options.py`, `relayout_place.py` and routing helpers are **mutating one-shot tools**, not a safe regeneration pipeline. Do not run them over later manual edits.
- English is canonical; maintain matching `.zh-CN.md` documents. KiCad 10.0.6 and standard libraries are required. A's local Bourns land pattern still needs independent approval; no validated manufacturer 3D body is attached to L1.

No Gerber/order package is generated. The reserved firmware repository is unchanged.
