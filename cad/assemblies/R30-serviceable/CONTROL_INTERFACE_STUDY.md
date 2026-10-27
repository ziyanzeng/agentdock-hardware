# REC and microphone interface study — next iteration inputs

[中文](CONTROL_INTERFACE_STUDY.zh-CN.md) · [A04 mounting audit](MOUNTING_AUDIT.md)

Recorded 2026-10-27. This is an engineering study before the next native build. It does not modify or qualify A04 geometry. Work was redirected to the user's Git/Fusion synchronization and persistent-branch requirement; no A05 model is claimed.

## Native and manufacturer inputs

- REC cap: center X229/Y35, D12, Z70–75. Actual Voice A SW4 is E-Switch **TL1105AF100Q**; the supplier-body envelope is X180.302748–188.197252, Y47.75–53.75, Z10.05–18.60. The actuator axis is X184.25/Y50.75. A straight rod from the visible cap misses SW4; moving the cap above SW4 conflicts with the central selector layout.
- The archived [exact switch record](../../archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r16-tactile-switches.md) gives nominal travel 0.25 ± 0.10 mm and support-to-actuator height 5 mm. The unmodified supplier STEP has bowed free-state leads; `AD-ICD-SW-001` installed seating remains unresolved. Do not trim supplier pins or enlarge the PCB holes to make a CAD check pass. Actual seated height and operating stroke require measurement before a fixed stop is finalized.
- MIC-A's actual visible PCB-body envelope in A04 is X201–216, **Y35–55**, Z17–18.51. The circuit's nominal board specification is 1.6 mm; the 1.51 mm substrate-body envelope excludes separate copper/source layers and is not a new PCB thickness requirement. The earlier verbal Y34–54 estimate is superseded by this native-body observation.
- PUI DMM-4026-B-I2S-R acoustic axis is X208.5/Y49 at the board underside Z17. Its 0.5 mm PCB aperture is separate from the external opening. The factory FFC connector occupies X203.95–213.05, Y36.10–42.50, Z18.60–20.70. The existing cradle occupies X199.5–217.5, Y33.5–56.5, Z13.5–17 and has no base attachment. The lid aperture at X209/Y48 is not connected to the bottom port.
- Preserve the 30 mm, 10-way Type-A Voice A → MIC-A cable. An endpoint straight-line distance is not a developed route, insertion allowance or bend-radius proof.

## Mechanical directions to evaluate

**REC:** evaluate a vertically guided translating bridge below the selector, with input at the current cap and output at SW4. The Z26–30 region is a starting search band, not a checked clearance. It requires an actual base-supported guide, return element, adjustable initial gap and independent hard stop. Include switch-height/travel tolerances; pressing the visible cap must not bottom the switch housing. Compare the complete stroke against Voice components, MIC/FFC, B3 movement, service tools and the cover-removal path. A free-floating bar alone is not a solution.

**MIC:** replace the floating cradle with a base-supported carrier, removable edge keepers and a gasket land under the acoustic port. Keep clamps outside mounted components and the FFC latch/withdrawal envelope. Prefer locating keys and simple printed supports; small PCB keeper screws remain acceptable if they improve serviceability. Check actual board outline and solder/copper keep-outs before fixing edge-contact locations.

**Sound route:** compare a short underside route at the existing PCB position with a board-placement change that permits a short side/top route while still satisfying the 30 mm cable. An underside route must account for desk clearance, dust, vibration and response; it is not selected or cut into A04 yet. A long thin tube to the present cosmetic lid hole must not be adopted without acoustic evaluation. PUI recommends a short direct path with a sealed gasket and a channel at least as large as a bottom-port PCB aperture: [manufacturer application guide, pp. 3–4](https://puiaudio.com/wp-content/uploads/2022/08/Wide-BandMEMSMicrophonesApplicationGuide.pdf). This guidance is not a frequency-response qualification for either proposed route.

Next native iteration must demonstrate connected load paths, insertion/removal of the board and keeper hardware, true actuator interaction/overtravel, connector access and clear cover/control motion. Reopen and compare the resulting local and cloud revision before committing/pushing it. Force, fatigue, seal quality, sound response and switch continuity remain physical tests.
