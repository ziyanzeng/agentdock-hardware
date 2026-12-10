# 2026-09-29 — Limits, startup, storage and VBUS sensing calculations

[中文](2026-09-29-power-chain-calculations.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-29**, America/Chicago (UTC−05:00). Date basis: Calculations are bound to the 2714c3b power-option revision. They describe the selected parts as of September 29; this entry does not add a new circuit or claim a measurement.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Calculation / implemented component values / planned verification**.

## Objective and design basis

Make the shared protection circuitry reviewable before accepting either regulator option. All values below are screening calculations from the cited design note/datasheets; tolerances, actual PCB thermal resistance and module capacitance remain test inputs.

## Equations and implementation decisions

**Equation PWR-3 — input limiter:** R39=464 Ω gives the first-order estimate `0.6/(656 µA/A×464)≈1.97 A`. The approximate 1.75–2.20 A tolerance envelope is not a guaranteed board trip range. R35/R36=249k/100k with a nominal 1.2 V threshold gives UVLO 4.188 V; R37/R38=374k/100k gives OVLO 5.688 V. C16=220 nF gives about 24.9 ms rise to 5 V under the reference soft-start model. TPS259630 latch-off can remove MCU power, so firmware cannot necessarily clear the fault without an external reset/unplug.

**Equation PWR-4 — motor startup and storage:** TPS2553DBVR-1 with R42=26.1k gives approximately 0.908/0.989/1.081 A min/typ/max current limit. R41 defaults EN off. For C24=220 µF±20%, 10 V, charging `264 µF×5.5 V/0.908 A≈1.60 ms` is below the 5 ms minimum deglitch interval in the simplified model. Enable with phases off and initially wait 20 ms. A 0.2 A deficit for 0.2 ms on 176 µF gives `ΔV≈0.227 V + ESR drop`. More capacitance can worsen inrush; it cannot supply steady motor current.

**Equation PWR-5 — NFC sequencing:** TPS22918, 4.7 nF timing capacitor, gives about 8–9 ms typical rise; start with 30 ms supply settling before reset. A hypothetical 100 µF total module capacitance and 125 Ω discharge path give `2.2RC≈27.5 ms` for 90→10%. Actual module capacitance is unknown. Low/Hi-Z signal sequencing is required to avoid back-power through unpowered reader inputs.

**Equation PWR-6 — presence detector:** 47k/150k divider ratio 0.7614 gives about 3.81 V at 5 V into 5.5 V-tolerant SN74LVC1G17, then a 3.3 V digital output to PA15/pin51. With 1 nF, `τ=(47k∥150k)×1nF≈35.8 µs`. This is protected-VBUS presence, not ADC voltage measurement, CC current permission or guaranteed early power-fail warning.

## Work, validation limits and next steps

The circuits and values are drawn in both studies, with USB/CC/Hall ESD and a 5 V-only TVS input. A later LDO selection does not validate startup/selectivity, discharge, thermal performance or USB permission. Run current/thermal and controlled protection tests on a protected bench supply, then qualify the exact Mac and cable. Keep high loads disabled without sufficient source permission; none of these calculations proves that the computer will grant it.

## Sources

- [Calculation derivations and manufacturer citations](https://github.com/ziyanzeng/agentdock-hardware/blob/2714c3b997100e738c30b433bf15a47e2f38d423/proposals/power-options/engineering.md).
- [Selected design explanation](../../docs/power-feasibility.md) — current navigation, not a new measurement.
