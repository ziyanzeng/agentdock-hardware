# Week 04 — Fixing the system architecture and power direction

[中文](2026-09-14-week-04-proposal-and-architecture.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-09-14 – 2026-09-20 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Translate the project concept into a three-slot architecture with a realistic division between host software, sensing, motion, and power. The September 14–18 proposal sequence supplied the main design anchors for this week.

## Work and engineering reasoning

I separated stationary NFC cards from the flip display. Keeping the card near a reader removes card travel from the display mechanism and lets the user select a project without repeated motorized card ejection. The design was organized into seven subsystems, with native agent execution, ASM state/context management, and device control treated as separate responsibilities.

The power direction returned from the earlier 12 V idea to a single 5 V USB supply. That simplified the external connection but made load budgeting and rail switching important. The controller allocation used the STM32G431 family, with separate interfaces for three motor drivers, NFC readers, and Hall sensing. A pin budget had to account for debug access and shared buses as well as the obvious actuator outputs.

Motion timing was another correction. The earlier two-second expectation was too optimistic for the intended mechanism and stepping arrangement, so the proposal moved to a 15-second target. This was a design target, not a measured response time. On the host side, a small identity/context reference on NFC was kept distinct from the full context stored on the computer or optional synchronization service.

## Result and next steps

The proposal revisions established a more coherent system: three fixed card positions, independent mechanical indicators, a 5 V supply direction, and explicit host/device responsibilities. The soldering-test preparation also emphasized checking basic LED and USB behavior before motor work. Next, I needed to turn these boundaries into a pin-level hardware specification and a state protocol that could distinguish a requested change from a verified display state.

## Sources

- [2026-09-14 — Separating stationary NFC cards from the flip display](../sources/semester-2026/session-2026-09-14-fixed-slots-and-flip-display.md.txt)
- [2026-09-17 — Seven subsystem boundaries and the return to 5 V USB power](../sources/semester-2026/session-2026-09-17-architecture-and-5v-revision.md.txt)
- [2026-09-18 — G431 signal budget and realistic motion timing](../sources/semester-2026/session-2026-09-18-mcu-budget-and-motion.md.txt)
- [2026-09-16 — Preparing LED and USB checks before motor tests](../sources/semester-2026/session-2026-09-16-soldering-test-preparation.md.txt)
