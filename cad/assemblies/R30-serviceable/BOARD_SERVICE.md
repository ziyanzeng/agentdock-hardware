# Removable selector supports and mainboard — A34

**2026-10-28 applicability update:** current revision is A43. [Review](../../DESIGN_RESET_REVIEW_2026-10-28.md) and [P05 trial](../../prototypes/P05-cleanup/README.md) control. Each guide/bridge set, detector/spacer set and ledge/frame set is consolidated. Six guide screw/nut pairs and retired cavities are removed. Their former separate-part/glue/lid-coupon instructions are superseded. No dedicated tie or FFC fixture remains. The versioned studies below remain references where unchanged, not the current print list.

[中文](BOARD_SERVICE.zh-CN.md) · [Candidate](README.md) · [Native](native/AgentDock_R30_A34_BoardService.f3d) · [Evidence](evidence/A34/)

## Problem and resulting assembly

The earlier six selector bridges were intended to be glued into the floor. Their upper bars would trap the main PCB during maintenance. A34 makes each B3 guide and its two bridges one removable module. Four feet bear directly on the base floor, broad short stops locate the feet, and the installed front cover limits upward movement. No bridge-to-floor adhesive or extra printed fastener is required. The central-right bridge retains the REC support.

The four mainboard screws and nuts are now represented. The electrical PCB, its mounting pattern, USB body, detector, latch travel, NFC cards, flip assemblies and front-wall MIC are retained. This is a nominal review candidate; it does not establish printed retention, button function, acoustic quality or a manufacturing release.

## Interfaces and dimensions

All dimensions are mm. X is left/right, Y front/rear, Z upward; floor top is Z3 and front-cover underside Z68.

| Interface | A34 definition | Qualification still needed |
|---|---|---|
| B3 feet | Four 8×4 bearing lands per module, centered X=cx±22.5, Y7/73.75; cx=60/180/300 | Flatness and load sharing |
| Base stops | 3.2 high; front feet have short front/back/outer-side stops, rear feet outer-side stops; nominal side gap 0.3 | Fit, wear, lateral strength, entry finishing |
| Cover restraint | Guide flange top Z67.7; 0.3 nominal free lift, 2.9 nominal stop engagement left at cover contact | Full tolerance chain, cover flex, impact/tilt retention |
| Guide/bridge connection | Two M2.5×10 flat heads and two AF5×2 nuts per module, axes X=cx±20,Y14 | Exact purchased hardware, torque and print strength |
| Guide nut slot | Outward-open, 5.4 wide, 2.4 high, 8 long; nominal nut Z59.2–61.2 | Anti-rotation, insertion and tool access on printed parts |
| Mainboard holes | Four D3.2 native holes at (13,15),(13,65),(103,15),(103,65) | Real PCB hole/outline/assembly tolerance |
| Mainboard retention | Four M3×8 socket heads, AF5.5×2.4 nuts; screw head seats at native Z11.51 | Real board top and clamp torque |
| Mainboard nut channels | Three rear-open and one left-open (103,15) channel, 5.9 wide×2.8 high; nut Z5–7.4 | Anti-rotation, printed roofs and received nuts |

The modified guide itself spans 49×26.2×35.8 (world X35.5–84.5, Y10.5–36.7, Z32–67.8 for S1); the cap and complete supported module have different envelopes.

The old narrow floor-key pockets are filled and the corresponding bridge keys removed. Front stops are tied into the front wall; rear stops are short and open. The support flange is extended forward with narrow arms outside the return spring. Original guide holes at Y32 are filled. The 24×24×6 cap, 8 mm total stroke and 5.5 mm stable-height difference are unchanged. These support changes do **not** make R29/S01 toolpaths applicable to the A34 guide or bridge.

## Assembly and service

