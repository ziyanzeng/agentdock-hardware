# Design evolution and repository cleanup — 2026-10-23

[中文](2026-10-23-design-evolution-and-repository-cleanup.zh-CN.md)

This record is written **before file relocation or replacement**. It distinguishes user decisions, implemented CAD, calculations and outstanding physical evidence. It is a source for the final report, not a claim that the prototype has passed bench tests. Starting development commit: `6c7e7c935426012e0ca618f4a89f175722dcc7dc`; Prototype 1 frozen source: `460e6fa6c8997d4de8ceb888173bbc211ed053d3`.

## 1. The two versions now being built

Tom reports that the **v0.1.0 LDO PCB has arrived and is being soldered**. This is the active assembly version on `main`, with mainboard silkscreen v0.1.0b, LDL1117S33R, STM32G431RBT6, three external motor/ULN2003 modules, three NFC readers and three remote Hall probes. Arrival of the bare boards does not establish power, USB, homing, NFC or thermal acceptance.

The **v0.2.0 microphone design has not arrived**. Its current work is parts preparation and review. Its development branch must remain separate from `main`. The suite consists of a unified mainboard, Voice A, Voice C and A's small microphone carrier. One operating unit contains either main + A + carrier, or main + C + a wired analog capsule. A and C are alternatives swapped with power disconnected, not simultaneous loads. Buying one of each enables a comparative experiment.

## 2. Why add voice input

The professor's feedback asked for a stronger hardware contribution. The proposed contribution is slot-scoped voice acquisition and a physically visible selection interface: users can request a report, brief progress or dictate the next change without leaving the dock interaction. Component count alone is not the success criterion. Acquisition quality, unambiguous targeting, reliable transport and measured electrical behavior must support the report.

Three design rounds established: mechanically persistent slot selection; multiple selected slots receive the same utterance; one shared microphone; computer-side speech-to-text and playback; 30–80 cm desk use; one external USB-C cable; a separate common record/stop button. The original wording “TTS to convert speech to text” was interpreted as STT/transcription; TTS is the computer's spoken output. Selection does not itself begin a recording under the final button decision.

Record start freezes the selected slots and agent/session identities. Any debounced selection change during the utterance latches a confirmation requirement, even if the original selection is restored. No target or no computer means no recording. Reset, USB loss or missing daughterboard stops recording without automatic submission. Motor stepping and computer playback pause during capture; energized motor holding coils remain powered. Firmware and host implementation are outside this CAD iteration.

## 3. Architectures considered and retained

| Option | Signal path | Decision and reason | Remaining cost/risk |
|---|---|---|---|
| A | DMM-4026-B-I2S-R → G431 I²S/DMA → existing USB → computer | Retained for comparison; relatively few audio parts and no USB hub | Audio clock tolerance, DMA/USB scheduling, bottom-port microphone assembly and cable integrity |
| B | Electret → PCM2912APJTR USB codec; USB2422 hub joins codec and G431 | Deferred, not proven unsuitable; a unified A/C mainboard better reuses the existing USB path | Hub/codec/crystals add board area, USB routing, descriptors, power and assembly work; separate USB cable rejected by the user |
| C | AOM-5024L-HD-R → MAX9814ETD+T → TLV9062 fourth-order filter → G431 ADC/DMA → USB | Retained for analog circuit and sensing comparison | Noise, AGC pumping, clipping, reference/ADC settling and filter tolerance |

The early 16-way connector and direct-button GPIO plan were superseded by a 30-way interface and TCA9539 expansion. The early PF0 ADC candidate was superseded by PA4/ADC2_IN17; PF0/PF1 are used for A's I²S. An early lower-rate analog concept was replaced by 48 ksample/s raw acquisition. The TLV75533 voice LDO candidate was replaced by TPS7A2433DBVR to cover the protected input voltage range. These historical options remain evidence of the design process and must not be presented as current wiring instructions.

## 4. Why these circuits moved between boards

The existing 60 × 100 mm mainboard was crowded. Moving the motor-control region was considered, then set aside: the high-current driver bodies already reside on external ULN2003 modules, so that move would yield less useful space and disturb established power/control paths. The implementation instead moves Hall harness interfaces and their protection/pullups, reset button, ordinary status LEDs, slot/record controls and the audio circuits to the daughterboard. Mainboard power/protection, LDO, MCU, USB, SWD, reset bias, NFC, motor supply/control and Hall MCU input filtering remain.

The common 30-pin FH12 interface carries logic, audio and protected supply; motor current does not use the FFC. An I/O expander preserves direct Hall and motor control. PC15 takes NFC3 IRQ, PD2 takes M3_IN4, PA8/PC11 carry I²C3, PB3 carries the expander interrupt, PC12 enables audio power, PC14 polls presence, PA3 drives recording indication and PC13 remains spare. PF0/PF1/PB15 carry I²S; PA4 carries analog audio. JTAG/SWO sharing and EXTI collisions were explicitly reviewed; SWD remains available.

