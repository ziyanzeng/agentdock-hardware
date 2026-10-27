# R30 installation and manufacturing audit — open

[中文](MOUNTING_AUDIT.zh-CN.md) · [Candidate and evidence](README.md) · [Every visible body](evidence/mounting-inventory.json)

Scope: R26 whole-device geometry plus R29 controls and R30 A04 mounts. All 2,778 visible bodies are assigned to the 22 families below; this includes soldered package bodies and modeled fastener pieces, not 2,778 independent purchased parts. Unmodeled wires, glue and some fasteners are additional work. **The complete mounting audit has not passed.** Digital checks mean only the stated nominal geometry was checked.

## Requirements trace

| ID | Goal | Present evidence | Remaining closure |
|---|---|---|---|
| M30-R01 | Simplify fastening | Ten former lid fastener positions removed; four integrated printed catches. Existing R29 printed pins/flexures retained. | Review remaining structural screws and print catch/pin/glue trials. No claim of minimum total fastener count. |
| M30-R02 | Every part supported and assembly feasible | New button load path reaches base; display ledges have cleats; complete body inventory. | Families F08–F12, harnesses and actual hardware access remain open; supplier-reference dimensions are not lot measurements. |
| M30-R03 | Front/rear covers removable with flips installed | Four main pieces become two glued covers; 524 prescribed poses clear with other cover installed. | Deforming latch transition, hand access, worst-case dimensions, retention force and final harnesses. |
| M30-R04 | FDM manufacturability | Rear seam avoids a 0.2 mm fragment; 3 mm ribs; flat ledges and side-printable rigid bridges. | Cover lap/catch support, complete frame orientation, slicer occupancy, bond strength and printed-fit coupons. |
| M30-R05 | Small appearance improvements | 2 mm outside cover-corner chamfers, original silhouette retained. | Base/button edge treatment and cosmetic review after mounting interfaces close. |

## Mounting families

