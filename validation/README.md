# Validation evidence

[中文](../docs/zh/validation.md) · [Status](../STATUS.md) · [Test procedure](../docs/assembly-validation.md)

## Current machine record

[verification.json](verification.json) binds the current KiCad ERC, DRC and geometry checks to exact input hashes, tool version, command exit codes and output hashes. [erc.json](erc.json), [drc.json](drc.json) and [geometry.json](geometry.json) are its native/current outputs. `python3 tools/hw.py status --json` checks freshness without rerunning CAD.

Current physical tests: **not performed**. A repository integrity pass means the declared facts and files agree, not that the circuit is complete. The native verification command returns failure while actual ERC findings remain.

## Scope and limitations

- Mainboard includes all schematic footprints plus four mechanical holes; J3–J12 are present. No logical connectors are excluded from PCB.
- NFC/Hall/simple peripherals are drawn; power/protection and exact mating connector selection remain incomplete.
- DRC advisory categories disabled in the existing project: missing courtyard, track endpoint not centered on via, tuning-profile geometry, symbol footprint-filter mismatch, and footprint type/pad-type mismatch. Two USB board-edge silk findings are individually excluded at the user's explicit request on 2026-09-28; comments remain in the project. Other categories are unchanged.
- No manufacturer stackup, USB controlled-impedance acceptance, current-capacity acceptance or final enclosure fit is established.
- Verification is read-only for native design files; refill zones and save deliberately before verifying an actual copper edit.

## Review outputs

[Schematic PDF](agentslot_g431_schematic.pdf) · [PCB PDF](PCB_LAYOUT_R1.pdf) · [PCB SVG](pcb-preview.svg) · [Netlist](agentslot_g431.net) · [Pin intent](pin_net_intent.json) · [STEP](../mechanical/agentslot_g431_R1_placement.step)

PDF/STEP/netlist/SVG were regenerated for the 2026-09-28 NFC, Hall and simple-peripheral revision. [Migration baseline](migration-baseline.json) identifies the pre-migration source commit and design hashes. These exports are review artifacts, not Gerber/drill manufacturing outputs.

## Historical evidence

`final_verification.json`, `drc_routed.json`, `erc_current.rpt` and `schematic_review.png` retain earlier R1 evidence. Paths inside the old record refer to the pre-migration layout. They are provenance, not the current verification interface; use `verification.json` for current freshness.

For a new result, run `python3 tools/hw.py verify --record`, then `python3 tools/hw.py docs` and `python3 tools/hw.py check`. Record real bench results separately using the validation Issue form and the fields in the test procedure; do not change `physical_validation_performed` based on a CAD check.

Current DRC: two `silk_edge_clearance` warnings from the unmodified standard USB4085 outline at the board edge; zero DRC errors, unconnected items or parity issues. These two warnings are individually excluded with user-approved comments; the global silk rule remains enabled. There are zero active DRC findings.


## Remote Hall probe

The same verification run checks the probe and stores its results under `hall_probe` in [verification.json](verification.json). Native [ERC](hall_probe_erc.json), [DRC/parity](hall_probe_drc.json), [pin/width/outline audit](hall_probe_geometry.json), [schematic PDF](hall_probe_schematic.pdf), [layout PDF](hall_probe_layout.pdf) and [STEP](../mechanical/hall_probe_placement.step) cover the separate 12×18mm two-layer candidate. The supply flags describe externally supplied rails. Physical magnetic, cable and mounting tests are still required.

[Layout refinement](layout-refinement.json) records the final 0805/central-placement iteration, route/via/length tradeoffs, three planning allowances and hashes of the native GUI views. [Existing copper audit](existing-copper-preservation.json) records authorized old-copper changes and the 47 preserved USB items.