## 5. Mechanical and assembly revisions

The initial three TL2201EEYA PCB push-push switches had insufficient visible travel for Tom's enclosure intent. User requirement is now 6–10 mm total motion and visibly different stable heights; a printed mechanism may provide the latch. Current A/C boards remove SW1–SW3 and fit two-wire J5/J6/J7 headers. A recommended external FB15ANEP4 momentary gold-contact detector reads each printed latch. The printed structure supplies persistence; the electrical detector does not have 8 mm travel and must not serve as an end stop. Cam, compliant overtravel, bracket and wire strain relief need a one-slot mechanical experiment. This is a recommendation awaiting mechanical acceptance.

A printed latch plus Hall detection was considered but not implemented: it needs powered three-wire sensing and magnetic-interference review. A complete panel push-push switch remains possible only if its documented travel meets the requirement. Two independent latching mechanisms should not be stacked without checking the resulting states.

Voice A was reduced from 60 × 100 mm to **60 × 60 mm** because it has fewer components. Main and C remain 60 × 100 mm, four layers; microphone carrier is 15 × 20 mm, two layers. Team/version/date markings were added. A's carrier alone hosts the bottom-port digital microphone; C uses a shielded wire to its analog capsule. The gray microphone body in a 3D rendering is not a single copper pad: assembly review must inspect its underside land pattern, paste and acoustic hole. A body-envelope model alone is not proof of solderability.

Routing follows the inherited hierarchy: 0.25 mm signals, 0.5 mm 3.3 V distribution, 1.0 mm 5 V trunks. Short fine-pitch escapes are explicitly recorded (including 0.2 mm at MAX9814); they are not a blanket relaxation. Existing CAD, PCB references, routing and Gerber submissions are outside this documentation cleanup.

## 6. Power, signal and validation reasoning

The extension reserves 80 mA at 5 V (0.4 W). The recorded engineering budgets estimate A at 67 mA and C at 75 mA, including incremental MCU work; they are not measured consumption. Paused motors still consume holding current. LDL1117's aggregate 3.3 V load uses a 0.2 A thermal review line, not the IC's 1.2 A headline rating. The separate audio LDO is not paralleled with the main LDO. USB-C source current permission, eFuse tolerance, inrush and loaded temperatures remain bench checks.

A uses nominal 48 kHz frames and 3.072 MHz BCLK with short DMA buffers; internal-clock tolerance prevents claiming an exact sample rate before measurement. C uses two Sallen–Key sections, nominal 6.778 kHz complete-chain −3 dB bandwidth and about −44.07 dB at 24 kHz in the recorded model; component corners were calculated. Raw 12-bit ADC samples use 16-bit transport containers. The computer stores complete utterances; neither SRAM capacity nor USB line rate alone demonstrates successful streaming.

CAD checks, package-family audits, supplier snapshots and GUI inspection are separate evidence classes. Required physical follow-up includes the seven nonempty slot masks, selection-change conflicts, disconnect/recovery, 60-second A/C streams, 30/50/80 cm speech, C gain/frequency response/clipping, three-motor holding current and thermal steady state. None is silently promoted to a passed test here.

## 7. BOM error and procurement interpretation

The previous catalog's internal **C23** meant an external HLMP3301 5 mm through-hole indicator; the printed mainboard's **C23** is **C0805C105K3RACTU**, a 1 µF 0805 SMD capacitor (selected rating 25 V). Mainboard D1–D4 are LTST-C170KGKT 0805 SMD LEDs. Reusing catalog IDs as if they were printed references made the assembly guide ambiguous. The corrected working BOMs use board + actual PCB reference; offboard items get descriptive names, not invented Cxx references. Native schematic/PCB values, footprints and DNP state were compared; a package-family audit is not a new dimensional qualification of every part.

Order 348739 contains ten MPNs / thirteen pieces, recorded purchased October 20 and awaiting receipt as observed October 21. Earlier six categories were reported received October 6 without a new count. Those are historical procurement observations, not current physical stock claims. School parts remain uncollected. The current display changes to **Find at school / 在学校找**, since other laboratories may be sources; the original TA form is retained as historical evidence, not a mandatory current sourcing route. Candidate substitutes are still unapproved. Prototype 2 does not automatically reuse stock allocated to Prototype 1.

## 8. Cleanup plan, reasons and preservation rules

