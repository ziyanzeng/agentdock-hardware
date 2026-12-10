# 2026-09-29 — Resolving TA questions on USB length, CC and NFC reset

[中文](2026-09-29-ta-usb-cc-nfc-review.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-29**, America/Chicago (UTC−05:00). Date basis: e58c9d9 at 20:07 contains the final routed correction and reset reasoning. TA questions are supplied through Tom’s discussion; no TA meeting duration or attendance list is inferred.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **TA question review / calculation / implemented routing / unperformed test plan**.

## Objective and context

Review the LDO design against three specific concerns: USB D+/D− path symmetry through A/B contacts, whether CC1/CC2 were floating, and whether NFC pin 7 was permanently held low. Tom required a layout-based USB improvement, explicitly excluding fixed-length serpentine tuning.

## USB implementation and calculated result

U9 ESD placement and nearby C29 were adjusted, with local routing shortened/straightened. **Table USB-1 — planar pad-centre path calculation, not oscilloscope measurement:**

| Path | Before | After |
|---|---:|---:|
| D+ main A contact to MCU | 19.816 mm | 19.540 mm |
| D− main A contact to MCU | 28.461 mm | 19.582 mm |
| Difference | 8.645 mm | 0.041421 mm |

Both main paths have one via. A/B contact bridges are about 1.702 mm, producing B-contact paths about 21.242/21.284 mm. The final approximately 10.975 mm coupled front-layer section uses 0.25 mm width/gap. No length-padding serpentine was added. Via barrels/internal connector lengths and actual 90 Ω differential impedance are not established by these planar measurements; stackup and return continuity remain separate review items.

## CC review

The native G431 UCPD/dead-battery wiring supplies the intended sink Rd behavior. CC1/CC2 are not intentionally floating simply because discrete pull-down symbols are absent. Do not add duplicate external Rd without revisiting the supported implementation. Firmware must preserve correct UCPD/current-detection behavior; passive attach is not evidence of a 3 A contract from this Mac.

## NFC reset reasoning

The module header pin 7 is RST; the MFRC522 IC uses NRSTPD on IC pin 6. LOW means reset/hard power-down, HIGH is required for normal reading. The SunFounder wiring guide connects RST to a controllable host pin; it does not reveal the HiLetgo module's internal bias network.

**Equation NFC-1 — why 100 kΩ pull-down is not an always-low clamp:** `3.3 V/100 kΩ=33 µA`. A healthy MCU push-pull HIGH overrides this weak bias. Using reviewed GPIO levels, HIGH 2.9 V exceeds the MFRC522 0.7×3.3=2.31 V threshold by 0.59 V; LOW 0.4 V is below 0.3×3.3=0.99 V. A hypothetical module 10k pull-up against our 100k pull-down gives 3.0 V while the MCU is Hi-Z; that is an illustrative warning, not an identified resistor on the purchased board.

Retain independent GPIO reset and R24–R26=100k pull-down, drive HIGH in operation, and avoid an always-on pull-up that could back-power an off NFC rail. The IC's ≥100 ns reset pulse and oscillator-dependent startup do not guarantee our selected initial waits. Plan rail settling, 1 ms active LOW after stabilization, HIGH, then a conservative initial 50 ms initialization budget with bounded ID/register retries. MISO isolation remains necessary: hard power-down is not a guaranteed shared-bus Hi-Z state.

## Validation, open questions and next steps

The PCB correction and checks are recorded, and schematic electrical meaning is retained. No module bias, reset waveform, USB enumeration or multi-reader experiment was measured. Before mainboard fabrication, use the already purchased modules to characterize bias and levels, then run the proposed 100 cold/100 reset cycles per reader with intended isolation/harness. Those counts are planned screening criteria, not completed results.

## Sources

- [USB correction review](https://github.com/ziyanzeng/agentdock-hardware/blob/e58c9d9165a7d95c75cb9c38b43090f043e40565/proposals/power-options/option-b-ldo/review/usb-layout-improvement/README.md).
- [Reset reasoning and primary datasheet citations](https://github.com/ziyanzeng/agentdock-hardware/blob/e58c9d9165a7d95c75cb9c38b43090f043e40565/proposals/power-options/option-b-ldo/review/usb-layout-improvement/nfc-reset-decision.md).
- [Retained raw length record](../../validation/usb-layout/measurements.json).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
