# AgentDock CAD

[中文](README.zh-CN.md)

Current: **R31 A14, 246 mm compact assembly, centered NFC tags and a five-plate whole-device print set**. The base prints as one part. All four controls remain equally recessed. Straight columns, beams and plates replace the old complex support mechanisms.

| Purpose | Record |
|---|---|
| Assembly and dimensions | [A14 design](assemblies/R31-simple/README.md) |
| Native model | [A14 F3D](assemblies/R31-simple/native/AgentDock_R31_A14_QuickRelease_RecessedUSB.f3d) |
| Printing and assembly IDs | [A14 five plates](assemblies/R31-simple/manufacturing/A14-S02-speed/README.md) |
| Existing PCB handoff | [R31 incremental TA package](../releases/r31-controls-2026-10-29/README.md) |
| Interfaces / history | [Design map](DESIGN_MAP.md) · [History](DESIGN_HISTORY.md) |
| Private cloud / current selection | [Cloud index](CLOUD_INDEX.md) · [Registry](registry/current-design.json) |

No PCB layout, FFC connector datum on a board, orientation or pin meaning changed in A14. Electronics retain their A13 assembly positions. P05/P06/P07 and A11 printing selections are historical. Keycaps and physical qualification remain future work; this package is for the owner's laboratory dry assembly without electronics. No printer job was sent.

Maintain separate revision-named native files on `cad/mechanical-design` and in private **AgentDock → CAD Review**. Follow [SYNC_POLICY.md](SYNC_POLICY.md), use `revision_copy.py`, verify cloud completion/reopen, and close reviewed documents. Do not accumulate hidden old geometry. Model files are editable direct B-Reps, not a fully constrained feature timeline. Native/STEP/mesh archives use Git LFS; run `git lfs pull` after cloning.

Regenerate `python3 cad/tools/catalog.py --write` and check `--check` after intentional changes. Stage only intended files and paired English/Chinese notes. Normal authorized pushes use the confirmed SSH remote; never force-push or merge main during routine CAD iteration. Digital clearance and synchronized files are not physical acceptance.


A14 restores left/right quick-release clips on both covers, with no cover-to-base glue. USB uses a recessed close-fitting aperture. Main, Voice and all four button PCBs use printed edge stops and top screws into owner-tapped seats. The body remains 246x158 mm, with a 57 mm one-piece base, cover top Z61 and display frame top Z115.

Use 4 M3x8 screws for Main, 4 M2.5x8 for Voice and 2 M2.5x8 for each button PCB: 16 screws total. M3 pilots are Ø2.50 mm and M2.5 pilots Ø2.05 mm, through the printed seat. No threads or underside nuts are modeled. Clean/tap before electronics installation. Lower Main 0.9 mm to the right, slide left into the Type-C aperture, then fasten from above. C-1 remains unglued and removable.

S02 changes slice speeds on all five plates; native CAD remains A14. Total estimated time is 26 h 07 min, saving 11 h 29 min 30 s. Layer height, wall count, infill and placement are unchanged; physical finish remains unverified.
