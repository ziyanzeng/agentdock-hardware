# R30 installation and manufacturing audit — open

[中文](MOUNTING_AUDIT.zh-CN.md) · [Candidate and evidence](README.md) · [Every visible body](evidence/A43/mounting-inventory.json)

Current A43: A41 cable fixtures removed; F03 consolidated into F04, F06 into F07. F23 remains a routing reference, not a qualified harness.

Current inventory: 2,711 visible B-Rep bodies in 19 solid families plus one F23 reference mesh. F03/F06/F08 are retired. These are model bodies, not printed or purchased part counts. **Whole-device assembly/manufacturing acceptance remains open.** Read historical checks against their stated revision; they do not replace physical testing.

## Requirements trace

| ID | Goal | Present evidence | Remaining closure |
|---|---|---|---|
| M30-R01 | Simplify fastening | Ten former lid fastener positions removed; four integrated printed catches. Existing R29 printed pins/flexures retained. | Review remaining structural screws and print catch/pin/glue trials. No claim of minimum total fastener count. |
| M30-R02 | Every part supported and assembly feasible | New button load path reaches base; display ledges have cleats; complete body inventory. | Families Physical qualification across the listed families, harnesses and actual hardware access remain open; supplier-reference dimensions are not lot measurements. |
| M30-R03 | Front/rear covers removable with flips installed | Four cover pieces form two short dovetail assemblies with integral shoulders; A14 and A15 cover checks clear. MIC stays on the front wall. | Physical flexure behavior, hand access, worst-case dimensions, retention and final harnesses. |
| M30-R04 | FDM manufacturability | 3.2 mm perimeter walls, 4 mm covers, short open-ended joints; retained 3 mm floor. | Stepped cover/flexure orientation, supports, bed/brim occupancy and fit coupons. |
| M30-R05 | Small appearance improvements | R4 plan corners and 25 native R0.8 exposed-edge fillets across six shell parts. | Button/remaining bracket edge treatment and final cosmetic review. |

## Mounting families

