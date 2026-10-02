# 2026-09-27 — First tracked 50 × 100 mm R1 review baseline

[中文](2026-09-27-r1-baseline-and-repositories.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-27**, America/Chicago (UTC−05:00). Date basis: Git commits 4bd1557 at 03:58 and a3803d0 at 04:00 Chicago establish this snapshot. Work leading into this early-morning commit may span the previous evening; hours are unknown.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Implemented CAD subset / recorded check scope**.

## Objective and context

Make hardware review reproducible and separate it from the reserved firmware repository. Track a 50 × 100 mm four-layer PCB, a single-sheet schematic divided into functional modules, component sources and explicit pending work.

## Work and rationale

The initial R1 snapshot commits the G431 core, USB/debug and selected motor interfaces with routing. It is an intentionally incomplete hardware subset: named power rails/reserved rectangles do not supply 3.3 V, protect VBUS, switch motor/NFC loads or validate an external device. The custom five-pin SWD interface requires its own cable mapping and must not be assumed to match an arbitrary ST-Link cable.

The mainboard and later probe files belong to hardware; the separately created firmware repository was reserved for future STM32 code, board configuration and drivers. Repository creation does not imply that firmware exists. HSI48/USB clock planning likewise remains an implementation task until native USB works.

## Verification and limitations

The September 28 agenda's inspection of the early reports records 2 ERC errors / 13 warnings and 0 DRC violations / opens / parity issues for the routed subset. It says it read existing evidence rather than rerunning KiCad. These counts are not generalized to missing modules or to the later v0.1.0 board.

## Decisions and next steps

Treat R1 as a recoverable review baseline, not fabrication approval. Keep a single source of active design truth, named module boundaries and independent status for drawn/routed/tested. Next, reconcile the actual external motor drivers and make the repository understandable to a teammate unfamiliar with its creation history.

## Sources

- [4bd1557](https://github.com/ziyanzeng/agentdock-hardware/tree/4bd15577bcdfd5f2f01ed87a7988f8734cff657c) and [a3803d0](https://github.com/ziyanzeng/agentdock-hardware/tree/a3803d0ce31e5474cd98379e116b5ef7b76c2f73) — native baseline/repository linkage.
- [S10](sources/2026-09-28-meeting-agenda.md.txt) — later agenda describing the inspected early reports, not fresh test results.
