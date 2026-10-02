# 2026-09-29 — Short-wire groups, real ground symbols and Hall readability

[中文](2026-09-29-compact-schematic-review.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-29**, America/Chicago (UTC−05:00). Date basis: fd144eb at 15:41 records the mainboard compact view; the Hall verification report is 20:50 UTC / 15:50 Chicago. The Hall result was subsequently included in e58c9d9.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Presentation implementation / CAD equivalence / software check**.

## Objective and context

Improve TA/team review without modifying the electrical source or PCB. The first “more wires” view still had long routes and too much separation between related parts. Tom clarified that readability means compact groups, not eliminating all labels within a module.

## Changes and reasoning

A separate `_readability_improvement` schematic keeps the source association while regrouping local circuits. The MCU view follows the course convention: short related supply/reset/decoupling groups, clear pin labels and labels for long connections. Dedicated `power:GND` symbols replace bare GND text wherever grounding is intended. Submodules remain distinct on one sheet.

The Hall probe received its own compact copy: connector, sensor and local bypass capacitor remain a three-component circuit; long connections can use labels, while local power and ground groups use short wires. Optional mainboard C12–C14 remain DNP; there are not three extra required filter capacitors to populate on each probe.

## Verification and limits

The mainboard review record compares electrical net membership, covering 91 nets, rather than judging only the appearance. Hall comparison preserves all component-pin membership with three electrical nets and zero ERC errors/warnings. Changing `/GND` to `GND` in the Hall review view reflects the global power symbol, not a changed conductive connection. The original Hall PCB/source hashes were preserved in the historical report.

These are CAD equivalence and presentation results. They do not verify actual sensor polarity, cable noise, assembly or RF performance. A clean drawing and ERC alone cannot prove the device works.

## Decision and next steps

Keep both source and readable view explicitly named, with one active PCB. Any later electrical edit must keep their normalized nets equivalent. Use the compact mainboard for TA review and carry any substantive correction back into both views. The later October 1 relocation check tests library resolution and equivalence again without changing native bytes.

## Sources

- [Mainboard readability check](https://github.com/ziyanzeng/agentdock-hardware/blob/fd144ebc34c4d480fd6ad415f9d136203a4489a5/proposals/power-options/option-b-ldo/review/readability_improvement/verification.json).
- [Historical Hall comparison](https://github.com/ziyanzeng/agentdock-hardware/blob/e58c9d9165a7d95c75cb9c38b43090f043e40565/proposals/hall-probe-readability/review/verification.json).
- [October 1 relocation check](../../validation/hall-readability/relocation-check.json) — a later check, not a September experiment.
