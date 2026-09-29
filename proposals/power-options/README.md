# Power options for TA review — 2026-09-29

[中文快速检查](README.zh-CN.md) · [Frozen omissions](../../TBD.md) · [Calculations](engineering.md) · [Procurement](procurement.md)

**Recommend Option A, the buck converter.** Option B is a lower-load LDO comparison, not an equivalent 0.6 A design. These are editable schematic/PCB studies; **both boards are routed at 60 × 100 mm; neither is fabrication-approved**.

Both options independently start from commit **64f5387**, tag **r1-pre-power-tbd-20260928**, pushed before either proposal was constructed. The root `pcb/` remains byte-for-byte at that checkpoint. See [provenance and checks](verification.json). Do not overwrite that baseline with a proposal before the team selects it.

| | [A: AP63203 buck](option-a-buck/README.md) | [B: LDL1117 LDO](option-b-ldo/README.md) |
|---|---|---|
| Intended 3.3 V design budget | 0.6 A, subject to measurements | Initially ≤0.2 A; thermal qualification required |
| Regulator loss estimate | 0.22–0.35 W at 0.6 A for assumed 90–85% efficiency | 1.02 W at 5 V / 0.6 A; 1.32 W at 5.5 V |
| PCB | 60 × 100 mm, 4 layers; 116 footprints | Same outline/stack; 113 footprints |
| New circuitry | All seven TBD blocks represented in schematic | Same; regulator/passives differ |
| Main tradeoff | Switching layout, ripple/EMI, inductor | Simpler conversion circuit; restrictive heat budget |
| Native checks | ERC 0; parity 0; 0 unconnected; 2 approved USB silk warnings | ERC 0; parity 0; 0 unconnected; 2 approved USB silk warnings |
| Proposed status | Preferred direction, pending TA and bench review | Conditional fallback if measured load is small |

## Five-minute review

1. Review the [seven omitted functions](../../TBD.md) and the frozen [baseline tag](https://github.com/ziyanzeng/agentdock-hardware/tree/r1-pre-power-tbd-20260928).
2. Read the [load, protection and startup calculations](engineering.md). Assumptions are identified separately from datasheet limits.
3. Open A's [KiCad project](option-a-buck/pcb/agentslot_g431.kicad_pro), [schematic](option-a-buck/pcb/agentslot_g431.kicad_sch) and [PCB](option-a-buck/pcb/agentslot_g431.kicad_pcb). B has an independent matching set. Both use one A1 sheet: original modules at left, new power modules at right.
4. Check the per-option BOM and the [source/price table](procurement.md). New parts are **proposed, not purchased**; the frozen production BOM is deliberately unchanged.
5. Use the following decision list with the TA. Record the decision before promoting one option to `pcb/`.

## Decisions for the TA

- [ ] Approve A's buck direction and 0.6 A planning budget; measure actual MCU + 3-reader + Hall load.
- [ ] Confirm how STM32 UCPD firmware qualifies a **5 V / 3 A** source and handles permission loss. A fixed 2 A protection threshold does not grant USB power permission.
- [ ] Accept or replace the 2 × 2 mm RPW eFuse package; independently inspect the local land pattern and stencil/reflow process.
- [ ] Review current/UV/OV limits, 220 µF motor bulk, fault latch/retry policy and hot-plug/short-circuit test procedure.
- [ ] Review buck input-current loop, FB sensing, ground return, USB routing and CC/harness protection scope before fabrication.
- [ ] Decide whether a mechanical detent is needed after measuring holding torque/back-driving. Hall homing alone cannot hold the display in place.
- [ ] Freeze exact LED/header/mating-harness MPNs and MLCC effective capacitance; confirm procurement.

## 60 mm routing result and remaining gates

The [60 mm revision record](routing-60mm.md) explains the enlargement, local rerouting and width exceptions. Both options now have **0 unconnected items, 0 DRC errors and 0 parity findings**. The two reported warnings are the original USB silk/edge exclusions already approved by the user; no new exclusions were added. Pre-existing motor, USB, Hall and NFC nets are connected in both proposals.

The extra 10 cm² accommodates the new power parts at the right. BOOT0 and VBUS detection required local In1 bridges of **5.718 mm and 5.201 mm**, respectively, to escape the enclosed MCU routing. The filled ground zone remains one connected polygon, and native DRC reports no ground opens. **Continuity does not prove acceptable high-frequency return paths:** the TA must review these two local cuts and USB/switching return paths before fabrication. In2 power islands are connected by explicit bridges.

General power trunks remain 1 mm, MCU supply branches 0.5 mm and signals 0.25 mm, with individually documented fine-pitch and low-current sense/discharge exceptions. The buck loop/FB layout, LDO thermal limits, exact parts, custom land patterns, actual Mac/cable source qualification and mechanical fit still need review or measurement. No Gerber or order package was generated.

Current [A 3D render](option-a-buck/review/pcb-60mm-render.png) and [B 3D render](option-b-ldo/review/pcb-60mm-render.png) come from the final native files. Computer-use reopening of KiCad timed out during this revision; native GUI review remains pending. Earlier 50 mm GUI captures are historical, not evidence for this revision.

## Files and agent interface

- `option-*/pcb/`: independent native sources, local symbol/footprint libraries and project settings.
- `option-*/README*.md`, `BOM*.md`: option narrative, completion state and new-part list.
- `engineering*.md`, `procurement*.md`: shared calculations, sources and decisions.
- `sources/manifest.json`: manufacturer links, saved PDF hashes and download failures. Publisher copyright is retained; see [component notice](../../components/NOTICE.md).
- `option-*/review/`: native ERC/DRC reports, schematic SVG, placement/routing attempt records and GUI captures.
- `tools/`: auditable construction scripts. **They are mutating one-shot study tools, not a safe daily regeneration command.** `build_boards.py` resets only its selected proposal to the frozen board; never run it over later manual edits.

Run `python3 proposals/power-options/tools/check_snapshot.py` to check hashes/provenance/pin invariants, and `python3 tools/hw.py check` for repository integrity. Neither command is electrical acceptance. KiCad 10.0.6 and its standard libraries are required; local RPW/inductor models still need independent review. These proposals do not change the reserved firmware repository.
