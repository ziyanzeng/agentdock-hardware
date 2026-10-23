# USB layout correction and NFC reset clarification

**Detailed NFC review:** [pre-fabrication reset decision](nfc-reset-decision.md), including IC timing, STM32 voltage margins, firmware sequencing and tests on the purchased modules **before PCB ordering**. [Current schematic PDF](agentslot_g431_readability_improvement.pdf) · [SVG](agentslot_g431_readability_improvement.svg).

[Option B LDO](../../README.md) · [中文](README.zh-CN.md) · [PCB](../../pcb/agentslot_g431.kicad_pcb) · [DRC](drc.json) · [Measurements](measurements.json) · [Earlier TA audit](../ta-usb-nfc/README.md)

Updated 2026-09-29. This revision improves **Option B LDO only**. It supersedes the earlier USB routing finding; it does not approve fabrication. The baseline and buck proposal are unchanged. Existing manual silkscreen edits were retained.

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

![USB routing by copper layer: D+ blue, D− orange-red](usb-routing-layers.png)

The measured geometry preserves 1 mm general power trunks and 0.25 mm USB data traces. Changed 0.5 mm local logic supply branches and fine-pitch ground/ESD escapes are individually recorded in [routing-policy.json](../../pcb/routing-policy.json). No additional DRC exclusions were introduced.

## Verification and limits

- Native KiCad 10.0.6 DRC on the live LDO project: **0 errors, 0 unconnected items, 0 schematic parity findings**. The two existing J2 silkscreen/board-edge warnings remain visible.
- All pad nets and all footprints except U9/C29 match the saved pre-change board. Track UUID comparisons restrict copper changes to the documented [manifest](change-manifest.json).
- Computer use reopened the exact LDO PCB and inspected the full board, USB/ESD/C29 area and GND layer. The straight F.Cu corridor has no visible plane split underneath it; via antipads and local connector transitions remain present. This is a visual check, not field simulation.
- The source and readability schematic changes are text-only; all electrical S-expression objects are identical to their pre-note versions. Native ERC reports are included with this revision.
- Actual manufacturer stack-up, 90 Ω differential impedance, layer-transition return behavior and USB attach/data operation still require engineering/bench verification. Matched planar length alone is not USB compliance. Do not manufacture from this report alone.

`verification.json` binds reports to file hashes. Older `review/relayout/` renders and `proposals/power-options/verification.json` describe their historical snapshot, not this updated USB geometry.

## NFC reset: what the supplied module guide establishes

The supplied [SunFounder MFRC522 module guide, p.3](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/5531/4411_CN0090%20other%20related%20document%20%281%29.pdf) shows RST connected to GPIO25. It is an application wiring diagram, not the purchased HiLetgo module's internal resistor schematic. It supports active GPIO control; it does not establish the actual board's internal reset bias.

[NXP MFRC522, Table 3 and §8.6.1](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf) defines NRSTPD LOW as hard power-down; normal operation requires HIGH, and a rising edge releases reset. The IC pin number is 6; the mainboard reset header pin is 7.

| Mainboard reset net | MCU output | Existing weak bias |
| --- | --- | --- |
| J6.7 / NFC1_RST_N | PB10 / U1.30 | R24, 100 kΩ to GND |
| J7.7 / NFC2_RST_N | PB11 / U1.33 | R25, 100 kΩ to GND |
| J8.7 / NFC3_RST_N | PB12 / U1.34 | R26, 100 kΩ to GND |

These are GPIO-controlled nets, not ground shorts. A 3.3 V push-pull HIGH only drives 33 µA through each 100 kΩ resistor. **Do not leave RST LOW during operation.** Retain independent GPIO control and the present resistors for this review; do not change to a strong pull-up based only on an application drawing. A module pull-up could defeat the passive default-low assumption, so settle that assumption on the received modules before fabrication. The detailed decision retains the 100 kΩ resistors and relies on active GPIO control, not guaranteed passive LOW.

Proposed firmware sequence: keep NFC power OFF; configure reset outputs LOW; enable reader power and wait for a stable rail; drive each reset HIGH, allow oscillator startup and initialize/read the module. Before power-off, drive RST LOW and apply the existing anti-backfeed policy to all reader signals. Firmware and physical measurements are not implemented by this PCB change.

Both LDO schematic views now explicitly say **LOW = reset, HIGH = run**, identify the 100 kΩ bias as weak, and explain internal USB-C Rd / UCPD handover. No reset resistor, connector pinout or CC topology changed. Follow signal names when building the harness: our header order is not assumed to match every vendor's module header order.

## Remaining review actions

- [ ] Confirm the fabrication stack-up and differential impedance/return path.
- [ ] Verify USB cold attach, MCU reset, both C-to-C orientations and data transfer.
- [ ] Inspect the three purchased modules' RST bias and verify commanded LOW/HIGH levels.
- [ ] Verify all readers initialize independently and recover across shared power cycles.
