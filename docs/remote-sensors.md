# Three-slot NFC and remote Hall design

[中文](zh/remote-sensors.md) · [Interfaces](interfaces.md) · [Power budget](power-feasibility.md) · [BOM](../bom/README.md)

2026-09-28. The user confirms ordering **HiLetgo RC522 three-reader kit, ASIN B07VLDSYRW**, and **TI DRV5023AJELPGMQ1** Hall sensors. Design demand is three readers and three sensors. Paid-order evidence was reconciled on 2026-09-30; received quantities remain unverified. These replace the former hiBCTR reader and US5881/DRV5033 Hall candidates.

**Accepted behavior: startup homing is allowed, followed by step-count positioning.** Each slot has one Hall sensor and one unique home magnet. Display-state count and state offsets remain mechanical calibration inputs. This document defines the interface and assembly proposal; Hall interfaces, the probe candidate and NFC header/buffer circuits are now drawn in native KiCad. See [current checks](../validation/README.md); exact mating parts remain open.

## Physical separation

```mermaid
flowchart LR
    Main[60 × 100 mm LDO mainboard] -->|J6–J8: three SPI harnesses| NFC[Three external HiLetgo reader boards]
    NFC -.->|RF| Cards[Stationary cards in three slots]
    Main -->|J9–J11: three 3-wire harnesses| Heads[Three fixed Hall probe boards]
    Magnet[One magnet on each rotating drum] -.->|Magnetic home window| Heads
    Heads -->|Three home inputs| Main
    Main -->|J3–J5| Drivers[Three external motor drivers]
    Drivers --> Drums[Three rotating flip mechanisms]
```

Mount the Hall head to a **stationary bracket**, with the magnet on the drum's final driven member. A magnet upstream of a slipping coupling would not prove the drum is home. Neither reader nor sensor head belongs on the mainboard. Keep moving parts clear of stationary cables.

## Hall probe and mainboard interface

