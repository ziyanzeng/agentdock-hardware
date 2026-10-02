# v0.1.0 — selected LDO design baseline

[中文](README.zh-CN.md) · [Main project](../../pcb/agentslot_g431.kicad_pro) · [Manifest](manifest.json) · [Current checks](../../validation/verification.json) · [Assembly list](../../bom/assembly-v0.1.0.md)

Selected by the maintainer on **2026-09-29**. This version promotes the latest Option B LDO design from commit `e58c9d9` into the canonical `pcb/` directory. The native PCB and both schematic views are copied without changing their geometry, nets or electrical content. `agentslot_g431` remains the filename to preserve KiCad associations; the version is recorded in VERSION, project.json and this manifest.

## Included

- STM32G431RBT6, 60 × 100 mm, four copper layers and four corner mounting holes; 117 PCB footprints including four board-only holes.
- LDL1117S33R 3.3 V LDO, TPS259630 input eFuse, LM74700/Q1 reverse-current blocking, TPS2553 motor power, TPS22918 NFC power, ESD/TVS and VBUS presence sensing.
- Three external motor interfaces, three external NFC interfaces with CS-controlled MISO isolation, three remote Hall connections, reset, LEDs and six 4 × 4 mm test pads.
- USB routing changed through U9/C29 placement and local rerouting, without serpentine. D+/D− main-path skew: **0.041421 mm**. [Detailed evidence](../../docs/usb.md)
- USB-C internal Rd retained. NFC reset remains independent push-pull GPIO plus 100 kΩ weak pull-down; HIGH for operation. [Pre-fabrication decision](../../docs/nfc-reset.md)
- Mainboard compact review schematic and separate compact Hall probe view. [Mainboard PDF](mainboard-readable.pdf) · [Front PCB](pcb-front.svg) · [Hall PDF](../../validation/hall-readability/hall_probe_readability_improvement.pdf)

## Evidence and limits

Native checks are rerun from the promoted root project, including independent pin intent, actual outline/widths and Hall-probe checks. See [verification.json](../../validation/verification.json). The two accepted USB silk/edge warnings remain visible; the strict verifier can therefore exit 1. Repository CI checks consistency and does not certify electrical behavior.

The routing-policy record is adapted to the existing root verifier by adding individually bounded maximum lengths and an empty implicit regional exception list. This changes metadata only, not copper or allowed blanket widths. The old R1 verification/export files are historical; only the current hash-bound record establishes freshness.

The initial LDO design review limit is **0.2 A sustained**, subject to thermal validation. Mac source-current permission, three-motor loads, startup/inrush, exact harness/LED procurement, NFC module bias and startup, controlled-impedance stackup and enclosure fit remain pending. Version selection does not mark these tests passed and does not authorize fabrication.

## Recovery and continued work

- Retrieve the selected design with `git switch --detach v0.1.0` after the tag is published; branch from it before editing.
- Recover the partial pre-power board with tag `r1-pre-power-tbd-20260928`.
- Historical A/B files are available at [the original release tree](https://github.com/ziyanzeng/agentdock-hardware/tree/33f9a84da829732c5e2d785affbf45659f0e3aff/proposals/power-options); future mainboard edits belong in `pcb/`.
- Firmware repository remains reserved. No Gerber/drill outputs, purchases or physical acceptance are included.


34 existing local ground segments (0.15–3 mm) were also audited and recorded as geometry-bound exceptions, bringing the total to 179. The original 145 did not cover these ground stubs. The common filled GND plane remains unchanged; this is metadata completeness, not a new current-capacity claim. Three schematic-only power flags are excluded from physical pad intent. [Audit](ground-escape-audit.json)

[Later manufacturing record](../../docs/manufacturing-review.md): the September 30 submission does not change this release acceptance boundary.
