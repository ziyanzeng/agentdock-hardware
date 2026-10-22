# Prototype 2 modular voice development

[中文](README.zh-CN.md)

Development branch: `hw/prototype2-modular-voice`. Base: `460e6fa`. Original Prototype 1 CAD and procurement files are immutable for this iteration. `baseline.json` records their hashes.

Mainboard is initially an exact byte copy. Voice A, Voice C and the digital microphone carrier will be independent native KiCad projects. A and C are swapped with power disconnected; one external USB-C connection. No fabrication or physical validation is claimed.

Milestones: baseline copy; references/BOM; schematics; placement; routing; native verification and review. Each milestone receives a separate commit. Main merge requires later user review.
