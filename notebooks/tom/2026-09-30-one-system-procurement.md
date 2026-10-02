# 2026-09-30 — One-system BOM, purchased inventory and school-stock limits

[中文](2026-09-30-one-system-procurement.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-30**, America/Chicago (UTC−05:00). Date basis: Procurement artifacts and the supplied order screenshot establish the September 30 reconciliation. Their preservation commit 26543f0 was made October 1; this entry does not backdate that commit.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Final quantity decision / procurement reconciliation / no new purchase**.

## Objective and final quantity decision

Prepare the exact v0.1.0 order for **one mainboard and three Hall probes**, with zero extra spares. Tom first considered two component sets, then explicitly reduced the instruction to one set and retained manual control over spare quantities. “One set” means all repeated placements, not one unit of every part number.

## Inventory reconciliation

**Table BUY-1 — purchased versus required, as recorded then:**

| Item | Needed | Already ordered | Interpretation |
|---|---:|---:|---|
| STM32G431RBT6 | 1 | 2 | Mainboard MCU; no additional purchase |
| Stepper + external driver | 3 pairs | 5 pairs | User-confirmed count |
| RC522 reader | 3 | 3 | One HiLetgo three-pack |
| DRV5023 Hall | 3 | 5 | One per remote probe |
| Radial Magnets 9098 | 3 | 10 | 3 mm diameter ×2.5 mm, diametric N35 |
| NUCLEO-G431KB | Development only | 1 | Not the previously proposed G431RB board |

The order screenshot says Purchased while received quantities are still zero. This does not prove arrival. The earlier 3×1.5 mm magnet placeholder is superseded. S50 cards/keyfobs in the kit do not prove NTAG215 was bought or that the intended tag-memory workflow is compatible.

## Work and source checks

Native reference coverage is 113 mainboard schematic footprint positions plus nine across the three probes. Six test pads need no purchased component and C12–C14 are DNP; 104 mainboard components plus nine probe components are populated. C30 still requires one 1 nF capacitor. Six three-pin headers are needed across mainboard and probes, not three. Shared values consolidate to 16×100 nF, 6×1 µF and 22×100k, among other quantities.

The prepared English/Chinese BOM, CSV and manual DigiKey list contain 26 primary order lines with a recorded $23.84 estimate; conditional school-passive fallbacks total $6.46. These are September 30 estimates, not current quotations. School catalog item 150103025 only establishes a generic SMD resistor/capacitor category, not exact value/package/dielectric/quantity. School through-hole LEDs do not fit the selected 0805 pads, so exact SMD LEDs and matched headers remain on the order list.

## Validation, decisions and next steps

Procurement reference coverage was reconciled without changing the native board or release assembly snapshot. No new MyECE order was submitted. Confirm stock, actual receipt, pickup ratings and harness items, then manually adjust spares if desired. Bare mainboard/probe manufacture and stencil are separate from this DigiKey component order.

## Sources

- [Preserved one-system order list](https://github.com/ziyanzeng/agentdock-hardware/blob/26543f072cd5dbadcf1f1195b48e45b12b0d951d/bom/DIGIKEY_ORDER.md).
- [Reference-level procurement record](https://github.com/ziyanzeng/agentdock-hardware/blob/26543f072cd5dbadcf1f1195b48e45b12b0d951d/bom/procurement-v0.1.0.json).
- [Purchased and school-source distinctions](https://github.com/ziyanzeng/agentdock-hardware/blob/26543f072cd5dbadcf1f1195b48e45b12b0d951d/bom/catalog.json).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
