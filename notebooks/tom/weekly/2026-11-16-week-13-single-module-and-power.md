# Week 13 — Isolating a flip module and diagnosing the V1 power path

[中文](2026-11-16-week-13-single-module-and-power.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-11-16 – 2026-11-22 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Make the mechanical validation smaller and more interpretable, then investigate why the assembled V1 board could not yet support normal programming and load tests.

## Work and engineering reasoning

On November 19, I prepared a separate R32-F01 mechanism based closely on the original reference geometry, retaining the original 35 mm page width. This reduced the number of enclosure adaptations involved in a trial. The mechanism was packaged as a one-module, one-plate validation print for the X1 Carbon, while the broader A05B design remained a separate integration effort. The reviewer handoff also gathered design files and explanations so that feedback could address actual geometry rather than an ambiguous screenshot.

On November 20, the V1 power investigation followed the electrical chain from input protection toward the logic regulator. The reported logic rail was 0.227 V, while nodes on the protected-output side were around 0.075 V. Input-side readings near 4.8 V and the EN/UVLO and OVLO network readings made the protection stage a useful place to investigate. These were the recorded probe locations, not a complete measurement of every IC pin.

Resistance and connectivity checks then compared exposed component contacts, ground references, and the native PCB network. Some probe-contact readings were inconsistent, so the investigation did not justify immediately naming a failed IC. Static KiCad connectivity could show the intended ground path, but it could not prove that the fabricated board, solder joint, or probe contact had the same continuity.

## Result and next steps

The mechanical output was an isolated validation module and print package. The electrical output was a more focused TA handoff around the U5 protection stage and its ground/contact path. The board needed reliable rail restoration before firmware or motor experiments. Later repair and programming observations belong to the November 30 record, rather than being folded into this week's unresolved measurements.

## Sources

- [2026-11-19 CAD reviewer handoff](../sources/semester-2026/session-2026-11-19-cad-review-handoff.md.txt)
- [R32-F01 original one-module flipclock review](../sources/semester-2026/session-2026-11-19-r32-f01-original-flip.md.txt)
- [R32-F01-P01 single-module validation printing](../sources/semester-2026/session-2026-11-19-r32-f01-single-plate.md.txt)
- [V1 power bring-up: low 3.3 V rail](../sources/semester-2026/session-2026-11-20-v1-power-bringup.md.txt)
