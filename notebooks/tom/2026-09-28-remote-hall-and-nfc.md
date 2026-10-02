# 2026-09-28 — Three remote Hall probes and three external NFC readers

[中文](2026-09-28-remote-hall-and-nfc.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-28**, America/Chicago (UTC−05:00). Date basis: Git 1e08573 at 18:02 records selection/homing decisions; a458138 at 20:56 records the native implementation. Both stages are separated below.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Purchased selection / decision / implemented circuit / calculation**.

## Objective and context

Match the purchased HiLetgo RC522 three-reader kit (B07VLDSYRW) and TI DRV5023AJELPGMQ1 Hall sensors to three slots. The NFC boards are external modules. Hall must be mounted close to the flip mechanism, so placing the sensor body on the mainboard would not meet the geometric requirement.

## Circuit and behavior decision

Each 12×18 mm remote probe contains one TO-92 Hall switch, 100 nF local bypass capacitor and a three-pin connector. DRV5023 pins are 1=VCC, 2=GND, 3=open-drain OUT. Mainboard headers J9–J11 use 3.3 V/GND/RAW. A 4.7 kΩ mainboard pull-up makes the inactive signal high; a 220 Ω series resistor feeds the MCU. Optional C12–C14, 1 nF to ground, are DNP pending cable-noise/timing measurements; the cross-out means deliberately unpopulated, not an unconnected required sensor.

**Figure HALL-1 — reconstructed topology; later ESD addition shown in words below:**

```mermaid
flowchart LR
  Logic[Always-on 3.3 V logic] --> Probe[Hall + 100 nF near mechanism]
  Probe --> Raw[RAW cable signal + 4.7k pull-up]
  Raw --> R[220 ohm]
  R --> MCU[PA0 / PA1 / PA2]
  R --> C[Optional 1 nF to GND, DNP]
```

**Equation HALL-1:** three sensors at 3.5 mA plus three low-state pull-ups draw `3×(3.5 mA + 3.3 V/4.7 kΩ) ≈12.6 mA`, about 42 mW; reserve 15 mA inside total logic load. The probe stays on 3V3_LOGIC, not the switched NFC rail. Later input protection adds mainboard Hall ESD clamps.

Tom accepted startup rotation to a unique magnet/home reference followed by step positioning. This does not provide stationary absolute page identification or continuous encoder feedback. The sensor is unipolar: magnet orientation/gap matter. Mainboard routing does not eliminate the need for three small probe boards and mechanical mounting.

## NFC wiring and implementation

Each board header uses 3.3 V, GND, SCK, MOSI, raw MISO, CS, RST, IRQ. The module's physical order is SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3 V; use signal-name wiring, not a blind straight cable. SDA means CS in SPI mode. A SN74LVC125A buffer gates each MISO by its CS; do not assume reader deselection or reset always tri-states MISO. Initial SPI target is about 1 MHz, still untested. Shared SPI does not isolate adjacent RF fields.

## Results, limits and next steps

Selection and then CAD implementation are evidenced by separate commits. No received-lot pin continuity, RF coexistence, magnet gap or homing repeatability is measured. Probe open cable and absent magnet can both appear high. Next: inspect exact module bias/connector orientation, prototype one slot, bound homing timeout and backoff/reapproach, then test all three readers/motors and longest harness.

## Sources

- [Selection and homing plan](https://github.com/ziyanzeng/agentdock-hardware/blob/1e085730dce9e73f5a7c1a2ed3fb47ab02b2035d/docs/remote-sensors.md).
- [Native implementation record](https://github.com/ziyanzeng/agentdock-hardware/blob/a458138282cfbcde03211dcec3f58e51880bc712/docs/sensor-implementation.md).
- [Probe source at implementation](https://github.com/ziyanzeng/agentdock-hardware/blob/a458138282cfbcde03211dcec3f58e51880bc712/pcb/hall_probe.kicad_sch).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
