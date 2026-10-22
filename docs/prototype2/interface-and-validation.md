# Prototype 2 interface and bench handoff

[中文](interface-and-validation.zh-CN.md) · [Electrical review](engineering.md) · [Pin table](pin-review.md)

## Interface contract

Three enclosure-mounted printed latching controls hold the chosen slot mask. J5/J6/J7 are fitted two-wire dry-contact inputs; board SW1–SW3 are removed. See [enclosure controls](enclosure-controls.md). SW4 is momentary record/stop. A and C use the same 30-way connector and only one is installed. TCA9539 has A1=A0=0 (7-bit address 0x74); its two ID inputs encode ID1:ID0 as A=01 and C=10 (00/11 invalid). Ordinary LEDs and conditioned selector/record inputs use the expander. PA3 alone controls the recording indicator. PC14 is a polled presence input, grounded on the daughterboard. NRST goes to the reset button and expander reset. The three Hall channels stay direct MCU inputs through retained mainboard series resistance; the daughter supplies their pullups and interface ESD protection.

At reset, keep VOICE_EN low, recording LED low, motor step outputs in their existing safe bias, audio clocks disabled, and all expander pins as inputs until configured. Initialize output latches before changing direction. The two unused Schmitt channels have defined inputs. On A, PA4 remains analog/high impedance; on C, unused I2S pins remain inputs with no pullups or clocks. Before disabling the audio LDO, stop DMA and clocks, drive WS/BCLK low, then disable VOICE_EN. Data is MCU input, and the carrier's data pulldown prevents floating while off. C's ADC is analog input without a pullup. Check powered-off rail leakage physically; a signal must never power an unpowered module through its clamp.

## Recording state machine (specification only)

| State | Event | Required transition |
|---|---|---|
| Idle | Record pressed, host ready and nonempty mask | Snapshot slot mask plus immutable agent/session IDs; pause motor stepping and host TTS; enable audio; start after settling; light REC |
| Idle | Empty mask, host absent or daughter absent | Stay idle; explain reason on computer; do not silently select a slot |
| Recording | Any debounced selector change | Latch target_conflict=true for this utterance; keep original target snapshot; display confirmation requirement |
| Recording | Record pressed | Stop capture, preserve complete utterance; transcribe on host; enter review if target_conflict, otherwise ready to submit |
| Review | User confirms exact target and transcript | Submit once to the explicitly confirmed target(s); attach utterance ID |
| Review | Cancel | Retain/discard transcript per host UI choice; never dispatch it |
| Any active state | USB disconnect, reset, missing board or transport error | Abort capture/submission; REC off; do not auto-resume or auto-submit |
| Stopped/aborted | Next record press | Start a new utterance only after repeating readiness and mask checks |

Returning the selectors to their original positions does not clear a conflict. One accepted utterance applies to every selected slot. Use at least 20 ms stable software debounce after the hardware RC/Schmitt path. Record/stop itself is edge-triggered after debounce. Resume deferred stepping and TTS only after capture has stopped, subject to normal application control. Holding coils remain energized; no homing action is implied by recording.

Audio packets carry protocol version, board type, utterance ID, start target IDs/mask, nominal/measured sample-rate metadata, signedness/bit depth/container format, monotonic frame sequence and sample count, and start/stop/abort events. Mark lost frames explicitly and block silent submission of an incomplete capture. A transports one selected 24-bit I2S channel in 32-bit containers; C transports unsigned 12-bit ADC samples in 16-bit containers. The computer removes DC as needed, stores the full recording, transcribes it (STT), and supplies TTS. No firmware or host implementation is included here.

## Cable installation

Use exact Type A FFCs, not a visually similar Type B. Both ends expose contacts on the same face of the unbent cable. Both FH12 connectors are bottom-contact. Boards are intended to sit parallel with matching connector orientation and a loose fold in the cable. The cable's marked conductor must connect marked Pin 1 to marked Pin 1; do not infer this from the visible stiffener colour.

