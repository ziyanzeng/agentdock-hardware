# Prototype 2: unified mainboard and replaceable voice boards

[中文](README.zh-CN.md) · [Electrical review](../../docs/prototype2/engineering.md) · [CAD validation](../../validation/prototype2/README.md) · [BOM](../../bom/prototype2/README.md)

Development branch: `hw/prototype2-modular-voice`, frozen baseline `460e6fa`. Four independent native KiCad 10.0.6 projects are provided. Open the `.kicad_pro` in each named directory.

| Project | PCB | Function |
|---|---|---|
| mainboard | 60 × 100 mm, four layers | Retained LDL1117/STM32/USB-C/NFC/motor interfaces; 30-way extension connector |
| voice-a | 60 × 60 mm, four layers | External slot-selector inputs/UI/Hall interfaces and digital microphone connection |
| voice-c | 60 × 100 mm, four layers | Same interface/UI plus MAX9814 and fourth-order analog filter |
| mic-a | 15 × 20 mm, two layers | DMM-4026 I²S microphone, bottom sound port and source damping |

Install **one** A or C daughterboard and change it only with USB power disconnected. Main J13 connects to daughter J1; A J9 connects to mic-a J1. See [interface.json](interface.json) and the [harness/state contract](../../docs/prototype2/interface-and-validation.md). Use the same Type A cable conductor at both pin-1 marks; verify continuity before power.

Native CAD is the editing authority. Construction scripts are migration aids, not a regeneration command. Do not rerun initialize/place/readability scripts over manual edits. KiCad standard symbol, footprint and 3D libraries are required; local libraries and model dependency hashes are supplied. Optional STEP exports and rendered previews are review aids, not fabrication files.

`baseline.json` freezes the original Prototype 1 files, release and procurement history. Original CAD was not overwritten. Milestone commits preserve baseline, references, schematics, placement, each routed board and review; rollback uses a new revert commit. No force push or automatic main merge.

Run `python3 tools/hw.py verify --project prototype2 --record` for all four projects, or use a project name. The default `--project prototype1` retains the legacy checks. Validation does not purchase, manufacture, flash or establish physical acceptance.

A is now 60 × 60 mm; C remains 60 × 100 mm. They share the electrical interface, but no longer share all mounting-hole positions. Silkscreen: main v0.2.0, A v0.2.1a, C v0.2.1b; Team 17 / 20261022. See [external controls](../../docs/prototype2/enclosure-controls.md).