| ID | Assembly / intended retention | Assembly and service dependency | Current disposition |
|---|---|---|---|
| F01 | Four cover pieces; two short dovetails per seam with integral shoulders; two side catches per cover | Join empty halves along X; ordinary front/rear service leaves each pair joined. Rear rims bear on left/right/rear walls. | A14 released-joint/catch/cover checks clear; A15 MIC payload stays on base. Fit, force, life, loaded support and hand access unaccepted. |
| F02 | Two base halves, broad wall fingers, two short floor dovetails and integral shoulders | Join empty base before electronics; use a flat fixture to assess seam step. No separate shell pins. | A14 joint insertion clear. A15 seals obsolete floor mic holes and integrates front-wall MIC guides/bosses. Seam loads, flushness and physical retention unqualified. |
| F03 | Retired into F04 | Two bridges and guide now one piece per slot | Six former guide screw/nut pairs removed; floor stops and removal path retained. |
| F04 | Integral support/guide and detector bridge per slot; retained cam, spring and NKK | Remove front cover, disconnect, lift intact; no guide-to-bridge fasteners | A42 stroke/removal checks pass, A43 fills retired cavities; real switch, pins, support cleanup and automatic routing untested. |
| F05 | Three N3 open-front guides/card/top-release hooks; six retained M3 feet | Seat guide feet, install fasteners, fit printed hook/root pin, insert card. Release paddle then withdraw card. | Base mounting pattern retained; card surroundings clear. Actual latch force, NFC sticker and fastener/pin fit untested. |
| F06 | Retired into F07 | Fixed ledge now integral with flip frame | Separate ledge/gluing removed; former 0.2 mm glue gap filled only at existing cleats. |
| F07 | Three integral frames/ledges on four short base keys each; one top-access M3 lock/nut per module | Remove covers and leads; screw out, rearward 7 mm, lift clear. Drivers and neighboring modules stay installed in checked poses. | A36 reduces 12 base screw/nut pairs to three; 921 service poses, three tool envelopes and nominal constraints clear. Print orientation, rocking/preload, stiffness and actual harness/hand access remain open. |
| F08 | Retired optical subsystem: zero current parts | No rods/receivers/windows to assemble | A40 owner deletion; old evidence retained, not a procurement or build requirement. |
| F09 | A15 front-wall MIC, one keeper, four soft edge pads, annular gasket and two M3 screw/nut pairs | Covers remove without MIC disconnect. Remove front cover, screws, keeper/pads, disconnect FFC, then board; nuts withdraw laterally. | Static, staged extraction, driver and two-scale acoustic gauges clear. Seals/preload, printed fit, 127 mm FFC contact mapping/bends and acoustics remain open. |
| F10 | A19 REC cap/guide, additional TL1105AF100Q and two independent adjustable stops; onboard SW4 retained, J8 parallel input | Front cover → release keeper/cap → unplug and release switch; screws withdraw upward, nuts slide outward through short open channels. | Nominal static, 205 service poses, nut restraint, two tool corridors, stops, cover/control and MIC slack checks clear. Harness/disconnect/strain relief, actual continuity/return, travel/locking calibration and printed life remain open. |
| F11 | Three A21 driver carriers: open base stops/two release arms; PCB rear lips/front flexures | Disconnect leads and remove rear cover. Carrier: release, lift 59 mm, rearward 60 mm. PCB: release, front tilt 8°, forward 4 mm, lift 20 mm. | Static, 699 service poses, 41 release states, 132 cover poses and nine plug reserves clear; no new separate fasteners. Actual board lot, plug/hand access, harness and printed fit/life remain open. |
| F12 | Three A25 nominal reader docks: sideways short dovetails, short guides/top flexure | Front cover captures dock. PCB-only service needs front cover/card removed; whole dock needs both covers and an 11-up/6-rear clearance step. Leads disconnect first. | Nominal geometry/service clear; 40×60×1.6 PCB thickness and edge/component/plug reserves remain assumptions. Actual lot/antenna/fit/force/RF and harness access remain open. |
| F13 | Four feet | Adhesive feet on clean base after bottom-access fastening; retain underside tool clearance. | Material, thickness, bond area, tip stability and screw/pin projection open. |
| F14 | Mainboard: four M3 pairs. Voice A: four M2.5×10 pairs directly on PCB | Front cover off, disconnect leads and remove screws; no optical hardware | A40 four screw removal paths clear. Clamp tolerance, actual torque and whole-board wiring service open. |
| F15 | Recessed Hall board/formed leads; carrier integrated into frame, one removable keeper and one M3 screw/nut per slot | Nominal side-sensing position retained; remove module for lateral service. Former continuous adjustment slots removed. | A16 short rear-open captive nut slot and keeper fence; one screw/nut per slot, no added parts. Static, nut anti-rotation, 369 fastener/keeper/nut poses, 183 whole Hall-payload poses and six driver envelopes clear with module isolated. Gap, actual tools, printed torque/retention and full module removal remain unqualified. |
| F16 | Three flat top bridges, original leaf-contact tongue and two M3 fasteners each | Install after drum/leaf assembly, before module installation; access from above. | A14 removes oval ring and grooved rails; static seat relief checked. Print strength/compliance and full leaf release still require tests. |
| F17 | Three motors and ear supports; two M3 fasteners each | Insert into frame, secure ears, then gear/shaft interface; keep original cable exit free. | Motor is explicitly present. Actual kit dimensions, torque, ear fit, driver heating and lead routing remain open. |
| F18 | Six bearings and six caps; four M2 cap screws per module | Fit bearings/shaft, close caps before top bridge. Module removal may precede axial service. | Precision retention kept. Fits, axial preload, endplay, thread engagement and printed-cap strength unqualified. |
| F19 | D shafts, keyed drums, motor/drum gears and idlers with sleeve/washer/screw stack | Assemble transmission off-base; set clamp/endplay, then mount module. | Complete prior transmission retained. Gear timing, true source dimensions, sleeve fit and full flap dynamics not revalidated by cover tests. |
| F20 | Three magnets, keyed resin wells, index hubs and removable caps | Establish pole orientation before bonding/capping; retain cap while adhesive cures. | R26 retention preserved. Adhesive, magnet source discrepancy, pole fixation and field tests remain open. |
| F21 | 72 visible flip leaves and hinge interfaces | Insert through drum hinge features before closing shaft/frame assembly; keep full moving envelope clear. | 82×30 leaves retained; front gap preserved. Complete gravity/dynamic cycle and hinge-life checks pending. |
| F22 | Individual PCB-soldered packages/connectors and USB source pins | Installed by PCB solder process; not independent enclosure fasteners. Check package/lead heights and paired plugs at assembly level. | Geometry/source classifications retained. Soldered CAD does not prove lot accuracy, connection strength or plug access. |

