# P07 V1 — fit samples extracted from A09

[中文](README.zh-CN.md) · [Test record](TEST_RECORD.md) · [Current product](../../assemblies/R31-simple/README.md)

**Withdrawn, 2026-10-29:** The owner cancelled sample printing in favor of full-device dry assembly. Use the [A10 nine-plate set](../../assemblies/R31-simple/manufacturing/A10-full/README.md). The following is historical preparation, not current print instructions.

Eight small specimens use the saved A09 geometry. Whole-device simplification and orientation review preceded this set. A09 and all PCB files remain unchanged. P05/P06 are historical and are not the files to print.

| Project, one plate each | Included parts, one each | X1C slice estimate |
|---|---|---|
| `projects/Team17_P07-V1_NFCFit_QTY1set_X1C_PLA_0p4.3mf` | N1 straight guide, N2 flat front, N3 plain 32 ×60 ×3 mm card | 19.0 g; 1 h 34 min |
| `projects/Team17_P07-V1_PanelBondFit_QTY1set_X1C_PLA_0p4.3mf` | P1 floor/post, P2 beam, P3 loose cover gauge, G1/G2 seam pieces | 32.11 g; 2 h 57 min 24 s |

Use the editable projects in Bambu Studio. The `print/` files preserve the reviewed slices; `stl/` contains individual parts in their selected print orientations. Profiles are inherited unchanged from the A09 study: X1 Carbon, PLA, 0.4 mm nozzle, 0.16 mm layers, four walls, Textured PEI, by-layer printing. Confirm the actual printer/material/plate matches before running. Support was enabled during review; both plates generated zero Support paths and no warnings. Nothing was sent to a printer.

## Assembly

NFC: dry-fit N1/N2 around the card before bonding. N2 contacts the two rail faces; keep adhesive out of the 32.6 ×3.6 mm channel and off the card. The card must slide vertically to the bottom stop. No latch, spring or NFC sticker is needed for this mechanical trial. For a later read test, reproduce the product's reader position and record the actual tag location; a reader held at an arbitrary distance is not product RF acceptance.

Panel: P1 preserves the integrated floor/post; P2 preserves the actual selector-to-post lever arm, board seating and locating pins. Bond the 8 ×12 mm post top to the matching beam underside, with the beam at Z51.4 mm and pins upward. Fit the real R31 B05 PCB only when available. The PCB bottom is Z61.4; its upper face is Z63. The P3 cover gauge is a separate 42 mm square ring, with a 30.4 mm opening and 4 mm thickness. It has no mounting support in this cropped fixture. Hold it independently with its lower face at Z68/top Z72; do not rest it on the PCB or button and call that the installed height. No printed PCB surrogate or keycap is included.

Seam: place G1 and G2 on the same flat surface, insert the small bump into its open pocket, then inspect the 0.2 mm nominal middle gap. Bond only after a dry fit. This is the actual A08/A09 locator detail, not a newly designed lap joint. Record the adhesive and full cure time before applying force.

![Current NFC sample](images/P07_V1_nfc.png)

![Panel fixture with loose cover gauge at nominal height](images/P07_V1_panel_height.png)

## Evidence and limits

[Source identity and parts](evidence/design.json), [actual slices](evidence/toolpath-qa.json) and [orientation/profile provenance](evidence/preparation.json) identify the checked files. Eight native solids and meshes are connected/closed; the separate Fusion archive reopens with matching solid summaries. Assembly checks exclude overlaps inside the imported supplier PCB component. Native and slice views were inspected.

Printing, fit, glue cure/strength, button feel, LED brightness/state behavior, actual FFC seating and electrical signals remain untested. The cropped beam and seam do not establish complete-frame strength, warpage or creep. No keycap, NFC tag recess, full-device print or purchase is included. Use [the blank test record](TEST_RECORD.md) for actual results.

The P07 native is also saved in private AgentDock → CAD Review → 03_Manufacturing_Trials, v1. Cloud reopen solid summaries and mesh match the local file. This does not change the physical-test status.
