# Historical designs and records

Use the current [v0.1.0](../bom/v0.1.0/README.md) or [v0.2.0](https://github.com/ziyanzeng/agentdock-hardware/blob/hw/v0.2.0-voice/bom/v0.2.0/README.md) BOM for assembly. This directory preserves superseded material, not additional active designs.

| Material | Why retained |
|---|---|
| [Power studies](proposals/power-options/README.md) | Buck/LDO comparison, promotion source and intermediate reviews |
| [Voice A/B/C proposal](proposals/voice-control/README.md) | Original tradeoffs; 16-pin wiring and early pin choices are superseded |
| [Legacy BOM](legacy-bom/README.md) | Original catalog IDs, sourcing decisions and old exports |
| [Original order 348739](legacy-bom/order-348739.json) | Ten MPNs / thirteen pieces; purchase and receipt evidence |
| [Old school request](legacy-bom/request-form/README.md) | Historical proposed quantities/substitutions; current route is Find at school |
| [Relocation manifest](manifest.json) | Original path, new path, SHA-256 and preserved original copy |

`frozen-inputs/` retains exact original bytes for baseline checks and replaced pages. Relative links inside these immutable copies retain their old context; use the navigable reading copies above or the source-commit snapshot recorded in the manifest. The original 46 baseline hashes are unchanged. Native CAD was not edited. This main checkout contains only the v0.1.0 active CAD.

Tom's [design notebook](../notebooks/tom/README.md) remains active and records the reasons **before** relocation. Historical branches use `archive/`; main and the versioned voice branch remain the two active workstreams. No history is force-pushed or discarded.
