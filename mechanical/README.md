# Mechanical design

[中文](../docs/zh/mechanical.md) · [R1 board placement STEP](agentslot_g431_R1_placement.step) · [Fit task](https://github.com/ziyanzeng/agentdock-hardware/issues?q=is%3Aissue+is%3Aopen+label%3Aarea%3Amechanical)

The STEP represents the provisional PCB and package placement. It is not a completed enclosure or whole-device assembly. Board substrate is 50 × 100 mm; USB body overhang is approximately 2.51 mm. Four proposed M3/3.2 mm NPTH locations are not mechanically accepted.

Before assembly CAD is accepted, measure the actual motors, readers, connectors and cable envelopes. Verify fastener access, shaft/display clearance, Hall magnet polarity/air gap and reader spacing. Preserve editable CAD sources here when they exist; export STEP for cross-tool review and identify the source revision. Record measured versus assumed dimensions and link evidence to the mechanical Issue.

The 2026-09-28 STEP refresh includes three six-pin motor-module headers and six test pads; onboard ULN drivers are removed. USB4085-GF-A is selected. External driver boards and their split harnesses still require measured assembly envelopes.

[Remote Hall and NFC mounting plan](../docs/remote-sensors.md): three stationary sensor heads near final driven drums; three independent reader boards near stationary card slots. The proposed 12 × 18 mm Hall carrier envelope and seller 40 × 60 mm reader dimensions remain unverified geometry.

The sensor revision adds J6–J12, U4, reset and indicator candidates to the mainboard STEP. [Hall probe STEP](hall_probe_placement.step) is a separate 12×18mm two-layer placement candidate for three copies. Standard TO-92/LED/connector models are envelopes; actual marked-face orientation, lead shape, LED colour and harness clearance require physical checks.
