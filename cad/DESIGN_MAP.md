# Current design map

[Review and removals](DESIGN_RESET_REVIEW_2026-10-28.md): read earlier interface details below with the A43 cleanup. No dedicated cable fixtures; F03 is consolidated into F04, F06 into F07.

[中文](DESIGN_MAP.zh-CN.md) · [Change history](DESIGN_HISTORY.md) · [CAD management](README.md)

Current: R30 A43 whole-device candidate + P05 two-plate X1 Carbon conditional trial. Stop design pending physical results. Formal MRS/MDD/2D and manufacturing acceptance remain open.

## Find the current answer

| Topic | Authoritative working record |
|---|---|
| Original controlled requirements | [AD-MRS-001 English Rev0.1](archive/voice-branch/mechanical/enclosure-v0.2.1a/documents/AD-MRS-001_Enclosure_Requirements_EN_Rev0.1.pdf), preserved historical draft |
| Whole-device solid model | [A43 Fusion](assemblies/R30-serviceable/native/AgentDock_R30_A43_PrintCleanSupports.f3d) |
| Mechanism / vendor decisions | [R01–R29 history and original addenda](DESIGN_HISTORY.md) |
| NFC/button assembly | [P05](prototypes/P05-cleanup/README.md) |
| Digital checks and remaining physical gates | [Current slice checks](prototypes/P05-cleanup/evidence/toolpath-qa.json), [native geometry checks](prototypes/R29-integrable/evidence/geometry-qa.json), [mesh checks](prototypes/P05-cleanup/evidence/mesh-qa.json) |
| Current print selection | [P05 X1 Carbon](prototypes/P05-cleanup/README.md) |
| Trial observations | [P05 test form](prototypes/P05-cleanup/TEST_RECORD.md) |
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
| NFC | 42×45×4 card, 34 mm insertion at current Z72 cover, 56 mm slot module, 46 mm foot pitch; positive latch and top release | Tag recess D25.4×0.4 is a trial target; real sticker fit, RF, printed release force |
| Reader | A25 independent printed frame, sideways short dovetails and top flexure; 1.6 mm PCB is an assumption | Actual edge/antenna/connector geometry, printed fit and powered reading |
| Selector support / mainboard | A43 one integral guide/bridge per slot; floor stops/cover capture and four mainboard M3 screws retained | Print/retention tolerance and real assembly; [service](assemblies/R30-serviceable/BOARD_SERVICE.md) |
| Button | 24×24×6 cap; 8 mm stroke; 5.5 mm stable difference; R29 core: 35 mm / 49 mm flange / 47.3 mm depth including wire reserve; A43 support envelope/assembly per P05 | Automatic push-push routing, force/creep, actual NKK thresholds |
| Electronic detector | NKK FB15ANEP4 drawing-based body; latch-branch follower; nominal 1.3 mm depression and independent 1.4 mm guard | Worst-case tolerance stack and actual purchased switch |
| Cables | 30-way 127 mm opposite-face candidate; 10-way 127±4 mm opposite-face MIC candidate, A39 115–127 mm external path | No dedicated holders. Pin map, engagement, bend radius, complete routes and physical tests remain open |
| Printing | X1 Carbon, posted 0.4 mm setup; P05 assumes PLA / Textured PEI; two trial plates | Actual spool/bed; support cleanup, physical fits and endurance |

The historical R29 lid holes at Y32 are retired. P05 uses a loose 4 mm aperture gauge at Z68–72 with a nominal 0.3 mm gap above the integral guide. NFC release clearance is retained. Do not use old 3 mm lid-coupon fastening instructions.

Next evidence is the selected P05 trial with actual NKK continuity, cleaning and assembly observations. Record failures before discussing changes; no further iteration is scheduled. Save/verify/close needed Fusion documents. Keep normal authorized pushes on the long-lived CAD branch.

## Current and historical studies

[A43](assemblies/R30-serviceable/README.md) retains short shell joints, three-sided rear support and the front-wall microphone. The [cleanup review](DESIGN_RESET_REVIEW_2026-10-28.md) controls this handoff. P02/P03 are historical P1S studies; P04 is withdrawn. Only [P05](prototypes/P05-cleanup/README.md) is selected. Whole-device manufacturing and complete harness acceptance remain open.
