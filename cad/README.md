# AgentDock CAD

[中文](README.zh-CN.md)

**Current: R31 A10, deep NFC pockets and the full-device print set.** The LED/commercial-latching-button PCB upgrade was completed and visually checked in KiCad first, then integrated into the complete Fusion assembly. All four control PCBs now share the recessed height; keycaps are deferred. The selected full-device set has 133 printed parts on nine X1 Carbon plates for dry assembly without electronics. P07 samples are withdrawn at the owner’s request.

| Purpose | Current record |
|---|---|
| Complete assembly, dimensions and checks | [R31 A10](assemblies/R31-simple/README.md) |
| Native Fusion archive | [A10 F3D](assemblies/R31-simple/native/AgentDock_R31_A10_DeepNFCCards.f3d) |
| Whole-device print package | [A10: 9 plates](assemblies/R31-simple/manufacturing/A10-full/README.md) |
| PCB package for the user to forward to TA | [R31 handoff](../releases/r31-controls-2026-10-29/README.md) |
| Current interfaces and remaining work | [Design map](DESIGN_MAP.md) |
| Revision reasons and superseded directions | [Design history](DESIGN_HISTORY.md) |
| Private Fusion model links | [Cloud index](CLOUD_INDEX.md) |
| Machine-readable current selection | [Current design](registry/current-design.json) |
| Canonical native script | [AgentDockCAD](tools/AgentDockCAD/AgentDockCAD.py) |

The long-lived branch remains `cad/mechanical-design`. R31 electrical changes are isolated under `pcb/r31/`; they do not merge into or replace the released mainboard baseline. Mainboard, MIC-A and every FFC position, orientation and pin assignment remain unchanged. Current CAD uses the checked R31 Voice A and panel STEP interfaces.

A06 replaces custom selector cams, NFC catches, dovetails and stacked clamps with straight columns, beams and flat plates, using simple locating pins and adhesive. Necessary flip-display geometry is retained. Native static, reserved-motion, card/cover extraction, connector-access and MIC-route checks pass within their documented scope. Fusion section views confirm the recessed three-slot switches. Nominal digital clearance is not physical validation, adhesive qualification or whole-device power acceptance.

P05 is withdrawn after negative physical feedback. P06 is a preserved preliminary study, not a current prototype instruction. R30 A43 and older native models remain history. Do not follow older print-selection or “stop pending P05” statements as the current plan. Keycaps and subsequent physical qualification remain future work; local orientation studies are recorded; no print job was released.

## Native files and synchronization

Save every maintained revision separately, locally and in the existing private **AgentDock → CAD Review** Fusion project. Follow [synchronization policy](SYNC_POLICY.md), verify cloud processing and reopen the selected model. A10 cloud v1 was reopened; visible solid summaries and the inherited mesh match the local archive, with no hidden superseded geometry. The [cloud record](registry/cloud-reopen-qa.json) distinguishes summary equivalence from exact topological equivalence.

Use `revision_copy.py` for the next named revision; never append old assemblies and hide them. Open only required designs, preserve any user edits, export/verify and close them. A06 and earlier builder snapshots are historical execution records, not commands to overwrite the current native. These are editable direct B-Reps, not a fully constrained parametric feature timeline.

Native/STEP/mesh archives use Git LFS. After cloning, install Git LFS and run `git lfs pull`; pointer text is not a CAD file. Preserve source provenance for vendor models. Recovery/session exports in `archive/` are history, not accepted manufacturing revisions.

After intentional changes, run `python3 cad/tools/catalog.py --write` then `--check`. Stage only the intended work and paired English/Chinese notes. Verify the SSH remote before a normal authorized push; never text-merge competing native archives. Physical fits, actual FFCs/harnesses, keycaps, strength, flip behavior, RF/audio, LED brightness and measured power remain open.

A08 restores two integral floor/wall/post base halves joined by two short locators and one bonded middle seam. The 133 current printed bodies generate no support paths in local orientation studies; physical qualification remains open.

A09 lowers the complete recording/Master panel 6 mm and removes the raised beam land. All four PCB bottoms are Z61.4 and released switch tips Z77.195, projecting 5.195 mm above the cover. PCB sources, FFC connectors and integral base halves remain unchanged.

A10 cuts Ø26 × 2 mm reader-facing recesses into all three NFC cards, leaving 1 mm floors. Other geometry is preserved. The [full print plan](assemblies/R31-simple/manufacturing/A10-full/README.md) replaces P07: nine plates, 133 parts, 1020.60 g, 62 h 20 min 48 s predicted. The same layout with old speeds takes 78 h 41 min 04 s; the moderate Generic PLA settings reduce predicted time 20.76%. No printer job has been sent.
