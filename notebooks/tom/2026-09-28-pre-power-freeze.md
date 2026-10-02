# 2026-09-28 — Freezing the incomplete power baseline before experiments

[中文](2026-09-28-pre-power-freeze.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-28**, America/Chicago (UTC−05:00). Date basis: Git 64f5387 at 23:44 and tag r1-pre-power-tbd-20260928 provide a firm baseline date. Later options are September 29 work, despite following the same overnight discussion.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Decision / committed baseline / explicit incompleteness**.

## Objective and context

Preserve the working sensor/motor-interface baseline before adding uncertain power circuits, so independent candidate designs can be compared and reverted. Tom first authorized NFC/Hall and simple peripherals while power selection awaited discussion.

## Decision and recorded scope

**Table FREEZE-1 — seven omitted functions in the frozen board:**

| Missing function | Why a routed reservation was insufficient |
|---|---|
| 3.3 V regulator and its capacitors | Part/stability/thermal design not frozen |
| VBUS input protection | Limit, overvoltage, reverse blocking and package choice unresolved |
| Motor power switch | Three-motor load, default-off and fault behavior unresolved |
| NFC power switch | Inrush, discharge and signal back-power sequencing unresolved |
| USB/CC/Hall ESD protection | Exact clamps and placement not complete |
| Motor energy-storage capacitor | Capacitance, inrush and mechanical size not chosen |
| VBUS presence detection | Safe interface and MCU pin not implemented |

The tag preserves the actual absence of these functions. It does not mean the later LDO board also lacks them. The team needed material that could be discussed with the TA: parts, suppliers, calculations, schematic, layout and explicit limits for each option.

## Work, verification and limitation

The frozen native project and bilingual TBD record are committed. The snapshot supports rollback and comparison; any check pass applies only to included circuitry. There is no assembled power supply or physical test result. Old `TBD.md` is therefore historical evidence, not today's pending-module list.

## Next steps

Branch independent Buck and LDO studies from the same frozen basis. Preserve the original pin/group logic and document why changes are needed. Track circuit inclusion, connectivity and manufacturing readiness as separate outcomes. Later main cleanup will remove superseded projects from the active tree while retaining this tag and fixed commit evidence.

## Sources

- [Frozen missing-circuit record](https://github.com/ziyanzeng/agentdock-hardware/blob/64f5387a74b294624bb5d7ed6e6e8279c9d18dc1/TBD.md).
- [Frozen baseline manifest](https://github.com/ziyanzeng/agentdock-hardware/blob/64f5387a74b294624bb5d7ed6e6e8279c9d18dc1/validation/baselines/r1-before-power-tbd.json).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
