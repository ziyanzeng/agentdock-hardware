# 2026-09-28 — Compact component groups and the unfinished mechanical envelope

[中文](2026-09-28-compact-layout-and-mechanical-space.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-28**, America/Chicago (UTC−05:00). Date basis: a458138 at 20:56 records the integrated layout refinement. The exact times of individual screenshot reviews are not treated as separate completed sessions.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Implemented layout / visual review / mechanical requirements**.

## Objective and context

Respond to Tom's visual review: a long resistor column wasted board area, left-edge wiring looked crowded/outside the intended envelope, and a central gap was poorly used. These problems affected connector access and space for the still-unselected power circuits.

## Changes and reasoning

The twelve motor pull-down resistors R3–R14 were grouped as a compact three-by-four array, preserving one group per motor rather than a tall single column. Local routing was adjusted with permission to free MCU escapes while retaining established pin assignments. Decoupling groups remain near the relevant supply pins; they cannot be moved into empty space merely for visual symmetry.

D1–D4 had been modeled as 3 mm through-hole LEDs using a school-stock candidate. Tom compared them with the course board; that small rectangular device was an 0805 LED. The selected change was to 0805 surface-mount LEDs, appropriate for the planned paste process, with exact procurement still unresolved at that point. A LED is a diode, but its mechanical package cannot be inferred from the symbol's reference prefix.

## Whole-device constraints

The fixed card slot and independent flip rotor require external reader antenna space, motor/driver clearance, Hall brackets, wire bends and access for assembly. The old R1 placement STEP is only a placement envelope, not a validated enclosure or moving mechanism. A central power reservation is intentional until those circuits are selected, but its mere presence does not constitute a power implementation.

## Verification and limitations

Commit evidence and saved CAD views document placement changes. No physical enclosure, measured module model, collision-free full motion, torque or printed fit is established here. Visual straightening should reduce needless bends, but must preserve clearance, return paths, net identity and the width policy.

## Decisions and next steps

Retain functional groups and reserve realistic power/connector space. Verify motor/USB connections after local rerouting. Obtain measured module and harness dimensions before freezing enclosure geometry; maintain the external-reader/Hall arrangement rather than relocating those sensing elements onto the mainboard for convenience.

## Sources

- [Integrated layout and simple-peripheral changes](https://github.com/ziyanzeng/agentdock-hardware/blob/a458138282cfbcde03211dcec3f58e51880bc712/docs/sensor-implementation.md).
- [Mechanical envelope status at the time](https://github.com/ziyanzeng/agentdock-hardware/blob/a458138282cfbcde03211dcec3f58e51880bc712/mechanical/README.md).
- [S10](sources/2026-09-28-meeting-agenda.md.txt) — proposed mechanical review questions.
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
