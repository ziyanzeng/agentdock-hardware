# Mechanical design

[中文](../docs/zh/mechanical.md) · [Current board source](../pcb/agentslot_g431.kicad_pcb) · [Release](../releases/v0.1.0/README.md)

The selected v0.1.0 substrate is **60 × 100 mm**, four layers, with four corner mounting holes and edge-accessible motor connectors. Use the native board/3D viewer for the current placement. The [R1 placement STEP](agentslot_g431_R1_placement.step.gz) is an explicitly historical **50 × 100 mm** model; it has not been regenerated as an LDO assembly and must not set the new enclosure width.

The [Hall probe STEP](hall_probe_placement.step.gz) represents the unchanged separate 12 × 18 mm probe, needed three times. Actual sensor lead form, marked-face orientation and cable clearance still require checking. No complete enclosure or whole-device assembly is present.

Measure actual motors, readers, connectors and cable envelopes before accepting mechanical CAD. Verify USB body overhang, fastener access, shaft/display clearance, Hall magnet polarity/air gap and reader spacing. Preserve editable CAD sources and distinguish measured from assumed dimensions. See the [remote-sensor plan](../docs/remote-sensors.md) and [mechanical task](https://github.com/ziyanzeng/agentdock-hardware/issues/7).

## Digital voice enclosure requirements

The [v0.2.1a enclosure requirements package](enclosure-v0.2.1a/README.md) covers the v0.2.0 mainboard, Voice A and MIC-A. AD-MRS-001 Rev 0.1 is submitted for user requirements review; MDD and Fusion 2D follow separate review gates. The package includes bilingual Word/PDF and editable engineering registers. No complete enclosure geometry is released.
