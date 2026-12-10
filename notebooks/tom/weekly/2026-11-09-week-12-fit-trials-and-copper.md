# Week 12 — Separating fit trials and repairing PCB copper spacing

[中文](2026-11-09-week-12-fit-trials-and-copper.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-11-09 – 2026-11-15 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Reduce the cost of mechanical iteration and address manufacturing feedback on the later mainboard. The two workstreams shared a common method: isolate the specific defect, preserve the surrounding design, and verify the actual output artifact.

## Work and engineering reasoning

The November 9 A04/A05B mechanical work simplified control joints and refined flat-backed NFC modules with integral fits. On November 10, I separated fit-test pieces from the assembly print plates. Small mating tests allow clearance and retention problems to be investigated before committing to a complete enclosure print. Print-ready packaging therefore needed consistent revision names, quantities, orientations, and a clear distinction between trial pieces and the intended assembly.

For the later mainboard, narrow copper gaps and same-net recesses required more than a normal different-net clearance check. The SP1 re-audit showed why passing a limited electrical screen did not settle manufacturing geometry. SP2 joined appropriate same-net copper across all four layers while preserving the original tracks, vias, footprints, pad nets, and component values.

The SP2 repair added 136 net-assigned polygons. The final recorded DRC result was zero errors, three retained warnings, zero unconnected items, and zero schematic-parity issues. The final Gerber audit reported a 0.150 mm minimum different-net gap on each copper layer. A separate connectivity comparison found all 85,491 pad-pair relations unchanged, with no cross-net short or component bypass in that model. These results describe digital geometry and DC connectivity, not thermal or USB signal-integrity measurements.

The expedited procurement discussion also clarified the seven-board set: one mainboard, one Voice A, one MIC-A, and four control panels. Quotes and delivery estimates remained separate from actual orders and receipt.

## Result and next steps

The output was a more focused print-trial package and a checked SP2 manufacturing archive. Next steps were physical fit testing, supplier CAM review, and assembly/powered validation of the applicable board revision. The later SP2 design must remain distinguishable from the V1 board used for the final demonstration.

## Sources

- [2026-11-09 — R32-A05B NFC clearance and integral fits](../sources/semester-2026/session-2026-11-09-r32-a05b-nfc-integral-fit.md.txt)
- [R32-A05B-P01 — separate coupons from assembly printing](../sources/semester-2026/session-2026-11-10-r32-a05b-p01-separate-tests.md.txt)
- [2026-11-11 — SP1 manufacturing spacing re-audit](../sources/semester-2026/session-2026-11-11-mainboard-sp1-spacing-reaudit.md.txt)
- [2026-11-11 — Mainboard SP2 copper-spacing repair](../sources/semester-2026/session-2026-11-11-mainboard-sp2-spacing-repair.md.txt)
- [Seven-board procurement within $300](../sources/semester-2026/session-2026-11-11-procurement-300-budget.md.txt)
