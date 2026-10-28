# Current design map

[中文](DESIGN_MAP.zh-CN.md) · [Change history](DESIGN_HISTORY.md) · [CAD management](README.md)

Status: R30 A40 whole-product review candidate + R29 isolated trial geometry + S01 conditional sliced trial. None is a physical manufacturing release. The older formal Rev0.1 requirements remain preserved; later decisions below supplement them and must be reconciled before a new formal release.

## Find the current answer

| Topic | Authoritative working record |
|---|---|
| Original controlled requirements | [AD-MRS-001 English Rev0.1](archive/voice-branch/mechanical/enclosure-v0.2.1a/documents/AD-MRS-001_Enclosure_Requirements_EN_Rev0.1.pdf), preserved historical draft |
| Whole-device solid model | [R30 A40 Fusion](assemblies/R30-serviceable/native/AgentDock_R30_A40_NoLightGuides.f3d) |
| Mechanism / vendor decisions | [R01–R29 history and original addenda](DESIGN_HISTORY.md) |
| N3 card latch, B3 button, electrical linkage and assembly | [R29 bilingual instructions](prototypes/R29-integrable/README.md), [illustrated views](prototypes/R29-integrable/review.html) |
| Digital checks and remaining physical gates | [R29 status](prototypes/R29-integrable/STATUS.md), [native geometry checks](prototypes/R29-integrable/evidence/geometry-qa.json), [mesh checks](prototypes/R29-integrable/evidence/mesh-qa.json) |
| Current machine-specific print files | [S01 P1S / PLA / 0.4 mm](prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.md) |
| Trial observations | [Blank test record](prototypes/R29-integrable/TEST_RECORD.md); create one copy per printed set |
| Regeneration / dimensions | [Canonical Fusion entrypoint](tools/AgentDockCAD/AgentDockCAD.py); sources and dimensions are retained, native designs are direct B-Rep rather than a fully constrained parametric timeline |
| File identity / historical recovery | [Registry](registry/), [158 exported live documents](archive/live-session-2026-10-26/index.html), [246 disk recovery files](archive/2026-10-26-fusion-recovery/registry.json) |

## Constraints to retain at the next iteration

| Area | Current decision / nominal target | Not yet closed |
|---|---|---|
| Configuration | v0.2.0 main board + v0.2.1a Voice A + MIC-A digital microphone; no analog-mic compatibility allocation | Purchased part and as-built PCB dimensions |
| Shell | Two base pieces and four cover pieces; two short dovetails per seam and five integral shoulders form base/front/rear assemblies; side catches permit service | Printed fit, flushness, seam strength and latch life |
| Display / width | Slot centers X60/180/300; thickened shell 361.6×181.6; 82×30 leaves | Complete flip motion, clearances and actual drive parts |
| Height / card visibility | Front/high rear top Z72; lower rear tray Z62–66; fixed display ledge Z71 retains 4 mm front-leaf gap; card Z38–83 | Printed warpage, moving leaves and readability |
| Hall / motor | Recessed drum-side sensing, vertical board with bent leads; motor buried, 20/24/60 rear-offset transmission direction | Forming, magnetic gap, torque, gearing and heat |
| Microphone | MIC-A fixed vertically to base front wall; Ø2.5 external port at X241.8/Z21.5; covers remain independent | Seals/preload, final FFC contact map and acoustic tests |
| REC | A19 base-supported short-travel cap and additional TL1105AF100Q through existing J8; onboard SW4 retained | Harness/disconnect, contact/return tests and independent stop calibration/locking |
| Indicators | Zero external lights in A40; board LEDs for internal debug only; no light pipes | Future external through-hole LEDs require a circuit/interface revision; [audit](assemblies/R30-serviceable/INDICATOR_DECISION.md) |
| NFC | 42×45×4 card, 33 mm insertion, 56 mm slot module, 46 mm foot pitch; positive latch and top release | Tag recess D25.4×0.4 is a trial target; real sticker fit, RF, printed release force |
| Reader | A25 independent printed frame, sideways short dovetails and top flexure; 1.6 mm PCB is an assumption | Actual edge/antenna/connector geometry, printed fit and powered reading |
| Selector support / mainboard | A34 removable bridge module; open 3.2-high stops and cover capture; four represented M3 mainboard screws | Print/retention tolerance, real hardware and harness access; [service](assemblies/R30-serviceable/BOARD_SERVICE.md) |
| Button | 24×24×6 cap; 8 mm stroke; 5.5 mm stable difference; R29 core: 35 mm / 49 mm flange / 47.3 mm depth including wire reserve; A34 support envelope per BOARD_SERVICE | Automatic push-push routing, force/creep, actual NKK thresholds |
| Electronic detector | NKK FB15ANEP4 drawing-based body; latch-branch follower; nominal 1.3 mm depression and independent 1.4 mm guard | Worst-case tolerance stack and actual purchased switch |
| Cables | 30-way 127 mm opposite-face candidate; 10-way 127±4 mm opposite-face MIC candidate, A39 115–127 mm external path | Pin map, engagement, bend radius, strain relief, complete routes and physical tests open |
| Printing | P1S confirmed; blue/orange available; S01 assumes PLA / 0.4 mm / Textured PEI | Actual spool, nozzle and bed; physical fits and endurance |

R29 changes the candidate lid locally: card release clearance X=cx+21.1…28.3, Y79.6…84.5; button holes Ø2.7 at X=cx±20, Y32. The R29 fit-review derivative contains these edits. It does not silently replace R26 or claim compatibility with its unchanged lid.

Next evidence needed is a printed N3/B3 trial with the real NKK detector. Record a failure before changing geometry; create a new R30 revision for mechanism changes or S02 for slicing-only changes. Keep one necessary Fusion document open, export/verify/close it, and reopen when needed. Commit native files, source, derivatives and evidence together. Normal pushes on the existing CAD branch have standing authorization; verify the SSH remote before each push.

## R30 current iteration

[R30 A40](assemblies/R30-serviceable/README.md) implements the [latest owner review](assemblies/R30-serviceable/REVIEW_2026-10-27.md). Base/front seam X121; rear seam X112.5; prescribed front/rear lifts 9.5/1.2 mm. Changed-shell static checks and 132 removal poses are clear. The mounting audit, print process and physical acceptance remain open. R29/S01 remains the print handoff.

Separate new [P02 flip-base joint coupon](prototypes/P02-flip-mount/README.md) and [conditional print package](deliverables/AgentDock_P02_A37_P1S_PLA_04.zip). P02 does not replace N3/B3; see [printability evidence](assemblies/R30-serviceable/PRINTABILITY.md) for the frame orientation study and A37 guide-corner repair.

Current six-shell process candidate: [P03](assemblies/R30-serviceable/SHELL_PRINT_PLAN.md). Geometry remains A37; physical manufacturing is unaccepted.
