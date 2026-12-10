# 2026-09-08 — Learning the course schematic and PCB workflow

[中文](2026-09-08-cad-methods.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-08**, America/Chicago (UTC−05:00). Date basis: S01 guide has September 8 creation/update times; no contemporaneous session log establishes exact working hours. This date identifies the surviving guide, not completion of every tutorial exercise.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Proposal / document preparation**.

## Objective and context

Establish a reproducible KiCad workflow before designing AgentDock. The course board is a teaching reference, not the selected project circuit. Its supplied schematic later identifies STM32F103C8Tx and L293D; these must not be mistaken for the eventual G431 and external ULN2003 boards.

## Discussion and reasoning

The guide organizes symbols into functional blocks, puts related resistors/capacitors near their pins and uses labels across longer connections. Ground uses the schematic power symbol. This makes the electrical relationship visible without drawing every inter-module connection across the page. Symbol, footprint and 3D model serve different roles; a visually plausible model alone does not verify pin numbering.

**Figure CAD-1 — reconstructed workflow from S01:**

```mermaid
flowchart LR
  S[Grouped schematic] --> E[ERC and pin review]
  E --> F[Assign exact footprints]
  F --> P[Update PCB and place groups]
  P --> R[Route and inspect ground return]
  R --> D[DRC and visual review]
```

## Work completed and verification

An explanatory Chinese workflow document exists. It provides operational guidance for schematic editing, footprints, board layout and checking. This record does not claim fabrication, soldering, firmware execution or passing physical tests on September 8. A later submitted design provides stronger evidence of concrete footprint choices.

## Decisions and next steps

Use the course method as a review standard: short local wires, clear module boundaries, dedicated ground symbols, explicit electrical checks and visual inspection. Recheck each reference against AgentDock's actual parts instead of copying the teaching circuit unchanged. Continue with the submitted assignment snapshot and extract the reusable USB, LED and test-pad choices.

## Sources

- [S01](sources/2026-09-08-cad-guide.md.txt) — original guide; times and hash in [source ledger](sources/manifest.json).
- [S14](sources/2026-09-11-cad-symbol-excerpt.txt) — later submitted schematic excerpt, used only to identify the teaching-board parts.
