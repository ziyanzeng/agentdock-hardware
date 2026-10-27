# Current design map

[中文](DESIGN_MAP.zh-CN.md) · [Change history](DESIGN_HISTORY.md) · [CAD management](README.md)

Status: R26 whole-product review baseline + R29 isolated trial geometry + S01 conditional sliced trial. None is a physical manufacturing release. The older formal Rev0.1 requirements remain preserved; later decisions below supplement them and must be reconciled before a new formal release.

## Find the current answer

| Topic | Authoritative working record |
|---|---|
| Original controlled requirements | [AD-MRS-001 English Rev0.1](archive/voice-branch/mechanical/enclosure-v0.2.1a/documents/AD-MRS-001_Enclosure_Requirements_EN_Rev0.1.pdf), preserved historical draft |
| Whole-device solid model | [R26 Fusion](archive/voice-branch/mechanical/enclosure-v0.2.1a/cad/fusion/AgentDock_R26_Magnet_Retention_Review.f3d) |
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
| Shell | Four printed main pieces; permanent left/right joints produce one base and one removable screwed lid | Joint material/adhesive, strength, printing and repeated service |
| Display / width | Three slots at X60/180/300; 360 mm whole width; compact R05 direction, 82×30 mm leaves | Complete flip dynamics, clearances and actual drive parts |
| Height / card visibility | Lid bottom/top Z68/71; front reading leaf target 4 mm above lid; card seated Z38–83, exposure 12 mm | Moving-leaf swept envelope, readability and handling |
| Hall / motor | Recessed drum-side sensing, vertical board with bent leads; motor buried, 20/24/60 rear-offset transmission direction | Forming, magnetic gap, torque, gearing and heat |
| Indicators | Three slot LEDs + REC + VALID visible; diagnostics concealed | Optical transmission, isolation and assembled brightness |
| NFC | 42×45×4 card, 33 mm insertion, 56 mm slot module, 46 mm foot pitch; positive latch and top release | Tag recess D25.4×0.4 is a trial target; real sticker fit, RF, printed release force |
| Button | 24×24×6 cap; 8 mm stroke; 5.5 mm stable difference; 35 mm core / 49 mm flange / 47.3 mm depth including wire reserve | Automatic push-push routing, force/creep, actual NKK thresholds |
| Electronic detector | NKK FB15ANEP4 drawing-based body; latch-branch follower; nominal 1.3 mm depression and independent 1.4 mm guard | Worst-case tolerance stack and actual purchased switch |
| Cables | 127 mm 30-way Type A FFC; 30 mm 10-way Type A FFC; connector insertion, bending and service space required | Actual routed and service lengths, microphone isolation |
| Printing | P1S confirmed; blue/orange available; S01 assumes PLA / 0.4 mm / Textured PEI | Actual spool, nozzle and bed; physical fits and endurance |

R29 changes the candidate lid locally: card release clearance X=cx+21.1…28.3, Y79.6…84.5; button holes Ø2.7 at X=cx±20, Y32. The R29 fit-review derivative contains these edits. It does not silently replace R26 or claim compatibility with its unchanged lid.

Next evidence needed is a printed N3/B3 trial with the real NKK detector. Record a failure before changing geometry; create R30 for mechanism changes or S02 for slicing-only changes. Keep one necessary Fusion document open, export/verify/close it, and reopen when needed. Commit native files, source, derivatives and evidence together. Remote push needs separate authorization.

## R30 service iteration (2026-10-27, incomplete)

[R30 A04](assemblies/R30-serviceable/README.md) retains the R26 dimensions and R29 controls while adding four front/rear cover pieces, release catches, fixed display ledges and base-mounted button bridges. Front/rear glue seams are X121/X128; front/rear removal lifts are 9.5/8 mm. The [mounting audit](assemblies/R30-serviceable/MOUNTING_AUDIT.md) keeps REC, MIC, optical, reader/driver and harness dependencies open. It has not replaced the print handoff or established complete assembly acceptance.