The inventory uses IDs with the `M30-` prefix, e.g. `M30-F08`. Reading each row as a physical installation pass is incorrect. PCB assemblies include legacy source bodies; supplier/package findings from R23 and earlier revisions remain unresolved unless explicitly superseded.

## Priority sequence for the next iteration

1. **M30-I01 / REC:** A19 supplies base support, guide and independent stops. Finish J8 harness/disconnect/strain relief, measure continuity/return, and calibrate/lock the stops. Onboard SW4 is retained without a long mechanical linkage.
2. **M30-I02 / MIC:** A15 front-wall mounting, staged service and acoustic geometry are implemented; close pad/seal preload, 127 mm FFC contact/engagement/bend/strain relief and acoustic tests. The 30 mm cable does not reach.
3. **M30-I03 / optics retired:** A40 removes the entire optical subsystem by owner decision. No optical sourcing/brightness task remains. Verify the sealed cover and revised PCB screws. See [decision](INDICATOR_DECISION.md).
4. **M30-I04 / readers/drivers:** A21 implements driver clips and base anchors. A25 adds reader retention with explicit assumed board thickness/edge reserves. Verify actual reader/driver lots, RF alignment, mated plug/hand access and printed holding force.
5. **M30-I05 / hardware and harnesses:** place remaining pins/fasteners; test driver/tool and finger access. Route both FFCs and all NFC/motor/Hall/selector/USB/service leads, with strain relief. Re-run cover and control checks.
6. **M30-I06 / manufacture:** review every changed part's orientation, support removal, fastener reduction and load path. Print catch/glue/fit coupons before whole-shell slicing; record measured failures. Finish modest base/button chamfers after functional edges are fixed.

The expected assembly order is: join the base → fit mainboard nuts/PCB → assemble controls and flip modules separately → seat removable B3 modules → fit Voice PCB/readers/drivers and harnesses → calibrate/test → fit independent covers → feet. A40 has no optical assembly step. A34 makes mainboard service explicit; unresolved physical and harness interfaces still prevent installation acceptance.

A36 full flip-base interface and remaining fabrication limits: [FLIP_MOUNTS](FLIP_MOUNTS.md). The mounting audit remains open.

A37 joins exterior corners of the F02/F03/F11 base guides, repairing 24 edge-only contacts without changing inner mating dimensions. Both base mesh checks and 921 flip/408 selector positions pass; global triangle self-intersection and physical acceptance remain untested. See [PRINTABILITY](PRINTABILITY.md) for P02 and the six-orientation study. F07 still requires actual four-key fit, locking and support-cleanup records.

## P03 shell print process

[Six-part process plan](SHELL_PRINT_PLAN.md) selects Z-up parts and a 45° XY rear-right layout. Rear-right bed margin grows from 1.086 to 7.248 mm; front face-up printing avoids support inside the five optical bores. Eleven conditional slices pass digital checks. Six selected parts estimate 711.79 g / about 55 h. A37 geometry/native/cloud remain unchanged; adhesion, support cleanup, shell joints and physical assembly remain unqualified.

A38/H01 addendum: the S2 front-left column clears Voice J1 straight entry, with 136 removal poses passing. MIC actuation requires prior keeper removal. The old S ribbon is rejected; 76 mm reach is unaccepted. All 19 PCB connectors / 20 links are registered, while complete mating harnesses and strain relief remain open. See [HARNESS_INTERFACES](HARNESS_INTERFACES.md).
