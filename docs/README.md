# Documentation map

> Current starting point: [v0.1.0 LDO release](../releases/v0.1.0/README.md), [assembly list](../bom/assembly-v0.1.0.md), [interfaces](interfaces.md). Design-review/decision pages marked historical preserve R1 work; STATUS and root PCB describe the current design.

[中文](zh/index.md) · [Project home](../README.md)

| Read in this order | What you learn |
|---|---|
| [Architecture](architecture.md) | Device purpose, repository boundaries and source-of-truth rules |
| [Current status](../STATUS.md) | Implemented modules, blockers and current evidence |
| [Getting started](getting-started.md) | Clone, review, open KiCad and run tools |
| [Interfaces](interfaces.md) | MCU pin map, supply/clock policy and logical connectors |
| [Design review](design-review.md) | R1 layout constraints, known omissions and design history |
| [Decisions](decisions.md) | Accepted directions and still-pending implementation details |
| [Assembly and validation](assembly-validation.md) | Inspection, bring-up and bench evidence requirements |
| [Contribution workflow](../CONTRIBUTING.md) | Claim tasks, edit, verify and review |
| [Original references](references/README.md) | Supplied documents and reconciliation |

English is canonical. [translations.json](translations.json) pairs team pages with their Chinese versions; update both within one change. Third-party references retain their original language and ownership.

- [Motor photo inspection and six-pin harness](motor-interface.md)
- [Actual track widths, USB selection and test points](routing-widths.md)
- [Mac power budget, motor retention and school-stock review](power-feasibility.md)

- [Purchased NFC readers, remote Hall probes and reset recovery](remote-sensors.md)

- [NFC, Hall and simple peripheral implementation](sensor-implementation.md)
