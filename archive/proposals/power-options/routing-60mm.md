> Historical revision at `5bac4c6`. Superseded by [the full relayout](relayout.md); the counts and images below are not current evidence.

# 60 × 100 mm routing revision

[中文](routing-60mm.zh-CN.md) · [Option comparison](README.md) · [Machine-readable checks](verification.json)

The user authorized increasing both proposal widths by 10 mm. Each proposal now has a **60 × 100 mm** outline: x = 50–110 mm, y = 50–150 mm. Area increases from 50 to 60 cm². The four-layer stack remains unchanged.

## Why the previous drafts were not ready

The 50 mm drafts at commit `f738acc` had 48 unconnected items in A and 42 in B. This was a physical routing deficit even though their schematic ERC and schematic/PCB parity checks passed. New parts were crowded into the old placement, and local changes interrupted some existing connections. Component fit alone did not establish routing feasibility.

The extra width gives the input protection, regulator and switched outputs their own strip at the right. MCU escape routing remains a separate constraint: its pad pitch and adjacent routes do not change when the board edge moves. This revision therefore also makes local escape and return-path changes, without changing pin assignments.

## What changed

- Moved the new power circuitry into the added right-side strip. Connector-adjacent USB/CC/Hall ESD devices remain close to their interfaces.
- Restored baseline copper before identifying local conflicts; recorded removed items by UUID. The later routing batches and their import records are under each option's `review/` directory.
- Kept the original 78 footprint positions and rotations. Mounting-hole positions are deliberately still provisional: the right-hand holes are now farther from the board edge, and the enclosure has not been redesigned or approved.
- Extended copper zones and refilled them. In1 remains the ground reference, with two low-speed signal bridges requiring return-path review: BOOT0 5.718 mm and VBUS_PRESENT 5.201 mm. Other new signals use F.Cu, B.Cu and Power_Signals. The final filled GND zone is one connected polygon; this proves continuity, not high-frequency return quality. In2 is a mixed routing/power layer, not a guaranteed continuous 3.3 V plane. Native connectivity checks are required after filling it.
- Rechecked all nets, including the pre-existing motor, USB, NFC and Hall circuits, rather than checking only the new power nets.

## Width policy

General 5 V and 3.3 V trunks use **1 mm**; MCU supply branches use **0.5 mm**; data/control routes use **0.25 mm**. Fine-pitch pad escapes must fit the actual land pattern: U5 uses short 0.2 mm signal and 0.3 mm supply necks; MCU and other small packages use explicitly recorded short necks before widening. These exceptions require land-pattern/current-density review and do not redefine the trunk widths.

R45 is a voltage-divider sensing branch, U6 FB is a feedback sense connection, and R44 is a 100 Ω quick-output-discharge branch (about 33 mA initially at 3.3 V). Their 0.25 mm routes are low-current branches, not paths delivering the general 3.3 V/5 V load. The per-option `pcb/routing-policy.json` records the applicable exceptions.

## What routing completion does not establish

Before fabrication, the team still needs to close these items with the TA:

1. **Source permission and load:** qualify the actual MacBook Pro, C-to-C cable and firmware source-current detection. A model name or eFuse current limit does not establish permission to draw the calculated current. Measure three motors moving/holding together and three readers, including startup and hot-plug behavior.
2. **Power layout and thermal behavior:** inspect the buck hot loop, FB return, output decoupling, USB return paths and the two local In1 cuts. For B, qualify the LDO at measured load; its 0.6 A estimate dissipates approximately 1.02 W at 5 V and is not accepted by this routing exercise.
3. **Assembly and parts:** independently verify the local RPW and inductor land patterns, paste/stencil rules, package orientation, effective MLCC capacitance, exact LEDs and mating harnesses. Confirm procurement and ratings.
4. **Mechanical and protection tests:** validate the 60 mm enclosure envelope and mounting, connector overhang, motor holding/detent requirements, current limit, reverse-current behavior, fault handling and ESD scope.

The repository's frozen root `pcb/` remains at `64f5387` / `r1-pre-power-tbd-20260928`. These widened studies are not promoted into it. No manufacturing order or fabrication package is issued by this revision.

## Evidence and review commands

The [comparison](README.md) and per-option READMEs report the final native counts. `verification.json` binds native sources, reports and current CLI renders by SHA-256. Current native GUI review remains pending because computer-use operations timed out; retained 50 mm GUI captures are historical. Failed routing experiments are not validation evidence; rejected copper is removed and identified in the relevant review record.

```sh
python3 proposals/power-options/tools/check_snapshot.py
python3 tools/hw.py check
```

These commands check repository evidence and provenance. Only the saved native KiCad ERC/DRC/parity reports establish their respective electrical-rule results; none substitutes for the reviews and measurements above.
