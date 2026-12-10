# Week 06 — Completing the power design and procurement baseline

[中文](2026-09-28-week-06-ldo-and-procurement.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-09-28 – 2026-10-04 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Replace the incomplete R1 power baseline with a reviewed circuit choice and a usable one-system parts list. This was a dense electrical-design week, with several related decisions recorded on September 28–30.

## Work and engineering reasoning

I aligned the board with purchased external motor drivers and remote NFC/Hall modules. Routing widths, probe pads, connector use, and compact component groups were revised together. The pre-power checkpoint deliberately preserved the incomplete design before the power studies, so later changes could be compared against a known starting point.

The power study compared buck and LDO approaches and expanded the board to 60 × 100 mm. The selected LDO design combined input protection and reverse blocking, a 3.3 V logic regulator, and separately switched motor/NFC loads. Protection-package changes required checking circuit behavior as well as footprint convenience. Calculations for startup, storage, VBUS sensing, and regulator load were used to expose assumptions; they were not substituted for temperature or load measurements.

USB routing and NFC reset were reviewed in detail. The USB pair was corrected without adding unnecessary serpentine routing, and the reader reset path used active GPIO control with a defined bias. These decisions tied firmware behavior to actual electrical conditions rather than assuming the purchased reader modules would always initialize correctly.

The one-system BOM separated parts already reported purchased, school-stock candidates, and remaining exact-MPN purchases. Supplier screening and form preparation were kept separate from an accepted or paid fabrication order.

## Result and next steps

The selected LDO design became the v0.1.0 baseline. Its purpose was to define a reproducible design, not to claim that the assembled board had passed power or RF tests. The next work was to reconcile sourcing, verify the complete physical power path, and prepare a one-slot module demonstration while the custom board and enclosure progressed.

## Sources

- [2026-09-28 — Freezing the incomplete power baseline before experiments](../sources/semester-2026/session-2026-09-28-pre-power-freeze.md.txt)
- [2026-09-29 — Buck/LDO studies and the move to 60 × 100 mm](../sources/semester-2026/session-2026-09-29-power-options-and-60mm-routing.md.txt)
- [2026-09-29 — Limits, startup, storage and VBUS sensing calculations](../sources/semester-2026/session-2026-09-29-power-chain-calculations.md.txt)
- [2026-09-29 — Resolving TA questions on USB length, CC and NFC reset](../sources/semester-2026/session-2026-09-29-ta-usb-cc-nfc-review.md.txt)
- [2026-09-29 — Promoting the selected LDO design to v0.1.0](../sources/semester-2026/session-2026-09-29-ldo-v010-selection.md.txt)
- [2026-09-30 — One-system BOM, purchased inventory and school-stock limits](../sources/semester-2026/session-2026-09-30-one-system-procurement.md.txt)
