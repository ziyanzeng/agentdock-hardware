# Recorded design decisions

> Historical R1/pre-power decision record. The selected current board is [v0.1.0 LDO](../releases/v0.1.0/README.md), 60 × 100 mm, with power/protection/VBUS circuitry included. Earlier missing-circuit lists, dimensions and exports below describe their dated stage; physical validation/procurement obligations still apply.

[中文](zh/decisions.md) · [Interfaces](interfaces.md) · [Source specification](references/README.md)

| Decision | Reason and scope | Current state |
|---|---|---|
| STM32G431RBT6 / LQFP64 | Main controller selected in the component baseline | Selected; procurement and powered bring-up pending |
| Motor phases on PC0–PC11 | Original PB4/PB6 allocation conflicts with UCPD use | Reflected in current pin intent and design |
| PA11 D−, PA12 D+ | Correct native USB pin functions; original shorthand was ambiguous | Reflected in current wiring |
| Separate CC1/CC2 and DBCC connections | UCPD sink/dead-battery scheme requires explicit review | Drawn; startup/current qualification unvalidated |
| HSI48/CRS clock plan | Avoid adding an unselected crystal from the prior assignment | Planned firmware configuration; hardware/USB validation pending |
| Custom five-pin SWD | J1 is VTref, SWDIO, SWCLK, GND, NRST | Drawn; not a standard Cortex 10-pin header |
| USB4085-GF-A selected (2026-09-28) | Assignment footprint and GCT USB 2.0 pinout/PCN checked; school source confirmed by user | DNP removed; pickup count, protection and host-current qualification remain open |
| Keep raw reader MISO nets separate | Isolation part and exact reader behavior not yet settled | Buffer unselected; reader test pending |
| Reject direct 3.3 V US5881 assumption | Minimum supply is 3.5 V | Superseded by ordered DRV5023AJELPGMQ1; remote circuit pending |
| Four layers, 50 × 100 mm target | User-defined initial board envelope | R1 laid out; final density/stackup/mechanics pending |
| External motor modules / 1×6 headers (2026-09-28) | User photos show ULN2003AN driver boards and 5 V motors; user selected six-pin mainboard interfaces | U2/U3 removed; J3–J5 pins 1–4=IN1–IN4, 5=5V_MOTOR, 6=GND; exact header rating and module power polarity pending |

Future decisions belong in a linked Issue with options, evidence, selected outcome and affected BOM/net/interface records. Summarize accepted outcomes here with a date; preserve superseded reasoning as history rather than leaving two conflicting active specifications.

2026-09-28: user requires three motors to operate simultaneously and limits initial host qualification to the 2024 14-inch M4 Pro MacBook Pro with direct C-to-C. Budget includes continuous holding; passive retention and exact active ICs remain open. [Calculations and evidence gates](power-feasibility.md).

2026-09-28: user ordered HiLetgo B07VLDSYRW and DRV5023AJELPGMQ1. Each slot has an external reader and remote Hall head. One unique magnet establishes home; startup homing followed by step counting is accepted. [Remote sensor design](remote-sensors.md).


## 2026-09-28 — Sensor implementation scope

Accepted: implement NFC, Hall and simple peripherals now; leave regulator, switches, protection, bulk and VBUS sense for team discussion. Solder paste assembly is planned, with through-hole limits reviewed separately. SN74LVC125AD and TL1105AF100Q are drawn candidates, not purchased confirmations. D1–D4 now use the user-approved CAD-assignment 0805 SMD package; exact LED MPN and source remain open, superseding the HLMP-1440 THT candidate. See [implementation](sensor-implementation.md).
