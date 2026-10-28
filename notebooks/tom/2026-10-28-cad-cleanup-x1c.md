# 2026-10-28 — manufacturing review, bounded cleanup and X1 Carbon trial

[中文](2026-10-28-cad-cleanup-x1c.zh-CN.md) · [Index](README.md)

- Event/record date: 2026-10-28, America/Chicago, live working session.
- Contributions: Tom set the simplicity, fewer unusual/separate parts, no cable fixtures, X1 Carbon and stop-after-handoff constraints. Codex performed the documented comparison, CAD edits, digital checks, slicing and archival work. No hours, attendance or physical tests are inferred.
- Evidence: owner decisions, CAD implementation, slicer calculations, digital file/reopen checks; **no physical measurements**.

## Review and decision

The owner rejected accumulated complexity. The [review](../../cad/DESIGN_RESET_REVIEW_2026-10-28.md) compares 44 original MRS requirements plus nine later addenda with the actual assembly. It explicitly records excess fixed brackets, small finishing features and the cost of separate printing/handling. A single full-width support would exceed the 256 mm bed and impair mainboard access; one integral removable support per slot was selected. Necessary moving and assembly-opening parts remain separate.

## Implementation

A41/P04 cable posts/caps/tie reserves are withdrawn and retained only as history. A42 restores the A40 right-base surface, consolidates three selector guide/bridge sets, three detector/spacer sets and three ledge/frame sets. It removes 17 printed pieces and six screw/nut pairs relative to A41. A43 only fills six obsolete internal pilot cavities detected during mesh review. A first failed ledge union exposed the former 0.2 mm glue gap; filling existing contact cleats fixed the connection. No compensating bracket was added.

Current native: [A43](../../cad/assemblies/R30-serviceable/native/AgentDock_R30_A43_PrintCleanSupports.f3d), SHA-256 `7ddc3544b120c4a576a6a4c83fec9ce3f24f25734b120b42f54debccdcf7a6c2`. The modified A40 review session was first preserved as a separate recovery archive. Every maintained new native has a private Fusion counterpart in the [cloud map](../../cad/registry/fusion-cloud-map.json); no prior assembly is hidden inside the current file.

## Print handoff and limits

[P05](../../cad/prototypes/P05-cleanup/README.md) selects two X1 Carbon plates: NFC plus two optional spring variants (21.46 g, 2:09:06) and one button with integral support/actual detector interface (53.36 g, 4:54:48). Total 74.82 g, 7:03:54. PLA/Textured PEI remain conditional. Photo evidence confirms X1 Carbon and the posted 0.4 mm setup; printer color does not establish polymer.

X-oriented support uses less material/time than the Y candidate, but still needs support, with about 70 min of support extrusion on the button plate. Small pins and the unchanged motion core remain practical risks. The button kit falls from 21 to 19 printed instances; this is a falsification trial, not a claim of production simplicity. The flip-frame study and old P1S/P04 files are excluded. Whole-device batch count has not been established.

Native exports/reopens and current cloud reopens match. A43 has 2711 visible B-Rep bodies and one unchanged routing reference mesh. A42 changed-material checks, 81-point stroke and 96-position removal per slot passed; A43 changes only internal retired cavities. STL topology, slices, machine settings, bounds and checksums pass. Plate renders and selected actual extrusion-layer images were inspected; interactive Bambu Studio preview was not completed. Files were saved and Fusion documents closed.

## Stop condition

No further additive design. Print the selected trial, record cleaning/assembly time, finishing, automatic routing, real NKK continuity, dwell and fatigue observations in [the test record](../../cad/prototypes/P05-cleanup/TEST_RECORD.md), then review with Tom. No life, fit, acoustic, NFC, temperature or manufacturing acceptance is claimed.
