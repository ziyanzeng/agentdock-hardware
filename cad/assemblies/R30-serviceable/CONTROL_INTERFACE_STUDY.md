# REC and microphone interfaces — current design study

[中文](CONTROL_INTERFACE_STUDY.zh-CN.md) · [Mounting audit](MOUNTING_AUDIT.md)

Updated 2026-10-27 against A15/A16. This supersedes the earlier A04-era microphone directions in this document. REC remains unimplemented; A15 front-wall microphone is implemented and inherited unchanged by A16. Neither is a manufacturing acceptance.

## REC inputs and feasibility

The existing cap is centered X229/Y35, D12, Z70–75. Actual Voice A SW4 is **E-Switch TL1105AF100Q**, actuator axis X184.25/Y50.75; supplier-body envelope X180.302748–188.197252, Y47.75–53.75, Z10.05–18.60. A direct vertical stem misses SW4. Moving the cap above SW4 conflicts with the central selector layout.

The [exact manufacturer drawing record](../../archive/voice-branch/mechanical/enclosure-v0.2.1a/inputs/r16-tactile-switches.md), J100019 rev B, gives travel 0.25±0.10 mm and support-to-actuator height 5 mm. Its 100±50 gf operating-force specification does not define allowable overload. The shared supplier STEP is a fused free-state reference with bowed leads. **AD-ICD-SW-001 installed seating remains open**; do not trim leads or enlarge PCB holes to conceal its recorded intersection. Measure installed height, operating stroke and continuity before setting final contact height or stops.

The [A16 native feasibility study](evidence/A16/clearance-study.json) uses temporary B-Reps, discarded after measurement, against all visible A15 parts:

| Envelope, mm | Result | Meaning |
|---|---|---|
| 8-wide diagonal band from (173.0625,54.6875) to (229,35), thickness 3, starting Z24 / 26 / 28 | All three clear | Candidate rocker routing only; no pivot or force verification |
| Output post D3.2, X184.25/Y50.75, Z18.65–27 | Clear | Nominal 0.05 gap above source actuator, not a tolerance-qualified setting |
| Input stem D5, X229/Y35, Z29–70 | Clear | Does not yet include guide, return or stop |
| Support bar X166–240/Y58–64/Z22–27 | Hits J6/J7 source pins (three pairs, each 0.010565 mm³) | Reject this support envelope; preserve mated-plug/withdrawal access in its replacement |
| Support columns X232–240 and X208–216, Y56–64/Z3–29 | Clear | No floor retention or stiffness established |
| Fulcrum search cylinder D18 at X173.0625/Y54.6875/Z23–29 | Clear | Search space only |
| Alternative FFC spare-loop box X208–221/Y25–48/Z24–44 | Clear | Candidate reserve if a REC stem occupies A15's larger loop box; not selected or wired |

A geometrically collinear ideal pivot at X173.0625/Y54.6875 would produce a 0.2 output/input ratio: 2.0 mm input gives 0.4 mm output before gaps/compliance. **This is not a safe stroke specification** for a 0.25±0.10 mm switch. A practical design still needs a real base-supported pivot/guide, return, contact-height adjustment, independent overtravel protection, tolerances and load analysis. Printed flexure motion cannot be equated to an ideal hinge without characterization.

Do not install a free-floating bar or claim that these envelopes are a latched-button prototype. The separate B3 selector performs long-travel latching and NKK detection; REC is a momentary control. The next build must demonstrate both complete moving geometry and service paths, including B3 motion, actual connectors and the MIC FFC reservation. Require printed force/travel and continuity tests before acceptance.

## Selected microphone direction

The owner withdrew top-panel mounting and selected **base front-wall mounting**. A15 implements MIC-A in the XZ plane, original bottom port facing −Y; sound axis X241.8/Z21.5, external aperture D2.5, 0.6 mm compressed gasket, PCB bare acoustic face Y3. The wall-to-board route is 3.8 mm. One removable keeper, four soft edge pads and two M3 screw/nut pairs retain the board. Covers remove without unplugging MIC. A16's retained-body comparison verifies these 2,742 unchanged bodies, including the entire MIC assembly.

The original 30 mm FFC does not reach. A15 proposes a 76±3 mm, 10-way, 0.5 mm-pitch FFC and records a 51.43 mm route, provisional 8 mm insertion allowance and spare-loop space. **AD-ICD-FFC-001 contact mapping, connector insertion, bend/twist, strain relief and I²S behavior remain unqualified.** Type A/B or opposite-side cable naming must not replace actual contact-side and pin-to-pin verification. BOM/electrical meaning is unchanged.

See [A15 implementation and evidence](README.md) and [FFC route study](evidence/A15/ffc-route-study.json). The manufacturer's [MEMS application guide](https://puiaudio.com/wp-content/uploads/2022/08/Wide-BandMEMSMicrophonesApplicationGuide.pdf) supports a short sealed sound path; geometric clearance does not prove acoustic response, dust protection or vibration isolation. No underside or top-panel alternative is currently selected.
