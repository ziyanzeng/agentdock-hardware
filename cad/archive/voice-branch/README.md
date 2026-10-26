# AgentDock Hardware — v0.2.0 Voice

[中文](docs/zh/README.md) · [Status](STATUS.md) · [BOM](bom/README.md) · [Design notebook](notebooks/tom/README.md)

**This branch develops the modular microphone revision. PCB arrival is pending; the team is preparing its component order.** The received v0.1.0 LDO PCB is being soldered and stays on [main](https://github.com/ziyanzeng/agentdock-hardware/tree/main). Physical validation remains pending for both versions.

| Active version | Branch | Work now | Parts |
|---|---|---|---|
| v0.1.0 LDO | [main](https://github.com/ziyanzeng/agentdock-hardware/tree/main) | Solder received PCB | [Assembly BOM](bom/v0.1.0/README.md) · [Excel](bom/v0.1.0/BOM.xlsx) |
| v0.2.0 Voice | [hw/v0.2.0-voice](https://github.com/ziyanzeng/agentdock-hardware/tree/hw/v0.2.0-voice) | Prepare new parts; await PCB | [Assembly BOM](bom/v0.2.0/README.md) · [Excel](bom/v0.2.0/BOM.xlsx) |

AgentDock links three NFC slots to software project state and motor-driven displays. This revision adds shared voice capture and external mechanically latched slot controls. One USB-C cable connects the dock to the computer, which stores audio and performs transcription/playback. Firmware is a separate workstream.

<!-- status:start -->
**v0.2.0: CAD and BOM complete; PCB not received, parts preparation in progress; physical validation pending.**

[CAD checks](validation/prototype2/README.md) · [BOM](bom/v0.2.0/README.md)

<!-- status:end -->

## Open the current design

| Board | Size / layers | Function | KiCad |
|---|---|---|---|
| Main v0.2.0 | 60 × 100 mm / 4 | LDL1117, G431, USB, NFC, motor power/control, 30-way interface | [Project](pcb/prototype2/mainboard/mainboard.kicad_pro) |
| A v0.2.1a | 60 × 60 mm / 4 | I²S audio interface, controls, Hall connectors | [Project](pcb/prototype2/voice-a/voice-a.kicad_pro) |
| C v0.2.1b | 60 × 100 mm / 4 | MAX9814 + TLV9062 analog front end, controls, Hall connectors | [Project](pcb/prototype2/voice-c/voice-c.kicad_pro) |
| MIC-A | 15 × 20 mm / 2 | DMM-4026-B-I2S-R bottom-port microphone, connects only to A | [Project](pcb/prototype2/mic-a/mic-a.kicad_pro) |

```text
A: Computer — USB-C — Main — 30-way FFC — A — 10-way FFC — MIC-A
C: Computer — USB-C — Main — 30-way FFC — C — shielded wire — analog microphone
```

Install one daughterboard at a time and disconnect power before swapping A/C. Three external printed latch assemblies connect through J5/J6/J7. They target 6–10 mm slider travel; the recommended electrical detector and enclosure mechanism still need mechanical review. A common record/stop button controls capture. Changing slot selection during recording requires confirmation before submission.

## Parts, review and assembly

| Task | Entry |
|---|---|
| Find a part by PCB silk | [v0.2.0 BOM](bom/v0.2.0/README.md); filter by board + reference |
| Review purchase demand | [Kit quantities](bom/prototype2/validation-kit.md); no P1 stock automatically allocated |
| Review circuits and power | [Engineering](docs/prototype2/engineering.md), [interface/tests](docs/prototype2/interface-and-validation.md) |
| Check parts and footprints | [Datasheets and package review](components/prototype2/README.md) |
| Check layout and evidence | [CAD index](pcb/prototype2/README.md), [native checks and previews](validation/prototype2/README.md) |
| Fit external controls | [Enclosure controls](docs/prototype2/enclosure-controls.md) |
| Find previous fabrication exports | [Submission record](submissions/2026-10-22_Prototype2_TA/README.md) |
| Write the final report | [Design process and decisions](notebooks/tom/2026-10-23-design-evolution-and-repository-cleanup.md) |

## Quick start

Use KiCad 10.0.6 and the repository's project-local libraries. Open the project for the intended board before editing.

```bash
git clone git@github.com:ziyanzeng/agentdock-hardware.git
cd agentdock-hardware
git switch hw/v0.2.0-voice
python3 tools/hw.py check
python3 tools/bom_versions.py --check
python3 -m unittest discover -s tools/tests
```

Native CAD checks: `python3 tools/hw.py verify --project prototype2`. These checks do not certify physical operation. [Tool contracts](tools/README.md) explain evidence and return codes.

## History

[Archive](archive/README.md) holds earlier power/voice proposals and superseded BOM views. [Tom's notebook](notebooks/tom/README.md) stays active. The [v0.1.0 release](releases/v0.1.0/README.md) and submission packages remain historical records. Current CAD authority is `pcb/prototype2/` on this branch and `pcb/` on main. No P2 merge into main is part of this cleanup.
