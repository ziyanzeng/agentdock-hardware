# Getting started

[中文](zh/getting-started.md) · [Home](../README.md)

## Read without installing CAD

Clone with SSH as shown in the README. Python 3.11+ is sufficient for `status`, `check` and the regression tests. Start with [STATUS.md](../STATUS.md), [schematic PDF](../validation/agentslot_g431_schematic.pdf), [PCB PDF](../validation/PCB_LAYOUT_R1.pdf) and [BOM](../bom/README.md).

```bash
python3 tools/hw.py status --json
python3 tools/hw.py check
python3 -m unittest discover -s tools/tests
```

## Open and edit the design

Install KiCad **10.0.6** with its symbol, footprint and 3D libraries. Open `pcb/agentslot_g431.kicad_pro` through the KiCad project manager, then open its schematic and PCB. The `agentslot_g431` basename is retained to preserve project associations. J2 resolves directly through the standard `Connector_USB` library using the CAD-assignment USB4085 footprint; no custom USB footprint library is needed. Standard package models use `${KICAD10_3DMODEL_DIR}`.

Checkpoint: one A2 schematic, a 50 × 100 mm four-layer board, 44 footprints including four proposed holes. Missing standard 3D models indicate an incomplete library installation, not a missing custom enclosure model. The whole-device enclosure has not been designed here.

Before editing, read the [interface contract](interfaces.md) and coordinate the affected file in an Issue. Save/close stale editors before an external change and reopen from the new path. Do not save an old root-path project window over the migrated project.

## Generate the BOM

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r tools/requirements.txt
python3 tools/hw.py bom
python3 tools/hw.py bom --check
```

Windows activation is `.venv\Scripts\activate`; use the same Python commands afterward. No Codex runtime, local dependency symlink or cloud service is required. Edit [catalog.json](../bom/catalog.json), not the workbook output.

## Refresh electrical evidence

Save the native design, then run `python3 tools/hw.py verify --record`. `KICAD_CLI` and `KICAD_PYTHON` can point to the CLI and a Python interpreter with matching `pcbnew`; the standard Mac install is detected. On other systems explicitly configure them if they are not on PATH. The current ERC findings produce exit 1 while still recording completed checks. Tool errors produce exit 2 and do not replace the current record.

Then run `python3 tools/hw.py docs` and `python3 tools/hw.py check`. See [tool contracts](../tools/README.md) for output fields and failure behavior. Verification does not refill/save the PCB or automatically approve fabrication.
