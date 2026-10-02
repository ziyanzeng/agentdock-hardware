# Manufacturing review: 2026-09-30 snapshot

[中文](zh/manufacturing-review.md) · [Audit source](../validation/manufacturing-review/audit-source.txt) · [Submitted specifications](../validation/manufacturing-review/submitted-specifications.pdf) · [TA handoff](../validation/manufacturing-review/ta-handoff-source.txt)

An external workspace audit generated Gerber/drill packages from unchanged v0.1.0 bytes and recorded a PCBWay submission on **2026-09-30 23:19 UTC** (18:19 America/Chicago), reference **W1152797AS3D1**. The recorded state was **Subject to audit**. No checkout/payment or production release was recorded. This is a dated record, not a live supplier status check.

The mainboard quotation was 10 boards, 60 × 100 mm, four layers, 1.6 mm FR4, 1 oz copper, 5/5 mil tier, 0.3 mm minimum hole and lead-free HASL: $55.93 PCB + $26.55 shipping = $82.48, subject to review. Ten boards was the quoted lot, not a ten-system BOM. One system requires one mainboard and three 12 × 18 mm two-layer Hall probes. Hall has a separate Gerber design; the record does not establish a separate Hall submission.

Native KiCad checks retained two accepted USB silk warnings and no unconnected/parity findings. A **separate, partial translation of the course Eagle two-layer profile** into conservative KiCad screening found **199 annular-ring and 96 clearance findings**, plus the two known silk warnings. It was not an exact profile conversion or a four-layer approval. In particular, 51 vias have 0.50/0.30 mm land/drill, a 0.10 mm nominal ring. This needs supplier disposition; native DRC success does not resolve it.

The review requested manufacturability and actual stackup confirmation. Physical power, thermal, module and harness tests remain open. Generated manufacturing files stay in the original handoff/archive and are not reissued or modified by this repository cleanup. [Provenance](../validation/manufacturing-review/provenance.json)
