# 2026-10-01 — Repository cleanup and September notebook reconstruction

[中文](2026-10-01-repository-cleanup-and-notebook-reconstruction.zh-CN.md) · [September index](README.md)

**Contemporary work record, written 2026-10-01, America/Chicago.** Tom authorized the plan; Codex performed file review, organization, retrospective drafting and automated checks. No physical lab work or teammate attendance is claimed.

## Objective and boundaries

Keep LDO v0.1.0 as the sole mainboard on local main, separate active native design, current engineering docs and dated design history, and reconstruct September hardware/whole-device decisions with honest provenance. Other ECE445 directories were read-only evidence. No remote push, PR or merge is part of this authorization.

## Work and reasoning

First preserve prior one-set BOM and procurement/reference work in commit `26543f0`. Then commit the cleanup as `cc61f56`: remove superseded Buck/duplicate LDO projects, one-shot scripts, stale routing outputs and the old 50×100 mm STEP; migrate current power datasheets, USB review evidence and Hall readability sources. Git tags/fixed commits preserve recovery without a second obsolete engineering tree on main. The legacy local library name is retained where native hashes depend on it.

Current docs now lead through architecture, interfaces, selected power, USB, motors/sensors and assembly/validation. Source-selection histories are in 24 September entries, each paired in English/Chinese; the actual reconstruction date is October 1. Seventeen source records include necessary external-project copies/excerpts and original paths, metadata and hashes. The other two notebook directories received placeholders only. A future-session template and contribution rules require dated corrections and explicit evidence categories.

BOM workbook changes were confined to the eight moved power-reference paths in each language. The authoring/render workflow was inspected, and unaffected workbook parts/cells were preserved. Current circuit values, copper, pins, release tag and release manifest were not edited. Twenty-seven ignored obsolete proposal UI/cache/history files were retained under `.local/september-closeout/retired-proposal-settings` after host inspection found no running KiCad process; they are not source-control content.

## Checks and limitations

Repository consistency and its 13 regression tests passed. Native verification was rerun; a sandbox DRC process initially crashed, then the host-context run completed with the known two accepted USB silk findings, zero opens/parity problems and zero ERC errors/warnings. Strict verification therefore returns a finding status, not an all-clear manufacturing result. Hall relocation passed ERC and normalized three-net component/pin equivalence; original native and release hashes were checked.

Final reconstruction evidence checks verify bilingual pairing, source hashes, fixed Git targets, repository links and workbook paths. See the [cleanup audit](../../validation/notebook-reconstruction.json) for exact counts/hashes. These are software/document checks. All previously open physical/manufacturing gates remain open; the PCBWay note is the September 30 pending/unpaid snapshot, not today's status.

## Decisions and next steps

Integrate the three local commits into local main after validation; retain the original tags and SSH remote. Do not push. Continue hardware work from `pcb/`, current explanations from `docs/`, and session records from the owner's notebook. Ask each team member to review their attributed contributions and supply missing measurements/minutes with actual dates rather than silently filling gaps. Future corrections should append date, reason and superseding evidence.

## Sources

- [BOM preservation](https://github.com/ziyanzeng/agentdock-hardware/commit/26543f072cd5dbadcf1f1195b48e45b12b0d951d) — local-only commit at this record; remote URL becomes accessible only if later published.
- [Migration manifest](../../validation/repository-migration.json), [Hall relocation check](../../validation/hall-readability/relocation-check.json), [current verification](../../validation/verification.json).
- [Source provenance](sources/manifest.json), [coverage and limits](sources/coverage.json), [recording template](TEMPLATE.md).