| ID | Assembly / intended retention | Assembly and service dependency | Current disposition |
|---|---|---|---|
| F01 | Four covers, two permanent laps, two releases per cover | Glue halves first; covers install last. Release/lift/translate separately. No control wiring attached to covers. | A04 nominal removal clear. Clip transition, root durability, glue/hand access untested. |
| F02 | Two base halves, existing locating/lap interface, modified receivers and button-foot pockets | Bond and fixture the base before electronics. Do not use cover bonds to hold base together. | New base solids connected. Base seam load and adhesive/process qualification open. |
| F03 | Six button side bridges; keyed feet glued into floor pockets | Insert and fixture before PCB installation. Forward/back legs straddle PCB regions; upper arms support guide flanges. | New nominal support path and surroundings checked. Bond strength, post buckling, screw pilots/heads and assembly tools open. |
| F04 | Three B3 selector assemblies; printed cam/follower/return spring and NKK FB15ANEP4 | Assemble/continuity-test each module separately; attach to base bridge with two proposed flat-head screws; wire before cover. | R29 mechanism remains a trial. R30 guide mount modified; unplaced trial pins/hardware still need explicit installation accounting. 9 mm³ free-spring overlap per slot is not deformed-state validation. |
| F05 | Three N3 open-front guides/card/top-release hooks; six retained M3 feet | Seat guide feet, install fasteners, fit printed hook/root pin, insert card. Release paddle then withdraw card. | Base mounting pattern retained; card surroundings clear. Actual latch force, NFC sticker and fastener/pin fit untested. |
| F06 | Three fixed display ledges on frame cleats | Bond after dry-fitting and clamping each frame; keep top Z71. Stays attached during cover removal. | Nominal 4 mm front gap; minimum 204 mm² total overlap per ledge. No adhesive strength qualification. |
| F07 | Three continuous flip frames; four retained bottom-access M3 fasteners per module | Assemble/test module separately; fasten to base before electrical harness connection. Module removal still requires underside access and support. | A04 cleats added; frame/base attachment inherited. Further screw reduction, tool access and printing strategy open. |
| F08 | Five optical channels, currently only panel stubs | Require continuous guide path from actual LED, opaque partitions and base-mounted retention before cover closure. | **Open: floating stubs and incomplete optical path.** No additional diagnostic-light openings. |
| F09 | MIC-A cradle and digital microphone PCB | Preserve short 30 mm FFC; support cradle from base, locate and seal the bottom port; define external sound route. | **Open: cradle-to-base connection and acoustic path.** Bottom port at X208.5/Y49, PCB underside Z17; current lid hole is not a connected duct. |
| F10 | REC cap and Voice A SW4 | Needs independent guide, actuator path to actual SW4 and overtravel stop; assemble and measure before installing cover. | **Open: cap and switch are not mechanically linked.** Cap centered X229/Y35; SW4 envelope X180.30–188.20/Y47.75–53.75/Z10.05–18.60. |
| F11 | Three ULN2003 carriers and reference boards | Carrier has floor feet and board pilots; install carrier, board and mated motor/control connectors before rear cover. | **Open: explicit matching base anchors and actual board hardware/lot dimensions.** Four M3 carrier holes and four M2.5 board pilots per carrier are historical targets, not verified procurement. |
| F12 | Three RC522 reader reserves | Require adjustable nonmetallic edge retention outside antenna and cable space; insert/adjust from a documented direction. | **Open: 40×60×4 reserve is not a mounted board.** Actual module outline, antenna, thickness and connector unmeasured. |
| F13 | Four feet | Adhesive feet on clean base after bottom-access fastening; retain underside tool clearance. | Material, thickness, bond area, tip stability and screw/pin projection open. |
| F14 | Main/Voice PCB assemblies | PCB screws to existing standoffs; board edges and mounting holes are datums; plug connectors while cover is off. | Main D3.2 and Voice D2.7 native holes differ. Actual screw length/head/washer, component keep-outs and tool access open. |
| F15 | Recessed Hall boards, formed sensor leads, carriage/clamp/cover hardware | Set gap at drum side; support lead roots during forming. Existing extraction on adjacent installed slots is constrained: remove module first. | Retain adjustment screws for now. Magnetic gap, pole position, flexed leads, access and real board retention await physical tests. |
| F16 | Three top bridges with two M3 fasteners each | Install after drum/leaf assembly, before module installation. Access above. | Retained prior geometry; evaluate printed locating pins plus reduced fastening only after loads/tolerances are established. |
| F17 | Three motors and ear supports; two M3 fasteners each | Insert into frame, secure ears, then gear/shaft interface; keep original cable exit free. | Motor is explicitly present. Actual kit dimensions, torque, ear fit, driver heating and lead routing remain open. |
| F18 | Six bearings and six caps; four M2 cap screws per module | Fit bearings/shaft, close caps before top bridge. Module removal may precede axial service. | Precision retention kept. Fits, axial preload, endplay, thread engagement and printed-cap strength unqualified. |
| F19 | D shafts, keyed drums, motor/drum gears and idlers with sleeve/washer/screw stack | Assemble transmission off-base; set clamp/endplay, then mount module. | Complete prior transmission retained. Gear timing, true source dimensions, sleeve fit and full flap dynamics not revalidated by cover tests. |
| F20 | Three magnets, keyed resin wells, index hubs and removable caps | Establish pole orientation before bonding/capping; retain cap while adhesive cures. | R26 retention preserved. Adhesive, magnet source discrepancy, pole fixation and field tests remain open. |
| F21 | 72 visible flip leaves and hinge interfaces | Insert through drum hinge features before closing shaft/frame assembly; keep full moving envelope clear. | 82×30 leaves retained; front gap preserved. Complete gravity/dynamic cycle and hinge-life checks pending. |
| F22 | Individual PCB-soldered packages/connectors and USB source pins | Installed by PCB solder process; not independent enclosure fasteners. Check package/lead heights and paired plugs at assembly level. | Geometry/source classifications retained. Soldered CAD does not prove lot accuracy, connection strength or plug access. |

The inventory uses IDs with the `M30-` prefix, e.g. `M30-F08`. Reading each row as a physical installation pass is incorrect. PCB assemblies include legacy source bodies; supplier/package findings from R23 and earlier revisions remain unresolved unless explicitly superseded.

## Priority sequence for the next iteration

1. **M30-I01 / REC:** choose and model a guided transmission to actual SW4, characterize travel/overtravel and show a real support/load path. Keep switch as detector, not structural stop.
2. **M30-I02 / MIC:** anchor cradle without blocking bottom port or the 30 mm FFC; minimize and qualify sound path. Do not move MIC-A upward and assume the short cable still reaches.
3. **M30-I03 / optics:** map three slot LEDs plus REC/VALID to actual board references, complete each optical channel and light-tight base support. Five stubs do not satisfy this requirement.
4. **M30-I04 / readers/drivers:** add actual adjustable/clip retainers and base mating anchors; retain procurement-dependent dimensions as unresolved parameters. Check full mated connector envelopes.
5. **M30-I05 / hardware and harnesses:** place remaining pins/fasteners; test driver/tool and finger access. Route both FFCs and all NFC/motor/Hall/selector/USB/service leads, with strain relief. Re-run cover and control checks.
6. **M30-I06 / manufacture:** review every changed part's orientation, support removal, fastener reduction and load path. Print catch/glue/fit coupons before whole-shell slicing; record measured failures. Finish modest base/button chamfers after functional edges are fixed.

The expected assembly order is: glue shell halves → install rigid supports and fixed ledges → mount PCBs/readers/drivers → assemble/test controls and flip modules → fasten modules → route and secure harnesses → calibrate/test → fit independent covers → feet. This is an **order proposal**; it is not accepted until the above missing interfaces and actual insertion/tool paths are closed.
