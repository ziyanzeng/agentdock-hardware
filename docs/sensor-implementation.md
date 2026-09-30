# NFC, Hall and simple peripheral implementation

> Historical R1/pre-power decision record. The selected current board is [v0.1.0 LDO](../releases/v0.1.0/README.md), 60 × 100 mm, with power/protection/VBUS circuitry included. Earlier missing-circuit lists, dimensions and exports below describe their dated stage; physical validation/procurement obligations still apply.

[中文](zh/sensor-implementation.md) · [Interfaces](interfaces.md) · [Native mainboard](../pcb/agentslot_g431.kicad_pro) · [Hall probe](../pcb/hall_probe.kicad_pro) · [Current checks](../STATUS.md)

2026-09-28. User scope: implement NFC, Hall and simple peripherals; leave power selection for team discussion. Solder paste is planned for assembly. This does not establish a reflow process for every through-hole part.

## Drawn circuits

| Circuit | References and exact connection | Remaining decision or test |
|---|---|---|
| Three external NFC readers | J6–J8, generic 1×8 2.54 mm. 1=reader 3.3 V rail, 2=GND, 3=SCK, 4=MOSI, 5=raw MISO, 6=CS, 7=RST, 8=IRQ | Exact mating part, received-board label check and cable/RF tests |
| MISO buffer | U4 SN74LVC125AD candidate: raw MISO inputs 2/5/9, active-low OE 1/4/10 follow CS1/2/3, outputs 3/6/8 join SPI1_MISO | Check three-reader contention; not purchased |
| Buffer power and defaults | VCC14=3V3_NFC_RESERVED, GND7; C15=100nF. Unused A12=GND, OE13=reader rail, Y11=NC. R15–R17=10k CS pull-ups to reader rail; R24–R26=100k RST pull-downs; R27–R29=100k raw-MISO pull-downs | Reader rail source and load switch deferred |
| Three remote Hall inputs | J9–J11: 1=3V3_LOGIC, 2=GND, 3=HALLx_RAW. R18–R20=4.7k pull-ups. R21–R23=220Ω to PA0/PA1/PA2. C12–C14=1nF, DNP | Cable immunity, ESD selection, magnet and home-window tests |
| Three identical Hall heads | Each hall_probe: U1 DRV5023AJELPGMQ1 LPG 1=VCC, 2=GND, 3=OUT; C1=100nF; J1=3V3/GND/OUT. Candidate 12×18mm PCB | Exact header, bracket, marked-face orientation and magnetic gap |
| Reset | SW1 TL1105AF100Q candidate across NRST and GND; existing R1/C11 retained | School pickup and mechanical fit |
| Diagnostic LEDs | D1–D4 0805 SMD candidates (MPN/colour TBD) with R30–R33=1k. VBUS, 3V3, source qualification, heartbeat | Brightness, polarity, source qualification firmware, exact MPN and source |
| External validity LED | MCU VALID_LED_RESERVED → R34 1k → J12.1, J12.2=GND | Panel LED, colour and mounting; LED itself stays off-board |

