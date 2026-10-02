# Contributing

[中文](docs/zh/CONTRIBUTING.md) · [Home](README.md) · [Open tasks](https://github.com/ziyanzeng/agentdock-hardware/issues)

## Choose and claim work

Read [STATUS.md](STATUS.md), then use an existing Issue or open a part-selection, design-change or validation-record Issue. Record the affected module, scope, evidence needed and intended outcome. Assign yourself if you have access; otherwise request assignment in the Issue. Owners are not assumed from authorship.

Labels describe `area:*`, `type:*` and `priority:*`. P0 blocks the current design/validation milestone; P1 supports completion. Milestones are Bench Validation, Design Completion and Fabrication Review. Do not invent deadlines or close a task solely because a file exists.

## Make a focused change

```bash
git switch main
git pull --ff-only
git switch -c hw/short-description
python3 tools/hw.py status
```

Coordinate in the Issue before editing the same `.kicad_sch` or `.kicad_pcb` file as another person. Commit one coherent change. Review KiCad diffs and rendered outputs; never accept a text merge of conflicting nets or geometry without electrical review. Save/close the GUI before external edits and reload it afterward.

## Update the right sources

- Design: update native files, reviewed pin intent and both interface documents when electrical meaning changes.
- Parts: keep the current reference-level assembly list aligned with native fields; use the reconciled one-set procurement catalog and check live availability before orders. Edit `bom/catalog.json` and the matching ID in `bom/zh-CN.json`; preserve unknown prices as null. Run `python3 tools/hw.py bom` after installing the documented dependency.
- References: preserve source, applicability, retrieval result and SHA-256. A candidate file does not confirm a part.
- Status: update `project.json` with the module state, blockers and Issue links. Run `python3 tools/hw.py docs`.
- Tests: record the hardware/firmware revision, operator, setup, limits, measured result and evidence. Planned tests stay pending.
- Documentation: update the English page and its partner listed in [translations.json](docs/translations.json) together.

## Before opening a PR

- [ ] Link the Issue and explain the resulting behavior or design change.
- [ ] Show schematic/PCB or mechanical review exports when applicable.
- [ ] Run `python3 tools/hw.py check` and `python3 -m unittest discover -s tools/tests`.
- [ ] For electrical changes, run `python3 tools/hw.py verify --record`, then regenerate the status pages. Include the actual failing findings as well as successes.
- [ ] Explain firmware, procurement and mechanical effects; update both languages.
- [ ] Review the staged files for editor backups, temporary outputs and credentials.

Repository CI validates consistency, not electrical release. Current ERC is clear. Two accepted USB silk-edge warnings remain visible and make strict native `verify` exit 1. Do not suppress findings merely to turn a check green.

## Review and merge

Use a branch and pull request for team changes. Request an appropriate teammate's review for electrical or mechanical changes; a tool-generated report is not an independent reviewer. Resolve comments, update affected evidence and merge only within the maintainer's authority. GitHub uploads use SSH remotes; agents must have explicit user authorization before pushing.

## Release boundary

v0.1.0 is the maintainer-selected LDO design baseline. Version tags record reproducible design states; they do not certify fabrication or bench tests. Fabrication requires the complete circuit, exact parts, accepted stackup/current/impedance limits, independent pin and mechanical review and recorded validation. Do not create manufacturing outputs or label a design fabrication-approved while those prerequisites remain open. The [assembly and validation procedure](docs/assembly-validation.md) defines evidence to collect.

## Working records

After each hardware session, update your own notebooks directory with date, objective, decisions, calculations, completed work, evidence and next steps. Pair English and Chinese entries in the translation map. Retrospective entries record both event and actual recording dates; corrections state their date and reason. See [notebook rules](notebooks/README.md).
