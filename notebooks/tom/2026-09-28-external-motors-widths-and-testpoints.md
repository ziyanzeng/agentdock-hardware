# 2026-09-28 — External drivers, corrected widths and square test pads

[中文](2026-09-28-external-motors-widths-and-testpoints.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-28**, America/Chicago (UTC−05:00). Date basis: Git 881c96c at 17:04 records the integrated correction; user photographs and design discussion motivated it. The photos establish connector labels, not measured motor characteristics.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Decision / implemented CAD changes / photo interpretation**.

## Objective and context

Correct the mainboard model to match purchased stepper motors supplied with external driver modules. The initial on-board driver assumption created the wrong assembly boundary.

## Design decision and actual changes

The purchased ULN2003AN module carries the four motor inputs and separate power terminals. Remove the duplicate mainboard driver ICs and expose one 1×6, 2.54 mm header per slot. Tom selected this connector grouping; the harness splits control and supply at the module end.

**Table MOT-3 — mainboard header contract:**

| Pin | Signal |
|---:|---|
| 1–4 | IN1–IN4, MCU phase control |
| 5 | 5V_MOTOR, switched supply planned at this stage |
| 6 | GND, common return |

The motor's five-wire plug stays on its driver board. Unused ULN2003 channels are not extra motor phases. The phase order and actual winding resistance still require inspection/measurement.

Route power trunks at 1 mm, MCU local supply at 0.5 mm and data/control at 0.25 mm, with documented fine-pitch escapes. USB VBUS carries power; D+/D− and CC are signals, so they do not all become 1 mm simply because they originate at the same connector. Six probe locations were changed to exposed 4×4 mm square copper pads, matching the course convention. They require no separately purchased component and no paste deposit.

The course USB4085-GF-A connector uses the existing KiCad footprint rather than a redundant custom USB `.kicad_mod`. Connector selection is distinct from confirming stock or USB current permission.

## Results, limitations and next steps

The commit records external interfaces, widths and pad changes. It does not establish powered motor operation, complete power protection or header current qualification. Keep the two later accepted USB silk warnings visible rather than inventing electrical significance. Next, size three simultaneous motors and determine whether unpowered retention is feasible.

## Sources

- [External-driver review](https://github.com/ziyanzeng/agentdock-hardware/blob/881c96c238193a980a58bf9481539dc290cbb5d6/docs/motor-interface.md).
- [Width/test-pad change record](https://github.com/ziyanzeng/agentdock-hardware/blob/881c96c238193a980a58bf9481539dc290cbb5d6/docs/routing-widths.md).
- [S14](sources/2026-09-11-cad-symbol-excerpt.txt) — course footprint reference.
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
