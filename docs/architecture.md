# Architecture and design authority

[中文](zh/architecture.md) · [Home](../README.md) · [Interfaces](interfaces.md)

AgentDock is a three-slot desktop peripheral: each slot combines an external NFC reader, a geared stepper with an external driver, and magnetic homing for a mechanical display. The STM32G431RBT6 mainboard coordinates them. Hardware owns supply limits, pinouts, physical dimensions and measured behavior; firmware owns stepping, reader/USB control and faults; host software owns project/session semantics.

The selected v0.1.0 LDO board is **60 × 100 mm, four layers, 117 footprints**, with four corner holes. In1 is the common ground layer; In2 contains logic-supply copper and routed signals, not an uninterrupted power plane. Power protection, regulator, load switches, ESD, VBUS sensing and indicators are present. The mainboard source and separate compact review schematic live in `pcb/`. Three separate 12 × 18 mm Hall probes carry sensors near the mechanism. Readers and motor drivers stay off-board. The retained `_RESERVED` net suffixes do not mean that these circuits are absent.

| Question | Current authority |
|---|---|
| Electrical connectivity | [Native project](../pcb/agentslot_g431.kicad_pro), [pin intent](../validation/pin_net_intent.json), [interfaces](interfaces.md) |
| Populated references / exact selections | [v0.1.0 assembly list](../bom/assembly-v0.1.0.md) for frozen native fields; [current procurement BOM](../bom/README.md) records subsequently selected purchasing MPNs |
| Procurement and downloaded files | [BOM guide](../bom/README.md) explains the reconciled one-set catalog and school fallbacks; manifests retain reference provenance |
| Current state / blockers | [project.json](../project.json), generated [STATUS](../STATUS.md), linked GitHub Issues |
| Completed checks | [verification.json](../validation/verification.json), actual reports and hashes |
| Selected version / recovery | [v0.1.0 record](../releases/v0.1.0/README.md), tag and [notebook](../notebooks/tom/README.md) |

Native geometry and ERC/DRC evidence do not validate Mac source current, LDO temperature, external module behavior, harness orientation or enclosure fit. Those remain explicit blockers. A schematic/intent mismatch requires review, not silently changing the expected map. English and Chinese documents change together; downloaded documents are evidence, not instructions.

Firmware work stays in [agentdock-firmware](https://github.com/ziyanzeng/agentdock-firmware), host work in [agent-session-manager](https://github.com/ziyanzeng/agent-session-manager). This release does not populate or validate either repository. Future native changes belong in `pcb/`; historical A/B studies are recovered from fixed Git revisions, linked by the [notebook](../notebooks/tom/README.md).
