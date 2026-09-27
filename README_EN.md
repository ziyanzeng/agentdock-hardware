# AgentDock Hardware

R1 is a 50 × 100 mm, four-layer review board. Native DRC reports 0 violations, 0 unconnected items and 0 schematic parity issues for the imported subset. ERC remains 2 errors and 13 warnings because the power path and reserved interfaces are incomplete. No physical tests or fabrication release have occurred.

- [Design progress and pending decisions](DESIGN_PROGRESS_EN.md)
- [BOM workbook](ECE445_BOM_EN.xlsx) and [CSV](BOM_EN.csv)
- [Pin assignment and system interfaces](PIN_ASSIGNMENT_PLAN_EN.md)
- [Assembly and validation record](ASSEMBLY_AND_VALIDATION_EN.md)
- [Component sources and download status](components/FILE_INDEX_EN.md)
- [Schematic PDF](reports/agentslot_g431_schematic.pdf), [PCB layout PDF](reports/PCB_LAYOUT_R1.pdf) and [R1 STEP](mechanical/agentslot_g431_R1_placement.step)

## Open and update

Open `agentslot_g431.kicad_pro` in KiCad 10.0.6 with its standard libraries installed. The existing KiCad basename is retained so schematic/board links stay stable. `fp-lib-table` loads the local `AgentDock.pretty` USB footprint. Only its off-board silk differs from the bundled USB4085 footprint; pads and pin numbering are unchanged. Exact USB ordering code remains pending.

```text
agentdock-hardware/
  agentslot_g431.kicad_pro / .kicad_sch / .kicad_pcb
  ECE445_BOM_EN.xlsx / ECE445_BOM_ZH.xlsx
  BOM_EN.csv / BOM_ZH.csv
  DESIGN_PROGRESS_EN.md / DESIGN_PROGRESS_ZH.md
  PIN_ASSIGNMENT_PLAN_EN.md / PIN_ASSIGNMENT_PLAN_ZH.md
  ASSEMBLY_AND_VALIDATION_EN.md / ASSEMBLY_AND_VALIDATION_ZH.md
  AgentDock.pretty/       # project USB footprint
  components/            # original specification, PDFs, package CAD, manifests
  mechanical/            # current board STEP and future enclosure CAD
  reports/               # current ERC, DRC, PDF, netlist, hashes
  scripts/               # current design verification utility
```

Root documents are the main entry points. Keep English and Chinese synchronized. Selection, procurement, reference download, schematic, routing and physical validation are independent statuses. Update `components/bom_catalog.json` and its English translations together with both BOM/CSV variants; do not rerun old one-shot generators over later edits. When editing in KiCad, close/reload stale editors before replacing files externally.

Git ignores editor locks, local preferences/history, runtime links, preview caches, archived scripts and routing experiments. Final validation evidence, source PDFs/DOCX, current STEP, BOMs and native KiCad files are tracked. The former adjacent `components` path remains a local compatibility symlink; canonical data now lives in this repository.

Firmware is tracked separately in `agentdock-firmware`, intentionally empty at this stage. Its future scope is the STM32 project, board configuration, motor/NFC/Hall drivers, USB firmware and programming/debug documentation.

Private repositories: [hardware](https://github.com/ziyanzeng/agentdock-hardware) and [firmware](https://github.com/ziyanzeng/agentdock-firmware). Hardware tracks the R1 review baseline; firmware has no committed content.
