# USB power, motor retention and school-stock review

> Historical R1/pre-power decision record. The selected current board is [v0.1.0 LDO](../releases/v0.1.0/README.md), 60 × 100 mm, with power/protection/VBUS circuitry included. Earlier missing-circuit lists, dimensions and exports below describe their dated stage; physical validation/procurement obligations still apply.

[中文](zh/power-feasibility.md) · [Interfaces](interfaces.md) · [BOM](../bom/README.md) · [Power task](https://github.com/ziyanzeng/agentdock-hardware/issues/2)

Reviewed 2026-09-28. **The calculated load fits a qualified 5 V / 3 A source. The actual Mac, cable and motor assembly have not passed a powered test.** This is a design budget and procurement review, not fabrication acceptance. Existing R1 power circuits remain incomplete.

## Scope and source permission

The user requires three motors to move simultaneously and now scopes host qualification to a **2024 14-inch MacBook Pro with M4 Pro, directly connected by a C-to-C cable**. Strix and docks are outside this qualification. Continuous two-phase holding is included so supply feasibility does not depend on successful mechanical power-off retention.

[Apple's exact model specification](https://support.apple.com/en-us/121553) lists three Thunderbolt 5 USB-C ports. [Intel's comparison](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/overview.html) lists 15 W minimum accessory port power for Thunderbolt 5. This supports a 15 W planning basis; neither page proves that this USB 2.0 sink will see a 3 A Type-C advertisement on the chosen port/cable. The Mac charger's input wattage is unrelated to this output qualification.

Before enabling the motors, establish permission for 3 A at 5 V: measure active-CC advertisement through a suitable Type-C analyzer or validated UCPD firmware. If the port requires a PD contract, verify a **5 V / 3 A** source capability and implement/test that sink negotiation before relying on it. The current plan only specifies advertisement detection. A 15 W Thunderbolt claim cannot bypass this step. Do not request 9 V or higher for the motor rail. [ST explains Type-C current advertisement and USB PD](https://wiki.st.com/stm32mcu/wiki/USB_Power_Delivery_overview).

Bootstrap logic must stay within the initially permitted USB current, with motor and reader branches off. Qualification loss, reset, disconnect and faults must disable the motor branch. The final design must include current-limit tolerances, inrush and reverse-current blocking.

## Current budget

The received motor photo reads **28BYJ-48, 5 V DC**. ELEGOO's [official tutorial](https://eu.elegoo.com/blogs/arduino-projects/elegoo-uln2003-stepper-motors-and-motor-driver-boards-tutorial) links an archive whose 5 V guide gives **50 Ω ±7% at 25°C**. See the [saved guide](../components/datasheets/28BYJ48/ELEGOO_5V_motor_guide.docx) and reference DS018. This is a family reference, not a measurement of our purchased lot. The same archive's separate motor PDF specifies a **12 V / 300 Ω** variant and was deliberately excluded from the 5 V calculation.

For normal one-/two-phase sequences, at most two windings per motor are energized. With Rmin = 46.5 Ω, ignoring the ULN2003 voltage drop gives a conservative steady-state winding estimate at that temperature:

`I_three_motors <= 3 × 2 × V / 46.5 Ω`

| Motor supply assumption | Three-motor winding current |
|---|---:|
| 5.00 V | 0.645 A |
| 5.25 V | 0.677 A |
| 5.50 V upper-input design check | 0.710 A |

5.50 V is a budget check, not a recommended motor operating setpoint. The upper voltage and room-temperature resistance must be replaced with the final protection limits and measured minimum winding resistance. Cold windings can draw more current. Supply loss through the [ULN2003](https://www.ti.com/lit/ds/symlink/uln2003a.pdf) reduces current but also reduces available torque. Four-phase-on faults are outside the normal sequence and require shutdown protection. A stopped energized stepper can remain a continuous thermal load.

| Allocation, not measurement | Input-current allowance |
|---|---:|
| Three motors plus driver-board overhead | 0.80 A |
| MCU, three NFC readers, Hall, buffer and LEDs | 0.60 A |
| Input/protection overhead | 0.05 A |
| Subtotal | 1.45 A |
| Subtotal with 25% design margin | 1.8125 A |
| Proposed whole-device continuous design ceiling | **2.00 A** |

The logic allocation is 0.60 A at 3.3 V, conservatively also charged as 0.60 A against the 5 V input budget; no unverified buck efficiency is credited. The [MFRC522 current table](https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf) separates RF, analog and digital supplies and makes antenna/loading conditions relevant. Module LEDs/regulators and the actual reader configuration still require verification. Firmware will use one RF field at a time, but this budget does not assume all other readers are physically disconnected.

At nominal 5 V, the 2 A ceiling is 10 W against a qualified 15 W source. This is sufficient on paper for simultaneous motion and holding. A different motor resistance, higher reader load, excessive startup peak or inadequate delivered voltage reopens the budget.

## Required circuit choices

The remaining parts include active ICs, beyond LEDs/resistors/capacitors. **All models below are candidates for discussion, not selected or purchased parts.** Exact suffixes, footprints, limit tolerances, thermal performance and support components need review before placement.

| Function / BOM ID | Candidate and design implication |
|---|---|
| 3.3 V supply / C14 | Prefer evaluating [AP63203](https://www.diodes.com/datasheet/download/AP63200-AP63201-AP63203-AP63205.pdf), a 2 A buck, with its specified inductor and capacitors. A 0.6 A LDO load dissipates (5−3.3)×0.6 = **1.02 W**, or 1.32 W at 5.5 V. [AP2112](https://www.diodes.com/assets/Datasheets/AP2112.pdf) rated output current alone does not establish acceptable SOT-25 temperature. |
| VBUS protection / C35 | [TPS25947 family](https://www.ti.com/product/TPS25947): input current/overvoltage protection, controlled startup and reverse blocking. Exact variant and thresholds remain open. Its 2×2 mm QFN requires a suitable assembly/reflow plan. |
| Motor branch / C15 | [TPS2553](https://www.ti.com/product/TPS2553): active-high enable, fault output and adjustable current limit; 1.5 A continuous class, fixed soft-start behavior. Check charging SOA/thermal limits. It does not replace upstream overvoltage protection. |
| NFC branch / C16 | [TPS22918](https://www.ti.com/product/TPS22918): adjustable slew and rail switching; does not itself provide current-limit/fault/OVP functions. |
| Data/CC/VBUS protection / C17–18 | Low-capacitance USB D+/D− ESD, separately reviewed CC protection and coordinated VBUS TVS. ESD protection alone does not establish DC short-to-VBUS tolerance. |
| Reader MISO / C06 | [SN74LVC125A](https://www.ti.com/product/SN74LVC125A), package and power-off behavior to confirm. Keep the three raw MISO nets separate. |

The previously suggested 1000–2200 µF bank remains provisional. For a 5 V ramp over 50 ms, charging alone would add **0.10–0.22 A**, before load current. TPS2553 does not provide an arbitrary programmable 50 ms ramp. Use `I = C × dV/dt` with the selected switch's actual limits. A capacitor cannot repair a steady-state current deficit. Set bulk value from measured droop, available startup current and switch SOA; never attach the large bank directly to VBUS.

## School inventory snapshot

The [ECE storeroom catalog](https://my.ece.illinois.edu/storeroom/catalog.asp) contained 2,602 rows in the 2026-09-28 snapshot. Prices below are listed unit prices, not a reservation or pickup record. These are alternatives; their prices are not inserted as confirmed BOM selections.

| Stock ID | Candidate | USD | Listed quantity |
|---|---|---:|---:|
| 620110710 | Adafruit 1489, 6 mm normally-open button | 0.43 | 94 |
| 30150250 | HLMP3301 red LED | 0.34 | 318 |
| 30152000 | HLMP1440 yellow LED | 0.41 | 24 |
| 300430120 | Molex 22-28-4063, 1×6 header | 0.44 | 98 |
| 180306500 | P5156-ND, 1000 µF / 25 V radial | 0.60 | 9 |
| 180307500 | 96K9202, 2200 µF / 35 V radial | 1.50 | 39 |
| 150103000 | Generic 1/4 W resistor category | 0.07 | 51,370 total category |
| 150103025 | Generic SMT resistor/capacitor category | 0.34 | 41 category entries/units |

The LED entries above are historical through-hole stock observations. D1–D4 now use a user-approved 0805 SMD package; their exact MPN, stock and price remain unknown in the current BOM.

Button footprint, LED current, header/mating-wire ratings and capacitor dimensions/ESR/ripple still require selection checks. The generic categories do **not** establish availability of each required 0805 value or X7R voltage rating.

No exact public-catalog matches were found for AP63203, AP2112, TPS25947, TPS2553, TPS22918, SN74LVC125A, suitable USB ESD/TVS or USB4085. This is not proof that course/lab bins lack them. The user's previously confirmed USB school channel remains recorded separately. Catalog LM317T/78xx parts do not automatically solve 5 V→3.3 V: [LM317 recommended headroom](https://www.ti.com/lit/ds/symlink/lm317.pdf) exceeds the available 1.7 V. A listed adjustable display regulator module is also not a selected mainboard IC.

## Can the motor be switched off at the display position?

**The module supports de-energizing: drive IN1–IN4 low. Whether the display stays put is a mechanical property.** Never unplug the motor to test this while energized. Do not open the module's inductive clamp return during coil decay; any later branch shutdown must preserve a safe flyback path and respect the power switch's reverse-current behavior.

The supplied [MakerWorld mechanism](https://makerworld.com/zh/models/908946-flip-clock-mechanism?from=search#profileId-869469) specifies a PETG flap spring latch. Its linked [community firmware](https://gitlab.com/-/snippets/4791675) includes `sleep_when_done: True`. The public description and linked code were reviewed; the assembly PDF preview required login, so its geometry was not verified. Another [three-motor flip-clock project](https://github.com/alexyu132/flipclock) uses 28BYJ-48/ULN2003 and releases its steppers at idle. These are feasibility examples, not torque evidence for our assembly.

At the driven drum shaft, use effective unbalanced mass, not total card mass:

`gravity torque = m_unbalanced × 9.81 × radius`

| Example only: 30 mm radius | Gravity torque | 2× static retention target, before disturbance |
|---|---:|---:|
| 10 g effective imbalance | 2.94 mN·m | 5.89 mN·m |
| 30 g | 8.83 mN·m | 17.66 mN·m |
| 50 g | 14.72 mN·m | 29.43 mN·m |

For passive retention, measured resisting torque must exceed twice the gravity plus agreed external disturbance torque. For motion, measured torque at the chosen speed must cover gravity, flap spring release, friction and acceleration, with margin. Account for any additional gear ratio/efficiency. The ELEGOO guide's torque labels do not establish a dependable **unpowered** torque at our drum. Motor holding torque normally refers to energized windings; see [Oriental Motor's explanation](https://www.orientalmotor.com/stepper-motors/technology/stepper-motor-basics.html).

Recommended mechanical direction: include the flap retaining lip/spring and Hall home reference; keep the drum balanced and reserve a detent/anti-backdrive feature. Add that feature if the unpowered retention test fails. Do not use a hard stop that the motor repeatedly stalls against as normal positioning for a continuously rotating drum. Hall senses position and supplies no holding force. No actual mass, radius, spring force or breakaway measurement exists yet, so an independent lock cannot honestly be declared mandatory or unnecessary.

## Evidence required before PCB order

| Test | Pass condition / required record | Current result |
|---|---|---|
| Received motors | Measure all 12 common-to-phase winding resistances, ambient temperature and module supply polarity. Recalculate the budget with minimum resistance; verify 3.3 V GPIO drive. | Not performed |
| Actual Mac and cable | Record chosen port, cable and both plug orientations. Establish 3 A advertisement or a verified 5 V / 3 A PD contract; include charger-connected and battery operation used in the demo. | Not performed |
| Simultaneous load | With a protected prototype, run all three motors together, then continuous two-phase hold, plus actual readers or a representative 0.6 A 3.3 V load. Measure source/board/module voltages and input current. Stay within the 2 A continuous target and negotiated limits, without host trip, MCU reset, lost steps or USB dropouts. | Not performed |
| Startup and faults | Capture inrush and rail droop with an oscilloscope; qualify motor branch only after permission. Test controlled short/overload, unplug, reset and sleep/wake behavior using suitable protected bench equipment first. Final thresholds must fit component ratings and source permission. | Not performed |
| Thermal | Log motor, driver, regulator and switch temperatures to thermal equilibrium under three-channel holding and motion. Compare against exact part limits, junction estimates and enclosure ambient with explicit margin. | Not performed |
| Passive retention | Weigh/measure one actual drum, measure unpowered breakaway torque at a known radius, and test every display position under the agreed disturbance. Check the 2× target and step margin through flap release. | Not performed |
| Design release | Complete power/protection, close ERC, review current DRC/parity, connector ratings, stackup, fit and independent pin review. | Not performed |

The next actionable step is to settle the active-IC shortlist with the team and build the protected power/motor prototype. Circuit drawing can proceed from reviewed parts; fabrication must wait for the evidence above. No parts have been ordered by this review.

### Ordered-sensor update, 2026-09-28

The user has now ordered HiLetgo B07VLDSYRW readers and DRV5023AJELPGMQ1 sensors. Reserve 15 mA for three Hall heads/pull-ups **inside** the existing 0.60 A logic allocation. Keep Hall on logic power so motor/NFC shutdown does not disable sensing. The seller reader peak claim is not substituted for load measurement. Startup homing is accepted; see [remote sensor and recovery plan](remote-sensors.md).
