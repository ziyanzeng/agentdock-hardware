# External long-travel slot controls

[中文](../archive/voice-branch/docs/prototype2/enclosure-controls.zh-CN.md)

The user requires **6–10 mm total button travel**, an obvious stable height difference, and accepts a printed push-push latch. The current electrical revision fits J5/J6/J7 on A and C and removes PCB-mounted SW1–SW3/TL2201. A is 60 × 60 mm; C stays 60 × 100 mm. Both accept the same three external control assemblies. The printed mechanism and detector choice below are a concrete recommendation awaiting mechanical review, not fabricated or tested hardware.

## Recommended assembly

Each slot uses a guided printed slider, return spring, push-push latch/cam, independent mechanical end stops and one **NKK FB15ANEP4** gold-contact, normally-open momentary detector. The detector mounts by its threaded bushing to a rigid adjustable bracket inside the enclosure, with soldered and strain-relieved wires; it is not soldered to the daughterboard. Its function is electrical state sensing. The printed latch supplies the persistent mechanical state and visible height difference.

Start the enclosure study with **8 mm total travel**, an approximately **5–6 mm latched height difference**, and the remaining travel for release/overrun. These are design targets. Arrange a cam on the latch member to hold the detector closed in the latched state, preferably sensing the latch engagement rather than transient finger pressure. A lost-motion/compliant cam must absorb the slider's extra travel. The detector must never be the slider's hard stop. Check both pressing and releasing paths; an unlatched slider held down must not falsely represent an engaged latch.

The [manufacturer datasheet](../archive/voice-branch/components/prototype2/datasheets/FB15ANEP4/FB.pdf) specifies 1.1 mm nominal pretravel, 0.57 mm overtravel, 1.67 mm total travel and 2.16 N nominal operating force. Therefore the **electrical switch does not itself have 8 mm travel**. Use an adjustable cam/bracket and measure operating/release points on the real part before finalizing tolerances. The family drawing specifies M5 × 0.5 bushing, a 5.3 mm panel cutout and maximum 2.8 mm panel thickness. Keep a thin mounting insert if the printed wall is thicker. The exact EP4 variant uses epoxy-sealed turret terminals and gold contacts; EP2 silver is not an automatic substitute.

Manufacturer STEP was not obtained. A separately labelled D8 × 25 mm conservative detector envelope is provided for early clearance studies only; it is not an actuator model, a certified manufacturing drawing or proof of fit. No PCB footprint is required for this offboard part. The circuit symbol is a generic normally-open contact in the harness diagram below.

## Connection and logic

```text
3V3_LOGIC -- 10k -- KEY_RC -- 1k -- J5/6/7 pin 1 -- NO contact -- J5/6/7 pin 2 -- GND
KEY_RC -- 1uF -- GND
KEY_RC -- SN74LVC14 input; Schmitt output -- TCA9539 input
```

| Slot | Header | Pin 1 | Pin 2 | Schmitt output / TCA9539 |
|---|---|---|---|---|
| 1 | J5 | KEY1_CONTACT | GND | SEL1 / P00 |
| 2 | J6 | KEY2_CONTACT | GND | SEL2 / P01 |
| 3 | J7 | KEY3_CONTACT | GND | SEL3 / P02 |

The two switch terminals are non-polarized. Fit a labelled two-position female harness to the existing 2.54 mm **61300211121** male header, or solder a serviceable harness to the same through-hole pair for the first mechanical experiment. Wire/socket length and retention remain assembly choices; no unverified mating housing is frozen in the BOM. Keep wires short, paired with their return, inside the enclosure and away from motor wiring; provide strain relief at both ends. Do not apply an external voltage to the contact input.

With the contact open, KEY_RC is approximately 3.3 V and the inverter output is **0 = unselected**. Closed current is approximately 3.3 V / (10k + 1k) = **0.30 mA**; KEY_RC is approximately **0.30 V**, and the inverter output is **1 = selected**. NKK's stated gold-contact operating range is 0.1–100 mA at 20 mV–28 V; this circuit is within that range. Three closed contacts consume about 0.9 mA / 3 mW from 3.3 V, already covered by the previous UI budget. No new MCU pin, ADC channel, bus address or audio power allowance is needed.

Use the existing RC/Schmitt filtering and at least 20 ms stable software debounce. Existing recording semantics remain: freeze the selected target/session at start; latch any debounced selection change as requiring confirmation even if it changes back. J8 remains an optional DNP remote **record** input; SW4 remains the board record button. An open wire appears unselected; this simple two-wire input does not diagnose a broken cable.

## Sourcing and comparison

[Exact DigiKey FB15ANEP4 page](https://www.digikey.com/en/products/detail/nkk-switches/FB15ANEP4/1058249): indexed evidence checked 2026-10-22 (crawl age six days), 61 in stock, MOQ 1, tray, US$9.12 at quantity 1, 15-week replenishment lead time. This is availability evidence, not a reservation or purchase. Three detectors are shared by A/C, not six. School availability is unconfirmed; nothing is marked received. The old TL2201 and 320.08BLK records remain historical and are removed from current kit demand.

| Approach | What it offers | Main tradeoff |
|---|---|---|
| **Printed latch + FB15ANEP4** | 6–10 mm slider travel; visible stable height; existing two-wire PCB input; no magnetic interaction | Printed latch wear/tolerances and cam preload need mechanical tests; detector itself has short travel |
| Complete panel-mounted push-push switch | Established mechanical latch and mounting | Must find a documented model with the required long travel/height difference; a normal short-stroke panel switch does not meet this requirement by itself |
| Printed latch + Hall sensor/magnet | No wearing electrical contacts, adjustable detection position | Needs power and a third wire, different connectors, added current and magnetic interference review with the existing Hall/motor system; not implemented in this revision |

## Mechanical acceptance before enclosure release

Prototype one slot first. Measure total travel and both stable heights; check switch continuity in latched/unlatched states, during both transitions and with the unlatched slider held down. Verify the switch never bottoms out, the bracket bears actuation force, the harness cannot reach moving parts and the mechanism releases at all tolerance corners. Then test three controls, all seven nonempty combinations, 100 repeated cycles as an initial screen, and recording-target conflicts. This screen is not a service-life qualification. Final spring, latch geometry, material, fasteners and mating harness are not yet frozen.

[Detector clearance STEP](../archive/voice-branch/components/prototype2/models/envelopes/FB15ANEP4_clearance_only.step.gz) · [External component record](../archive/voice-branch/components/prototype2/external-controls.json)