```
Top view of each connector, same board orientation:
     pad 1  2 ... 29 30        pad 1  2 ... 29 30
     MAIN J13                 DAUGHTER J1
       [bottom-contact slot]    [bottom-contact slot]
          copper faces PCB         copper faces PCB

Electrical harness requirement, irrespective of fold:
MAIN 1 -------------------- DAUGHTER 1
MAIN 2 -------------------- DAUGHTER 2
  ...       no crossover       ...
MAIN 30 ------------------- DAUGHTER 30
```

Keep a service loop outside the board edge. Support the cable before actuating the latch; avoid repeated unneeded insertion (FH12 is rated for 20 mating cycles). The 30 mm carrier cable permits only a small microphone relocation: do not increase it casually. The enclosure and cable bend radius remain mechanical-design work; verify the unpowered physical harness against the connector drawings before attaching electronics.

## Assembly and first power

1. Record board revision, actual BOM options and instrument IDs. Inspect solder bridges, polarity, exposed-pad soldering and unobstructed microphone hole. Fit the three external slot-control harnesses at J5/J6/J7; J8 remains the optional remote record input. R36 AGC-off bridge is DNP; remove threshold divider R34/R35 before fitting it.
2. Without power, check every FFC conductor 1:1 and no adjacent short. Check ground, each 3.3 V rail and protected 5 V separately. Confirm no connection between VOICE_3V3 and LOGIC_3V3.
3. Start with a current-limited bench source and modules disconnected. Measure main 3.3 V, audio-off rail, then enabled audio 3.3 V. Observe startup, power-fault line, NRST and audio shutdown/backfeed. Record current and limits; do not treat a powered LED as circuit acceptance.
4. Add MCU debug, then NFC/Hall, then daughter logic, then motor modules. Qualify the real USB-C source advertisement before full operation. Check each Hall cable pin order against the reused probe documentation.
5. Fit microphone and acquire raw audio before AGC/transcription UI tests. In C, scope preamp OUT, both filter outputs and PA4 against GND; verify DC bias, settling, no clipping and no rail excursions during start/stop/overload. In A, probe WS/BCLK/DATA at both FFC ends, confirm 64 clocks/frame and selected channel timing.

## Test record template

Leave results blank until measured. Each row needs board hashes/revision, firmware commit, host version, source, ambient, instrument, date/operator, observed data, pass/fail and evidence path.

| Test | Acceptance / measurement | Result |
|---|---|---|
| Seven slot combinations | 001,010,011,100,101,110,111 each dispatch once to exactly the snapshotted agents | Not executed |
| Selector conflict | Any stable change, including change-and-return, requires explicit confirmation before submit | Not executed |
| Empty/no-host/missing board | No recording or implicit target; visible reason | Not executed |
| USB/reset interruption | Stops and never auto-submits/resumes; next action starts a fresh utterance | Not executed |
| A / C continuous capture | 60 s each; contiguous sequences, expected total sample count, no unnoticed loss | Not executed |
| Clock accuracy | Measure actual WS / ADC trigger rate and drift; preserve metadata | Not executed |
| 30 / 50 / 80 cm audio | Same speaker/text/room; record noise floor, clipping, intelligibility/transcription, selected gain | Not executed |
| C response | Swept amplitude/phase and clipping at preamp, filter stages and ADC; compare tolerance envelope | Not executed |
| Pause/holding | Step transitions stop, coils retain display state; no unintended homing or NFC dropout | Not executed |
| Power and temperature | Three motors holding + C recording; input peaks, logic current, LDO case/ambient, eFuse margin through thermal steady state | Not executed |
| Shutdown/backfeed | Audio off and USB removal: rail decay/leakage, safe GPIO, no stuck REC | Not executed |
| Assembly service | Button full travel/cap clearance, connector latch access, cable strain relief, microphone acoustic opening | Not executed |

CAD checks, physical tests, user review, merge, procurement and fabrication are separate gates. This branch does not authorize any order or fabrication release.
