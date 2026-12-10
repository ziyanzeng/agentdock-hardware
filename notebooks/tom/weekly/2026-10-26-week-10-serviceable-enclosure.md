# Week 10 — Iterating the enclosure, controls, and print assemblies

[中文](2026-10-26-week-10-serviceable-enclosure.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-10-26 – 2026-11-01 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Make the developing enclosure easier to print, assemble, and repair. The October 26–31 work contained many local revisions, so the main engineering thread was retaining useful geometry while reducing fragile or unnecessarily complicated interfaces.

## Work and engineering reasoning

R29 trial parts were required to retain the full design's spatial constraints. An oversized isolated mechanism can appear successful yet fail when placed beside the real reader, PCB, or cable. I therefore organized canonical CAD files, preserved historical models, and made the trials relevant to the actual enclosure envelope.

The R30 work emphasized serviceability: removable reader docks, accessible Hall retention, driver-board retainers, and supports that did not trap the mainboard. FFC entry, microphone position, cover orientation, and removal paths were considered together. A fastener or clip is only useful if it can be reached after neighboring parts are installed.

On October 29, the control direction simplified to four commercial latching switches, five exterior white LEDs, and straight gravity card slots. More elaborate card locking/ejection mechanisms were dropped. The R31 electrical work added the corresponding control/LED panels. Recessed controls and PCB mounting details then had to agree with cable pin mappings and the mechanical stack.

The October 30–31 iterations addressed compact packaging, centered NFC cards, enclosed reader placement, removable PCB fasteners, side-cover releases, recessed USB, and print-plate organization. Later changes included page-count/gravity-home studies and the A20 repair of plate-02 ribs, rear clearance, and open Hall mounts. These candidates were not all equivalent final assemblies; retained print plates and revision names prevent mixing parts from incompatible versions.

## Result and next steps

The week produced a clearer CAD authority and several concrete manufacturing/assembly packages. The repeated revisions showed that a clean whole-device rendering does not establish reliable flap release, shaft retention, or printed fit. Next, the flip mechanism itself needed simplification and a more dependable reference geometry, followed by smaller fit trials before another full print.

## Sources

- [R29 integrable prototypes and CAD registry / 可集成试件与 CAD 管理](../sources/semester-2026/session-2026-10-26-r29-integrable-prototypes.md.txt)
- [R30 serviceable assembly iteration](../sources/semester-2026/session-2026-10-27-r30-serviceable-iteration.md.txt)
- [2026-10-29 — R31 controls PCB and native visual review](../sources/semester-2026/session-2026-10-29-r31-controls-pcb.md.txt)
- [2026-10-30 — A12 compact assembly and centered NFC cards](../sources/semester-2026/session-2026-10-30-a12-compact-nfc.md.txt)
- [A20 · Plate 02 mount repair](../sources/semester-2026/session-2026-10-31-a20-plate02-mount-repair.md.txt)
- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
