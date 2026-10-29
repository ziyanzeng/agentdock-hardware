# R31 controls and indicator interface

[中文](INTERACTION.zh-CN.md) · [Wiring](README.md) · [Drive/power](ENGINEERING.md)

This is the hardware-to-firmware handoff contract, not a firmware implementation or a passed powered test. The owner’s later SMD preference supersedes the original through-hole LED wording. All four boards use TL2201EEYA; three Slot boards fit D1 only and Master fits D1/D2. No addressable LED protocol or additional load is required.

## Slot light states, in priority order

| Priority | Normalized slot state | White LED |
|---:|---|---|
| 1 | Error | Three short flashes, then dark for 2 s, repeat |
| 2 | Not working, with no error to display | Off, even if its physical selector is latched |
| 3 | Working and selected as a voice target | 0.5 s on / 0.5 s off, continuously |
| 4 | Working and not selected | Steady on |

For deterministic implementation, use 100 ms pulses with 100 ms between the first/second and second/third pulses. After the third pulse, remain dark for 2000 ms. The error cycle is therefore 2500 ms: on at [0,100), [200,300), [400,500), off otherwise. The 100 ms short-pulse choice is an engineering default; the owner specified the three pulses and 2 s pause. Restart the phase when the displayed state changes, using monotonic time. Do not block input, sampling or communications while blinking.

“Working” requires valid device/host readiness for that slot, not just switch position or a detected NFC UID. Selection means the accepted target set. During capture, show the frozen accepted targets; a pending physical-selector change does not silently change either delivery targets or the meaning of the selected indication. Error and not-working states retain priority. Status display is not delivery confirmation.

## Electrical polarity and inputs

Panel SW1 COM pin 2 connects to ground pin 3 when latched. The contact net is therefore low when selected. Existing Voice A U2 (SN74LVC14) inverts each filtered input once: SEL1/SEL2/SEL3/REC_KEY arrive at U1 pins 4/5/6/7. With no additional expander polarity inversion, the corresponding sampled logic level is high when latched. Firmware must explicitly normalize polarity; do not copy the raw contact polarity to the post-Schmitt input.

SLOT1_LED/SLOT2_LED/SLOT3_LED are U1 pins 11/13/14 and Voice J5/J6/J7 pin 4. The panel MOSFET channels are active high. REC_LED is Voice J1 pin 22 to J8 pin 5; it must come from the actual capture state. Master D1 is supplied by POWER_LED_EN through R33 from the logic rail and indicates powered logic, not host/ASM readiness. Net/pin facts are supported by the packaged native netlist and schematic.

Initialize controlled LED output latches low before enabling their output directions. Configure all four button channels as inputs. Accept a stable button level for at least 20 ms; the RC/Schmitt filter is retained but is not a substitute for verified debounce. Do not change any FFC pin assignment to implement this behavior.

## Recording lifecycle

The three independent selectors permit any subset, including several targets. Starting capture snapshots the accepted target identities. Changes while recording require the existing explicit confirmation flow; they cannot retarget an in-progress capture automatically.

A latched recording switch at power-up must not start capture. Require an observed, debounced released state and then a fresh deliberate latch transition after readiness checks. A released recording switch requests stop. The recording LED becomes on only when capture actually starts and becomes off when capture actually stops; a command request, mechanical latch or queued host request alone cannot light it.

On a capture fault, stop local capture, publish its actual stopped state, inhibit automatic restart and keep the fault latched until the recovery conditions and deliberate user action are satisfied. A reconnect or fault disappearance does not restart recording or submit automatically. Require a released recording switch before a new latch can start a new session. Existing per-target delivery receipts and identity/fencing rules remain the host/protocol authority; this PCB handoff does not redefine them.

## Pending acceptance cases

These are required observations for the later integrated test, not recorded passes.

| Stimulus | Required observation |
|---|---|
| Working slot, unselected | Steady LED |
| Working slot, selected | Repeating 500 ms on / 500 ms off |
| Unavailable slot, selector latched | LED off, target not made eligible by the latch |
| Error with any selector position | Three pulses and 2000 ms dark; error overrides selection |
| Two or three accepted selectors | All selected working slots blink; no single-selection restriction |
| Power-up with record switch latched | No capture and no REC LED until release and a fresh valid start |
| Contact bounce / short transition | No repeated selection or recording edges before stable debounce |
| Selector changes during capture | Frozen identities unchanged until the prescribed confirmation flow |
| Start command rejected or capture not yet active | REC LED remains off |
| Stop or capture fault | Actual capture stops; REC LED follows it; reconnect cannot restart |
| Logic rail present, host absent | Power LED can remain on; slot readiness and REC indication remain truthful |

Actual button travel, low-current LED brightness through the recessed opening/keycap, interface continuity and these state transitions remain untested. No procurement, firmware repository modification or physical pass is implied.
