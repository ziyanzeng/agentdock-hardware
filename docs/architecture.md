# Architecture and design authority

[中文](zh/architecture.md) · [Home](../README.md) · [Interfaces](interfaces.md)

## System boundary

AgentDock is a planned three-slot desktop peripheral for associating NFC-tagged objects with host project state and showing state through motor-driven mechanical displays. Each slot needs an external MFRC522 reader, a geared stepper, magnetic homing and a mechanical display. The mainboard coordinates these functions through an STM32G431RBT6 in LQFP64.

Hardware owns electrical limits, connector orientation, supply sequencing, board geometry and measured behavior. Firmware owns GPIO setup, stepping, reader control, USB behavior and fault handling. Host software owns project/session semantics and the host-side protocol. See the [firmware](https://github.com/ziyanzeng/agentdock-firmware) and [host](https://github.com/ziyanzeng/agent-session-manager) repositories; neither implementation is validated by this PCB snapshot.

## Current implementation

The single A2 schematic has six visual regions. R1 imports 40 schematic footprints (including six test pads) and adds four board-only mounting holes. J3–J5 are provisional six-pin mainboard headers for the purchased external motor drivers; J6–J8 NFC connectors remain excluded pending physical selection. The four-layer substrate is 50 × 100 mm; F.Cu/B.Cu carry signals, In1 is ground and In2 is a continuous 3V3 plane. USB connector body overhang is approximately 2.51 mm.

MCU support, phase-control wiring, debug and portions of USB/NFC are present. Regulator, protected load switches, ESD/TVS, remote Hall circuits, MISO buffer and final harnesses remain incomplete. HiLetgo B07VLDSYRW and DRV5023AJELPGMQ1 are selected and ordered; see the [remote-sensor plan](remote-sensors.md). The STEP is a board placement model, not an enclosure or whole-device model. See [status](../STATUS.md) and the [review record](design-review.md).

## Sources of truth

| Question | Authority | Derived view |
|---|---|---|
| What is electrically connected? | KiCad schematic/PCB plus [reviewed pin intent](../validation/pin_net_intent.json) | [Interface explanation](interfaces.md), schematic PDF |
| What part, price or procurement state is recorded? | [English catalog](../bom/catalog.json), stable component IDs | CSV and both XLSX files |
| Where did a reference come from? | [PDF manifest](../components/reference_manifest.json), [CAD manifest](../components/cad_manifest.json) | [Component index](../components/INDEX.md) |
| What is implemented or blocked? | [Project manifest](../project.json) | README status block and STATUS.md |
| What checks actually ran? | [Verification record](../validation/verification.json), input/output hashes and native reports | Status and CI integrity checks |
| Who is working on a task? | GitHub Issues and PRs | Linked blockers in the project manifest |

A mismatch between a schematic and pin intent is a review failure, not permission to silently change one to match the other. English is canonical; Chinese team documents and BOM translations must be updated in the same change. Source document claims, candidate datasheets and example footprints are evidence with limited scope, not automatic design approvals.

## Interface boundaries

The current [pin contract](interfaces.md) defines board-side electrical names. It does not define the final keyed harness order, host wire protocol or completed firmware API. Changes to nets, active levels, supply limits or connector order require a linked Issue, corresponding English/Chinese documentation and a firmware impact note.

## Design decisions

R1 reserves PB4/PB6 for UCPD, moves motor phases to PC0–PC11, maps PA11 to USB D− and PA12 to D+, and keeps each raw reader MISO separate until isolation is selected. US5881's minimum 3.5 V supply conflicts with a direct 3.3 V sensor assumption. These corrections supersede the corresponding original-specification examples; see [decision record](decisions.md).
