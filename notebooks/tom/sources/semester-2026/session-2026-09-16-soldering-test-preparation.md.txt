# 2026-09-16 — Preparing LED and USB checks before motor tests

[中文](2026-09-16-soldering-test-preparation.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-16**, America/Chicago (UTC−05:00). Date basis: S02 explicitly says its generated-code baseline is September 16 and file times agree. The reference testing handout was present earlier; no September 13 physical session is inferred.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Test preparation / recorded software check**.

## Objective and background

Prepare tests for the course soldering board that isolate power/debug, basic firmware and USB reception before connecting a motor. These teaching-board examples are not AgentDock firmware.

## Work and reasoning

Two separate C-file sets were prepared: LED1 toggles every 500 ms; the USB version preserves that heartbeat and maps `L`/`R` commands to LED2/LED3 while motor enables remain low. This distinguishes serial command reception from an unverified motor phase sequence. The prepared Python utility runs on the Mac and selects `/dev/cu.*`; firmware runs on the MCU. A terminal “Sent” message is only host-side write evidence.

**Table TEST-1 — prepared diagnostic sequence:**

| Stage | Intended observation | What it cannot establish |
|---|---|---|
| Power and SWD | Correct rails and debug connection | USB enumeration |
| LED heartbeat | Program advances beyond initialization | USB reception or motor motion |
| USB L/R | Corresponding board LED changes | Correct coil wiring or loaded torque |
| Motor phase test | Physical opposite-direction movement | Three-slot system reliability |

S02 warns that an example comment uses PB0 while the generated LED mapping uses PB4; code and schematic must be reconciled. It also distinguishes the ST-Link supply/reference wiring and notes the 8 MHz HSE / 48 MHz clock dependency.

## Verification and limitations

The retained record says both C variants compiled and linked using the installed ARM GCC in temporary copies, and the Python syntax/key parsing was checked. It explicitly says no physical board was connected. These are recorded software checks; they were not rerun during this reconstruction and do not prove LED operation, enumeration or reception.

## Decision and next steps

Use staged diagnostics and protect the original project from duplicate backup `.c` files. Obtain actual motor/driver wiring before choosing a phase sequence. Preserve the distinction between host write, device response and completed mechanical action in the later product interface.

## Sources

- [S02](sources/2026-09-16-testing-preparation.md.txt) — prepared procedures and the explicit software-only verification statement.
