# Assembly and validation

[中文](zh/assembly-validation.md) · [Interfaces](interfaces.md) · [Status](../STATUS.md) · [Manufacturing review](manufacturing-review.md)

One system uses one LDO mainboard and three identical Hall probes. The circuit is drawn and routed; no powered hardware acceptance is recorded. Use the [current one-set BOM](../bom/DIGIKEY_ORDER.md), not a superseded proposal list.

| Stage | Evidence still needed |
|---|---|
| Incoming inventory | Count received MCU, motor/driver, readers, sensors and magnets; verify packages, polarity, school pickups and harness terminals |
| Mechanical fit | 60 × 100 mm mainboard, four corner holes, 12 × 18 mm probes, USB overhang, module/magnet positions and cable clearance |
| Unpowered inspection | Independent pin review, solder/thermal-pad inspection and rail resistance/short checks |
| First power | Current-limited bench supply; record startup, rails, inrush, eFuse/branch limits, reverse leakage and LDO temperature |
| MCU / SWD / USB | Correct custom SWD wiring, boot/reset, firmware identity, enumeration, both C-to-C orientations and reconnect/suspend behavior |
| One motor + Hall | Coil sequence/current, driver voltage drop, sensor polarity/gap, bounded homing and interruption recovery |
| One / three readers | Reset bias/levels, startup cycles, register/tag operations, CS-gated MISO, RF spacing and switched-rail backfeed |
| Concurrent operation | Three motors with USB/NFC traffic; droop, thermal behavior and invalid/stale display handling |
| Fabrication acceptance | Supplier DFM disposition, stackup/impedance, exact parts, mechanical and electrical review; quote submission alone is insufficient |

Reflow SMD parts using a qualified paste/profile. Fit through-hole connectors, TO-92 sensors and switch afterward unless those exact parts support the chosen reflow process. The eFuse has visible perimeter leads and a hidden thermal pad; inspect stencil/thermal-via design separately. Check NFC wiring by signal names, Hall face/pin orientation, LED cathodes and SW1 terminal pairs. See [sensor wiring](remote-sensors.md) and [test pads](routing-widths.md).

Each test entry needs date/operator, hardware and firmware revision, instruments/setup, limits, measured data, pass/fail and follow-up. Keep procedures separate from completed results. Manufacturing screening findings remain in the dated review; do not waive them through a documentation cleanup.
