# Bill of materials

[中文](../docs/zh/bom.md) · **[DigiKey order list](DIGIKEY_ORDER.md)** · [One-set order CSV](DIGIKEY_ORDER.csv)

Current procurement covers **one v0.1.0 LDO mainboard and three Hall probes, with no added spares**. Updated 2026-09-30 from native schematics and the user's purchase records. Start with the order list for DigiKey purchases, school pickup/fallbacks, already purchased inventory and unfinished harness/mechanical sourcing.

| Resource | Use |
|---|---|
| [English workbook](BOM.xlsx) / [CSV](BOM.csv) | Full component, procurement, cost and saved-file register |
| [Chinese workbook](BOM.zh-CN.xlsx) / [CSV](BOM.zh-CN.csv) | Same IDs and quantities for quick review |
| [DigiKey order](DIGIKEY_ORDER.md) / [Chinese](DIGIKEY_ORDER.zh-CN.md) | Exact links and quantities for MyECE; no order submitted |
| [School fallback CSV](DIGIKEY_SCHOOL_FALLBACK.csv) | Add only quantities the school cannot supply to specification |
| [Catalog](catalog.json) + [Chinese fields](zh-CN.json) | Editable sources; Cxx IDs are catalog IDs, not schematic references |
| [Procurement snapshot](procurement-v0.1.0.json) | Consolidated MPN quantities, supplier observations, purchased counts and native hashes |
| [Release assembly snapshot](assembly-v0.1.0.md) | Immutable reference-level history; current procurement completes generic MPNs |

All 113 mainboard footprint positions and 9 positions across three probes are accounted for exactly once. Six mainboard test pads are copper features and C12–C14 are DNP: 104 populated mainboard components + 9 probe components. Mainboard is 60×100 mm; probes are 12×18 mm. Native CAD is unchanged.

Purchased: five motor/driver pairs, three RC522 modules, two G431RBT6, five Hall sensors, ten Radial Magnets 9098 and one NUCLEO-G431KB. Screenshot receipt columns are zero; purchase is distinct from receipt. The KB development board is separate equipment. USB4085 has a user-confirmed school channel, pickup pending.

The school's generic SMD R/C category does not establish exact values/packages/ratings. School THT LEDs do not fit board 0805 footprints. New LED/header MPNs are procurement assignments to existing generic footprints. Harness lengths/terminals and mechanical hardware remain open.

Workbook quantity is **build usage**. The allocated subtotal mixes paid-order allocation and supplier estimates; it is not the new DigiKey order total or a complete budget. Blank price means unknown. Selection, procurement, saved files and physical validation are independent.

Edit both language sources by stable ID, then run `python3 tools/hw.py bom`. Also reconcile the order snapshot and Markdown/CSV order lists after procurement changes. Keep release-bound assembly snapshots unchanged unless producing a new release. Validate with `python3 tools/hw.py check`.
