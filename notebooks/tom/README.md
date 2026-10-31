# Tom — September 2026 hardware design notebook

[中文](README.zh-CN.md) · [Evidence index](sources/README.md) · [Session template](TEMPLATE.md) · [Current design docs](../../docs/README.md)

**Retrospective reconstruction, recorded 2026-10-01.** These 24 English entries and 24 Chinese companions form Ziyan Zeng (Tom)'s hardware and whole-device design record. Codex assisted the reconstruction; team documents, assisted implementation, Tom's decisions and physical tests are attributed separately. Unknown hours/attendance are not invented. The other members maintain their own directories.

Filenames use evidence-supported event dates in America/Chicago. File times alone support only inferred windows. Commits retain real timestamps; September 30 BOM work was preserved in an October 1 commit. Entries distinguish proposals, decisions, implementation, calculations, software checks and physical measurements; preparation is not a pass.

## Chronological index

| Date | Topic | Evidence anchor |
|---|---|---|
| 2026-09-08 | [Learning the course schematic and PCB workflow](2026-09-08-cad-methods.md) | S01 metadata; inferred |
| 2026-09-11 | [Assignment snapshot: USB, routing widths and probe pads](2026-09-11-cad-submission.md) | S14 submission metadata; inferred |
| 2026-09-14 | [Separating stationary NFC cards from the flip display](2026-09-14-fixed-slots-and-flip-display.md) | S03 dated body |
| 2026-09-16 | [Preparing LED and USB checks before motor tests](2026-09-16-soldering-test-preparation.md) | S02 dated preparation |
| 2026-09-17 | [Seven subsystem boundaries and the return to 5 V USB power](2026-09-17-architecture-and-5v-revision.md) | S04–S06 revision chain |
| 2026-09-18 | [G431 signal budget and realistic motion timing](2026-09-18-mcu-budget-and-motion.md) | S07/S08/S13 proposal |
| 2026-09-22 | [The host must distinguish requested and observed display state](2026-09-22-host-device-state-contract.md) | S12 dated execution contract |
| 2026-09-24 | [Draft team responsibilities and hardware handoff gates](2026-09-24-team-hardware-handoffs.md) | S09 unsigned draft |
| 2026-09-25 | [Translating the component specification into a pin and BOM plan](2026-09-25-component-specification-review.md) | S16 / 4bd1557; Sep 25–27 window |
| 2026-09-27 | [First tracked 50 × 100 mm R1 review baseline](2026-09-27-r1-baseline-and-repositories.md) | 4bd1557 / a3803d0 |
| 2026-09-28 | [English-first repository and decision-focused review preparation](2026-09-28-collaboration-and-review-agenda.md) | 185d951–513e41a / S10 |
| 2026-09-28 | [External drivers, corrected widths and square test pads](2026-09-28-external-motors-widths-and-testpoints.md) | 881c96c |
| 2026-09-28 | [Mac USB power and the need to prove unpowered retention](2026-09-28-mac-power-and-mechanical-retention.md) | 6ee0dc2 |
| 2026-09-28 | [Three remote Hall probes and three external NFC readers](2026-09-28-remote-hall-and-nfc.md) | 1e08573 → a458138 |
| 2026-09-28 | [Compact component groups and the unfinished mechanical envelope](2026-09-28-compact-layout-and-mechanical-space.md) | a458138 |
| 2026-09-28 | [Freezing the incomplete power baseline before experiments](2026-09-28-pre-power-freeze.md) | 64f5387 / frozen tag |
| 2026-09-29 | [Buck/LDO studies and the move to 60 × 100 mm](2026-09-29-power-options-and-60mm-routing.md) | f738acc → 5bac4c6 |
| 2026-09-29 | [Visible-lead protection and complete two-option relayout](2026-09-29-leaded-protection-and-full-relayout.md) | 2714c3b |
| 2026-09-29 | [Limits, startup, storage and VBUS sensing calculations](2026-09-29-power-chain-calculations.md) | 2714c3b calculations |
| 2026-09-29 | [Short-wire groups, real ground symbols and Hall readability](2026-09-29-compact-schematic-review.md) | fd144eb / Hall report |
| 2026-09-29 | [Resolving TA questions on USB length, CC and NFC reset](2026-09-29-ta-usb-cc-nfc-review.md) | e58c9d9 |
| 2026-09-29 | [Promoting the selected LDO design to v0.1.0](2026-09-29-ldo-v010-selection.md) | 31328a9 → 33f9a84 |
| 2026-09-30 | [One-system BOM, purchased inventory and school-stock limits](2026-09-30-one-system-procurement.md) | Sep 30 evidence / Oct 1 commit |
| 2026-09-30 | [Manufacturing screening, pending PCBWay audit and two-board handoff](2026-09-30-manufacturing-screening-and-pcbway.md) | 23:19 UTC supplier snapshot |

