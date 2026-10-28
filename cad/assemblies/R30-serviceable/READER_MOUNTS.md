# RC522 reader docks — A25 nominal interface candidate

[完整中文版](READER_MOUNTS.zh-CN.md) · [Native](native/AgentDock_R30_A25_ReaderMounts.f3d) · [Evidence](evidence/A25/) · [Installed view](images/R30_A25_reader_installed.png) · [Frame](images/R30_A25_reader_frame.png)

## Source boundary

The selected kit remains HiLetgo B07VLDSYRW. The manufacturer's [product page](https://hiletgo.com/ProductDetail/2152065.html), available through the search index on 2026-10-27, states a 40×60 mm outline; the direct page fetch returned HTTP 502. It does not establish the purchased lot's thickness, holes, antenna boundary, components or assembled connector. **The new 1.6 mm PCB is a design target, not a measured or manufacturer-authenticated board model.** The prior 40×60×4 reserve is hidden and retained in the archive; it was not a valid PCB-thickness specification.

The mechanical design now supplies a real dock and a service path for that nominal interface. Fit, antenna alignment and reliable reading remain open. No electrical net, BOM, purchase or antenna location on an actual board changed.

## Parts and retention

Each slot gains one independent printed reader frame. Two short dovetail tabs are added to the existing N3 slot's rear legs, expanding sideways within the original rear print plane; no original N3 material is removed. The original NFC card, card latch and mounting screws/nuts are retained. Across three slots: three additional structural prints, no additional fastening hardware.

The frame drops over the tabs and rests on the base floor at Z3. The tabs occupy Z13–21, and their bottom-open sockets end at Z21.4. They prevent fore/aft and lateral separation. With the front cover installed, the frame's Z67.5 top stop has 0.5 mm clearance to the cover underside at Z68. This limits upward travel well before the short sockets can clear the tabs. **The cover is the frame's vertical retention; with it removed, the dock is intentionally lift-out.** Do not lift or turn over an open unit by its reader frame.

The frame has two short guide stations per edge, Z10–14 and Z50–54, rather than full-height tight slots. The channels span Y89.7–91.9 around the nominal PCB at Y90–91.6. The board is supported at Z6; 0.4 mm lateral clearance, 0.3 mm front/rear clearance and a 0.3 mm top-stop gap are trial targets. They deliberately permit slight play rather than relying on a continuous interference clamp. Actual edge copper, solder and components must be checked before reducing or changing these clearances.

A printed upper-right cantilever keeps the board from lifting. Release outward by 2 mm before extraction; do not force the PCB past the hook. The nominal flexible length is 30.3 mm, bending thickness 1.2 mm and depth 1.6 mm. The model prescribes a released shape; it does not prove material strain, force, fatigue or creep. The recess around it remains open for inspection and finishing.

The reader outline stays at X(center ±20), Y90–91.6, Z6–66. The card's tag recess center remains at Z62. This is **not** a proof of coil-center alignment: actual PCB antenna geometry, sticker orientation, RF spacing and adjacent-slot interference still require measurement and powered testing. No metal fastener is added near the board.

## Assembly and service

1. Fit the modified N3 slot using its existing interfaces. Finish the two short tabs and matching bottom-open pockets; remove elephant-foot interference. Do not widen blindly until the frame is loose.
2. Lower the empty frame onto the tabs until its feet reach the floor. Inspect the open middle and confirm both pockets engage; install the nominal reader into its short edge guides and bottom supports, with the top hook manually released.
3. Route and connect the reader leads while the front cover is off. The actual header and plug remain unselected mechanically; the reserved connector volume is not a verified harness design.
4. Confirm the board cannot rise past the returned hook. Close the front cover and verify the dock is vertically captured without preloading the PCB or bending the cover.
5. For PCB-only service, remove the NFC card and front cover, disconnect the reader lead, release the board hook and lift the PCB 75 mm before moving it forward. The frame, rear cover and flip mechanisms remain installed.
6. For whole-dock service, remove both covers and the NFC card, disconnect the reader lead and leave the PCB latched in its frame. Lift 11 mm to clear the short dovetails, move rearward 6 mm to clear the wider upper N3 back panel, then lift to 76 mm total and move forward 110 mm. Flip mechanisms remain installed. This is a clear reference path, not a hand-grip qualification. Refit by reversing it. PCB-only service still needs only the front cover removed.

## Nominal verification and printing intent

Native A25 checks pass: installed changed-part intersections, 825 staged service positions, 63 prescribed hook-release positions, 132 cover positions, 153 NFC-card positions and nine component/connector/finger reserves. All 2,751 other inherited body summaries are unchanged, including the front-wall MIC and A21 drivers. Reopen matches 2,760 visible solids. Boolean subtraction confirms zero original N3 material removed; each pair of side tabs adds 125.44 mm³ wholly inside the original Y86.3 rear plane.



See raw evidence for static, release, cover-removal, card-motion and service checks. Sampled clear poses are not a continuous swept-volume proof, force test, fit test or RF test. Component and connector prisms are provisional space reserves: components X(center ±18), Y91.6–94, Z8–64; header/mating reserve X(center ±11), Y91.6–108.6, Z7–18. They exclude assumed clear edge strips and therefore must be compared with the actual module. Do not treat the reduced solid PCB as elimination of the module's other geometry.

The frame's common rear plane is Y94.7, selected as the proposed print-bed face. In that orientation the flexure bends in the broad printed plane, the central opening remains open, and the two short socket interiors are reachable for filing. Small inward guide lips still require slicer/bridge review and a fit coupon. N3 gains sideways tabs wholly within Y80–86.3, retaining its original Y86.3 rear print plane and its existing support-demanding geometry; the historical S01 toolpath must not be reused for this changed part. No A25 G-code or whole-product manufacturing release is supplied by this revision.

## Iteration record and closure tasks

- A22 was rejected: local guide unions refilled portions of the docking pockets, lower mounting blocks occupied the PCB clearance, and tall rear ribs crossed the rear tray. Raw intersections and native are retained.
- A23 cleared the installed static check. A24 unified the reader frame rear plane and passed nominal service checks, but its N3 tabs protruded behind the original print-bed plane. A25 turns the tabs sideways, preserving that N3 plane; whole-dock removal now uses both covers and a short rearward clearance step. PCB-only service and cover independence are retained. A22–A24 remain history, not print selections.
- Close with actual board measurements: outline tolerance, thickness, solder height, usable edge strips, antenna polygon, header orientation and mated plug. Adjust parameters and regenerate if needed; no PCB cutting is intended.
- Print one dock/N3 interface first. Measure pocket fit, hook release/return, retained play and creep. Validate real harness disconnection and powered NFC reading with the actual tag/card in all three slots. Record physical results separately.
