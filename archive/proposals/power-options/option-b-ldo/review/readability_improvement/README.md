# LDO schematic — readability improvement

> Historical report/export snapshot. The 2026-09-29 [USB correction and new schematic annotations](../usb-layout-improvement/README.md) supersede its USB routing status and contain the current ERC/DRC/hash evidence. [Current readability PDF](../usb-layout-improvement/agentslot_g431_readability_improvement.pdf). Electrical connections in the two schematics are unchanged by that annotation update.

[中文](README.zh-CN.md) · [Option B](../../README.md) · [Editable schematic](../../pcb/agentslot_g431_readability_improvement.kicad_sch) · [Review project](../../pcb/agentslot_g431_readability_improvement.kicad_pro) · [PDF](agentslot_g431_readability_improvement.pdf) · [SVG](agentslot_g431_readability_improvement.svg) · [Verification](verification.json)

**Presentation-only review copy, revision B-view-2, 2026-09-29.** The original [schematic](../../pcb/agentslot_g431.kicad_sch) remains the design authority for the existing PCB. This view changes drawing geometry, annotation placement and ground notation. No PCB, component selection, pin assignment or fitted/DNP decision was changed. Standard ground symbols give the review copy the native global name `GND` in place of the original local `/GND`; its connected pins are unchanged.

Open the suffixed project/schematic for interactive review, or use the vector PDF. Revision 2 fits on **one A2 sheet**, replacing the previous A0 review layout. The board remains 60 × 100 mm.

## Drawing convention

The local course reference was `CAD-Assignment/0911submission/kicad-cad-assignment-project.kicad_sch`. Its useful pattern is a functional module containing several compact circuit groups, rather than a continuous wire linking every item in the module.

- Keep every group inside its existing submodule boundary.
- Use short direct wires for resistor dividers, RC networks, parallel capacitors, LED/resistor pairs, Hall filters and buffer bias circuits.
- Use named ports between distant groups, even within the same submodule. Supply labels and standard `power:GND` symbols replace long return loops. Every ground annotation uses the native ground symbol; no bare GND local/global labels remain. Sideways connector ground symbols follow the short pin stubs, with repeated value text hidden to avoid crowding.
- MCU GPIO labels sit beside their pins on short aligned stubs. The repeated CC labels retain the existing PA9/PB6 and PA10/PB4 connections without a loop around the MCU.
- MCU capacitors form separate **VDD (C1–C4), VBAT (C5), VDDA (C6/C9), VREF+ (C7/C10), and bulk (C8)** groups. Each group has short local rails. All still use the original `3V3_LOGIC` and `GND` nets.
- The copy deliberately retains same-sheet **local labels** for signals and supplies, preserving their source net names exactly. Ground alone uses the standard global power symbol. Equal labels on this single sheet are connected electrically; a long visible wire is unnecessary. The assignment's framed global labels have broader hierarchy scope, which this one-sheet copy does not need.
- Dots identify wire junctions. Blue crosses denote intentionally unused pins. Red crosses retain DNP assembly status.

[MCU detail](mcu-detail.png) · [Hall detail](hall-detail.png)

## C12–C14 and the remote Hall boundary

**DNP means “Do Not Populate.”** C12–C14 are optional **1 nF signal-filter capacitors on the mainboard**, connected from the MCU side of R21–R23 to ground. Their pads and schematic connections remain; initial assembly leaves the capacitors uninstalled. The red cross does not mean a missing wire, an ERC failure, or that Hall sensing is disabled.

Retain them as tuning options until the actual harness is tested with the motors stepping. Populate only if measured noise reduction and homing-edge timing support it. This drawing revision does not decide to fit them or remove their crosses.

| Location | Circuit / hardware |
|---|---|
| Stationary remote head, close to the flip mechanism | DRV5023AJELPGMQ1, **100 nF local VCC–GND bypass**, three-wire interface / small carrier |
| Harness to J9–J11 | Pin 1 = `3V3_LOGIC`; pin 2 = `GND`; pin 3 = `HALLx_RAW` |
| Mainboard | 4.7 kΩ pull-ups R18–R20; 220 Ω series resistors R21–R23; optional 1 nF C12–C14; ESD U11/U12; MCU inputs PA0/PA1/PA2 |
| Moving mechanism | Magnet marking the unique home position |

“Remote” means away from the mainboard. The head may sit **inside the enclosure** near the mechanism; it need not be outside the housing. Its **100 nF supply bypass is required by the existing probe design and is not C12–C14**. One Hall/magnet pair gives home/not-home, followed by startup homing and step counting; it does not identify every page while stationary. See the [remote sensor plan](../../../../../../docs/remote-sensors.md) and [sensor implementation](../../../../../../docs/sensor-implementation.md).

## Review map

| Block | Circuit to trace |
|---|---|
| 01 | USB-C, combined USB2 pin pairs, data/CC ESD, VBUS/GND test pads |
| 02 | TVS, LM74700 + Q1 reverse-current protection, ANODE-referenced C31 |
| 03 | TPS259630 eFuse, compact UVLO/OVLO dividers, dV/dt, ILM, fault pull-up |
| 04 | LDL1117S33R with local input/output capacitors and test pads |
| 05 | VBUS divider/filter and Schmitt buffer |
| 06 | STM32G431 pin labels and functional decoupling groups |
| 07 | SWD header, reset pull-up/RC/button, reset pad, BOOT0 pull-down |
| 08 | Motor switch, default-off, current limit and output bulk |
| 09 | NFC switch, default-off, CT and QOD resistor |
| 10 | Three external motor headers and three grouped pull-down banks |
| 11 | Four onboard LED/resistor pairs and external VALID LED header |
| 12 | Three mainboard Hall conditioning groups, connectors and ESD |
| 13 | Three NFC headers, local MISO buffer/bias groups, U4 supply and unused gate |

## Verification and scope

KiCad 10.0.6 exported both netlists. All **91 networks have identical component-pin membership**, including intentional unconnected-pin nets. The only net-name change is `/GND` → `GND`, from the standard power symbol; the other 90 names match exactly. The copy retains **113 electrical components / 120 original symbol instances**, all values, footprints, DNP flags, part properties, symbol UUIDs and original embedded symbol libraries, and adds **66 standard ground-symbol instances** plus the standard `power:GND` library definition. Board-only mounting holes are outside this comparison.

[ERC](erc.json): **0 errors, 0 warnings**, using unchanged settings and no new exclusions. Revision 2 contains **199 local labels, 66 ground symbols and 404 wire segments**. Labels are intentionally retained where they make the drawing easier to follow. The original schematic, original project and pre-existing locally modified PCB retain their starting SHA-256 hashes. Evidence: [verification](verification.json), [source netlist](source.net), [copy netlist](netlist.net), [drawing intent](drawing-intent.json).

The native KiCad view and exported module details were visually inspected. This verifies the presentation copy; it does not close thermal, USB source-current, procurement, physical testing or fabrication gates in the [Option B review](../../README.md).

## Maintenance

Edit this copy independently for review. Reconcile proposed electrical changes into the authoritative design separately. **Do not use “Update PCB from Schematic” from this review project.** Source changes do not automatically propagate into it.

The snapshot builder is [`build_ldo_readability.py`](../../../tools/build_ldo_readability.py). It checks the source hash, refuses an open review editor and requires `--replace-review-copy` to overwrite the generated view. Rebuilding discards later manual edits to this review copy. Its saved `source.net` belongs to the recorded source hash; rerun native exports, connectivity comparison and visual review after rebuilding.
