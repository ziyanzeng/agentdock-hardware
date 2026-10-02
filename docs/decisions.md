# Current design decisions

[中文](zh/decisions.md) · [Chronology and evidence](../notebooks/tom/README.md) · [Interfaces](interfaces.md)

| Selected outcome | Reason / limit | Detail |
|---|---|---|
| LDO v0.1.0; 60 × 100 mm, four layers | Selected 2026-09-29; native integrity is not thermal approval | [Power](power-feasibility.md) |
| STM32G431RBT6, native USB and HSI48/CRS plan | Twelve motor phase GPIOs plus reader/sensor/debug signals; clock firmware remains untested | [Interfaces](interfaces.md) |
| USB4085-GF-A and standard assignment footprint | School channel confirmed by user; received suffix/revision still needs inspection | [USB](usb.md) |
| Internal UCPD Rd with separate CC1/CC2 | Not floating; do not add parallel external Rd without revisiting the scheme | [USB](usb.md) |
| Three external ULN2003AN driver boards and 1×6 headers | Matches photographed purchased hardware; PC0–PC11 drive phases | [Motor harness](motor-interface.md) |
| Three external HiLetgo RC522 readers and CS-gated SN74LVC125AD | Individual reset/IRQ/CS; shared SPI without relying on reset to isolate MISO | [NFC reset](nfc-reset.md) |
| 100 kΩ weak reset pull-down; push-pull HIGH to run | Does not force GPIO LOW; module bias is still unmeasured | [Reset calculation](nfc-reset.md) |
| Three DRV5023 remote probes; home then step-count | One magnet gives a reference, not absolute page feedback | [Remote sensors](remote-sensors.md) |
| Six 4 × 4 mm pads; four 0805 LEDs | Probe access without discrete test-pin purchases; LTST-C170KGKT procurement assignment | [BOM](../bom/README.md) |
| One mainboard + three probes, no automatic spares | Latest quantity direction; existing purchases excluded from buy-now totals | [Order list](../bom/DIGIKEY_ORDER.md) |

Keep dated alternatives and changed reasoning in the notebook. Record new decisions there and update the affected current interface, BOM and validation documents together. All physical tests remain pending unless a measured record states otherwise.

Dated decision evidence: [power / 电源](../notebooks/tom/2026-09-29-power-options-and-60mm-routing.md) · [USB / CC / NFC](../notebooks/tom/2026-09-29-ta-usb-cc-nfc-review.md) · [Hall / home](../notebooks/tom/2026-09-28-remote-hall-and-nfc.md) · [v0.1.0](../notebooks/tom/2026-09-29-ldo-v010-selection.md)
