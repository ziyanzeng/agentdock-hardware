# 2026-09-17 — Seven subsystem boundaries and the return to 5 V USB power

[中文](2026-09-17-architecture-and-5v-revision.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-17**, America/Chicago (UTC−05:00). Date basis: S04/S05 have dated bodies; the 5 V revision S06 was saved September 17. Word core metadata can inherit September 14 template dates, so body/version and filesystem agreement take precedence.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Proposal / rejected alternative / design decision**.

## Objective and context

Make the proposal internally consistent across host software, the device, mechanics and its power source. Candidate-part research temporarily explored a 12 V bipolar-motor route, which conflicted with the desired one-cable desktop peripheral.

## Alternatives and decision

S05 considered a NEMA17/Adafruit 324 motor, A4988 or TMC2209 STEP/DIR driver, STM32L476RG and ST NFC front ends. These were research candidates, not purchases. The same day's 5 V revision restored a single qualified computer USB-C data/power connection, with no 12 V adapter or boost stage. The reference motor became TS-24BYJ48A-25, a geared five-wire unipolar motor; this required four low-side phases, not the old bipolar driver topology.

**Table SYS-2 — logical responsibilities (not seven separate PCBs):**

| ID | Responsibility |
|---|---|
| S1–S3 | ASM state, host adapter/checkpoint, authorization/context reference |
| S4 | NFC reading/writing and physical slot association |
| S5 | MCU USB, timing, sensor and actuator control |
| S6 | Fixed card holder plus independent flip mechanism |
| S7 | USB input qualification, protected 5 V distribution and 3.3 V logic |

The display vocabulary converged on red/error, blue/waiting, yellow/warning, green/running and white/idle. Four-to-five-metre visibility and transition timing were proposal targets, not observations.

## Work and verification

Architecture-review text, component comparisons and revised proposal files survive. They establish what was considered and rejected. They do not establish a built five-state mechanism or a qualified 3 A USB source. The 120 Ω ±10%, 1:25 reference motor specification must not later be applied to the purchased 28BYJ48 lot without rechecking.

## Open questions and next steps

Confirm MCU signal count, tag memory/library support, loaded torque and homing. Keep the power requirement as 5 V while separately proving current permission from the eventual port. The September 18 calculation supplies the next quantitative MCU/motor review.

## Sources

- [S04](sources/2026-09-17-architecture-review.md.txt) — architecture review.
- [S05](sources/2026-09-17-component-options.md.txt) — superseded 12 V candidate report; its later warning banner is not an earlier decision timestamp.
- [S06](sources/2026-09-17-5v-proposal.txt) — 5 V revision text with DOCX metadata in the source ledger.
