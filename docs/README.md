# Documentation map

[中文](zh/index.md) · [Project](../README.md) · [Design notebook](../notebooks/tom/README.md)

These pages describe the selected **LDO v0.1.0**. Read the notebook for the sequence of proposals, rejected options and implementation changes.

| Read in order | Purpose |
|---|---|
| [Architecture](architecture.md) and [getting started](getting-started.md) | System boundary, design authority and tools |
| [Interfaces](interfaces.md) | Pin, rail and harness contract |
| [Power](power-feasibility.md) | LDO limits, protection, load calculations and sequencing |
| [USB](usb.md) | Type-C Rd, data routing and remaining checks |
| [Motors](motor-interface.md), [remote sensors](remote-sensors.md), [NFC reset](nfc-reset.md) | External modules, Hall probes and GPIO behavior |
| [Routing and test points](routing-widths.md) | Width policy and measurement access |
| [Assembly and validation](assembly-validation.md), [manufacturing review](manufacturing-review.md) | Inspection, test and dated supplier-audit state |
| [Current decisions](decisions.md), [status](../STATUS.md) | Selected outcomes and open work |
| [Source references](references/README.md), [component files](../components/INDEX.md), [BOM](../bom/README.md) | Original specifications and current procurement |

English is canonical; [translation map](translations.json) pairs the Chinese documents. Historical evidence uses fixed Git revisions rather than obsolete live project copies.
