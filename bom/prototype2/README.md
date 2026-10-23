# Prototype 2 BOM and procurement preparation

**Current assembly entry: [v0.2.0 PCB-reference BOM / Excel](../v0.2.0/README.md). The per-board exports below retain design-stage provenance.**

[中文](README.zh-CN.md) · [Validation kit](validation-kit.md) · [Exact supplier observations](procurement.json) · [Package review](../../components/prototype2/package-review.json)

The four native-CAD BOMs are [mainboard](mainboard.md), [A](voice-a.md), [C](voice-c.md) and [microphone carrier](mic-a.md). JSON versions include stable `p2:board:reference` IDs, fitted/DNP state, footprint, exact MPN, source and historical procurement fields. `python3 tools/prototype2/bom.py` regenerates them and checks schematic/PCB value, footprint and DNP agreement.

The validation kit counts one of each PCB, one shared 30-way cable, one short 10-way cable and one C microphone. Three recommended FB15ANEP4 external detectors are shared between A/C and remain subject to mechanical review. J5/J6/J7 are fitted; J8 remains DNP. Reuse the three existing Hall probes/leads, three motor/ULN2003 assemblies and three NFC modules. Do not order a second set based on this PCB BOM. A/C operate one at a time.

All new stock remains **not ordered**. School availability is unconfirmed; **Find at school — nothing has been collected; other laboratories may supply parts**. Prototype 1 order 348739, received counts and school-request records remain unchanged. No inventory credit is taken against old orders without a physical allocation count; kit quantities are gross demand, not an instruction to duplicate owned stock.

`procurement.json` records exact MPN, MOQ, cut-tape/bulk/bag packaging, observed stock, price, indexed-page age and replenishment lead time. These are October 22 research observations, not reservations; refresh exact stock at purchase. All 32 new CAD MPNs have an observed MOQ-1 DigiKey route. Inherited mainboard parts retain their earlier procurement evidence and require inventory allocation before ordering.

Selection changes are explicit: SN74LVC14ADT replaces unavailable ADR packaging with the same D14 package; obsolete initial capacitors were replaced by the fitted exact MPNs; C9 uses 2.2 µF X7R. The available Murata GRM219R71E105KA88D is NRND, so retain that lifecycle caveat for production planning. TL1105AF100Q uses current J100019 rev B; the archived E-Switch PCN page 79 concerns replacement of old drawing D310019, not discontinuation of the current selected drawing. No substitute is automatically authorized at checkout.