The [exact TI part](https://www.ti.com/product/DRV5023-Q1/part-details/DRV5023AJELPGMQ1) is the three-lead LPG/TO-92 version. [TI datasheet](../components/datasheets/DRV5023-Q1/drv5023-q1.pdf), sections 5–7: supply 2.7–38 V, open-drain output; LPG pins **1=VCC, 2=GND, 3=OUT**. Use 3.3 V logic supply. AJ is active low when a suitable south pole faces the package's marked face. Verify the drawing's viewing direction; do not substitute SOT-23 numbering or infer lead order from an arbitrary photograph.

Drawn head candidate per slot:

- One DRV5023AJELPGMQ1 plus **100 nF ceramic** directly between pins 1 and 2.
- Three connections: **1=3V3_LOGIC, 2=GND, 3=HALL_OUT**. The BOM assigns Würth 61300311121 unkeyed 2.54 mm board headers. Mating contacts, wire and polarity control remain to be finalized. These are proposed harness numbers, not an existing purchased connector standard.
- Start the mechanical study with a **12 × 18 mm** carrier envelope, subject to connector/fastener fit. Put the sensor at the edge so its marked face can approach the magnet. Support its body and relieve cable strain; do not hang the package from bent leads.
- Use a slotted nonmagnetic bracket for gap adjustment and repeatable removal. Avoid steel fasteners next to the sensing face. A soldered prototype carrier can validate geometry before ordering three copies of a final probe PCB.

Drawn mainboard circuit for each channel:

```text
3V3_LOGIC ── 4.7 kΩ pull-up ── HALL_OUT (connector pin 3)
                                      │
                                      └── 220 Ω ── MCU HALLx input
                                                      │
                                               optional 1 nF
                                                      │
                                                     GND
```

The 1 nF filter starts DNP; populate only if the measured cable noise and homing timing support it. U11/U12 TPD2E2U06 ESD clamps are drawn on the mainboard raw-signal side; the series resistor is not an ESD clamp. System ESD performance remains untested. Keep each return with its signal, route away from motor wiring, and scope the longest intended harness while all motors step. Keep sensors on **3V3_LOGIC**, not the switched NFC/motor supply, so position sensing remains available whenever the MCU operates. This does not provide sensing while the whole device is unpowered.

| Slot | Connector | Return signal | STM32G431RBT6 |
|---|---|---|---|
| 1 | J9, pin 3 | HALL1_RESERVED (current net name) | PA0 / pin 12 / EXTI0 |
| 2 | J10, pin 3 | HALL2_RESERVED | PA1 / pin 13 / EXTI1 |
| 3 | J11, pin 3 | HALL3_RESERVED | PA2 / pin 14 / EXTI2 |

The connector signal is HALLx_RAW; R21–R23 lead to the preserved MCU HALLx_RESERVED net names. All three connectors use pin 1=3.3 V and pin 2=GND. At the datasheet's 3.5 mA upper current entry, three sensors plus three asserted 4.7 kΩ pull-ups budget approximately **12.6 mA**, about **42 mW at 3.3 V**; reserve **15 mA** as part of total logic load, not in addition to it. The earlier 0.60 A allocation is historical; the selected LDO uses a provisional 0.20 A sustained review limit pending thermal measurement.

## Magnet placement and recovery

For AJ, the specified operate threshold spans 3–12 mT and release threshold 1–5 mT. Design the home position above **12 mT with margin** and the clear region below **1 mT with margin**, considering field direction, neighboring magnets, motor fields and tolerances. No fixed working distance is confirmed: the purchased Radial Magnets 9098 is a 3 mm diameter × 2.5 mm N35 diametrically magnetized disk. Its actual pole orientation, gap and mounting material still need checking; the old 3 × 1.5 mm candidate is superseded.

One Hall plus one magnet gives **home / not-home**, not an absolute page number. A high level also cannot distinguish magnet absence from an open cable. Stepping estimates position between home passages; a jammed flap or missed steps can remain undetected until a reference discrepancy. Firmware must expose that distinction.

1. On power-up, brownout or reset, set each slot's position to **UNKNOWN**. Do not trust a stored step counter after loss of power. Keep motor outputs low until the source is qualified.
2. After sensor supply and inputs settle, use a mechanically safe rotation direction. If Hall is already low, first move out of the active window and observe high, then seek the next low edge. Do not accept an arbitrary point inside the magnet window as calibrated zero.
3. Approach the chosen edge slowly and in the same direction for repeatability. Qualify pulse width/stability against the measured home window and maximum homing speed. Do not reverse a one-way flip mechanism merely to imitate machine-tool homing.
4. Limit travel and time to a calibrated revolution plus a defined search allowance. Stuck high, stuck low, missing transitions or implausible pulse spacing cause **FAULT**, stop that motor and invalidate its position. Do not run indefinitely. Simple three-wire sensing cannot diagnose every broken-wire fault separately.
5. Apply the measured home-to-display offset, then advance to the desired state's calibrated step offset. Do not assume exactly 2048/4096 steps per output revolution. Validate the actual geared motor and drum, including backlash.
6. Reconcile home on later passes. After de-energizing, loss of position confidence or detected disturbance, re-home before claiming a known page. A bump outside the home window cannot always be detected by this sensor alone.
7. On restart, reread slot tags and synchronize with the host before asserting a valid display state. Mechanical position validity, NFC card identity and current software status are separate facts.

Hall feedback helps recover position; it does not supply holding torque. The passive retention and continuous-hold power tests in the [power review](power-feasibility.md) still apply. Test power removal mid-move, start inside/outside the home window, missing/reversed magnet, cable faults, simultaneous motor interference and repeated homing from every state.

## Purchased external NFC readers

The [HiLetgo listing](https://www.amazon.com/dp/B07VLDSYRW) identifies three 3.3 V SPI reader kits. The public module photo was inspected in the browser; see [header evidence](../components/inspection/nfc-2026-09-28/hiletgo-listing-header.png). From the **SDA-labelled end** its labels are SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V. In SPI mode, SDA is the chip-select signal. The photo establishes a wiring reference, not received-lot continuity or mechanical inspection.

Keep J6–J8's existing logical numbering and use a documented cross-wired harness. It is **not a straight-through pin-number mapping** to the module:

| Mainboard J6/J7/J8 pin | Connect to corresponding reader label |
|---|---|
| 1 | 3.3V, from the TPS22918 switched reader rail |
| 2 | GND |
| 3 | SCK, shared PA5 |
| 4 | MOSI, shared PA7 |
| 5 | MISO, reader-specific raw line before isolation buffer |
| 6 | SDA / NSS / CS, one per slot |
| 7 | RST, one per slot |
| 8 | IRQ, one per slot |

Maintain separate CS/reset/IRQ controls, the drawn CS-gated MISO buffer and one active RF field at a time. Start with short serviceable cables and conservative SPI speed; validate waveform settling and three-reader operation before increasing speed. Provide connector-side ground return and optional source-termination provisions only after topology review. Do not power a reader at 5 V or drive a switched-off module's signal pins high.

Listing dimensions are **40 × 60 mm**, and listed peak current is below 30 mA per module. Treat these as seller claims: measure board holes, connector height, wiring bend space and load before final enclosure/rail decisions. The historical 0.60 A logic allocation is not validated LDO capacity; the selected LDO review limit is 0.20 A sustained, pending thermal tests. Keep antenna areas away from mainboard copper, metal brackets, motors and the other readers; determine placement with tags installed. The bundled S50 cards/keyfobs are not automatically NTAG215 media or interchangeable with the chosen tag-memory workflow.

## Implementation checklist

- [x] User confirmed both purchased models and startup homing policy; paired BOM and interface plan updated.
- [x] Exact Hall datasheet saved and public NFC pin-label photograph reviewed.
- [ ] Count/inspect received parts; confirm magnet orientation and mating harnesses. Paid records and board-header MPNs are in the current BOM.
- [ ] Prototype one remote Hall head and calibrate home window, gap, direction and state offsets.
- [x] Draw J9–J11, pull-ups/filter provisions, a probe candidate and J6–J8 with generic header footprints.
- [ ] Freeze exact mating connector models and inspect received module labels.
- [x] Draw reader MISO isolation and inspect the single-sheet schematic in KiCad.
- [x] Reader power, input protection and Hall ESD are drawn in the selected LDO design; electrical tests remain pending.
- [ ] Validate three-slot power, RF separation, cable noise, homing, release/hold behavior and fault recovery before fabrication.
