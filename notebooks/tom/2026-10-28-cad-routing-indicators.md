# 2026-10-28 — A39 MIC route and A40 indicator removal

[中文](2026-10-28-cad-routing-indicators.zh-CN.md) · [Notebook](README.md)

- Event: 2026-10-27–28, America/Chicago; recorded 2026-10-28 during the session.
- Contributions: Tom specified independent revision files, front-wall MIC mounting and removal of the optical indicator approach. Codex performed the source audit, candidate geometry, Fusion operations, digital checks and paired records. No physical operator/test or work hours are claimed.
- Classification: owner decisions, CAD implementation, mathematical geometry and software checks; no physical measurement.

## Work and reasoning

The active A38 had already eliminated embedded hidden history. A39 copies/renames it and adds only a developed MIC ribbon reference, because the old S surface did not preserve flat-strip edge lengths. A wider return replaced a tighter conservative self-clearance failure. The selected family reserves 115–127 mm external length; 131 mm hits the S2 support. Total cable length includes unmeasured connector engagement, so 127±4 mm Molex 0150200104 remains a candidate and 4 mm minimum bend radius remains an assumption. No BOM, ordering or circuit change.

Tom subsequently rejects light pipes and permits external status lamps only where the existing circuit supports separately wired through-hole LEDs. Fresh KiCad XML and PCB-pad extracts show seven 0805 Voice LEDs and no dedicated lamp connectors; historical v0.1 J12 is absent from the current mainboard. A40 removes 13 optical components and seals five holes. Three shared receiver screws are shortened/lowered; all four Voice positions now use M2.5×10 directly on the PCB. The baseline keeps zero external status lamps and internal board LEDs for debug.

## Verification and evidence

- A39: all 2,751 B-Rep summaries unchanged; one reference mesh; 232 boxes cover the continuous length family, 136 S2 and 704 control/cover samples clear. Nonlocal separation and closed/oriented mesh checks pass; these are not FEA, full self-intersection or continuous-motion proofs.
- A40: 2,734 untouched summaries and mesh match; 2,738 resulting B-Rep bodies. Five full-thickness fill probes, changed static checks, 66 cover-addition and 100 screw-extraction positions pass. Actual clamp tolerance remains open.
- A40 local/private Fusion v1 reopens match, with 468 root / 1,435 total occurrences and no hidden geometry. Archive SHA-256: `518c4b5323ce7ed1b2d39a97799e69ef4d4d5db63756cf290df816ce101dc0de`.
- Modified A38/A39 review sessions were separately exported, ZIP-checked and synchronized before closure. Their edits are preserved independently, not silently merged. Verification ended with zero open documents.

[Route record](../../cad/assemblies/R30-serviceable/MIC_FFC_ROUTING.md), [indicator audit and decision](../../cad/assemblies/R30-serviceable/INDICATOR_DECISION.md), [raw A39](../../cad/assemblies/R30-serviceable/evidence/A39/), [raw A40](../../cad/assemblies/R30-serviceable/evidence/A40/), [cloud verification](../../cad/registry/cloud-reopen-qa.json), [history](../../cad/DESIGN_HISTORY.md). Raw exported source hashes and actual API snapshots are the evidence; Git commit follows this record.

## Remaining work

Qualify real FFC engagement/radius/pin mapping/retention and the rest of the harnesses; measure actual printed joints, switches, hardware and acoustics. Regenerate the right-front-cover slice before printing A40. R29/S01 and P02 packages are unchanged. No whole-device printing, physical acceptance or electrical release occurred. Continue on the one authorized CAD branch with independently named current-only native files.

## Continuation: H03 orientation investigation

After A40, tested 0/−90/+90/180° Voice placement using temporary copies of all 679 PCB/electronics bodies (51 roots). Static bodies clear in all four placements, but connector operation dependencies differ; the 180° J1 tail intersects a support. A restricted one-to-four-bend search found no ≤131 mm main ribbon route for either original or clockwise placement. This negative search is not a global feasibility proof. Retained A40 rather than publishing an unverified rotated revision. See the [H03 addendum](../../cad/assemblies/R30-serviceable/HARNESS_INTERFACES.md#h03-continuation--orientation-study-2026-10-28). Source archive unchanged, no new native, no remaining open Fusion document. Corrected the current assembly sequence to omit retired optical work. Harness routing/retention remains open.
