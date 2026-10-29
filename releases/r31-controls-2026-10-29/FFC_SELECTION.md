# R31 A09 FFC selection

[中文](FFC_SELECTION.zh-CN.md) · [Pin map](WIRING.md) · [Machine-readable selection](ffc-selection.json)

The owner confirmed on 2026-10-29 that neither FFC has been ordered. Select the following catalog cables, one of each, without moving or rotating any PCB connector. These replace the earlier provisional 203 mm main cable and historical Molex candidates.

| Link | Manufacturer part / DigiKey link | Required | Live unit price / stock observed 2026-10-29 |
|---|---|---:|---|
| Main J13 → Voice A J1 | [GCT 05-30-D-0152-A-4-06-4-G](https://www.digikey.com/en/products/detail/gct/05-30-D-0152-A-4-06-4-G/26775920), 30 conductors, 152 mm | 1 | $2.54 / 480 |
| Voice A J9 → MIC-A J1 | [GCT 05-10-D-0127-A-4-06-4-G](https://www.digikey.com/en/products/detail/gct/05-10-D-0127-A-4-06-4-G/26775865), 10 conductors, 127 mm | 1 | $1.51 / 387 |

DigiKey part numbers are respectively `2073-05-30-D-0152-A-4-06-4-G-ND` and `2073-05-10-D-0127-A-4-06-4-G-ND`. Total observed parts price is $4.05 before shipping/tax; stock and prices can change. Nothing was ordered.

Both are 0.5 mm pitch, Type D with exposed contacts on opposite faces, gold plated, 0.30 ±0.03 mm terminal thickness, 4 mm nominal exposed conductor and 6 mm support strips. These match the existing FH12 bottom-contact thickness class of 0.30 ±0.05 mm. The letter A after the cable length identifies conductor cross-section, not same-face contacts. [GCT drawing B9](https://gct.co/files/drawings/gct-flat-flex-cable.pdf), [Hirose FH12 reference](../../components/prototype2/datasheets/Hirose-FH12.pdf).

Use the same-number pin map, keep exposed conductors toward the bottom contacts and seat both ends fully before closing the actuators. Do not substitute same-face Type A merely because conductor count and length match. Keep the reinforced ends straight and avoid pulling on the locks.

## Route and limits

A09 main-cable geometry uses five smooth cylindrical bends with 2 mm design radii, 6 mm straight external ends and a conservative 16 mm strip width. The 141/143/147/151 mm external samples clear the saved assembly in native Fusion checks; 155 mm hits the left control beam and is rejected. A 152 ±3 mm catalog cable with an assumed 2–4 mm engagement at each end has 141–151 mm outside the connectors. Engagement is a sensitivity assumption, not a measured FH12 insertion dimension; the four samples are not a continuous tolerance proof. [Actual native clearance](../../cad/assemblies/R31-simple/evidence/H04/native-clearance.json).

![Temporary native Fusion route view; base hidden for visibility](../../cad/assemblies/R31-simple/evidence/H04/main-route-147.png)

The first 2 mm patch grid overbounded the near-wall bend. Refining to at most 0.75 ×1 mm patches, while retaining 0.175 mm half-thickness, 0.1 mm margin and curvature-error allowance, resolves the front-wall false positives. The actual surface stays at least Y3.6 mm, versus the wall inner face at Y2.4 mm. Nonadjacent inflated patch boxes also have zero self-overlaps. The review mesh was temporary; A09 native geometry and PCB coordinates remain unchanged.

For MIC, retain the earlier 115/119/123/127 mm external route samples, rechecked against the R31 structure; 127 ±3 mm total with 2–4 mm assumed insertion per end gives 116–126 mm external. Actual seating, bend behavior, retention and audio signals remain untested. No clips or cable holders are added.

The [GCT specification](https://gct.co/files/specs/gct-flat-flex-cables-spec_reva.pdF) gives ±3 mm total-length tolerance for these lengths, 0.5 A per conductor and 2.2 Ω/m maximum conductor resistance. Its R0.5 mm folding test is a test condition, not a general bend-radius approval. Thus the proposed R2 mm installation still requires actual fit verification. These passive cables add no active circuit load; current, contact loss and I2S performance remain system qualifications. No prototype or print was produced.
