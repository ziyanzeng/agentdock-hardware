# 2026-09-28 — Mac USB power and the need to prove unpowered retention

[中文](2026-09-28-mac-power-and-mechanical-retention.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-28**, America/Chicago (UTC−05:00). Date basis: Git 6ee0dc2 at 17:48 contains the dated feasibility review. Source-port model and simultaneous-motor requirements are user decisions captured in that review, not measured results.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Calculation / operating requirement / proposed tests**.

## Objective and context

Evaluate one direct C-to-C connection from the 2024 14-inch MacBook Pro with M4 Pro. The earlier second ROG/Strix computer is outside this qualification scope. Three motors must be allowed to move together; continuous holding remains in the budget until the mechanism proves it can hold unpowered.

## Calculations and alternatives

The purchased motor family is no longer the earlier 120 Ω reference. The saved ELEGOO family guide provides 50 Ω ±7% at 25°C; actual lot resistance remains unknown.

**Equation PWR-1 — conservative motor-branch screening:**

`Rmin = 50×0.93 = 46.5 Ω; I = 3 motors×2 phases×5.5 V/46.5 Ω ≈0.710 A.`

Ignoring Darlington drop overestimates coil current. Allowing driver LEDs/uncertainty gives a provisional 0.8 A branch budget. The 5.5 V value is a sizing envelope, not a claim about normal USB voltage. The early 0.6 A logic allocation is a planning budget and was later constrained by LDO thermal reasoning.

A USB-C/Thunderbolt port description does not itself grant a USB 2.0 peripheral 3 A. High loads must remain off until the interface can establish adequate current permission. Trace width cannot resolve that protocol requirement.

A flip-clock precedent can inform geometry but cannot prove our motor will resist flap torque with power off. A Hall sensor gives position reference, not holding torque. Options are energized hold or a validated detent/retention mechanism; even a hard end-stop alone may not hold intermediate pages.

## Work, limits and decision

Prepared power/retention reasoning and checked school inventory categories. No winding current, retention torque, port advertisement or three-motor transient was measured. Simple passives in school stock do not replace regulator, load-switch, reverse-blocking or ESD IC selection. Solder-paste assembly was accepted, but package inspectability remained a separate concern.

## Next steps

Measure cold resistance, voltage after the Darlington driver, loaded torque and unpowered breakaway with the intended flap geometry. Capture CC/current permission and cable drop on the exact Mac. Keep the power circuit on hold for team discussion rather than declaring the supply adequate from a catalogue.

## Sources

- [Dated feasibility and retention review](https://github.com/ziyanzeng/agentdock-hardware/blob/6ee0dc2c834291274b9d2f93e103ac262d036608/docs/power-feasibility.md).
- [Saved motor-family reference](https://github.com/ziyanzeng/agentdock-hardware/blob/6ee0dc2c834291274b9d2f93e103ac262d036608/components/datasheets/28BYJ48/ELEGOO_5V_motor_guide.docx).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
