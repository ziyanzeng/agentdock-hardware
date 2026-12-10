# Week 05 — Implementing host state and establishing the R1 board

[中文](2026-09-21-week-05-host-state-and-r1.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-09-21 – 2026-09-27 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Make the host state model precise enough to control a physical indicator, while translating the component specification into an initial custom-board layout.

## Work and engineering reasoning

The September 22 ASM work established a clean baseline and a host-foundation development version. The host separates project/session state, slot association, device transport, and optional context storage. Local runtime state and a simulated byte peer allow software behavior to be exercised before the real board is available. The context archive and synchronization foundation are optional; a card-pointer preview is not a physical card write.

A key interface decision was to separate desired display state, device acknowledgment, and observed mechanical state. An accepted command does not prove that a leaf moved. Binding generations also matter: when a card or project changes, a delayed response from the old binding must not control the new one. Reconnection needs a fresh snapshot rather than automatic replay of stale motion commands.

For the hardware, I reviewed the component specification and moved toward the first tracked R1 design, recorded on September 27 at 50 × 100 mm. The review linked the BOM and pin assignment to the interfaces required by three stations. It also exposed the need to preserve room for power/protection circuitry and realistic connectors, rather than treating the first routed outline as a finished mainboard.

## Result and next steps

The week produced a usable software architecture and an initial tracked PCB baseline. The team-responsibility document remained a draft, so it did not certify completed work by individual teammates. Next, the board needed its complete power chain and external-module interfaces, while the software needed continued handling of stale state, connection loss, and exclusive ownership of hardware tests. Physical USB, NFC, motor, and cross-computer acceptance remained separate from the virtual host results.

## Sources

- [2026-09-22 — The host must distinguish requested and observed display state](../sources/semester-2026/session-2026-09-22-host-device-state-contract.md.txt)
- [2026-09-24 — Draft team responsibilities and hardware handoff gates](../sources/semester-2026/session-2026-09-24-team-hardware-handoffs.md.txt)
- [2026-09-25 — Translating the component specification into a pin and BOM plan](../sources/semester-2026/session-2026-09-25-component-specification-review.md.txt)
- [2026-09-27 — First tracked 50 × 100 mm R1 review baseline](../sources/semester-2026/session-2026-09-27-r1-baseline-and-repositories.md.txt)
- [ASM host architecture](../sources/semester-2026/host-architecture.txt)
- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