1. Keep two clear entry points: v0.1.0 assembly on `main` and v0.2.0 voice on a version-named development branch. Rename historical remote branches under `archive/`; retain their commit tips. Do not merge P2 CAD into `main`.
2. Keep `notebooks/tom/` active and indexed. Do not archive or delete these design records. This new entry preserves the reasoning before any content is moved.
3. Simplify working BOM columns to reference, board, component type, amount, status, value and MPN. Put long notes, full footprints, sources, historical quantities and caveats later in the workbook/document. Keep unknown counts unknown.
4. Archive obsolete proposal iterations, revision notes and superseded catalog-shaped BOMs; preserve native files, source documents and procurement snapshots. Publish an old-path/new-path/hash manifest. If a frozen historical page requires updated links, preserve its original bytes separately.
5. Keep datasheets, package evidence, validation tools, production submissions and release records reachable. Update live references, tooling and translation pairs with the relocation. Historical package exports remain immutable.
6. Rewrite the P2 root README around its actual four-board suite, sizes, connectivity, BOM and status; use the established concise P1 structure. Correct “before fabrication” wording where the user now reports a received P1 board, without inventing passed bench tests.
7. Verify native CAD hashes, historical snapshot preservation, BOM counts/order quantities, generated documents and links. Record actual validation results and branch changes in a follow-up section before committing the completed cleanup. Preserve the unrelated untracked submission ZIP.

No file deletion, branch-tip loss, physical procurement or fabrication is authorized by this cleanup record. Relocation is for discoverability; a deferred option is not erased from the design history. Local branches/worktrees with unique changes must remain recoverable.

## Evidence for the final report

Use [current CAD](https://github.com/ziyanzeng/agentdock-hardware/blob/hw/v0.2.0-voice/pcb/prototype2/README.md), [electrical review](https://github.com/ziyanzeng/agentdock-hardware/blob/hw/v0.2.0-voice/docs/prototype2/engineering.md), [mechanical control study](https://github.com/ziyanzeng/agentdock-hardware/blob/hw/v0.2.0-voice/docs/prototype2/enclosure-controls.md), [interface and test contract](https://github.com/ziyanzeng/agentdock-hardware/blob/hw/v0.2.0-voice/docs/prototype2/interface-and-validation.md), [BOM audit](../../bom/reference-audit/README.md), and the [previous discussion record](2026-10-21-procurement-and-voice-review.md). Supplier availability is dated evidence and must be rechecked for an actual order. Cite this entry for decisions; cite native reports and later bench logs for achieved results.

## Implemented cleanup and specification view

Teammate feedback identified repeated parts scattered across the assembly list. We retained silk-first lookup and added `By Spec`. The grouping key is exact MPN + footprint, never nominal resistance/capacitance alone. A summary gives specification and gross build demand, followed by naturally sorted board/reference children using native Excel row outlines. DNP entries remain visible with zero demand; offboard items use descriptive names, not invented PCB references. Detail quantities link to PCB BOM/External; the summary sums those details, avoiding a second manual quantity ledger.

P1 has 52 groups, 126 PCB positions and 113 fitted parts. P2 has 71 groups, 304 PCB positions and 258 fitted parts for one main + one A + one C + one MIC-A validation kit. This is not a runtime installation of both daughterboards or an inventory-deducted purchase order.

The remote voice branch was renamed `hw/v0.2.0-voice`; four inactive branches received the `archive/` prefix, with each tip SHA unchanged during rename. `archive/manifest.json` records old paths and original hashes. Historical pages with rebased links retain separate byte-identical originals. Old procurement tables, the original school form, orders, CAD, Gerbers, PDFs and previews survive. Five historical submission BOM Markdown links were repaired with originals and their old hash manifest retained; fabrication data did not change.

Current navigation focuses on P1 assembly and P2 parts preparation; Tom notebook stays active. Repository, package-family, group-quantity and Excel-export checks pass. P2 native CAD evidence remains bound to unchanged source bytes. The two known P1 USB silk warnings remain visible. The main cleanup was prepared in a separate documentation branch; no P2 CAD is merged into main.

## Component usage column

The team requested a short functional description for every BOM entry. Before
editing the tables, we reviewed native PCB pad nets, schematic circuit groups
and the interface/analog-front-end notes. Usage will be keyed by version,
board and printed reference, not MPN alone: identical resistors can serve
different pull-up, pull-down, current-limit or filter functions. Each English
description is limited to ten words. Grouped MPN summaries with multiple uses
refer readers to the per-reference details. Quantities, procurement evidence,
CAD and historical exports remain unchanged. JSON, CSV, Markdown and the
existing Excel views will read the same reviewed usage mapping.

Verification completed: all 430 PCB positions and 28 external entries across both versions have 1–10-word usage descriptions. The 9,668 existing data/formula cells in the four BOM views were compared after accounting for inserted columns; values and formulas match the previous exports. Native Excel outline manifests are identical, all 18 repository regression tests pass, and the changed views were rendered and visually reviewed. Usage mappings include CAD SHA-256 bindings so later circuit changes require a fresh role review.
