# PCB reference and mounting-type audit — 2026-10-23

[中文](README.zh-CN.md) · [Current BOMs](../INDEX.md) · [Machine results](results.json) · [Legacy ID crosswalk](legacy-id-map.json)

The old BOM's `C01`–`C66` column was a catalog ID, not a PCB reference. The new versioned assembly BOMs use the native PCB reference in column one and board identity in column two. Existing IDs survive only in JSON provenance and the crosswalk.

| Finding | Resolution |
|---|---|
| Old catalog C23 meant HLMP3301, an external THT lamp | Moved to External, connected through P1 main:J12; never shown as board C23 |
| Actual main:C23 = 1 µF / 16 V minimum / X7R / 0805 | Listed as C0805C105K3RACTU; selected part is rated 25 V. Native KiCad 10.0.6 GUI showed C23 at X94/Y113 mm, two SMD pads, and matching Value/MPN/footprint |
| P1 D1–D4 retain frozen `LED_0805_TBD` value text | Selected MPN column identifies LTST-C170KGKT SMD 0805. The panel lamp is not a substitute |
| LDO catalog datasheet label still named AP2112/TLV73333 candidates | New main:U6 entry links the selected LDL1117 datasheet; SOT-223-3_TabPin2 is retained |
| Some header fields still say TBC or have a generic CAD description | New BOM takes the exact footprint from native CAD and selected MPN from procurement data |
| P2 per-board export omitted four board-only mounting holes | New assembly lookup includes H1–H4 as PCB features, quantity zero; fitted count remains 258 |
| School alternatives/old receipts could be mistaken for acquired inventory | No school receipt asserted; candidate substitutions and historical receipt dates retained; P2 inventory credit is zero |

The native-file audit covers all **126 P1 positions** (117 main + three identical 3-position probes) and **304 P2 positions** (116 main + 79 A + 103 C + 6 mic-a). Fitted counts are **113** and **258**; the other rows are DNP or PCB features. Every fitted position has a selected MPN and passes an independent expected mounting/package-family check. No further SMD/THT family mismatch was found in this scope.

Checks compare schematic and PCB references, values, footprints and DNP state; detect missing or duplicate board-qualified references; validate every fitted MPN's mounting/package family; and retain all 10 MPNs / 13 pieces from order 348739. The recorded 46-file P1 baseline is byte-identical. Source hashes are in results.json and each BOM.json. Native CAD, Gerbers and submission ZIPs were not changed.

Special cases were deliberately retained: the eFuse U5 is SMD despite thermal vias; the digital MEMS microphone is SMD despite its non-plated sound hole; USB4085 is genuinely through-hole; C24 is a polarized SMD aluminum can, not a radial through-hole capacitor. Package-family agreement does not establish new dimensional tolerances, pin-number correctness, cable fit, assembled-board performance or receipt counts. Existing package-review and native CAD validation remain separate evidence.

Manufacturer evidence: [KEMET C0805C105K3RACTU](https://search.kemet.com/component-documentation/download/specsheet/C0805C105K3RACTU), [Lite-On LTST-C170KGKT](https://optoelectronics.liteon.com/upload/download/DS22-2000-073/LTST-C170KGKT.pdf), [Broadcom HLMP-3301](https://www.broadcom.com/products/leds-and-displays/standard-brightness/5mm-t1-three-quarter/hlmp-3301), [ST LDL1117](https://www.st.com/resource/en/datasheet/ldl1117.pdf), [GCT USB4085](https://gct.co/files/specs/usb4085-spec.pdf). Existing [P2 package review](https://github.com/ziyanzeng/agentdock-hardware/blob/hw/v0.2.0-voice/components/prototype2/package-review.json) and [legacy reference manifest](../../components/reference_manifest.json) retain source provenance.

The September assembly snapshot is superseded for assembly lookup; order evidence remains dated October 21 and earlier user receipts October 6. No fresh MyECE status or physical count is asserted by this audit.

The cleanup checks cover printed references, MPN/package agreement, original procurement records and the new grouped view. By Spec groups exact MPN + footprint, sums linked detail quantities and gives DNP zero demand; no unknown inventory is deducted. Archive originals are SHA-256 checked. Historical submission Markdown links were repaired with originals preserved; Gerber ZIPs, PDFs, images and CAD are unchanged. Repository integrity passes; physical acceptance remains pending.

This checkout maintains v0.1.0 CAD only. P2 counts above describe the separate development branch; follow the versioned BOM index for its evidence.
