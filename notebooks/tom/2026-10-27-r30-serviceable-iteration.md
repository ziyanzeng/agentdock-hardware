# R30 serviceable assembly iteration

[中文](2026-10-27-r30-serviceable-iteration.zh-CN.md)

- Event and recording date: 2026-10-27, America/Chicago; Fusion run evidence records UTC.
- Direction: Tom requested fewer screws, practical mounting/assembly, independently removable front/rear covers, better FDM manufacture and modest edge treatment. Tom also authorized a conditional PLA/0.4 mm prototype slice while school consumables remain unknown.
- Contributions: Codex generated/reviewed native Fusion candidates and records. No human physical measurements or tests are asserted.
- Evidence classes: implementation, nominal CAD calculation, software checks; no physical acceptance.

The prior R26 whole-device review and R29 N3/B3 prototypes remain preserved. Before generating new designs, one modified open Fusion document was exported with a hash and then closed. Its 2,740 visible-body bounds matched the archived R26; this does not prove identical internal topology. All later build and read-only documents were closed after exports/checks.

R30 A01 replaced the old lid with four pieces forming independently removable front/rear covers. The first removal check found 34 colliding samples out of 132: rear hanging leaves extend below the front display edge, and the latch downstand needs more lift. A02 opened the wells and added frame-supported display ledges at Z71, retaining a 4 mm front gap. A03 integrated R29 controls on six base-mounted button bridges. A04 moved the rear seam to X128 to avoid a 0.2 mm fragment, added 3 mm rear ribs, changed the rear lift to 8 mm and made the button mounting holes clearance/countersunk so the removable cover does not carry them.

A04 has 2,778 visible bodies, all mapped to 22 mounting-review families. 524 prescribed cover positions and 546 control-versus-surroundings positions were clear. Three inherited 9 mm³ undeformed spring/hook overlaps remain in the raw report. Reopening the saved native matched body count, bounds, volume and solid/lump summaries; this is not exact topological equivalence or physical validation. The new catches have only an elementary strain estimate, not a qualified material/force/fatigue model.

The full task is unfinished: microphone support/sound path, REC-to-SW4 linkage, continuous optical channels, driver/reader retention, actual harness and fastener access, further screw reduction and whole-part print checks remain explicit. These were not hidden by the passing cover test. No R30 slicing or whole-product fabrication release was made.

The existing R29/S01 delivery was rechecked: ZIP CRC and all 114 payload hashes passed, SHA-256 `6f3c3c31e7185fe3805a73f4fba4634f46f747b154fcbb98b82956f0cfbe211b`. Its four conditional P1S/PLA/0.4/Textured-PEI plates remain the isolated print handoff (estimated 45.25 g, 4 h 55 min). At that A04 build checkpoint, no printer was connected/started, electrical source changed or Git remote written; the later authorized storage synchronization is recorded below.

Records: [candidate](../../cad/assemblies/R30-serviceable/README.md), [mounting audit and next work](../../cad/assemblies/R30-serviceable/MOUNTING_AUDIT.md), [design history](../../cad/DESIGN_HISTORY.md), [R29 print instructions](../../cad/prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.md). All revisions, rejected geometry, executed-source snapshots, actual checks and review views reside under `cad/`; current assumptions are not backdated into old reports.

## Later storage synchronization and branch clarification

Tom required both Git tracking/remote synchronization and native Fusion cloud review access, then explicitly authorized normal CAD-branch pushes. He requested a versionless long-lived branch rather than a branch per iteration. Renamed the same local branch to `cad/mechanical-design`; interrupted the old-name push before it created a remote ref. Successfully pushed history through `926cc69` and 575 LFS objects to the existing SSH remote. No main-branch merge or force push occurred.

Synchronized 71 named native archives to the existing private Fusion project `AgentDock/CAD Review`, retaining all earlier root-level cloud documents. Recovery/cache/live-session duplicates remain preserved in Git and outside routine cloud navigation. A read-only cloud description setter failed on the first small upload; it was removed, the recorded cloud ID was reused, and no duplicate was created. A historical same-name source/reference pair was preserved in separate folders after a duplicate guard stopped the batch. Both diagnostic records remain in `cad/registry`.

A04, N3 and B3 were reopened from cloud and compared with their local archives: 2,778 / 3 / 18 visible bodies respectively, matching names, bounds, volume and solid/lump summaries. This proves neither full topology identity nor physical function. Temporary check documents were closed; the A04 document Tom had opened for review was preserved (one open document). All 71 local input hashes were checked when generating the bilingual cloud index.

The [sync policy](../../cad/SYNC_POLICY.md), [review index](../../cad/CLOUD_INDEX.md), [cloud mapping](../../cad/registry/fusion-cloud-map.json) and CAD-specific continuation rules establish the dual-save workflow. This session changed storage/history, not the A04 model. [REC/MIC research](../../cad/assemblies/R30-serviceable/CONTROL_INTERFACE_STUDY.md) records exact source/native inputs and unresolved next-iteration choices; no A05 build, R30 slice or physical test is claimed. Repository integrity passed after index generation; acceptance remains review-only.
