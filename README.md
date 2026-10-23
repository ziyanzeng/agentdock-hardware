# AgentDock Hardware — v0.1.0 LDO

**PCB received; soldering in progress.** [Find parts by PCB reference](bom/v0.1.0/README.md) · [Excel](bom/v0.1.0/BOM.xlsx) · [Design notebook](notebooks/tom/README.md)

The [v0.2.0 voice revision](https://github.com/ziyanzeng/agentdock-hardware/tree/hw/v0.2.0-voice) awaits PCB arrival and is preparing parts. Its CAD stays on its development branch.


**v0.1.0 — the selected LDO design for a three-slot NFC and motor-driven desktop peripheral.**

[中文](docs/zh/README.md) · [v0.1.0 release notes](releases/v0.1.0/README.md) · [Status](STATUS.md) · [Start here](docs/getting-started.md) · [For agents](AGENTS.md)

[![Repository checks](https://github.com/ziyanzeng/agentdock-hardware/actions/workflows/repository-checks.yml/badge.svg)](https://github.com/ziyanzeng/agentdock-hardware/actions/workflows/repository-checks.yml)
[![v0.1.0 LDO](docs/assets/review.svg)](releases/v0.1.0/README.md)
[![KiCad 10.0.6](docs/assets/kicad.svg)](docs/getting-started.md)
[![60 by 100 mm, four layers](docs/assets/board.svg)](pcb/README.md)

AgentDock connects physical NFC slots with software project state and three mechanical displays. The STM32G431RBT6 mainboard connects three external motor-driver boards, three external MFRC522 readers and three remote Hall heads. Hardware, firmware and host software have separate repositories and acceptance records.

<!-- status:start -->
**v0.1.0 LDO: PCB received, soldering in progress; physical validation pending.**

ERC 0 errors; DRC 2 findings; unconnected 0. Evidence: `current`. [Native reports](validation/verification.json) · [Status](STATUS.md)

<!-- status:end -->

## Open the current design

| Task | Current entrypoint |
| --- | --- |
| Edit the mainboard | [KiCad project](pcb/agentslot_g431.kicad_pro), [source schematic](pcb/agentslot_g431.kicad_sch), [PCB](pcb/agentslot_g431.kicad_pcb) |
| Review compact circuit groups | [Readable schematic](pcb/agentslot_g431_readability_improvement.kicad_sch), [PDF](releases/v0.1.0/mainboard-readable.pdf) |
| Review placement and wiring | [Front copper/Silk SVG](releases/v0.1.0/pcb-front.svg), [USB routing review](archive/proposals/power-options/option-b-ldo/review/usb-layout-improvement/README.md) |
| Wire firmware and harnesses | [Current interface contract](docs/interfaces.md), [NFC reset decision](archive/proposals/power-options/option-b-ldo/review/usb-layout-improvement/nfc-reset-decision.md) |
| Prepare parts | [Current assembly BOM](bom/v0.1.0/README.md), [Excel](bom/v0.1.0/BOM.xlsx), [component evidence](components/INDEX.md) |
| Review remote Hall heads | [Probe project](pcb/hall_probe.kicad_pro), [compact probe PDF](archive/proposals/hall-probe-readability/review/hall_probe_readability_improvement.pdf) |
| Take a team task | [Contribution guide](CONTRIBUTING.md), [Issues](https://github.com/ziyanzeng/agentdock-hardware/issues), [milestones](https://github.com/ziyanzeng/agentdock-hardware/milestones) |

`pcb/` is now the design authority. The LDO files under `archive/proposals/` preserve the reviewed promotion source; the buck option is an alternative study. Do not continue editing a proposal copy as if it were the mainboard. The [release manifest](releases/v0.1.0/manifest.json) records the promotion and hashes.

## System at a glance

```mermaid
flowchart LR
    Host[Host application] <-->|USB FS / intended CDC firmware| MCU[STM32G431RBT6]
    USB[USB-C 5 V] --> Protect[TVS + reverse blocking + eFuse]
    Protect --> LDO[LDL1117S33R 3.3 V]
    LDO --> MCU
    Protect --> MotorSwitch[TPS2553 motor switch]
    MotorSwitch --> Drivers[Three external ULN2003 boards]
    MCU -->|12 phase GPIOs| Drivers
    Drivers --> Motors[Three 5 V steppers]
    LDO --> NFCSwitch[TPS22918 NFC switch]
    NFCSwitch --> NFC[Three external MFRC522 readers]
    MCU <-->|SPI / CS / RST / IRQ| NFC
    Hall[Three remote Hall heads] --> MCU
```

The diagram describes the selected circuit. It does not assert completed firmware or bench validation. See [architecture](docs/architecture.md), [module status](STATUS.md) and [assembly/validation procedure](docs/assembly-validation.md).

## Quick start

```bash
git clone git@github.com:ziyanzeng/agentdock-hardware.git
cd agentdock-hardware
python3 tools/hw.py status --json
python3 tools/hw.py check
python3 -m unittest discover -s tools/tests
```

Use Python 3.11+ and KiCad 10.0.6 with standard libraries. Open `pcb/agentslot_g431.kicad_pro`. Save/close stale CAD windows before changing files externally. Native verification is `python3 tools/hw.py verify --record`; retained warnings remain visible and can make that strict command return 1. [Tool contracts](tools/README.md)

## Repository map

| Path | Purpose |
| --- | --- |
| [pcb/](pcb/README.md) | Current LDO mainboard, review schematic and remote Hall source |
| [releases/v0.1.0/](releases/v0.1.0/README.md) | Version scope, promotion hashes and release review exports |
| [bom/](bom/README.md) | Current versioned assembly lists, grouped specification views and procurement history |
| [components/](components/README.md) | Datasheets, models and provenance |
| [mechanical/](mechanical/README.md) | Board/probe placement exports and mechanical acceptance boundaries |
| [docs/](docs/README.md) | English design and collaboration guidance; Chinese in `docs/zh/` |
| [validation/](validation/README.md) | Current native reports, pin intent and hash-bound verification |
| [archive/](archive/README.md) | Historical power/voice studies, superseded tables and retained originals |
| [notebooks/tom/](notebooks/tom/README.md) | Design process, alternatives and final-report material |
| [tools/](tools/README.md) | Portable status, consistency, native verification and document tools |

## Version scope and next work

- [x] Select LDO as v0.1.0; promote the reviewed 60 × 100 mm design into `pcb/`.
- [x] Include power/protection, motor/NFC/Hall interfaces, debug, LEDs and test pads.
- [x] Improve USB routing by layout; retain active NFC reset control and internal USB-C Rd.
- [ ] Close exact connector/LED procurement, module bias/harness checks and three-reader tests.
- [ ] Verify Mac power permission, LDO temperature, simultaneous motor operation, USB stackup and enclosure fit before full-power operation.

The release tag identifies the original **design baseline**. The team now has bare PCBs; assembly and physical acceptance are in progress. Old R1 exports remain historical; the pre-power board can be recovered from [r1-pre-power-tbd-20260928](https://github.com/ziyanzeng/agentdock-hardware/tree/r1-pre-power-tbd-20260928). The [TBD document](archive/TBD.md) records that earlier snapshot, not missing v0.1.0 circuitry.

## Collaboration and references

[Issues](https://github.com/ziyanzeng/agentdock-hardware/issues) track ownership and evidence. Coordinate before editing the same KiCad source, use a branch/PR, and update both languages. [project.json](project.json) drives status; [AGENTS.md](AGENTS.md) provides the agent entrypoint.

- [agentdock-firmware](https://github.com/ziyanzeng/agentdock-firmware): reserved STM32 work; this release does not implement firmware.
- [agent-session-manager](https://github.com/ziyanzeng/agent-session-manager): host software, with its own versioned contract.
- [ST G431 documentation](https://www.st.com/en/microcontrollers-microprocessors/stm32g431rb.html), [NXP MFRC522 datasheet](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf), [local source index](components/INDEX.md).

Private ECE445 team repository. Project files have no open-source license grant. Third-party files retain their own terms; see [notices](components/NOTICE.md).

[Archive and retained original records](archive/README.md)
