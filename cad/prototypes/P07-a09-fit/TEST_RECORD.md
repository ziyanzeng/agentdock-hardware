# P07 physical test record

[中文](TEST_RECORD.zh-CN.md) · [Assembly](README.md) · [Per-case CSV](test-record.csv)

Every case remains untested; there are no PASS results. The owner has RC522 and NFC tags. Availability of buttons, LEDs and R31 PCBs is not established; neither FFC is ordered. Tag installation is deferred at the owner's request and does not block mechanical fit work.

First record print appearance/dimensions, card dry fit, bonded guide behavior over 20 insertions, locator fit and bonded seam handling. Once the actual button/PCB is available, inspect locating holes, leads and plug clearance; perform 20 latch/release actions and unpowered contact measurements, then check height with the independently supported cover gauge. Twenty cycles are an initial fit screen, not lifetime or load qualification.

Record actual printer, nozzle, filament brand/lot, plate, project hash, cleanup, measured dimensions, adhesive and cure time. Preserve failed parts and photographs. Leave unknown values blank; do not enter nominal CAD values as measurements.

Run every [R31 interaction acceptance case](../../../releases/r31-controls-2026-10-29/INTERACTION.md), including error priority, multiple selection, frozen recording targets, no start from a boot-latched switch and deliberate restart after a fault. REC must follow actual capture; manually driving the signal high does not pass that requirement. Qualify actual selected FFC faces, conductor identity, seating, bends and audio. NFC read tests require documented final tag position, actual spacing and UID logs.

This stage does not measure complete-device loads, drops, long-term adhesive creep or the complete flip mechanism. Actual feedback must be reconciled into the full candidate after specimen tests; an empty record does not complete the goal.
