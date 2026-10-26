# Assembly and validation record

[中文](zh/assembly-validation.md) · [Home](../README.md)

2026-09-27 · R1 · **Physical assembly and powered tests have not been performed.**

Use [design progress](../STATUS.md) for module completion and [pin assignment](interfaces.md) for the electrical interface contract. The firmware repository is reserved and intentionally empty. A generic logical connector does not establish a purchased module's keyed pin order.

| Stage | Current state | Required evidence before completion |
|---|---|---|
| Incoming parts | Motor bundle purchased; at least one motor/driver pair verified by photos, total inventory pending. HiLetgo NFC and DRV5023 Hall ordered; incoming counts and MCU procurement remain open. | Exact MPN, quantity received, package, markings, polarity and source; update both BOMs. |
| Mechanical fit | 50 × 100 mm PCB and four proposed M3 holes; package STEP available. | Actual motor, reader and connector dimensions, enclosure clearances, fastener access and cable bend space. |
| Power-path review | Pending regulator, switches, ESD/TVS and bulk capacitor selection. | Complete schematic, source-current qualification, default-off motor branch, startup/inrush and thermal budget. |
| Unpowered inspection | Not run. | Independent pin-by-pin review, orientation checks, solder inspection and resistance/short checks between rails. |
| First power | Not run; incomplete design must not be powered. | Complete power design and approved limits; use a current-limited source, record voltage/current/temperature and shutdown behavior. |
| MCU / SWD / USB | Logical wiring and imported subset routed; firmware not started here. | Correct VTref and custom SWD adapter, boot/reset, device identity, USB enumeration and unplug/replug recovery. |
| One motor + Hall | Not run; DRV5023 selected, remote head and harness pending. | Measure winding order/current, ULN drop/temperature, sensor supply and polarity, homing repeatability and stall/fault behavior. |
| One NFC channel | Not run; MISO buffer unselected. | Confirm module pin order, voltage, reset/IRQ, UID/NDEF operations, CS/MISO isolation and power-cycle recovery. |
| Three-slot system | Not run. | Concurrent motor/NFC behavior, peak current, thermal behavior, USB disconnect recovery and mechanical interference. |
| Fabrication release | Not released. | Close pending parts, electrical and mechanical review, ERC/DRC/parity, manufacturer stackup/impedance/current-width rules, then reviewed fabrication and assembly outputs. |

For each actual test, record date, operator, hardware revision/Git commit, firmware commit, exact setup/instruments, expected result, measured result, pass/fail, evidence path and follow-up. Keep measured results separate from planned limits; no test row above is an acceptance record.

Repository workflow: change the relevant design and both language documents together, rerun affected checks, update `validation/verification.json`, review `git diff`, and commit one coherent change. Purchase, download, schematic completion, routing completion and physical validation are separate statuses. Do not commit tool caches, editor locks, temporary routing candidates or credentials.

Use the [six test points](routing-widths.md) for unpowered continuity and later controlled bring-up. Confirm external driver supply polarity/jumper before connecting the split harness. The selected USB connector and added pads do not complete the power path.


## NFC / Hall assembly additions

Follow the [implementation record](sensor-implementation.md) for J6–J12 harnesses, LED polarity, SW1 terminal pairs and sensor orientation. Build three copies of the probe board. Reflow the SMD parts; fit through-hole parts afterward unless the exact parts and a qualified process support through-hole reflow. Confirm the NFC cross-wired harness with continuity checks before connecting readers. Probe checks alone do not validate cable ESD, magnetic gap or the incomplete mainboard supply.
