# Architecture and design authority

[中文](zh/architecture.md) · [Home](../README.md) · [Interfaces](interfaces.md)

## System boundary

AgentDock is a planned three-slot desktop peripheral for associating NFC-tagged objects with host project state and showing state through motor-driven mechanical displays. Each slot needs an external MFRC522 reader, a geared stepper, magnetic homing and a mechanical display. The mainboard coordinates these functions through an STM32G431RBT6 in LQFP64.

Hardware owns electrical limits, connector orientation, supply sequencing, board geometry and measured behavior. Firmware owns GPIO setup, stepping, reader control, USB behavior and fault handling. Host software owns project/session semantics and the host-side protocol. See the [firmware](https://github.com/ziyanzeng/agentdock-firmware) and [host](https://github.com/ziyanzeng/agent-session-manager) repositories; neither implementation is validated by this PCB snapshot.

## Current implementation

The single A2 mainboard schematic has seven visual regions. R1 imports 74 schematic footprints (including six test pads) and adds four board-only mounting holes, for 78 footprints. J3–J5 connect the purchased external motor drivers, J6–J8 connect external NFC readers and J9–J11 connect remote Hall probes; these generic header footprints are present while exact mating parts remain candidates. The four-layer substrate is 50 × 100 mm. In1 is ground; In2 contains logic-supply copper and routed power/signal tracks, so it is not a continuous 3V3 plane. USB connector body overhang is approximately 2.51 mm.

MCU support, motor phase interfaces, debug, basic USB connections, NFC MISO buffering, Hall input conditioning, reset and indicator circuits are drawn and routed. R3–R14 form a compact three-column by four-row motor pull-down grid. A separate 12 × 18 mm two-layer Hall probe candidate carries the sensor and local decoupling. HiLetgo B07VLDSYRW and DRV5023AJELPGMQ1 are selected and ordered; see the [implementation record](sensor-implementation.md) and [remote-sensor plan](remote-sensors.md). Regulator, protected load switches, ESD/TVS, VBUS sensing, bulk capacitors and final harness selection remain open. STEP files represent board placement, not an enclosure or whole-device model. See [status](../STATUS.md) and the [review record](design-review.md); this partial design is not fabrication ready.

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

R1 reserves PB4/PB6 for UCPD, moves motor phases to PC0–PC11 and maps PA11 to USB D− and PA12 to D+. Each reader's raw MISO reaches a separate SN74LVC125AD buffer channel; its active-low output enable follows that reader's CS. The buffer is a drawn candidate awaiting procurement and bench validation. DRV5023AJELPGMQ1 replaces the earlier US5881 example, whose minimum 3.5 V supply conflicts with a direct 3.3 V sensor assumption. These corrections supersede the corresponding original-specification examples; see [decision record](decisions.md).
