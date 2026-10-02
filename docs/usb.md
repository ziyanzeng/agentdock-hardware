# USB-C and differential routing

[中文](zh/usb.md) · [Interfaces](interfaces.md) · [NFC reset](nfc-reset.md) · [Historical measurements](../validation/usb-layout/measurements.json)

USB4085-GF-A A6/B6 are D+ to PA12; A7/B7 are D− to PA11. Separate CC1/CC2 connect the G431 UCPD/DBCC scheme. Internal Rd provides sink/dead-battery termination: these are not untreated floating pins, and external parallel Rd is not added. Firmware handover and current permission still require validation. Connector rating is not host authorization.

The following 2026-09-29 layout was promoted into v0.1.0. It addresses geometrical skew, not completed 90 Ω impedance or enumeration testing. Proposal paths inside original reports refer to their source commit; see the [migration record](../validation/repository-migration.json).

## What changed

U9, the USB data ESD device, moves between the receptacle and MCU. C29 moves beside U13, freeing a straight route toward U1.45/46. Nearby CC2, VBUS_PRESENT, 5V_PROTECTED and local supply/ground escapes were adjusted without changing their net assignments. The 60 × 100 mm outline, connector locations, component choices and every pad-to-net assignment remain unchanged.

D+ and D− each use one through via on the main A-contact-to-MCU path, changing from B.Cu to F.Cu. Both routes progress toward the MCU without a serpentine or a length-padding loop. The last **10.975 mm** is a parallel straight F.Cu corridor, with 0.25 mm trace width and 0.25 mm edge spacing. The connector crossover and ESD fanout are locally uncoupled; this is not a claim of uniform coupling over the entire route.

| Planar centerline measurement | Before D+ | Before D− | After D+ | After D− |
| --- | ---: | ---: | ---: | ---: |
| J2 A contact → MCU | 19.816 mm | 28.461 mm | **19.540 mm** | **19.582 mm** |
| J2 B contact → MCU | 21.518 mm | 30.163 mm | 21.242 mm | 21.284 mm |
| Same-polarity A↔B bridge | 1.702 mm | 1.702 mm | 1.702 mm | 1.702 mm |
| ESD branch, route junction → pad center | 3.273 mm* | 5.803 mm* | 0.969 mm | 0.688 mm |

Main-path skew falls from **8.645 mm to 0.041 mm**. Lengths are graph paths to MCU pad centers, not sums of all copper on branched nets. They exclude via barrels and connector/package internals. *Earlier ESD figures used the pad contact; new figures use the pad center and are conservative for the short branches.* The duplicate-contact bridges remain on B.Cu (D+) and Power_Signals (D−).

![USB routing by copper layer: D+ blue, D− orange-red](../validation/usb-layout/usb-routing-layers.png)

The measured geometry preserves 1 mm general power trunks and 0.25 mm USB data traces. Changed 0.5 mm local logic supply branches and fine-pitch ground/ESD escapes are individually recorded in [routing-policy.json](../pcb/routing-policy.json). No additional DRC exclusions were introduced.

## Verification and limits

- Native KiCad 10.0.6 DRC on the live LDO project: **0 errors, 0 unconnected items, 0 schematic parity findings**. The two existing J2 silkscreen/board-edge warnings remain visible.
- All pad nets and all footprints except U9/C29 match the saved pre-change board. Track UUID comparisons restrict copper changes to the documented [manifest](../validation/usb-layout/change-manifest.json).
- Computer use reopened the exact LDO PCB and inspected the full board, USB/ESD/C29 area and GND layer. The straight F.Cu corridor has no visible plane split underneath it; via antipads and local connector transitions remain present. This is a visual check, not field simulation.
- The source and readability schematic changes are text-only; all electrical S-expression objects are identical to their pre-note versions. Native ERC reports are included with this revision.
- Actual manufacturer stack-up, 90 Ω differential impedance, layer-transition return behavior and USB attach/data operation still require engineering/bench verification. Matched planar length alone is not USB compliance. Do not manufacture from this report alone.

`verification.json` binds reports to file hashes. Older `review/relayout/` renders and `proposals/power-options/verification.json` describe their historical snapshot, not this updated USB geometry.
