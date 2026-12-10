# Week 08 — Connecting NFC diagnostics with motor control

[中文](2026-10-12-week-08-nfc-motor-and-packaging.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-10-12 – 2026-10-18 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated October 12 tooling plus continuing integration work summarized at week level.

## Objective

Make the single-slot experiment easier to operate and use its interface requirements to guide continuing software and mechanical work. October 12 commits anchor the NFC/motor tooling; the rest of the week represents continuing integration work rather than a separately measured acceptance campaign.

## Work and engineering reasoning

The firmware development added an NFC-bound stepper test and configurable presence filtering. A raw reader response and a stable present-card state are different things. Filtering gives the host a way to avoid reacting to every transient read change, while a bounded motor test lets an operator check the actuation path without implying a calibrated flip display.

I worked on the diagnostic interface and packaged the NFC/motor controls into a self-contained HTML page. Keeping related controls and results together made it easier to repeat a specific operation and interpret its response. The repository also contains Achintya's motor GPIO generation and Windows filename/build fixes; these are collaboration inputs, not all my individual firmware authorship.

For the continuing host work, the important questions were which object owns the serial connection, how commands are ordered, and how a failed operation is reported. A successful reader probe should not automatically trigger a motor command, and a UI status should reflect the returned result rather than an optimistic assumption.

Mechanical refinement continued around the relationship between the reader carrier, card insertion path, motor module, and wiring. A part that works alone still needs accessible connectors and a removal path in the enclosure. Those concerns later became explicit serviceable-mount and trial-part requirements; this week does not claim that the later R29/R32 geometry already existed.

## Result and next steps

The concrete output was a more integrated test interface and source-level NFC/motor support. The following work needed to carry these interface constraints into the evolving enclosure and voice/control extension, while preserving the distinction between a module test, a free-running motor, and a loaded mechanical display.

## Sources

- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
- [Dated design decisions and contribution statements](../sources/semester-2026/design-decisions.txt)
