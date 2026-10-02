# Getting started

[中文](zh/getting-started.md) · [Home](../README.md)

Start with [v0.1.0](../releases/v0.1.0/README.md), the [readable schematic PDF](../releases/v0.1.0/mainboard-readable.pdf), [PCB preview](../releases/v0.1.0/pcb-front.svg), [assembly list](../bom/assembly-v0.1.0.md) and [current status](../STATUS.md). Python 3.11+ is sufficient for read-only repository checks:

```bash
python3 tools/hw.py status --json
python3 tools/hw.py check
python3 -m unittest discover -s tools/tests
```

Install KiCad **10.0.6**, including standard libraries. Open `pcb/agentslot_g431.kicad_pro`; use `pcb/agentslot_g431_readability_improvement.kicad_pro` for the compact review view. Expected PCB: **60 × 100 mm, four layers, 117 footprints**. The retained basename preserves project associations. The compact view is a separate schematic, not a second PCB source; keep electrical equivalence when changing either view.

J2 uses the standard USB4085 footprint from CAD-assignment. Standard package models resolve through `${KICAD10_3DMODEL_DIR}`. Missing models indicate library setup or an unmodeled part, not a completed enclosure. Read the [interfaces](interfaces.md), coordinate shared native files and save/close stale editors before external changes.

The [BOM guide](../bom/README.md) distinguishes the current reference-level assembly list from the current one-set procurement workbook. To regenerate the catalog's exports after intentionally reconciling both language sources:

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r tools/requirements.txt
python3 tools/hw.py bom
python3 tools/hw.py bom --check
```

Windows activation: `.venv\Scripts\activate`. Edit catalog data rather than generated workbooks; use DIGIKEY_ORDER.md for required new purchases and conditional school fallbacks.

After a native design change, save and run `python3 tools/hw.py verify --record`, then `python3 tools/hw.py docs` and `python3 tools/hw.py check`. `KICAD_CLI` and `KICAD_PYTHON` override the detected CLI and matching pcbnew interpreter. Current strict verification exits 1 for two accepted USB silk-edge warnings; ERC, unconnected and parity counts are zero. Exit 2 means tool failure. Verification does not refill/save the PCB or approve fabrication.
