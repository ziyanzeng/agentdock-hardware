# A21 driver mounts — open retainers and service paths

[中文](DRIVER_MOUNTS.zh-CN.md) · [Mounting audit](MOUNTING_AUDIT.md)

A21 replaces the uncompleted screw attachment of the three driver carriers with base-integrated locating stops and two printed release arms per carrier. It replaces the four proposed PCB screws with two fixed rear lips and two front flexures. No separate pins or new fasteners are added. The 24 eliminated positions are **previously proposed screw positions**, not 24 screws removed from an installed prototype.

The electronics remain the preserved 16-body mgesteiro ULN2003 public reference per slot, not authenticated geometry for the purchased ELEGOO lot. The 31.7×34.5×1.6 mm PCB and its component models move rigidly 2 mm forward; nothing is scaled or trimmed. Board undersides stay at Z12.4 and component/lead geometry is retained. Actual board outlines, components, solder, connectors and tolerances still require comparison with received parts. The unchanged RC522 bodies remain unmounted reserves; A21 does not resolve their fit.

## Geometry and print intent

- Each carrier is one connected print with four broad, solid feet on the existing floor datum Z3, rails above the flip-frame foot at Z7, and four support lands under the existing board-hole regions. Feet stay at X=cx±21/Y152 and 169; they locate against short open L stops with 0.4 mm nominal radial/plan gap. The stops use broad faces, not press-fit round pins. Obsolete driver/carrier pilot holes are filled.
- Two base arms run forward from rear roots. Their free length is 22 mm, bending thickness 1.2 mm and vertical depth 3.5 mm. Hooks lie over the front feet with a nominal 0.2 mm vertical gap. Prescribed outward release is 2 mm. The underside is open for support removal; flexure/guide regions still need slicing and finishing review.
- Two carrier front arms have a nominal 16 mm free length and 1.2 mm bending thickness, with prescribed forward release 1.8 mm. Their hooks and the fixed rear lips have undersides at Z14.3, about 0.30 mm above the reference PCB. The lip's rear upright starts at Y174.9, leaving clearance for the board's tilt; its outer edge Y176.5 is 1.1 mm from the rear wall.
- These clearances intentionally avoid interference-based retention. They can allow slight board movement; print fit, rattle, creep, retention force and fatigue are not accepted. Geometry alone cannot establish a safe deflection for unspecified PLA.
- Candidate printing is carrier feet down and base floor down, with support under bridges/arms where necessary. Supports, accessible cleanup, layer orientation and actual wall paths must be inspected before selecting a print process. No new R30 print file is released by this note.

## Assembly and service sequence

For whole-carrier installation, remove the rear cover and keep the front cover/flip modules installed. With harnesses disconnected, bring the populated carrier from behind at the checked raised position, move forward, hold both base arms outward, lower the four feet into the open stops and release the arms. Check both hook shoulders visibly engage. Connection/strain-relief details remain a separate unfinished interface.

For whole-carrier removal, disconnect every driver lead, release both base arms outward 2 mm, lift the carrier 59 mm, then pull rearward 60 mm. The rear cover is removed; neither the front cover nor the three flip modules is removed in the sampled path. These are clearance targets, not a hand-force or cable-removal demonstration.

For PCB-only service, leave the carrier seated. Disconnect the leads and release both front PCB arms forward 1.8 mm. Tilt the board's front upward 8° about its rear underside edge at Y174.25/Z12.4, pull it forward 4 mm, then lift 20 mm. Reverse this path to install it under the rear lips. Do not bend the PCB or force it vertically past the fixed lips.

## Recorded checks and limits

[Raw A21 results](evidence/A21/) retain every checked pose and collision, with the final result in `check-status.json`. The six service sequences cover 699 positions: three whole-carrier paths ×120 and three board-only paths ×113. Static checks exclude only preserved within-vendor-module contact geometry; cross-part contacts are checked. Release, cover and plug-space results are reported separately rather than inferred from a static fit.

The provisional plug checks use provisional rectangular reserves above the reference control, power and motor connector regions. They do not establish the actual mating part, wire bend radius, finger access or an electrically correct harness. No electrical source/BOM/procurement changed.

A20's base clip roots/front locators collided with the flip feet in Y139–147/Z3–6, 108 mm³ per slot. That native and its intersection bounds are preserved. A21 keeps the feet at the original Y152/169 stations, moves the clip roots behind the carrier and moves the PCB supports forward independently. No flip-frame geometry was cut away to conceal the conflict.

Front-wall microphone, A19 REC, Hall sensing, drum, motor, gears and the user-visible interface remain inherited. A21 is a review candidate; physical acceptance and the complete mounting/manufacturing objective remain open.

Final A21 static, 699 service poses, 41 release states, 132 cover poses and nine plug reserves pass. Local reopen matches 2,757 body summaries. No original base material is removed; additions lie within Y147.4–177.2. The other 2,704 retained body summaries are unchanged.

![Installed driver](images/R30_A21_driver_installed.png)

Private Fusion A21 v1 processing is complete; cloud reopen matches all 2,757 local visible body summaries. See `cad/registry/cloud-reopen-qa.json`.
