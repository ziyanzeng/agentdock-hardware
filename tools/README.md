# Hardware tools

[中文](../docs/zh/tools.md) · [Setup](../docs/getting-started.md) · [Agent entry](../AGENTS.md)

Run from any working directory using the path to `hw.py`; it locates the repository relative to itself. Python 3.11+ is the supported public runtime. Standard-library commands do not need KiCad or workbook dependencies.

| Command | Inputs and output | Writes |
|---|---|---|
| `python3 tools/hw.py status --json` | Schema v1: revision, modules, blockers, paths, evidence freshness/counts | None |
| `python3 tools/hw.py check` | Links, translations, BOM outputs, reference hashes, generated summaries, current evidence | None |
| `python3 tools/hw.py bom` | Native CAD → current versioned JSON/CSV/Markdown BOMs | `bom/v*/` outputs |
| `python3 tools/hw.py bom --check` | Compare BOM outputs and input/reference integrity | None |
| `python3 tools/hw.py docs` | Project state + verification → both status pages and README status blocks | Generated Markdown sections |
| `python3 tools/hw.py docs --check` | Detect generated document drift | None |
| `python3 tools/hw.py verify --json` | Run native ERC/DRC and geometry/pin-intent checks; report JSON | Temporary reports only |
| `python3 tools/hw.py verify --record` | Same checks plus bound evidence | Current validation JSON files |

Exit codes: **0** completed successfully, **1** actual findings or drift, **2** command/tool failure. `status` is informational and returns 0 even when it reports incomplete hardware. For v0.1.0, native `verify` returns 1 because two accepted USB silk-edge warnings remain active; ERC is clear. Repository `check` can pass when those findings are accurately recorded.

## Evidence contract

`status --json` has `schema_version: 1`; `evidence.freshness` is `current`, `stale`, `damaged` or `missing`. Input hashes include native design files, project footprint library, pin intent and verifier code. Changed constraints invalidate the record. Output hashes bind native reports. `source_commit` is provenance, while file hashes identify the exact checked bytes including uncommitted changes.

`verify` checks the KiCad version, runs ERC, DRC with schematic parity, then geometry through matching `pcbnew`. It refuses a new record if inputs change during the run or any report is absent. It does not refill zones, save the design, waive findings or certify physical hardware. Inspect the ignored advisory categories in the output.

Set `KICAD_CLI` and `KICAD_PYTHON` to override discovery. KiCad 10.0.6 is pinned for comparable evidence; version upgrades require a reviewed dependency/evidence change.

## Current PCB-reference BOMs

`python3 tools/bom_versions.py` writes the versioned JSON/CSV/Markdown views; `--check` performs a read-only native-CAD, package-family, frozen-baseline and generated-output check. [Assembly entrypoint](../bom/INDEX.md). Do not edit generated tables by hand or reuse old catalog IDs as silk labels.

`tools/bom_workbooks.mjs` creates the two bilingual Excel workbooks with the bundled `@oai/artifact-tool` Node package. Run `node tools/bom_workbooks.mjs /absolute/path/to/repository` in an environment where that package resolves. It renders each sheet under ignored `.local/bom-review/`; inspect those previews and the highlighted C23 rows. It does not alter CAD or original order files. On this Mac, the Codex bundled runtime supplies the package; no external installation is needed. The portable JSON/CSV audit uses only Python's standard library.

The first-column key is the PCB reference, qualified by the Board column. Fitted/DNP/features, external supplies and per-MPN procurement history have distinct roles. Missing receipt counts remain blank. P2 quantities do not consume P1 inventory without an explicit allocation record.

## Historical catalog export

Install `tools/requirements.txt` in a virtual environment. `openpyxl==3.1.5` is the only export dependency. CSV/XLSX share one normalized row model. Prices remain numeric or missing; formulas compute unit and allocated prices. Simple cached results support file preview, and Excel recalculates on open. XLSX byte identity is not required: integrity checks compare values rather than ZIP timestamps.

## Regression tests and CI

```bash
python3 -m unittest discover -s tools/tests
python3 tools/hw.py check
```

CI runs on pull requests, pushes to main and manual dispatch. It checks data, links, translation pairing, generation drift and evidence integrity. It does not install KiCad or run electrical checks; those use the native local toolchain. No CI step pushes changes or uses a personal GitHub token.

`acquire_references.py` is an explicit download utility. It retries entries from the existing manifest and preserves successful files and their provenance. Run it only when refreshing reference files is intended; normal checks never download anything. Historical one-shot CAD/BOM scripts remain outside tracked sources in local ignored storage and are not part of the supported workflow.

Native geometry verification also audits actual track widths against `pcb/routing-policy.json`, including 179 individually bounded local supply/ground/package segments. Of these, 34 existing ground stubs were explicitly audited when promoting the LDO design; see `releases/v0.1.0/ground-escape-audit.json`. This prevents narrow power routing from being accepted merely because clearance DRC passes.

DRC summaries distinguish active findings from individual exclusions. The full native report retains excluded findings and comments. KiCad `--severity-all` can return exit 5 for approved exclusions; that actual exit code is preserved rather than presented as zero.

`verify --record` also runs Hall-probe ERC, DRC/parity and an independent eight-pad/12×18mm/two-layer/width audit. Probe results are stored under `hall_probe` in `validation/verification.json`; native reports use `hall_probe_*.json`. Any probe finding prevents a hardware-check pass.

Historical catalog inputs and exports are retained under `archive/`; `repository_paths.py` resolves their immutable source locations. `hw.py bom` now generates the current PCB-reference tables. Rebuild Excel with `bom_workbooks.mjs`. The archive manifest verifies retained bytes; navigable archive pages have rebased links, and original pages retain their historical context. / 旧表和原始证据归档保留；现行 BOM 按实板丝印生成。

Artifact Tool writes the grouped-view formulas and formatting. `bom_outline.py` adds only native Excel row-outline attributes and verifies that cell contents stay unchanged. Summaries sit above their details, initially collapsed. Regression checks reconcile every group with the CAD-derived quantity. See [Microsoft outline documentation](https://support.microsoft.com/en-us/excel/outline-group-data-in-a-worksheet).
