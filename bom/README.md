# Bill of materials

[中文](../docs/zh/bom.md) · [English XLSX](BOM.xlsx) · [English CSV](BOM.csv) · [中文 XLSX](BOM.zh-CN.xlsx) · [中文 CSV](BOM.zh-CN.csv)

Edit [catalog.json](catalog.json), the English authority, and the corresponding ID in [zh-CN.json](zh-CN.json). C01–C34 are catalog IDs, not schematic reference designators. Regenerate with `python3 tools/hw.py bom`; see [setup](../docs/getting-started.md).

Selection, procurement and saved files are separate fields. `confirmed` applies to the scope stated in the selection text; a selected module does not establish connector orientation or exact geometry. `partial` means the function/family is known but a specific choice remains open. `pending` includes engineering value proposals.

Unknown prices are null and display blank. The original checked dates are preserved; this migration did not re-quote prices. Unit price is pack price divided by pack quantity. Allocated cost is quantity used times unit price; it is not cash required to buy whole packs. The known subtotal is not the full project budget.

The motor five-set bundle was purchased for $15; photographs verify at least one motor/module pair, with total received stock still to count. Three pairs are required. External boards are included in C02; the superseded C03 loose-SOIC row is zero quantity. USB4085-GF-A is selected with a user-confirmed school source; pickup/count remains pending. C34 records six PCB test pads at zero incremental component cost.

Reference IDs link to [PDF](../components/reference_manifest.json) and [CAD](../components/cad_manifest.json) manifests. File availability does not establish module geometry. Both workbooks include file provenance and usage notes. Do not edit generated spreadsheets as the authoritative catalog.
