# External motor modules and harnesses

[中文](zh/motor-interface.md) · [Pin contract](interfaces.md#motor-channels) · [BOM](../bom/README.md) · [Connector task](https://github.com/ziyanzeng/agentdock-hardware/issues/6)

The purchased driver boards stay **outside the main PCB**. User inspection on 2026-09-28 supersedes the earlier two-SOIC driver design. Each of the three mainboard headers connects one complete driver/motor assembly.

## What the photographs establish

| Evidence | Visible fact | Still unverified |
|---|---|---|
| [Motor label](../components/inspection/motor-2026-09-28/motor-label.jpg), IMG_7617 | 28BYJ-48, **5V DC**; five motor wires | Coil resistance/current, gearbox ratio, dimensions and delivered quantity |
| [Driver close-up](../components/inspection/motor-2026-09-28/driver-module.jpg), IMG_7618 | Chip marked **ULN2003AN**; populated **IN1–IN4**; IN5–IN7 are unpopulated holes; four indicator LEDs; five-pin motor socket | Module supplier/revision, exact circuit, 3.3 V drive performance, supply +/- orientation and jumper function |
| [Motor plug](../components/inspection/motor-2026-09-28/motor-plug.jpg), IMG_7619 | Five-position keyed housing supplied with motor | Exact connector family/pitch and winding order; wire color alone is not a pinout |

<img src="../components/inspection/motor-2026-09-28/driver-module.jpg" alt="Purchased ULN2003AN module with IN1-IN4 labels" width="480">

The photos show at least one motor/module pair. The project needs three pairs; the five-set purchase record does not by itself prove the received inventory count. Module boards are included in BOM C02. C03 remains a zero-quantity, superseded loose-SOIC alternative.

## Mainboard-to-module wiring

**Read mainboard pad numbers, not left/right position.** The user selected a 1×6, 2.54 mm header per module. The current BOM selects Würth 61300611121 for each board header. Cable terminals, length, polarity and measured current remain open.

| Header pin | J3 (motor 1) | J4 (motor 2) | J5 (motor 3) | Module destination |
|---|---|---|---|---|
| 1 | PC0 / U1.8 | PC4 / U1.22 | PC8 / U1.40 | IN1 |
| 2 | PC1 / U1.9 | PC5 / U1.23 | PC9 / U1.41 | IN2 |
| 3 | PC2 / U1.10 | PC6 / U1.38 | PC10 / U1.52 | IN3 |
| 4 | PC3 / U1.11 | PC7 / U1.39 | PC11 / U1.53 | IN4 |
| 5 | 5V_MOTOR | 5V_MOTOR | 5V_MOTOR | Verified module + supply terminal |
| 6 | GND | GND | GND | Verified module − / ground terminal |

The harness splits at the module into four control leads and a supply pair. Plug the motor's original five-wire connector directly into the white socket on that module. There is no five-wire motor-phase harness back to the mainboard. IN5–IN7 remain unused; the jumper is not assigned an MCU enable function.

```mermaid
flowchart LR
    MCU[STM32: four GPIOs per motor] -->|J3/J4/J5 pins 1-4| Module[External ULN2003AN module]
    Supply[TPS2553 switched 5V_MOTOR supply] -->|1 mm bus; header pin 5| Module
    Ground[Common ground plane] -->|header pin 6| Module
    Module -->|original five-wire plug| Motor[28BYJ-48: 5 V]
```

## Electrical checks before power

1. With power disconnected, establish which module supply terminal reaches ULN2003AN pin8 (GND). Trace the other terminal and jumper to the motor common and clamp node. The right-side markings in the photo are obscured; terminal polarity and jumper routing have not been measured.
2. Use **5 V** for this motor. The module's printed “5–12V” describes the board range and does not authorize 12 V on the photographed 5 V motor. The mainboard power path and TPS2553 switch are drawn; their actual electrical behavior remains untested.
3. Verify the exact purchased module responds to STM32 3.3 V GPIOs at the measured winding current. GPIOs supply driver input current only; motor current comes through pin5 and returns through pin6. ULN2003A is a Darlington sink with clamp common on pin9 and ground on pin8, not a STEP/DIR controller. Its input requirements and voltage drop depend on load; see the [TI datasheet](https://www.ti.com/lit/ds/symlink/uln2003a.pdf).
4. Initialize all four inputs low before energizing each module. Retain the mainboard pull-downs and verify reset/power-cycle behavior. Check phase order, current, temperature and Hall homing on one assembly before operating all three. Confirm header/cable ratings against the measured simultaneous load.

The six-pin assignment is implemented in the schematic and PCB. Module supply polarity, jumper behavior, actual phase sequence and powered operation remain unverified.
