# Routing widths and test access

[中文](zh/routing-widths.md) · [Policy](../pcb/routing-policy.json) · [Geometry audit](../validation/geometry.json) · [USB](usb.md)

The current 60 × 100 mm LDO board follows the user's CAD-assignment widths: **1.00 mm general 5 V / 3.3 V supply and return tracks, 0.50 mm local MCU supply/return branches, 0.25 mm data/control**. The MCU receives 3.3 V; it does not generate that rail. Ground planes and supply zones are separate from track-width counts.

Fine-pitch pads require bounded escapes before the wider trunks. The policy binds **179** local exceptions by UUID, endpoints, net, width and maximum length, including 34 ground stubs audited during release. There is no blanket narrow-power exemption. Use the current geometry report for segment counts and locations; earlier R1 counts are obsolete. Width alone cannot certify ampacity without stackup, temperature, vias and measured load.

| Test pad | Net | Use |
|---|---|---|
| TP1 | VBUS_RAW | Input before reverse blocking/eFuse |
| TP2 | GND | Input measurement reference |
| TP3 | 3V3_LOGIC | LDO/MCU supply |
| TP4 | GND | Logic measurement reference |
| TP5 | 5V_MOTOR | Switched motor supply |
| TP6 | NRST | Reset waveform, high-impedance probe |

All six use `TestPoint:TestPoint_Pad_4.0x4.0mm`: exposed front copper, no through-hole or paste aperture. They need no discrete BOM purchase and are not power-injection connectors. Read positions from the current PCB, not the old R1 screenshots. Check shorts/continuity before controlled bring-up. Two accepted USB silk-edge warnings remain active, not suppressed.
