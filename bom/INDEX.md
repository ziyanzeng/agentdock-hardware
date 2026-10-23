# Current assembly BOMs — start here

[中文](INDEX.zh-CN.md)

Use **the board name and the actual printed PCB reference** to find a component. The first column is C23, D1, U6, J12, etc.; it is not the old catalog's C01–C66 item number.

| Hardware | Read on GitHub | Download workbook | Scope |
|---|---|---|---|
| Prototype 1 / v0.1.0 | [Assembly BOM](v0.1.0/README.md) | [BOM.xlsx](v0.1.0/BOM.xlsx) | Mainboard silk v0.1.0b + three Hall probes; 113 fitted parts |
| Prototype 2 / v0.2.0 | [Assembly BOM](v0.2.0/README.md) | [BOM.xlsx](v0.2.0/BOM.xlsx) | Main v0.2.0 + A v0.2.1a + C v0.2.1b + mic-a; 258 fitted parts |

Each workbook has **PCB BOM**, **External**, **Procurement**, and **Guide** sheets. Filter PCB BOM by Board and PCB reference. Procurement quantities occur once per MPN; they are not repeated for each solder position. DNP and PCB features have zero assembly quantity.

**C23 correction:** actual mainboard C23 is a 1 µF 0805 SMD capacitor, **C0805C105K3RACTU**. The old catalog's internal ID C23 denoted an **external HLMP3301 5 mm THT LED**, connected through Prototype 1 J12. Prototype 1's actual board LEDs are **D1–D4, LTST-C170KGKT, SMD 0805**. Never select a component by matching the old catalog ID to PCB silk.

Historical records remain intact: [order 348739](order-348739.json), [Prototype 1 remaining parts / TA form](PROTOTYPE1_REMAINING.md), and the old root-level `BOM.*`, catalog and September assembly snapshot. These frozen files are **historical procurement/catalog views**, not the current assembly lookup. Use the two versioned BOMs above when soldering. [Audit and old-ID crosswalk](reference-audit/README.md)

No school parts have been collected. Order 348739 remains purchased/receipt-pending according to the October 21 record; earlier receipts are user reports from October 6, not a fresh count. P2 parts are not recorded as ordered, and P1 inventory is not automatically allocated to P2. These are gross build requirements, not authorization to order duplicate stock.

Maintain the current views with `python3 tools/bom_versions.py`; use `--check` for drift/package/ref checks. See [tool instructions](../tools/README.md) for Excel generation. Native CAD and frozen procurement records are inputs, never overwritten by this command.
