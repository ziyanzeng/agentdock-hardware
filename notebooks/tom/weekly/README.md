# Tom — Fall 2026 weekly progress notebook

[中文](README.zh-CN.md) · [Detailed session records](../README.md) · [Source manifest](../sources/semester-2026/manifest.json)

Prepared December 9, 2026. These weekly notes cover August 24–December 9 in America/Chicago and bring together my PCB, ASM/debug software, CAD adaptation, 3D printing, and integration work. Existing dated session records remain the detailed technical record.

## Reading the dates and contributions

Dated commits, design records, and test logs anchor the chronology. Continuing work is organized into weekly phases; Weeks 02 and 14 have approximate placement rather than a uniquely dated completion event. I confirmed that software development and structural improvement continued through gaps in the original weekly notes. Specific implementation details are explained using the relevant source versions; later results are not assigned to earlier experiments. December 9 is the preparation date, not a claim that these pages were written or reviewed each week.

I directed the design and integration work described here, with Codex assistance in implementation, analysis, and documentation where reflected in the source records. Teammate firmware work, inherited CPM code, and the referenced split-flap mechanism retain their separate attribution. No attendance, actual labor hours, TA sign-offs, or additional experiments are supplied by this notebook.

## Semester progress

- **Problem and architecture:** physical project/session selection developed into three fixed NFC slots, independent indicators, a 5 V power direction, and separate host/device responsibilities.
- **Software:** ASM was adapted from the existing application; runtime, state, device simulation, and optional context foundations were developed. Diagnostic interfaces and the later standalone V1 console provided the demonstrated native-session path.
- **Electrical design:** R1 progressed to the selected LDO V1 baseline, followed by the voice/control extension and the later SP2 spacing repair. These revisions have different fabrication and physical-validation histories.
- **Mechanical work:** the enclosure and controls evolved through serviceable R29/R30/R31 designs, ten-leaf R32 fit trials, and the isolated F01 mechanism, with printing and assembly feedback driving simplification.
- **Integration:** V1 power/debug work led to a single NFC1/Motor1 demonstration with 0/2/4 session states. Multi-slot reliability, automatic origin recovery, the voice extension, and full context portability remained separate future work.

## Weekly index

| Week | Period | Focus | Date basis |
| --- | --- | --- | --- |
| 01 | 2026-08-24 – 2026-08-30 | [From concurrent projects to a physical interface](2026-08-24-week-01-project-direction.md) | Dated anchors |
| 02 | 2026-08-31 – 2026-09-06 | [Refining the card and host workflow](2026-08-31-week-02-workflow-and-subsystems.md) | Approximate phase |
| 03 | 2026-09-07 – 2026-09-13 | [Learning the PCB workflow and separating ASM](2026-09-07-week-03-cad-and-asm-baseline.md) | Dated anchors |
| 04 | 2026-09-14 – 2026-09-20 | [Fixing the system architecture and power direction](2026-09-14-week-04-proposal-and-architecture.md) | Dated anchors |
| 05 | 2026-09-21 – 2026-09-27 | [Implementing host state and establishing the R1 board](2026-09-21-week-05-host-state-and-r1.md) | Dated anchors |
| 06 | 2026-09-28 – 2026-10-04 | [Completing the power design and procurement baseline](2026-09-28-week-06-ldo-and-procurement.md) | Dated anchors |
| 07 | 2026-10-05 – 2026-10-11 | [Preparing the breadboard demonstration and parts requests](2026-10-05-week-07-demo-preparation.md) | Dated anchors |
| 08 | 2026-10-12 – 2026-10-18 | [Connecting NFC diagnostics with motor control](2026-10-12-week-08-nfc-motor-and-packaging.md) | Dated anchors |
| 09 | 2026-10-19 – 2026-10-25 | [Designing the voice extension and separating board revisions](2026-10-19-week-09-voice-extension.md) | Dated anchors |
| 10 | 2026-10-26 – 2026-11-01 | [Iterating the enclosure, controls, and print assemblies](2026-10-26-week-10-serviceable-enclosure.md) | Dated anchors |
| 11 | 2026-11-02 – 2026-11-08 | [Rebuilding the ten-leaf mechanism and cover retention](2026-11-02-week-11-ten-leaf-redesign.md) | Dated anchors |
| 12 | 2026-11-09 – 2026-11-15 | [Separating fit trials and repairing PCB copper spacing](2026-11-09-week-12-fit-trials-and-copper.md) | Dated anchors |
| 13 | 2026-11-16 – 2026-11-22 | [Isolating a flip module and diagnosing the V1 power path](2026-11-16-week-13-single-module-and-power.md) | Dated anchors |
| 14 | 2026-11-23 – 2026-11-29 | [Continuing software and mechanical integration preparation](2026-11-23-week-14-integration-preparation.md) | Approximate phase |
| 15 | 2026-11-30 – 2026-12-06 | [Bringing up V1 and connecting native session states](2026-11-30-week-15-v1-and-native-sessions.md) | Dated anchors |
| 16 | 2026-12-07 – 2026-12-09 | [Reconciling the semester design and demonstrated results](2026-12-07-week-16-semester-closeout.md) | Dated anchors |

## Evidence and use

The portable source pack includes selected early concept messages, dated decision extracts, host architecture, final codec/state-reducer source snapshots, and the existing command log. Its manifest records the original paths and SHA-256 values. Test results quoted here are historical results, not tests rerun while preparing the notebook. Source comments and software checks do not establish physical acceptance beyond their stated observations.

Some detailed session notes were not yet present in the remote baseline. Their exact text is included in the source pack and linked from the weekly notes; paths mentioned inside those snapshots refer to the original workspace.