## Key design turns

- September 14–18: stationary slots and independent flip indicators; reject 12 V and return to one-cable 5 V USB; G431 allocation and a 15 s target replace the premature 2 s assumption.
- September 22–24: command ACK is not mechanical completion; host/adapter/firmware jointly own the interface; the responsibility document is still a draft.
- September 25–28: specification and partial 50 mm PCB evolve to external drivers, three NFC readers, remote Hall and startup homing; square test pads, 0805 LEDs and compact resistor groups.
- Late September 28–29: freeze the incomplete power baseline, branch Buck/LDO studies, expand to 60 mm and re-layout the whole board; the visible-lead eFuse replacement also requires restoring reverse blocking.
- September 29: compact drawings, no-serpentine USB matching, internal CC Rd and actively driven NFC reset; select LDO v0.1.0 without closing physical acceptance.
- September 30: one-system procurement; mainboard submission was awaiting audit and unpaid, and three Hall boards require their own manufacturing item.

## Evidence gaps and non-inferences

- No reviewed hardware evidence supports September 1–7 entries; September 9–10 is covered only by assignment preparation. September 12–13 establishes source availability, not a physical session. September 15, 19–21, 23 and 26 lack independent new-event evidence. No diary entry was invented to fill the calendar.
- Assignment/specification anchors partly rely on file metadata; exact sessions, participants and hours cannot be recovered. Inherited Word template properties are not revision completion dates.
- The September 28 agenda is not meeting minutes. The September 24 draft review does not prove signatures or acceptance by proposed owners.
- No recovered raw physical USB/three-motor/RF/Hall-repeatability/LDO-temperature results establish success. Test plans, compilation and ERC/DRC are not physical measurements.
- The old mechanical STEP is a placement envelope only; no confirmed enclosure, full-travel collision check, printed fit or unpowered-retention torque was established. Family motor data and seller dimensions are not lot measurements.
- HiLetgo internal reset bias and actual harness continuity remain unverified; S50 and NTAG215 workflows cannot be assumed interchangeable. Received quantities remain unknown.
- Mac current permission and firmware load gating need evidence; the ≤0.2 A LDO value is a conditional review limit, not thermal acceptance.
- PCBWay status applies only to the September 30 snapshot. No payment/production/manufacturing approval is established. Translated course-rule annulus/clearance findings and actual four-layer applicability remain unresolved.

## Recovery and continued recording

[v0.1.0 original tree](https://github.com/ziyanzeng/agentdock-hardware/tree/33f9a84da829732c5e2d785affbf45659f0e3aff) · [current checks](../../validation/verification.json) · [migration map](../../validation/repository-migration.json)

Superseded Buck/duplicate LDO projects are recovered through fixed commits and the `r1-pre-power-tbd-20260928` / `v0.1.0` tags, not a second project archive on main. Recover into a new branch or isolated checkout rather than overwriting active files. Use the template after each hardware session; append dated corrections/reasons and superseding links. This reconstruction is not a contemporaneously signed original log.

## October continuation

[2026-10-01 — repository cleanup / 仓库整理](2026-10-01-repository-cleanup-and-notebook-reconstruction.md)

[2026-10-27 — R30 serviceable assembly iteration](2026-10-27-r30-serviceable-iteration.md)

[2026-10-28 — A39 MIC route and A40 indicator removal](2026-10-28-cad-routing-indicators.md)

[2026-10-28 — manufacturing review, cleanup and X1 Carbon trials](2026-10-28-cad-cleanup-x1c.md)

[2026-10-29 — R31 PCB, complete CAD simplification and recessed controls](2026-10-29-r31-controls-pcb.md)

[2026-10-30 — A12 compact assembly, centered NFC cards and five-plate printing](2026-10-30-a12-compact-nfc.md)

| 2026-10-30 | [A13: enclosed readers and screw-mounted PCBs](2026-10-30-a13-internal-nfc-screw-mount.md) | Owner decisions and A13 digital evidence |

| 2026-10-30 | [A14: side clips, recessed USB and tapped PCB seats](2026-10-30-a14-side-clips-usb-tapped-seats.md) | Owner decisions and digital evidence |

[2026-10-30 — A14 S02 five-plate print speed](2026-10-30-a14-s02-print-speed.md)

[2026-10-30 — A15/A16: base NFC, exposed clips and even speeds](2026-10-30-a15-a16-base-nfc-side-release.md)

[2026-10-30 — A17/A18: insertion, open rear, eight states and color plates](2026-10-30-a17-a18-beams-open-eight-colors.md)

[2026-10-30 — A19: twelve leaves, gravity home, frozen 01/02](2026-10-30-a19-twelve-gravity-home.md)

[2026-10-31 — A20: plate 02 mount repair and replacement printing](2026-10-31-a20-plate02-mount-repair.md)
