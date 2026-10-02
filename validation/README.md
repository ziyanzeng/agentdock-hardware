# Verification evidence

[中文](../docs/zh/validation.md) · [Current record](verification.json) · [v0.1.0](../releases/v0.1.0/README.md)

The current root LDO project was checked with KiCad 10.0.6. Mainboard: **0 ERC errors/warnings, 0 DRC errors, 0 unconnected, 0 parity issues**, plus **two active, user-accepted USB `silk_edge_clearance` warnings**. These are not hidden by exclusions. The strict `hardware_checks_passed` aggregate remains false and `verify` exits 1. Geometry, all reviewed physical pin assignments and routing-width checks pass. The three schematic-only power flags are not physical footprints.

The Hall probe has zero ERC/DRC/unconnected/parity findings; its independent eight-pad, 12 × 18 mm, two-layer geometry/width audit passes. Physical magnetic and harness checks are still pending.

[verification.json](verification.json) binds exact design/tool inputs and outputs by SHA-256. `source_commit` gives parent provenance; hashes identify the actual checked bytes. `python3 tools/hw.py status --json` verifies freshness. After native changes run `verify --record`, then `docs` and `check`. Repository checks validate consistency, not electrical or physical acceptance.

Current visual exports: [readable main schematic](../releases/v0.1.0/mainboard-readable.pdf), [front PCB](../releases/v0.1.0/pcb-front.svg), [compact Hall view](../validation/hall-readability/README.md). Older R1 exports are available through Git history; they are not active validation inputs. The [release manifest](../releases/v0.1.0/manifest.json) records promotion, readable-view equivalence and the policy adaptation.

Ignored advisory DRC categories are listed in the native record; an absence of findings does not test disabled categories. See the dated [manufacturing review](../docs/manufacturing-review.md) for the separately submitted Gerber package and unresolved supplier screening; no bench or fabrication approval is established.
