# Routing and visible warning review

[English](routing-review.md) · [中文](routing-review.zh-CN.md)

Signals use 0.25 mm; 3.3 V logic/MCU and local audio distribution use 0.5 mm; 5 V trunks use 1.0 mm. The inherited 0.2 mm fabrication minimum is unchanged. C uses short 0.2 mm MAX9814 escapes.

Every below-nominal segment is enumerated under width_exceptions in the [independent audit](../../validation/prototype2/independent-audit.json). These are short pad necks or low-current sensing/indicator branches; they are not general power-trunk widths.

| Board | Bounded segments | Maximum single length (mm) |
|---|---:|---:|
| mainboard | 34 | 1.4250 |
| voice-a | 12 | 1.1000 |
| voice-c | 31 | 2.4360 |
| mic-a | 4 | 1.4156 |

Mainboard layer 2 remains GND with the following local MCU signal bridges; it is not an uninterrupted ground plane. Native refill produces two geometric GND regions connected through ground copper/vias, with no GND unconnected items. A/C each have one filled GND region; mic-a has one bottom GND region. Audio noise and USB transport still require bench validation.

| Net on main GND layer | Total length (mm) |
|---|---:|
| /HALL2_RESERVED | 5.955 |
| /I2S_BCLK_MCU | 13.191 |
| /M1_IN1 | 7.660 |
| /M3_IN1 | 6.250 |
| /M3_IN3 | 5.908 |
| /NFC2_CS_N | 35.116 |
| /NFC3_IRQ_N | 4.587 |
| /NRST | 4.778 |
| /SPI1_MISO | 7.749 |

USB D+/D− track/via geometry is exactly preserved from the frozen LDL1117 baseline. Minimum projected copper-edge distance from the listed layer-2 signal bridges to USB data traces is 0.425 mm; the 0.2 mm signal-to-GND fill clearance does not cut directly under those USB traces. Raw summed conductor lengths include connector branches and are not a differential electrical-delay measurement.

All five inherited optional ignored DRC categories are enabled in these projects, with no exclusions. Four remaining warnings are individually recorded in [warning-review.json](../../validation/prototype2/warning-review.json), bound to PCB hashes. Two mainboard and one C joins intentionally overlap a same-net via off-centre; native clearance/connectivity pass, while forcing the endpoint to the centre infringes another net. The fourth is the U5 TPS259630DDAR SMD eFuse footprint embedding plated thermal vias in grounded exposed pad 9, triggering the optional through-hole-type heuristic. It remains an SMD assembly. Warnings remain visible; none are hidden.

The local USB4085 footprint preserves the baseline edge-clipped silk and 0.15 mm local clearance; all pads match the standard library. The redundant SPI via near J7 was replaced by layer transfer through the plated header hole, removing the hole-spacing warning.
