# 2026-09-18 — G431 signal budget and realistic motion timing

[中文](2026-09-18-mcu-budget-and-motion.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-18**, America/Chicago (UTC−05:00). Date basis: S08 is explicitly prepared for the September 18 MCU discussion; S07 and the submitted proposal S13 corroborate the revised design period. These do not prove that a meeting or experiment occurred.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Recommendation / calculation / proposal submission**.

## Objective and context

Choose an MCU for wired USB, three readers, three motors and home detection without putting host AI execution on the embedded device. Evaluate G431RB/LQFP64 first; retain L476RG as the documented ST NFC-library baseline. ESP32-S3 wireless capability was not a current requirement.

## Calculations and alternatives

**Equation MCU-1 — conservative planning budget, from S08:**

`12 phase + 3 home + 3 shared SPI + 3 CS + 3 IRQ + 3 reset + 3 CC controller + 2 load/fault + 1 display-valid = 33 application signals; +2 USB +2 SWD = 37.`

Optional UART/ADC/card-presence/spares increased the planning total to 48, not a claim that all fit at once. Twelve motor outputs are phase-sequencing GPIO, not twelve mandatory PWM channels; the required dedicated PWM count was zero. Package alternate functions, boot/debug and actual board access still required CubeMX review. The proposed NUCLEO-G431RB evaluation board must not be confused with the G431KB board purchased later.

**Equation MOT-1 — reference-motor timing (not the eventual purchased lot):**

`5.625° / 25 = 0.225° per increment; 360 / 0.225 = 1600 increments/rev; five positions → 320 increments/position; four-position forward move = 1280 / 100 pulses/s = 12.8 s.`

This motivated a provisional 15 s transition target instead of assuming 2 s. The proposal's five-state, 95%-within-target criterion remained a test requirement.

**Equation MOT-2 — electrical/mechanical screening:** at 5 V and 120 Ω, phase current is 41.7 mA; six energized phases total about 1.25 W. At 5.25 V and 108 Ω, winding power is about 1.53 W. Reference torque 200 gf·cm is 0.0196 N·m. A model with 5 g eccentric mass at 40 mm, 0.004 N·m friction, inertia 8×10⁻⁵ kg·m² and 0.2 s ramp required about 0.0122 N·m with 2× margin; doubling friction raised it to about 0.0202 N·m. These are assumption-sensitive calculations, not torque measurements.

## Work, limits and decisions

Prepared the MCU review and submitted proposal; no conflict-free final pin map, firmware-size build or loaded motor qualification is established by these documents. G431 was recommended for interfaces/tooling, not merely its motor-control marketing. Home plus step count cannot prove every leaf release.

## Next steps

Build reader firmware, audit Flash/RAM, demonstrate native MCU USB rather than an ST-Link UART bridge, measure loaded motion and test three motors/readers together. Recalculate if the motor, gearing, voltage drop or mechanism changes.

## Sources

- [S08](sources/2026-09-18-mcu-review.md.txt) — signal allocation and motor assumptions.
- [S07](sources/2026-09-18-proposal.txt) — revised proposal with mechanical calculation.
- [S13](sources/2026-09-18-submitted-proposal.pdf) — submitted proposal PDF; proposal targets are not test results.
