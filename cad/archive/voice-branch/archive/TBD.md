# R1 to be decided — frozen pre-power baseline

> Historical R1/pre-power decision record. The selected current board is [v0.1.0 LDO](../releases/v0.1.0/README.md), 60 × 100 mm, with power/protection/VBUS circuitry included. Earlier missing-circuit lists, dimensions and exports below describe their dated stage; physical validation/procurement obligations still apply.

[中文](TBD.zh-CN.md) · [Status](../STATUS.md) · [Design review](../docs/design-review.md)

This checkpoint preserves the 2026-09-28 mainboard **without the seven power/protection functions below**. It is an editable discussion baseline, not an operating or fabrication-ready board. All later power proposals must start independently from this checkpoint rather than from another proposal.

Native design source commit: `a458138282cfbcde03211dcec3f58e51880bc712`. The checkpoint tag is `r1-pre-power-tbd-20260928`; exact native hashes are in [baseline manifest](../validation/baselines/r1-before-power-tbd.json).

| ID | Omitted circuit / parts | Decision needed |
|---|---|---|
| TBD-01 | 5 V to 3.3 V regulator and associated passives | Topology, full MPN, load budget, inductor/capacitors and thermal design. A 0.6 A linear path dissipates 1.02 W at 5 V. |
| TBD-02 | VBUS current/overvoltage/reverse-current protection and TVS | Exact topology, thresholds, startup and fault behavior; source/cable current qualification. |
| TBD-03 | Motor high-side supply switch, default-off network, current limit and fault feedback | Three-motor current, charging SOA, drop and thermal limits. |
| TBD-04 | NFC supply switch and rise-time/discharge network | Exact part, startup/off sequencing and signal back-power control. |
| TBD-05 | USB D+/D−, CC and external-harness ESD protection | Interface-specific capacitance, stand-off/clamp ratings and pinouts. |
| TBD-06 | Motor bulk capacitance | Value, ESR, ripple, package, droop and controlled charging; 1000–2200 uF was only an earlier proposal. |
| TBD-07 | VBUS voltage/presence sensing | Sensing point, ADC pin, resistor ratio, filtering and unpowered-MCU behavior. |

## Present but not fully frozen

MCU, assignment USB4085, motor headers, NFC buffer/headers, Hall conditioning, remote Hall probe, reset, 0805 LED candidates and six square test pads are drawn. Exact LED and connector MPNs, mating harnesses, magnet/gap/mount, school pickup and physical validation remain open. External HSE is optional under the internal-clock plan.

BOM C36–C40 contain stale “not implemented” text; native Hall circuitry is already implemented. This discrepancy does not add five missing circuits and is to be reconciled separately from the frozen PCB bytes.

## Baseline evidence and recovery

Mainboard: 50 × 100 mm, four layers, 78 footprints; 0 active DRC findings, 0 unconnected, 0 schematic-parity issues, passing width/pin/outline checks. Two approved USB silk-edge exclusions remain. Main ERC has 3 errors and 3 warnings. Remote Hall probe checks pass. No bench validation or fabrication release.

Inspect safely with `git show r1-pre-power-tbd-20260928:pcb/agentslot_g431.kicad_pcb`. To resume from the checkpoint, create a separate checkout/branch at that tag; do not reset a working tree containing later work. [Verification](../validation/verification.json) describes the exact present circuit only.
