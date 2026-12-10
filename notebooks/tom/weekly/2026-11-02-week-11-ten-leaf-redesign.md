# Week 11 — Rebuilding the ten-leaf mechanism and cover retention

[中文](2026-11-02-week-11-ten-leaf-redesign.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-11-02 – 2026-11-08 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Address the weak points in the earlier flip mechanism and prioritize a dependable ten-leaf design. The November 3–7 work focused on torque transfer, axial retention, module access, and simpler printed interfaces.

## Work and engineering reasoning

I chose to adapt the referenced ten-leaf mechanism rather than continue adding complexity to the earlier shaft/gear arrangement. The source family and its license were retained. My work was the adaptation, CAD integration, and print preparation; the reference mechanism's original geometry was not my invention.

R32-A01 used a 20/60-tooth, module-0.875 gear pair, a double-D coupling, a screwed pinion keeper, and four-foot slide-lock modules. The nominal gear center distance is 35 mm, calculated as module × total teeth / 2. The 3:1 gear ratio also means the required motor motion must be derived from the transmission rather than assuming that the motor shaft and page wheel turn together.

Hall mounting was simplified to a flat mast, and the mechanism retained the PCB, magnet, and FFC reference positions. Integration checks addressed collisions involving the Hall header, leaf width, rear walls, screw heads, and module slide paths. The recorded reader-service order required removing the rear flip cassettes before sliding/lifting the NFC carriers.

The November 7 A02/A03 trials continued the same simplification: direct-press/captured-cover concepts were followed by a four-screw lid. The aim was predictable retention and accessible assembly, not merely fewer screws. Geometry and DfAM checks identified useful constraints but did not measure printed flexure force, wear, or loaded motion.

## Result and next steps

The result was a more explicit ten-leaf assembly and a manageable set of trial parts. I also documented this design work for the individual progress report. Next, the printed interfaces needed focused trials for NFC clearance, base retention, and cover fit, while motor phase/position calibration remained a separate physical task.

## Sources

- [R32: reference ten-leaf mechanism and simple Hall support](../sources/semester-2026/session-2026-11-04-r32-ten-leaf-hall-simplification.md.txt)
- [R32-A02 direct press and cover locking](../sources/semester-2026/session-2026-11-07-r32-a02-direct-press-cover-lock.md.txt)
- [2026-11-07 — R32-A03 four-screw lid repair](../sources/semester-2026/session-2026-11-07-r32-a03-four-screw-cover.md.txt)
