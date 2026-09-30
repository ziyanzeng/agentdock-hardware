# Bill of materials

[中文](../docs/zh/bom.md) · [Current v0.1.0 assembly list](assembly-v0.1.0.md) · [Power-part supplier detail](../proposals/power-options/option-b-ldo/BOM.md)

**Use the v0.1.0 assembly list to identify what is on the selected LDO board.** It lists all 113 schematic footprints, DNP/board features, exact recorded MPNs and unresolved selections, derived from the promoted native source. The linked power overlay supplies 39 added reference-level selections and previously checked DigiKey links. Historical price/stock checks are not new quotes or proof of purchase.

The existing [English XLSX](BOM.xlsx), [English CSV](BOM.csv), [Chinese XLSX](BOM.zh-CN.xlsx), [Chinese CSV](BOM.zh-CN.csv), [catalog.json](catalog.json) and [zh-CN.json](zh-CN.json) are the **pre-power procurement/reference snapshot**, with IDs C01–C42. These IDs are not schematic references. Some rows still describe pending power choices and the former 50 × 100 mm board. Preserve this evidence, but reconcile it against the assembly list before placing orders; it is not a complete current order list.

The motor bundle was purchased for $15; photographs establish at least one received pair, while total stock needs counting. Three pairs are required. Three HiLetgo reader modules and DRV5023 Hall sensors were ordered per the user. USB4085-GF-A has a user-confirmed school source; pickup and count remain separate. New power-part selections are not recorded as ordered.

Keep selection, procurement and downloaded-file status separate. Unknown prices remain null. Catalog unit price is pack price / pack quantity; allocated cost is usage × unit price, not the cash cost of whole packs. The known subtotal is incomplete. Reference manifests preserve source, applicability and hashes; downloads do not establish actual module geometry.

When procurement is reconciled, edit both catalog language sources by stable ID and run `python3 tools/hw.py bom`. Update the reference-level assembly list if the native design changes. See [setup](../docs/getting-started.md); never silently overwrite historical purchase claims with design assumptions.
