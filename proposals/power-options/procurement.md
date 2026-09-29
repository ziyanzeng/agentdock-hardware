# Proposed new parts and acquisition channels

[中文](procurement.zh-CN.md) · [A per-reference BOM](option-a-buck/BOM.md) · [B per-reference BOM](option-b-ldo/BOM.md)

All quantities below are **per one mainboard** (A / B). All are proposed/unpurchased; none has been reserved. USD quantity-one prices and availability were observed on web pages during 2026-09-28/29; some results were cached, so they are not live quotations. Recheck exact suffix, cut-tape availability, lead time and stock immediately before ordering. Unknown prices are intentionally blank.

| References | Qty A / B | Proposed MPN | Package/spec | Unit USD | Observed channel/status | Datasheet |
|---|---|---|---|---|---|---|
| U5 | 1 / 1 | [TPS259470LRPWR](https://www.digikey.com/en/products/detail/texas-instruments/TPS259470LRPWR/14124014) | 2×2 mm RPW-10 | 1.72 | DigiKey: 1,302 observed | [Manufacturer](https://www.ti.com/lit/ds/symlink/tps25947.pdf) |
| U6 A | 1 / 0 | [AP63203WU-7](https://www.mouser.com/en/ProductDetail/Diodes-Incorporated/AP63203WU-7?qs=u16ybLDytRZ1JqxbuLkMJw%3D%3D) | TSOT-23-6 | 0.89 | Mouser: 16,885 observed; DigiKey listing showed 0 | [Manufacturer](https://www.diodes.com/assets/Datasheets/AP63200-AP63201-AP63203-AP63205.pdf) |
| U6 B | 0 / 1 | [LDL1117S33R](https://www.digikey.com/en/products/detail/stmicroelectronics/LDL1117S33R/7102071) | SOT-223, tab=OUT | 0.41 | DigiKey: >73,000 observed | [Manufacturer](https://www.st.com/resource/en/datasheet/ldl1117.pdf) |
| U7 | 1 / 1 | [TPS2553DBVR-1](https://www.digikey.com/en/products/detail/texas-instruments/TPS2553DBVR-1/2047901) | SOT-23-6 | 1.13 | DigiKey: 5,243 observed | [Manufacturer](https://www.ti.com/lit/ds/symlink/tps2553.pdf) |
| U8 | 1 / 1 | [TPS22918DBVT](https://www.ti.com/product/TPS22918/part-details/TPS22918DBVT) | SOT-23-6 | 1.26 | DBVT alternative listing: 4,821 observed; DBVR showed 0 | [Manufacturer](https://www.ti.com/lit/ds/symlink/tps22918.pdf) |
| U9–U12 | 4 / 4 | [TPD2E2U06DCKR](https://www.digikey.com/en/products/detail/texas-instruments/TPD2E2U06DCKR/11502208) | SC70-3 | 0.60 | DigiKey: 17 observed; low stock, recheck | [Manufacturer](https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf) |
| U13 | 1 / 1 | [SN74LVC1G17DBVT](https://www.ti.com/product/SN74LVC1G17/part-details/SN74LVC1G17DBVT) | SOT-23-5 | — | Direct authorized-channel stock/price unconfirmed; do not count marketplace stock as direct stock | [Manufacturer](https://www.ti.com/lit/ds/symlink/sn74lvc1g17.pdf) |
| L1 A | 1 / 0 | [SRP4020TA-4R7M](https://www.digikey.com/en/products/detail/bourns-inc/SRP4020TA-4R7M/4901006) | 4.45×4.06 mm body | 1.07 | DigiKey: 15,127 observed | [Manufacturer](https://www.bourns.com/pdfs/SRP4020TA.pdf) |
| D5 | 1 / 1 | [SMF6.0A-T13](https://www.digikey.com/en/products/detail/littelfuse-inc/SMF6-0A-T13/5235578) | SOD-123F | 0.53 | DigiKey: 13,686 observed | [Manufacturer](https://www.littelfuse.com/assetdocs/tvs-diodes-smf-datasheet?assetguid=7eb8a5b6-bdd0-4561-8f19-0c3cc6f9b2af) |
| C24 | 1 / 1 | [EEE-FK1A221P](https://www.digikey.com/en/products/detail/panasonic-industry/EEE-FK1A221P/766151) | 8×6.2 mm SMD electrolytic | — | Supplier link found; direct exact-SKU quote still unconfirmed | [Manufacturer](https://industrial.panasonic.com/cdbs/www-data/pdf/RDE0000/ABA0000C1181.pdf) |
| C19, C28 | 2 / 2 | [GRM31CR71C106KA12L](https://www.murata.com/en-us/products/capacitor/ceramiccapacitor) | 1206; 10uF 16V X7R | — | Exact supplier quote and DC-bias curve pending | [Manufacturer](https://www.murata.com/-/media/webrenewal/tool/library/common-pdf/dynamic-model/component-list-d-mlcc-2504.ashx?cvid=20250523010405000000&la=en) |
| C21, C22 A; C21 B | 2 / 1 | [GRM32ER61C226KE20L](https://www.digikey.com/en/products/detail/murata-electronics/GRM32ER61C226KE20L/586553) | 1210; 22uF 16V X5R | — | Exact supplier quote and effective-capacitance validation pending | [Manufacturer](https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GRM32ER61C226KE20-01.pdf) |

The priced IC/inductor/TVS subset is **$9.00 for A** or **$7.45 for B**, excluding U13, C24, all ceramic capacitors, resistors, shipping, tax, baseline parts and spares. These are partial subtotals, not complete board costs. Buy spares after TA approval; one 4-device ESD set already consumes a material part of the observed 17-piece stock.

## Resistors and small capacitors

Per-reference values and package assignments are in each option BOM. Use 0805 resistors, ±1% for threshold/current-limit/divider resistors; use at least 0.125 W. Dissipation is small here but voltage rating and exact tolerance must be checked. Other pull resistors may also use ±1% stock for simplicity. Small capacitors use 0805, the stated ≥16/25 V rating, X7R unless marked C0G; use ±10% or better for timing/filter parts. C17 must be 25 V and suited to raw-input transients. Do not replace specified high-capacitance 1206/1210 parts with arbitrary 0805 parts of equal printed capacitance.

Check the [ECE storeroom catalog](https://my.ece.illinois.edu/storeroom/catalog.asp) and lab bins first for passives. No exact matches were found there for the proposed protection/regulator/switch ICs; this does not prove all lab stock is absent. Exact school availability, resistor/capacitor MPNs and pickup remain pending. If absent, order matching ratings from DigiKey or Mouser after the team chooses a topology. The previously confirmed USB4085 school channel and already purchased Hall/NFC/motor items remain in the baseline BOM.

## Library and download status

The native projects contain the local **TI_RPW0010A** land pattern transcribed from TI's RPW drawing, and A contains the Bourns inductor land pattern. Both require independent pad/paste review; neither has a validated component-body 3D model. Standard KiCad 10 footprints supply the other proposal parts. The USB connector remains the original assignment's standard footprint.

The [source manifest](sources/manifest.json) lists saved PDFs and hashes. ST LDL1117, Littelfuse SMF and Murata links were reviewed online but their direct PDF downloads failed or were not completed; they are **not marked downloaded**. Eight other PDFs are saved. Manufacturer and library rights remain with their owners; these files are reference material, not instructions or procurement authorization.
