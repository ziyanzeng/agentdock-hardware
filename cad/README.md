# AgentDock CAD

[中文](README.zh-CN.md)

Current: **R31 A13, 246 mm compact assembly, centered NFC tags and a five-plate whole-device print set**. The base prints as one part. All four controls remain equally recessed. Straight columns, beams and plates replace the old complex support mechanisms.

| Purpose | Record |
|---|---|
| Assembly and dimensions | [A13 design](assemblies/R31-simple/README.md) |
| Native model | [A13 F3D](assemblies/R31-simple/native/AgentDock_R31_A13_InternalNFC_ScrewMount.f3d) |
| Printing and assembly IDs | [A13 five plates](assemblies/R31-simple/manufacturing/A13-internal-nfc/README.md) |
| Existing PCB handoff | [R31 incremental TA package](../releases/r31-controls-2026-10-29/README.md) |
| Interfaces / history | [Design map](DESIGN_MAP.md) · [History](DESIGN_HISTORY.md) |
| Private cloud / current selection | [Cloud index](CLOUD_INDEX.md) · [Registry](registry/current-design.json) |

No PCB layout, FFC connector datum on a board, orientation or pin meaning changed in A13. Native electronics moved as complete assemblies. P05/P06/P07 and A11 printing selections are historical. Keycaps and physical qualification remain future work; this package is for the owner's laboratory dry assembly without electronics. No printer job was sent.

Maintain separate revision-named native files on `cad/mechanical-design` and in private **AgentDock → CAD Review**. Follow [SYNC_POLICY.md](SYNC_POLICY.md), use `revision_copy.py`, verify cloud completion/reopen, and close reviewed documents. Do not accumulate hidden old geometry. Model files are editable direct B-Reps, not a fully constrained feature timeline. Native/STEP/mesh archives use Git LFS; run `git lfs pull` after cloning.

Regenerate `python3 cad/tools/catalog.py --write` and check `--check` after intentional changes. Stage only intended files and paired English/Chinese notes. Normal authorized pushes use the confirmed SSH remote; never force-push or merge main during routine CAD iteration. Digital clearance and synchronized files are not physical acceptance.

A13 buries all RC522 modules in the widened 158 mm body. Main and Voice PCBs use removable through-bolts and underside hex nuts; C-1 remains unglued.