1. Finish and join the two base halves. Deburr open stops and nut channels while empty. Dry-fit feet without forcing or gluing them.
2. Insert three mainboard nuts from +Y and the (103,15) nut from −X. Lower the PCB onto its original bosses and install four M3×8 screws from above. USB and all board leads must be disconnected for later board extraction.
3. Assemble and electrically test each B3 mechanism separately. Attach its two bridges using the six total guide screw/nut pairs; verify the moving spring clears the forward arms. S2 carries the existing REC module.
4. Lower each complete module onto its four floor lands. Route and connect its leads without crossing the stop seats or lid-contact flanges. The uninstalled cover provides no upward retention: support the module during open-cover servicing and keep the base upright.
5. Complete the existing reader, optical and harness assembly. Install the front cover; it captures the selector flanges while retaining its independent side catches.
6. For mainboard service: remove the front cover, disconnect the S1 module leads, lift S1 by 80 then forward by 110 in the checked path. Remove four mainboard screws upward; disconnect USB/FFC/all leads, lift the entire PCB assembly by 75 and move it forward by 110. Flips, NFC modules and rear cover remain installed in the sampled checks. These are checked clearance paths, not minimum hand travel.
7. After PCB removal, slide three main nuts rearward; the (103,15) nut slides left through its open channel. Guide nuts slide outward after their screw is removed, on an isolated module. Reverse the sequence for installation.

Actual connector release, wire bend/slack, hand reach and anti-rotation under torque remain open. The model contains rigid reference electronic solids, not live cables. Nominal screw withdrawal omits helical thread engagement and proves only a geometric extraction corridor.

## Source applicability and rejected iterations

The digital-voice mainboard source is `pcb/prototype2/mainboard/mainboard.kicad_pcb` in the voice worktree, not the top-level legacy v0.1 board. Its 60×100 outline maps into world X8–108,Y10–70 using X=8+(PCB Y−50), Y=10+(PCB X−50). The imported substrate is 1.51 thick versus the nominal 1.6; no electrical source was edited. File hashes and source URLs are recorded in [reference inputs](evidence/A34/reference-inputs.json).

[Westfield cap-screw dimensions](https://www.westfieldfasteners.co.uk/Datasheets/ScrewBolt_SHCap_M.pdf) supply the M3 D5.5×3 head and H2.5 tool reference. [Westfield countersunk dimensions](https://www.westfieldfasteners.co.uk/Datasheets/ScrewBolt_SHCsk_M.pdf) supply the M2.5 D5.08 maximum head and 1.69 maximum head height; the modeled 90° cone/rim is dimension-derived, not vendor CAD. [Nut dimensions](https://www.westfieldfasteners.co.uk/Datasheets/Nut_Hex_M.pdf) supply AF5/AF5.5. Nut thicknesses 2/2.4 are nominal design selections; the sheet lists minimum thicknesses 1.75/2.15. An Accu M2.5 listing gives a different maximum head diameter; hardware must be selected to the recorded envelope, not assumed interchangeable from thread size alone. No purchase or current-stock claim is made.

| Revision | Finding and disposition |
|---|---|
| A30 | Wider pads at Y32 interfered with keeper/spacer/guide; rejected native and report retained. |
| A31 | Moving to Y25 crossed the printed return spring; rejected native retained. |
| A32 | Y14 front arms cleared static geometry, controls and module/PCB extraction. Two front main-nut withdrawal paths collided. The 0.8-deep original floor keys also gave only 0.5 engagement after cover lift. Preserved as unselected history. |
| A33 | Broad stops and rear-open channels clear the other checks, but the (103,15) nut crosses the base-seam geometry; unselected history retained. |
| A34 | Three rear-open and one left-open main nut channels and broad open floor stops replace the failed withdrawal direction and shallow keys. No additional prints; six proposed guide screws now have explicit screw/nut geometry. |

## Printing and acceptance

Base halves remain floor-down candidates. Broad stop faces are short, exposed and reachable with a file. Guide and bridge orientation must protect the long legs and return-spring clearance; no A34 whole-part orientation/support audit or slice is accepted. Nut-channel roofs require a print coupon: do not treat a clear CAD slot as a proven horizontal bridge. Use selected real screws to test fit, anti-rotation and moderate clamp load before installing electronics.

Evidence checks static solids, discrete rigid service poses, prescribed controls, tool envelopes, cover capture and inherited geometry. It excludes tolerance accumulation, elastic cover/leg deflection, buckling, material creep, fatigue, dynamic shocks, automatic latch routing, electrical continuity, actual hands/plugs and continuous swept-volume proof. The front-wall MIC and independent cover direction remain controlling; front-wall sealing/acoustic and longer-FFC work remain separate open tasks.
