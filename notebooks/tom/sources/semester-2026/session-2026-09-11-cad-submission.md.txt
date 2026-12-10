# 2026-09-11 — Assignment snapshot: USB, routing widths and probe pads

[中文](2026-09-11-cad-submission.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-11**, America/Chicago (UTC−05:00). Date basis: Submitted schematic mtime is September 11 20:56 and PCB mtime 23:39; later project/settings times are not submission dates. This is an artifact-date reconstruction, not a timestamped lab session.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Implementation evidence / later design policy**.

## Objective and context

Identify which course-board choices can be carried into the project. The `0911submission` snapshot provides concrete evidence beyond a tutorial description.

## Discussion and implementation evidence

The schematic property excerpt records the USB4085-family connector footprint, `LED_SMD:LED_0805_2012Metric`, and `TestPoint:TestPoint_Pad_4.0x4.0mm`. These explain three later reviews: the small rectangular “diode” was an LED, the large square copper area was a valid probe pad, and the laboratory USB connector had an existing footprint rather than requiring a new custom file.

**Table CAD-2 — routing policy subsequently carried into AgentDock:**

| Route role | Nominal width | Later application limit |
|---|---:|---|
| General 5 V / 3.3 V distribution | 1.00 mm | Power trunks; width is not proof of USB source permission |
| Local MCU 3.3 V branches | 0.50 mm | Short supply branches and decoupling connections |
| Data/control | 0.25 mm | Fine-pitch pad escapes still require clearance review |

This table records the course-based policy explicitly requested in the later design discussion. It is not a claim that every track in the submitted board was measured in this retrospective review. USB differential impedance additionally depends on stackup and geometry.

## Results, decisions and limitations

The source drawing and footprint properties are retained as a bounded excerpt with original-file hash. The original assignment remains outside this repository; no second editable teaching board is made active here. There is no recovered evidence of assignment DRC acceptance or physical test success in this entry.

Reuse the USB footprint and 0805/4 mm probe-pad conventions after checking actual part availability and pin mapping. The project MCU, motor interface and regulator must be independently selected. Subsequent September 28 records document when these conventions were implemented on AgentDock.

## Sources

- [S14](sources/2026-09-11-cad-symbol-excerpt.txt) — submitted properties with source-file hash/times.
- [S01](sources/2026-09-08-cad-guide.md.txt) — workflow reference.
- [September 28 implementation of the width policy](https://github.com/ziyanzeng/agentdock-hardware/blob/881c96c238193a980a58bf9481539dc290cbb5d6/docs/routing-widths.md).
