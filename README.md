# AgentDock Hardware

[Frozen pre-power baseline and TBD list](TBD.md) · [TA power options A/B](proposals/power-options/README.md)

**A three-slot desktop peripheral that makes software project state visible through NFC-linked mechanical displays.**

[中文](docs/zh/README.md) · [Current status](STATUS.md) · [Start here](docs/getting-started.md) · [Work items](https://github.com/ziyanzeng/agentdock-hardware/issues) · [For agents](AGENTS.md)

[![Repository checks](https://github.com/ziyanzeng/agentdock-hardware/actions/workflows/repository-checks.yml/badge.svg)](https://github.com/ziyanzeng/agentdock-hardware/actions/workflows/repository-checks.yml)
[![R1 review](docs/assets/review.svg)](STATUS.md)
[![KiCad 10.0.6](docs/assets/kicad.svg)](docs/getting-started.md)
[![50 by 100 mm, four layers](docs/assets/board.svg)](pcb/README.md)

AgentDock pairs physical slots and NFC tags with a host application. The intended device identifies inserted tags, positions three motor-driven displays, and uses Hall sensing to establish a home position. This repository contains the custom STM32G431RBT6 mainboard, component evidence, mechanical placement model, procurement records and hardware verification work.

The mainboard is an editable engineering prototype. The NFC readers and motors are external modules; their final harnesses and mechanical integration remain open. See the [architecture](docs/architecture.md) for the complete system boundary.

<!-- status:start -->
**R1 review · Not fabrication ready · Physical hardware validation not performed.**

Evidence: `current`. ERC **3 errors / 3 warnings**; active DRC **0** (individual exclusions **2**), unconnected **0**, schematic parity **0**.

[Verification record](validation/verification.json) · [Current status](STATUS.md)

<!-- status:end -->

> [!IMPORTANT]
> The CI badge describes repository consistency. Electrical acceptance, physical testing and fabrication readiness are separate. Several power and interface blocks are still missing from this partial board.

[Power feasibility and school-stock review](docs/power-feasibility.md): current budget, mechanical retention calculations and pre-order measurements for the 2024 M4 Pro MacBook Pro.

## Start with your role

| I want to… | Start here | Then open |
|---|---|---|
| Understand the project | [Architecture](docs/architecture.md) | [Current status and blockers](STATUS.md) |
| Review or edit electronics | [KiCad quick start](docs/getting-started.md) | [Pin/interface contract](docs/interfaces.md), [design review](docs/design-review.md) |
| Buy or assemble parts | [BOM guide](bom/README.md) | [English workbook](bom/BOM.xlsx), [component index](components/INDEX.md), [assembly checklist](docs/assembly-validation.md) |
| Integrate firmware | [Interface contract](docs/interfaces.md) | [Firmware repository](https://github.com/ziyanzeng/agentdock-firmware), currently reserved and empty |
| Work as an agent | [AGENTS.md](AGENTS.md) | [Tool interface](tools/README.md), `python3 tools/hw.py status --json` |
| Take a team task | [Contribution guide](CONTRIBUTING.md) | [Open Issues](https://github.com/ziyanzeng/agentdock-hardware/issues), [milestones](https://github.com/ziyanzeng/agentdock-hardware/milestones) |

## System at a glance

```mermaid
flowchart LR
    Host[Host application] <-->|USB CDC: intended interface| MCU[STM32G431RBT6]
    USB[USB-C 5 V input] --> Power[Power and protection: incomplete]
    Power -.-> MCU
    MCU -->|12 phase GPIOs| Drivers[Three external ULN2003AN modules]
    Drivers --> Motors[Three external steppers]
    Hall[Three remote DRV5023 Hall heads] -.-> MCU
    MCU <-->|SPI and per-reader control| NFC[Three external MFRC522 readers]
    NFC <-->|RF| Tags[NTAG215 tags]
```

The diagram shows the intended architecture. Dashed connections identify unfinished power/feedback blocks; other lines describe interfaces, not completed hardware tests. [Module-by-module implementation](STATUS.md) and [exact net/pin assignments](docs/interfaces.md) are the design references.

<p align="center"><a href="validation/PCB_LAYOUT_R1.pdf"><img src="validation/pcb-preview.svg" alt="Actual R1 PCB copper and silkscreen plot, 50 by 100 millimetres" width="330"></a></p>

*Actual PCB plot from the tracked KiCad file. Selected USB4085-GF-A overhangs the substrate; J3–J5 connect external motor modules; the drawing is not a fabrication release.* [Schematic PDF](validation/agentslot_g431_schematic.pdf) · [PCB PDF](validation/PCB_LAYOUT_R1.pdf) · [Board placement STEP](mechanical/agentslot_g431_R1_placement.step)

## Quick start

Requires repository access, Git and Python 3.11 or newer. Design editing additionally requires **KiCad 10.0.6 with its standard libraries**.

```bash
git clone git@github.com:ziyanzeng/agentdock-hardware.git
cd agentdock-hardware
python3 tools/hw.py status
python3 tools/hw.py check
```

Open `pcb/agentslot_g431.kicad_pro` in KiCad. Keep the project-local footprint table next to the project. Save and close stale editor buffers before applying external file changes. [Full setup and commands](docs/getting-started.md)

## Where things live

| Location | Purpose | Editing rule |
|---|---|---|
| [pcb/](pcb/README.md) | Native schematic, PCB, project and local footprint library | Design sources; preserve net/pin meaning and coordinate with other editors |
| [mechanical/](mechanical/README.md) | Board placement STEP and future assembly CAD | Label provisional versus measured geometry |
| [bom/](bom/README.md) | Catalog, translations, CSV and Excel review outputs | Edit JSON by component ID; regenerate exports |
| [components/](components/README.md) | Datasheets, library models, provenance and licenses | Preserve publisher, scope, retrieval result and hash |
| [docs/](docs/README.md) | Architecture, interfaces, design decisions and validation procedure | English canonical; Chinese counterparts in `docs/zh/` |
| [validation/](validation/README.md) | Current checks, review exports and historical R1 evidence | Bind reports to their design inputs; never relabel old evidence as new |
| [tools/](tools/README.md) | Portable status, checks, BOM generation and KiCad verification | Read-only commands by default; generation is explicit |
| [.github/](.github/) | Issue forms, PR template and repository CI | English collaboration workflow |

The root [project manifest](project.json) maps modules, blockers and entrypoints. [Source-of-truth rules](docs/architecture.md#sources-of-truth) explain which file to update for each change.

## Roadmap and contribution

- [ ] **Bench Validation:** verify parts and deliveries; test one motor/Hall path and one NFC channel.
- [ ] **Design Completion:** finish power/protection, final connectors, USB routing and mechanical fit.
- [ ] **Fabrication Review:** complete independent review, current ERC/DRC/parity and release evidence.

[Issues](https://github.com/ziyanzeng/agentdock-hardware/issues) own task discussion and assignment; [STATUS.md](STATUS.md) owns the repository's design snapshot. Claim an issue, agree on the affected files, make a focused branch and attach evidence to a PR. Before editing the same KiCad board concurrently, coordinate with the current editor. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Related projects and references

- [agentdock-firmware](https://github.com/ziyanzeng/agentdock-firmware): reserved STM32 firmware repository; no firmware implementation is claimed here.
- [agent-session-manager](https://github.com/ziyanzeng/agent-session-manager): host software. Its versioned contract governs host behavior; hardware documents do not prove current host capabilities.
- [Original electrical specification and reconciliation](docs/references/README.md): historical design input and the changes made during R1 review.
- [ST STM32G431 documentation](https://www.st.com/en/microcontrollers-microprocessors/stm32g431rb.html), [local datasheet and CAD index](components/INDEX.md), [KiCad 10 CLI manual](https://docs.kicad.org/10.0/en/cli/cli.html).

## Ownership and reuse

This is a private ECE445 team repository. No open-source license has been granted for project-owned design files. Third-party PDFs and KiCad library assets retain their original ownership and license terms; see [reference notices](components/NOTICE.md). Maintainer routing is through repository Issues; contributors and task owners are recorded in GitHub, not inferred from document authorship.
