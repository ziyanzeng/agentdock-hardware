# AgentDock digital enclosure requirements package

[中文](README.zh-CN.md) · [Mechanical index](../README.md)

**AD-MRS-001 Rev 0.1, 2026-10-25 — submitted for requirements review.** Configuration: v0.2.0 mainboard + v0.2.1a Voice A + MIC-A, on `hw/v0.2.0-voice`; electrical input commit `03ce694616a7f1f797079bf53010b97a1a297e06`.

This package contains the evidence audit and requirements review draft. The user subsequently authorized an initial Fusion 3D iteration based on the preserved visualization; see the [authorization](inputs/3d-iteration-authorization-2026-10-25.md) and [current CAD progress](cad/README.md). The earlier 2D-only boundary below describes the original plan and no longer limits this authorized iteration. No overall enclosure dimensions, fabrication, or physical acceptance are released.

## Review documents

| Edition | Editable Word | PDF |
|---|---|---|
| English canonical | [MRS EN](documents/AD-MRS-001_Enclosure_Requirements_EN_Rev0.1.docx) | [MRS EN PDF](documents/AD-MRS-001_Enclosure_Requirements_EN_Rev0.1.pdf) |
| Complete Chinese counterpart | [MRS ZH](documents/AD-MRS-001_Enclosure_Requirements_ZH_Rev0.1.docx) | [MRS ZH PDF](documents/AD-MRS-001_Enclosure_Requirements_ZH_Rev0.1.pdf) |

The published Rev 0.1 documents contain 44 requirements, 16 open-input closure tasks, five reserved drawing groups and the next-stage contract. Each requirement has an ID, acceptance basis, source, verification method and design trace. Critical unknown dimensions remain explicit and prevent the affected interface from being frozen.

The editable trace now contains **53 requirements**, including eight R03/R04/R05 additions and the R09 microphone procurement requirement. See the [R05 bilingual compact-display addendum](inputs/r05-compact-display.md) and [current native CAD](cad/README.md). These additions have not been reissued into the Rev 0.1 Word/PDF files.

## Confirmed product inputs

- Four printed shell main parts form two permanently joined left/right assemblies: base and lid. Maintenance separates the screwed lid from the base; neither adhesive seam is reopened.
- Three stationary custom cards have their own slot latches, a circular NFC recess on one face and an elongated paper-label recess on the opposite face. This latch is distinct from each voice push-push selector.
- Selected NFC tag: [ASIN B0BKZVMPCV](https://www.amazon.com/dp/B0BKZVMPCV). The inspected listing specifies 25 mm PVC and **no adhesive**. Thickness/tolerance and an added adhesive layer remain to be qualified. Selection does not establish purchase or receipt.
- Exactly five exterior indicators: Voice A D1/D2/D3/D4/D7. Four diagnostic PCB LEDs stay internal; external module LEDs are also checked for light leakage.
- User confirmed school **Bambu P1S**, with blue or orange ordinary printing material available. Polymer/grade, actual nozzle and profile keepouts remain open. The original MakerWorld files remain unavailable; the complete iz2k reference and its R05 derivative are now saved in the CAD package.

## Editable engineering records

| Record | Coverage |
|---|---|
| [Component audit](data/component-audit.csv) | 210 native footprint instances: 182 fitted, 4 DNP, 24 mechanical/test features |
| [Package envelopes](data/package-envelopes.csv) | 51 fitted MPN groups; package evidence and remaining height/lead qualification |
| [Board envelopes](data/board-envelopes.csv) / [interfaces](data/board-interfaces.csv) | Six physical boards; native positions, rotations, holes and pad nets |
| [Dimension register](data/dimension-register.csv) | 53 parameters with evidence class, tolerance and unresolved status |
| [Harness register](data/harness-register.csv) | 19 paths including both FFCs and temporary SWD service access |
| [External mechanical BOM](data/external-mechanical-bom.csv) | 26 rows covering cards, modules, mechanics, optics, adhesive and fasteners |
| [LED visibility](data/led-visibility.csv) | Nine PCB LEDs, exactly five external |
| [Requirement trace](data/requirements-trace.csv) | Bilingual requirements linked to future MDD sections and drawing groups |
| [Open issues](data/open-issues.csv) | Measurement/decision, proposed role and affected interface |
| [Sources](data/source-register.csv) / [input manifest](data/input-audit.json) | Source locations, hashes, electrical commit and audit results |

The automated audit checks native PCB/BOM/schematic identity and assembly flags. It does **not** measure installed heights, certify mating connectors, prove mechanism clearance, or establish NFC/acoustic/thermal performance. Courtyards are not installed or service envelopes. Owners in the open-input register are proposed roles, not accepted assignments.

`bom_procurement_record` preserves the versioned BOM text; it is not a fresh inventory or receipt confirmation.

## Review and continuation

1. Review the MRS configuration, requirements and open-input closure plan. Record accepted changes and reviewer/date in the next revision.
2. Close or explicitly bound the inputs affecting the proposed MDD arrangement. Obtain the reference mechanism files and measure the actual modules, connectors and card tag.
3. Prepare AD-MDD-001 with spatial budget, dimensional chains, joints, controls, optics, acoustic stack, wiring and assembly; obtain the planned MDD review.
4. Original plan: execute AD-DRW-2D through Fusion Computer Use, verify sketch-only drawing/export capability, and deliver editable native files, PDF and per-sketch DXF. The later authorization also permits the initial 3D iteration; it does not establish physical or fabrication acceptance.

## Reproducibility

The accepted user clarifications are recorded in [accepted inputs](inputs/accepted-inputs.md). Structured bilingual content is in `inputs/content.json`. `tools/audit_inputs.py` reads native electrical files without modifying them; `tools/build_content.py` produces the registers; `tools/build_mrs.py` creates both Word editions. Use the Codex bundled Python runtime for DOCX generation. PDF rendering and page review must follow every document change. The [QA record](data/qa-report.json) records checks and their limits.

[R09 microphone CAD and procurement / 麦克风模型与采购要求](inputs/r09-microphone-procurement.md).