NFC mainboard pin order differs from the purchased module. Use the [pin-to-label wiring table](remote-sensors.md#purchased-external-nfc-readers). Do not use a straight-through cable by pin number. Generic Hall headers are unkeyed candidate footprints, not a finalized keyed connector choice.

## Firmware and power dependencies

Keep all CS lines inactive before selecting one reader. Start SPI at 1 MHz, with one RF field active at a time. While the reader supply is off, keep SCK/MOSI/CS/RST low or high impedance and disable MCU pull-ups on module signals. Set valid CS states only after the rail is valid. U4 Ioff protects its outputs at zero supply; it does not isolate the other reader pins. Power-off leakage, startup defaults and shutdown order require bench checks.

Hall sensing is always on the logic rail. Startup homing is allowed, then calibrated step counting. One magnet reports one home window and cannot identify every page without movement or guarantee holding torque. Follow the bounded recovery sequence in [remote sensors](remote-sensors.md#magnet-placement-and-recovery).

## Scope still open

- 3.3 V regulator and input/output capacitors; motor and NFC switches; default-off hardware, fault feedback, soft start and bulk capacitors.
- VBUS overvoltage/transient/overcurrent/reverse-current protection; USB/CC and external-cable ESD; VBUS detection.
- Actual MacBook Pro M4 Pro and C-to-C source-current qualification, inrush, three-motor hold/move current, thermal and USB enumeration tests.
- Connector MPNs, received parts, assembly process, magnetic geometry and enclosure fit.

Native checks describe only the circuits that exist. Missing rail sources remain ERC findings; no fake mainboard power flags close them. Routing and physical verification are separate states in [STATUS](../STATUS.md). Do not fabricate this partial board.

## Assembly notes

Use an appropriate stencil/paste/reflow process for the SMD MCU, SOIC buffer, 0805 LEDs and passives. Fit through-hole USB, headers, button and remote TO-92 sensors according to their actual soldering limits; hand-solder after reflow unless a qualified through-hole reflow process and exact part ratings support otherwise. Confirm LED cathode pad 1 and anode pad 2, switch common-terminal pairs and the Hall drawing's viewing direction. The remote probe supply flags represent externally supplied rails, not onboard regulation.

Sources: [TI SN74LVC125A](../components/datasheets/74LVC125A/sn74lvc125a.pdf), [TI DRV5023-Q1](../components/datasheets/DRV5023-Q1/drv5023-q1.pdf), [E-Switch TL1105 drawing](../components/datasheets/TL1105/TL1105.pdf). Exact candidate parts remain separate from purchased parts in the [BOM](../bom/README.md).

## Motor pull-down placement

R3–R14 remain twelve discrete 100k 0805 resistors. They form a 3-column × 4-row grid: M1 uses R3–R6, M2 R7–R10, and M3 R11–R14. Column pitch is 4.5mm and row pitch 3mm. The component/courtyard envelope is approximately 12.41×10.95mm, versus the previous 3.41×37.95mm strip. Signal branches are rerouted at 0.25mm and local ground stubs at 1mm. This changes placement, not the resistor part type or pin assignment.

The left-edge copper remains inside the 50×100mm Edge.Cuts outline; its closest track/via copper is about 0.526mm from the left edge. Obsolete User.Comments reservations were removed. The USB connector housing overhang at the top is intentional; its two previously accepted silk-edge exclusions remain.

## LED package and layout revision

The CAD-assignment native schematic uses `LED_SMD:LED_0805_2012Metric`, approximately 2.0 × 1.25 mm. The previous round model represented the HLMP-1440 3 mm through-hole candidate. On 2026-09-28 the user approved changing D1–D4 to the assignment's standard 0805 SMD footprint. Exact LED MPN, colour, polarity marking, forward voltage, brightness and reflow limits remain procurement checks; the old school THT quote does not apply. The 3D model is a generic package envelope.

U4 and C15 move into the central space, with R27–R29 spaced alongside the buffer. R33 moves toward its LED. Connector positions, MCU pin assignments, the compact motor pull-down grid and 50 × 100 mm outline remain fixed. Signal cleanup removes unnecessary small zigzags; retained bends provide clearance and use straight/45-degree sections where feasible. The `Power_Signals` name describes a mixed inner layer, not an exclusively power-carrying layer; In1 remains the ground reference. This cleanup is not impedance or signal-integrity acceptance.


## Central layout and power placement allowance

The latest native 2D/3D review confirms D1–D4 as standard 0805 LEDs. U4 is at (77,101)mm, C15 at (80.5,94.5)mm, R27–R29 at x=69mm and y=99/102.5/106mm, and R33 at (91.6,95.5)mm. This opens the left-side connector/button area while using the former central gap.

Three `User.Comments` rectangles mark **planning space, not copper keepouts or fitted power circuitry**:

| Planned function | Bounds x1,y1–x2,y2 (mm) | Placement allowance |
|---|---|---|
| Input protection / logic regulation | 59,56–69,66 | 10×10mm |
| Reader power switch | 61,98–66.5,110.5 | 5.5×12.5mm |
| Motor power control / bulk | 66,126–81.5,134 | 15.5×8mm |

The combined 292.75mm² is a component-placement allowance. Existing copper crosses these regions; selecting actual regulator, switch, protection and bulk packages will require local rerouting and may require resizing/replanning. It is not evidence that every unselected part fits.

Across this layout refinement, total track segments changed from 1404 to 1176 (228 fewer), while vias changed from 179 to 235 (56 more). Total routed centerline also increased from 2802.76mm to 3234.16mm (about 15.4%). Straightening removes grid-sized zigzags; the new placement adds layer transitions. This is a placement/readability improvement with a via-count tradeoff, not a claim of globally optimal routing. Clearance-driven bends remain. All 47 original USB copper items retain their geometry; mainboard DRC, connectivity, parity and width checks pass for the present circuit.

Review [front layout](assets/mainboard-array-layout.png), [Power_Signals](assets/mainboard-power-signals.png), [3D view](assets/mainboard-sensors-3d.png) and [layout evidence](../validation/layout-refinement.json). Native views were reopened from the formal file after external edits. Exact 0805 LED procurement and the deferred power path remain open.
