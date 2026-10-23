# Full relayout and leaded power packages

[中文](relayout.zh-CN.md) · [Option comparison](README.md) · [Engineering](engineering.md) · [Procurement](procurement.md) · [Exact snapshot](verification.json)

**Both 60 × 100 mm proposal boards are fully connected.** KiCad 10.0.6 reports ERC 0, DRC errors 0, unconnected 0 and schematic/PCB parity findings 0 for each. Only the two original USB4085 silk/edge warnings remain; the user previously accepted these. No new rule exclusions were introduced.

Branch: `modeling/two-power-options-leaded-protection-relayout`. Root `pcb/` remains byte-for-byte at `64f5387`; previous option placement is recoverable at `5bac4c6`. Baseline component references and pad nets remain, except the previously approved U1.51 VBUS-detection assignment. Positions are intentionally changed throughout both proposals.

## Geometry and grouping

Coordinates are absolute KiCad millimetres. The board spans X=50–110, Y=50–150.

| Feature | Current location / reason |
|---|---|
| Four mounting-hole centers | (55,55), (105,55), (55,145), (105,145); 50 × 90 mm rectangular spacing, 5 mm edge inset |
| MCU U1 | (80,80), horizontally centered; local decoupling and fanout translated together |
| USB J2 | Body center X=80; origin (82.975,56.1) at 180°. The footprint origin is not its body center |
| Motor J3/J4/J5 | Pin 1 at (106.5,85), (106.5,106), (106.5,127); pin centers 3.5 mm from right edge; IN1–IN4, 5V, GND labels aligned on outer side |
| NFC J6/J7/J8 | Left edge, one vertical connector per slot; buffer and pull-ups remain a functional group |
| Hall J9/J10/J11 | Bottom edge; nearby pull-up, series resistor and filter/ESD groups; remote sensors stay off the main board |
| Motor pull-downs R3–R14 | Three compact rows of four, X=80/84/88/92 and Y=98/102/106 |
| Input protection | Upper right, close to USB; reverse-blocking MOSFET/controller and eFuse are separate blocks |
| Buck or LDO | Lower center; motor switch/bulk to its right, NFC switch to its left |
| Test pads | All retained at 4 × 4 mm. TP5 moved to (76,112) for probe access and motor connector text clearance |

A has 122 footprints / 44 additions; B has 117 / 39. [A placement](option-a-buck/placement.json) and [B placement](option-b-ldo/placement.json) enumerate every reference. Mounting holes and accessible connectors are arranged consistently in both options; remaining spaces are usable for assembly and review rather than an unused extension strip.

## Electrical changes

- TPS259470 → **TPS259630DDAR**, visible SOIC-8 perimeter leads. **Its bottom thermal pad still requires soldering** and cannot be inspected from above. Add **LM74700QDBVTQ1 + AO3404A** to restore reverse blocking. UV/OV divider, current resistor and soft-start capacitor were recalculated; this is not a footprint-only substitution.
- AP63203 → **TPS62160DGKT**, VSSOP-8 DGK, visible leads and no bottom thermal pad. It is a functionally compatible 3.3 V solution, **not pin-to-pin compatible**; 2.2 µH inductor, feedback pair and C20 connectivity were redesigned.
- Unavailable TPD2E2U06DCKR → stocked **TPD2E2U06DRLR**, exposed-lead SOT-553. Pin map changed to IO=3/5, GND=4, NC=1/2. The package's fixed 0.15 mm pad-edge gap has a local pad clearance; track clearance remains 0.2 mm.
- The obsolete 10 µF Murata suffix was replaced by **GRM31CR71C106KAC7L**, matching the 1206/10 µF/16 V/X7R requirement. All added resistors/capacitors now have exact proposed MPNs.

[Engineering](engineering.md) contains threshold/load/thermal calculations and primary sources. [Procurement](procurement.md) lists all 30 unique added MPNs, DigiKey links, prices and observed stock. Some observations are cached; U13's Marketplace-labelled page requires seller confirmation, and Q1 / 22 µF capacitors are NRND. Nothing is ordered or stock-reserved.

## Routing and checks

General power distribution uses **1 mm**, MCU-region supply branches **0.5 mm**, data **0.25 mm**. Fine-pitch leads cannot accept 1 mm directly: short USB power necks and IC pad escapes are enumerated by UUID, width, length and coordinates in each [A width audit](option-a-buck/pcb/routing-policy.json) / [B width audit](option-b-ldo/pcb/routing-policy.json). A few local routing constrictions remain narrower than 1 mm (up to 2.55 mm long in A); they require current-density review, not a blanket claim that every power segment is 1 mm.

Routing used fixed MCU-local copper, separate signal/power passes, local reconnection and native zone refill. Native DRC found and removed unused tails; cleanup was rechecked for every connected revision. A needed local Hall3/NFC1 reset rerouting to complete a 0.5 mm MCU supply path. All motor, USB, Hall and NFC networks were included in final parity/connection checks.

Existing short BOOT0 and VBUS-detection routes on In1 total **10.920 mm** in each board. They remain explicit exceptions to the preferred ground-plane-only layer. Ground continuity passes DRC, but this is not proof of an uninterrupted RF return path. The TA should inspect those cuts together with USB returns and the buck switching loop. No fabrication stackup or impedance certification is claimed.

| Current evidence | A | B |
|---|---|---|
| Native ERC | [0 findings](option-a-buck/review/relayout/erc.json) | [0 findings](option-b-ldo/review/relayout/erc.json) |
| Native DRC/parity | [0 errors / 0 opens / 0 parity, 2 accepted warnings](option-a-buck/review/relayout/drc.json) | [same](option-b-ldo/review/relayout/drc.json) |
| Native top render | [A render](option-a-buck/review/relayout/pcb-render.png) | [B render](option-b-ldo/review/relayout/pcb-render.png) |
| Visual record | [A review](option-a-buck/review/relayout/visual-review.json) | [B review](option-b-ldo/review/relayout/visual-review.json) |

The current native CLI renders were inspected. The attempted computer-use reopening encountered a **locked Mac**, so native GUI 2D/3D inspection is pending user unlock. This is recorded separately from successful CLI checks. A's L1 lacks a validated manufacturer body model; the absent 3D body is not clearance evidence. Old `review/*60*` files show the previous board, not this relayout.

## Remaining gates

- [ ] Finish native GUI review after Mac unlock; independently inspect pin-1/orientation, package lands and paste/thermal-via details.
- [ ] TA review of protection limits, reverse blocking, power sequencing, local necks, USB/ground return and buck loop/feedback.
- [ ] Verify actual Mac/cable USB-C current advertisement and implement source-permission enforcement before enabling all loads.
- [ ] Measure simultaneous three-motor load, MCU/NFC/Hall load, hot-plug/inrush, short-circuit response, ripple and worst-case temperatures. B remains limited by heat.
- [ ] Freeze exact baseline LED/connector/harness parts, refresh availability, validate NFC supply and harness interfaces, and inspect the L1 land pattern/3D envelope.
- [ ] Confirm mechanical access, mounting spacers, flip mechanism holding torque/detent and startup homing.

These are not Gerber-release files. Use `check_snapshot.py` for integrity, `record_relayout.py` only after new native checks/visual records. `record_snapshot.py` belongs to the previous fixed-placement revision and must not be used for this branch.
