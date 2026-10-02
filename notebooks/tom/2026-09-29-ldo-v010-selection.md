# 2026-09-29 — Promoting the selected LDO design to v0.1.0

[中文](2026-09-29-ldo-v010-selection.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-29**, America/Chicago (UTC−05:00). Date basis: 31328a9 promotes the design at 20:30 Chicago; merge 33f9a84 is stored as September 30 09:32 +08:00, which is September 29 20:32 Chicago. The timezone conversion explains the apparent date discrepancy.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Maintainer decision / release implementation / software verification**.

## Objective and decision

After reviewing the USB and NFC reasoning, Tom selected the latest LDO design as v0.1.0 and authorized the PR/merge. Promote it into the canonical `pcb/` location so collaborators have one mainboard entrypoint rather than needing to select an option folder.

## Work completed

The selected board and source/readable schematic views were copied from e58c9d9 into the root PCB project without changing geometry, nets or electrical content. The release manifest records the promotion hashes. The board is 60×100 mm, four copper layers, with 117 footprints including four board-only holes. Three 12×18 mm Hall probes are separate designs/assemblies, not physical sensor components mounted on the mainboard.

The included power chain now covers the seven functions omitted by the pre-power freeze. Motor drivers and NFC readers remain external; mainboard headers, buffers, switches, sensing and protection connect them. No firmware implementation is implied by the release.

## Validation and limits

Native verification includes ERC, DRC/connectivity/parity, outline, independent pin intent and probe checks. Two accepted USB silkscreen/edge warnings remain visible rather than hidden by exclusions. Local width exceptions are bounded to specific geometry; auditing 34 additional ground stubs brought the recorded total to 179 without changing copper. Repository integrity and CAD checks are distinct from physical/manufacturing acceptance.

The ≤0.2 A sustained LDO review limit remains conditional on actual thermal/load measurement. Mac source permission, three-motor operation, startup/reverse leakage, module reset bias, NFC coexistence, harness orientation, USB stackup and mechanical fit remain open. A version label is a design milestone, not fabrication authorization.

## Next steps

Reconcile purchasing for this exact design, then independently review manufacturing rules and two-board handoff. Preserve the release tag/hash manifest. Future design changes require a new traceable revision; the October cleanup is limited to repository organization, not a silent v0.1.0 circuit change.

## Sources

- [Promotion record](https://github.com/ziyanzeng/agentdock-hardware/blob/31328a922acdc79c5336db08279f89a3631b54bd/releases/v0.1.0/README.md).
- [Immutable release manifest](https://github.com/ziyanzeng/agentdock-hardware/blob/33f9a84da829732c5e2d785affbf45659f0e3aff/releases/v0.1.0/manifest.json).
- [Ground exception audit](https://github.com/ziyanzeng/agentdock-hardware/blob/33f9a84da829732c5e2d785affbf45659f0e3aff/releases/v0.1.0/ground-escape-audit.json).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
