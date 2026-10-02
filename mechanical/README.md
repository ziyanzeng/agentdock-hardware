# Mechanical design

[中文](../docs/zh/mechanical.md) · [Current board source](../pcb/agentslot_g431.kicad_pcb) · [Release](../releases/v0.1.0/README.md)

The selected v0.1.0 substrate is **60 × 100 mm**, four layers, with four corner mounting holes and edge-accessible motor connectors. Use the native board/3D viewer for the current placement. The obsolete 50 × 100 mm R1 STEP has been removed from main. A current LDO mainboard STEP has not been generated; do not use the old model to size the enclosure.

The [Hall probe STEP](hall_probe_placement.step) represents the unchanged separate 12 × 18 mm probe, needed three times. Actual sensor lead form, marked-face orientation and cable clearance still require checking. No complete enclosure or whole-device assembly is present.

Measure actual motors, readers, connectors and cable envelopes before accepting mechanical CAD. Verify USB body overhang, fastener access, shaft/display clearance, Hall magnet polarity/air gap and reader spacing. Preserve editable CAD sources and distinguish measured from assumed dimensions. See the [remote-sensor plan](../docs/remote-sensors.md) and [mechanical task](https://github.com/ziyanzeng/agentdock-hardware/issues/7).
