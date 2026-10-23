# Procurement reconciliation and voice-extension review

[中文](2026-10-21-procurement-and-voice-review.zh-CN.md)

- Event and recording date: 2026-10-21, America/Chicago.
- Contributions: Tom supplied order 348739, confirmed no school pickup and made the three-round interaction decisions. Codex inspected the order and Git state, reconciled procurement and researched component-level alternatives. No hours, physical tests or independent design review are claimed.
- Evidence: live order observation, user report, native-file hash comparison, repository checks and preliminary design analysis.

## Completed work

Remote main was `33f9a84da829732c5e2d785affbf45659f0e3aff`. Its LDO mainboard schematic and PCB match the release manifest and local current native files. An isolated worktree incorporates the relevant unpublished one-set BOM reconciliation from `26543f0`, excluding the other local housekeeping commits and unrelated working changes.

Order 348739 / department 264690 was purchased October 20: ten MPNs, thirteen pieces, $14.17 item subtotal; October 21 receipt counts are zero. School components remain uncollected and require a TA form. The current [remaining-parts register](../../archive/legacy-bom/PROTOTYPE1_REMAINING.md) accounts for all 113 fitted positions once: four previously reported received, thirteen ordered/unreceived and ninety-six needing sourcing. The unchanged October 7 form contains 29 matched and 30 candidate pieces. Candidate substitutions remain unapproved.

Three design rounds confirmed mechanical per-slot latching, multiple selected targets, one shared microphone, host STT/playback, 30–80 cm distance, permission to pause motor motion, one external USB-C cable, an added common record/stop button and a confirmation gate after mid-record target changes. [Candidate architectures](../../archive/proposals/voice-control/README.md) compare digital I2S/G431, hub/USB codec and analog/G431 ADC. No architecture is accepted yet.

## Checks and limits

The native mainboard and probe schematic/PCB SHA-256 values match their procurement inputs. Repository integrity and 13 existing regression tests passed before proposal documentation was added; final checks are repeated for added links. Both BOM exports were regenerated with the repository tool and imported/recalculated for a formula-error scan and visual checks of affected status, notes and guidance ranges. No new KiCad ERC/DRC run is needed for unchanged CAD. Existing hardware acceptance limits remain open.

Sources: [order snapshot](../../archive/legacy-bom/order-348739.json), [reference coverage and hashes](../../archive/legacy-bom/prototype1-coverage-2026-10-21.json), [school evidence](../../archive/legacy-bom/request-form/README.md), manufacturer links in the proposal, and this chat's explicit decisions. Earlier receipt statements are attributed to Tom's October 6 report retained in the local procurement record; they are not a new count.

Next: submit the school form through TA when authorized, confirm candidate substitutions, review the voice architecture, then prototype the selected audio path before a new schematic/layout iteration. No TA message or school submission was made in this session.
