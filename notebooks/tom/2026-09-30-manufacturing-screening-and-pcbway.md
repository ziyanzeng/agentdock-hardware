# 2026-09-30 — Manufacturing screening, pending PCBWay audit and two-board handoff

[中文](2026-09-30-manufacturing-screening-and-pcbway.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-30**, America/Chicago (UTC−05:00). Date basis: The retained supplier record timestamps submission at 23:19 UTC / 18:19 Chicago on September 30. Captured evidence is historical, not a live supplier-status query on October 1.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Recorded software screening / submitted for audit / no payment or approval**.

## Objective and context

Check the selected board against manufacturing constraints and prepare a complete TA handoff. Submission/upload, supplier audit, payment and production release are separate events. The historical authorization stopped before ordering/payment.

## Screening results and engineering implications

Native design checks record zero ERC errors, zero opens/parity errors and two accepted USB silk warnings. A conservative partial translation of a course two-layer Eagle rule profile produced **199 annular-ring findings, 96 clearance findings and two silk warnings** on the mainboard. That translated screen is not an exact Eagle-rule equivalent or a validated four-layer supplier profile; neither can its results be dismissed merely because ordinary DRC passes.

**Equation MFG-1 — via annulus:** 51 vias use 0.50 mm land / 0.30 mm drill, so nominal radial annulus is `(0.50−0.30)/2=0.10 mm`, before manufacturing tolerances. These findings require rule reconciliation and supplier review. The screen did not modify released copper.

## Submission evidence

PCBWay reference **W1152797AS3D1** was submitted and displayed **Subject to audit**. The record states no checkout, payment or production release. Requested mainboard specifications were 60×100 mm, four layers, 1.6 mm FR4, 1 oz, 5/5 mil trace/space, 0.3 mm minimum drill, green mask/white silk and lead-free HASL. The quoted lot was ten mainboards: $55.93 plus $26.55 shipping = $82.48 as recorded then. This is not ten complete systems and does not supersede the one-system assembly BOM.

## Handoff and limitations

The TA package included separate mainboard and Hall Gerber/drill designs. One system needs one mainboard and at least three identical 12×18 mm two-layer Hall probe boards. They must be distinct manufacturing line items; including probe files in a ZIP does not order them or prove a Hall supplier audit. No separate completed Hall submission is established by the retained record.

## Decisions and next steps

Keep supplier status dated and pending; do not infer today's outcome or declare manufacture approved. Resolve annular-ring/clearance applicability, confirm stackup and quantity for each board design, and obtain the physical/electrical evidence still required by v0.1.0. This notebook preserves the submission boundary without creating a new purchase or production authorization.

## Sources

- [Saved September 30 audit record](../../validation/manufacturing-review/audit-source.txt).
- [Submitted specifications](../../validation/manufacturing-review/submitted-specifications.pdf).
- [TA handoff note](../../validation/manufacturing-review/ta-handoff-source.txt).
- [Original paths and hashes](../../validation/manufacturing-review/provenance.json).
