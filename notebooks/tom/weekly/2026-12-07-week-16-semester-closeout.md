# Week 16 — Reconciling the semester design and demonstrated results

[中文](2026-12-07-week-16-semester-closeout.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-12-07 – 2026-12-09 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Organize the completed work into a coherent final account covering my PCB design, host/debug software, mechanical CAD adaptation, printing, and integration work. The reporting cutoff is December 9; no later delivery or submission is implied.

## Work and engineering reasoning

I organized the distinction between the original three-slot proposal, the later voice/control CAD and PCB designs, and the single-channel V1 demonstration. This matters because the final physical board is V0.1.0b, while the R31/SP2 mainboard and voice/control extension represent later digital design work. A polished render of the later enclosure should not be used as proof that all its features were assembled.

The software account also needed to preserve multiple implementations. ASM includes inherited application foundations and new runtime/state/context work; its virtual-device and local synchronization results have their own scope. The final native-session demonstration instead uses the standalone V1 console, an ADS1 UUID record, lifecycle hooks, and JSON commands over USB CDC. The card selects an identity; it does not transfer a complete running agent process or context payload.

The recorded lifecycle log provides a useful timing example. Nine movement-bearing successful lifecycle records span approximately 2.460–8.665 s, with a mean of 6.113 s from host state timestamp to logged motor-job completion. They are a selected successful subset, not a reliability rate or a measurement of visual settling. No-motion synchronization records are excluded from that movement count.

I also reconciled personal contribution statements with the actual work: PCB design, ASM/debug tooling, CAD adaptation, and 3D printing are my confirmed areas, with collaborative firmware and third-party mechanism provenance retained. Estimated labor in the early budget is not an actual timesheet. Procurement forms and quotes likewise do not establish the final amount paid.

## Result and next steps

The outcome is a semester-level account that links design choices, implemented artifacts, and observed behavior. This weekly notebook provides a navigation layer over the existing detailed records. Remaining engineering work includes reliable multi-channel NFC/motion, automatic origin recovery or a validated manual procedure, the voice/control hardware integration, and broader physical repeatability tests. Report submission and teammate acceptance are separate actions, not consequences of preparing these notes.

## Sources

- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
- [Software behavior and recorded measurements](../sources/semester-2026/software-evidence.txt)
- [Dated design decisions and contribution statements](../sources/semester-2026/design-decisions.txt)
- [Recorded V1 command log](../sources/semester-2026/v1-commands.jsonl)
