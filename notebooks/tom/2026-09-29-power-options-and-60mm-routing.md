# 2026-09-29 — Buck/LDO studies and the move to 60 × 100 mm

[中文](2026-09-29-power-options-and-60mm-routing.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-29**, America/Chicago (UTC−05:00). Date basis: f738acc at 00:33/00:34 records initially incomplete studies; 5bac4c6 at 03:44 records completed 60 mm study routing. These are successive states, not simultaneous claims.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Alternatives / calculation / implemented CAD / recorded check**.

## Objective and context

Compare two ways to generate 3.3 V while completing the seven missing functions, using the same frozen baseline. The initial 50 mm width was too restrictive for the attempted routing, so Tom explicitly allowed both options to expand to 60×100 mm.

## Alternatives and calculations

Option A used a Buck converter; option B used LDL1117S33R LDO. Shared input protection, motor/NFC switches, ESD, bulk capacitance and VBUS sensing were required in either option. The first Buck candidate was AP63203; later procurement review replaced it with TPS62160 because of availability and visible-lead requirements.

**Equation PWR-2 — historical comparison, not measured demand:** with a 0.8 A motor allocation, 0.6 A logic allocation and 0.05 A overhead, A at 4.4 V and assumed 85% conversion efficiency gives `Ilogic = 3.3×0.6/(4.4×0.85)=0.529 A`; total 1.379 A, or 1.724 A with 25% margin. B gives 1.45 A, or 1.813 A with margin. These allocations never establish port permission or continuous LDO thermal capability.

**Equation LDO-1 — the decisive thermal caveat:** `(5−3.3)×0.6=1.02 W`; at 5.5 V it becomes 1.32 W. A 120°C/W reference-board estimate gives 122/158°C rise, unacceptable at 40°C ambient. At 0.2 A and 5.5 V, 0.44 W predicts roughly 93°C junction using the same assumption. Thus a provisional ≤0.2 A sustained logic review limit and real thermal measurements are essential; the LDO's current rating alone is not an acceptance argument.

## Work and verification

The first commit explicitly says routing incomplete. The later 60 mm study commit records the attempt's connectivity completion; this does not close schematic applicability, thermal, USB stackup, source permission or manufacturing findings. The added area is 10 cm² (`10 mm×100 mm`), not a power guarantee.

## Decisions and next steps

Keep both candidates tied to the pre-power baseline for TA discussion. LDO offers a simpler circuit but requires a substantially smaller demonstrated logic load; Buck reduces conversion loss at the larger planning load. Review complete board placement and exact package/supplier choices next. Choosing LDO later does not retroactively validate the 0.6 A thermal assumption.

## Sources

- [Initial option rationale](https://github.com/ziyanzeng/agentdock-hardware/blob/f738acc434badcabb7b4a4ab435b441c2bdefe39/proposals/power-options/engineering.md).
- [60 mm routing results](https://github.com/ziyanzeng/agentdock-hardware/blob/5bac4c65af4efd50eb2d300fb8dcd081c2029032/proposals/power-options/routing-60mm.md).
- [Revised calculations and parts](https://github.com/ziyanzeng/agentdock-hardware/blob/2714c3b997100e738c30b433bf15a47e2f38d423/proposals/power-options/engineering.md).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
