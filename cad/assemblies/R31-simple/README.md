# R31 A13 — compact 246 mm assembly

[中文](README.zh-CN.md) · [Native Fusion](native/AgentDock_R31_A13_InternalNFC_ScrewMount.f3d) · [Five-plate print plan](manufacturing/A13-internal-nfc/README.md) · [Assembly IDs](manufacturing/A13-internal-nfc/ASSEMBLY_IDS.md)

The current layout is 246 × 158 mm. The main cover is at Z61; the straight display frames reach Z115, or 117 mm including the 2 mm feet. The base is one integral printable part. This replaces the 361.6 mm A11 two-half assembly. The size derives from the X1 Carbon's 256 mm bed minus the owner's 10 mm margin; the 3 mm brim is included separately in the plate layout.

![Native assembly](evidence/A13/assembly-iso.png)

Purchased PCBs, motors, bearings, connectors, switches and magnets retain their actual dimensions. Electronics move as complete assemblies; no PCB layout, FFC connector placement on a PCB, orientation or pin assignment changes. The exterior reduction is therefore approximate, not a uniform scale of real components. Slot pitch is 82 mm. All four control PCBs remain equally recessed: bottoms Z50.4, released tips Z66.195, 5.195 mm above the cover. Keycaps remain deferred.

| Structure | A13 construction |
|---|---|
| Base / covers | One 246 × 158 × 57 mm integral floor/wall/post base; two flat covers at Z57–61 |
| Control support | Three integral straight posts and one removable beam; locating bumps, no adhesive |
| Display frames | Three pairs of straight vertical supports with bottom/top beams; top beams raised 2 mm for the leaf sweep |
| Moving display | 72 leaves, each 52 × 20.4 × 0.5 mm with hinge interfaces preserved; 74 mm shafts; 20/24/60 teeth at module 246/361.6 mm; original bores restored after tooth-field scaling |
| Reader mounting | Flat cover-mounted backing plates; board bottoms Z10 and tops Z50 in a dedicated lane behind the lower PCB region; original 60 × 40 mm module envelope retained |
| NFC slots | Open toward the antenna, with guides only at the edges and the opposite face; card surface nominally touches the reader PCB |
| Cards | Two bonded 32 × 58 mm shells, 3.28 mm assembled thickness; matching K-1A/B, K-2A/B and K-3A/B IDs |

The middle reader is in front of its card; the outer readers are behind theirs. The middle card is also 11 mm farther forward. The modeled antenna region is offset 10 mm from the board center, opposite the header; cards align to that region. The first two headers point right, the third left. Explicit 8-way 2.54 mm header, mated socket and wire-bend reference solids reserve 16.5 mm from the board edge to the socket tail, then an 8 mm bend radius. These are conservative nominal design envelopes, not measurements of the owner's module/socket. Do not bury the header under a wall or bond over the antenna face.

![Wiring view](evidence/A13/internal-wiring.png)

Both card shells have a **0.64 mm exterior skin** and a **1 mm internal recess**, forming a central Ø26 × 2 mm cavity. Four opposing edge pads leave a nominal 0.6 mm tag gap about the card midplane; the assumed tag is Ø25.4 mm, not a verified owner measurement. Align the integral pins, place the tag between the pads, apply adhesive to the perimeter, and bond A to B. Keep adhesive off the antenna/tag coil. The tag midplane is nominally 1.64 mm from either exterior face. Both shells print separately, flat and open, without a printed moving hinge. For the requested electronics-free trial, assemble the empty card halves without permanently bonding them yet.

![Open card shells](evidence/A13/card-open-halves.png)

The 152 mm main/Voice and 127 mm Voice/MIC cable selections remain unpurchased. Their modeled external spans are 147 and 119 mm respectively, with unchanged connector interfaces. The unchanged A12 routes are developed finite-radius ribbon surfaces; native solid checks and nonlocal self-overlap checks are recorded in [A13 evidence](evidence/A13/). Actual engagement depth, allowable vendor bend radius, continuity and installation remain untested.

The complete set has **128 printed parts, including 72 leaves and 41 engraved major pieces**, on five X1C plates. Use only the A13 print package; A11 and all P05/P06/P07 sample selections are historical. The R31 electrical/TA package is unchanged by this mechanical iteration.

Native static intersections, cylindrical motion reserves (excluding the functional release tongue), continuous card withdrawals, downward control-harness reserves and both FFC routes are checked separately. These are nominal digital evidence, not RF/audio, bond strength, print-fit, flip timing, torque or electrical acceptance. The physical tag dimensions, sockets and cable engagement remain assumptions; do not infer completed tests. No printer job was sent.

This iteration moves the display assemblies rearward by 34 mm. Readers, right-angle headers, mating sockets and wire bends stay below the Z57 cover underside; board tops have 7 mm clearance. Only the 12 mm card grips remain exposed. Tags are centered at Z30 with the antenna-side slot face open.

Main PCB: **4 M3x12 pan-head machine screws + 4 M3 hex nuts**. Voice PCB: **4 M2.5x14 + 4 M2.5 hex nuts**. The base has through-holes and underside anti-rotation hex pockets. Neither PCB is glued, and no printed threads are used. Hold each underside nut until its screw engages; nuts can fall out after disassembly. For maintenance, remove the front cover, disconnect the affected harnesses, lift the controls and unglued C-1 beam, then unscrew and lift the PCB vertically. Front feet clear the nut pockets.
