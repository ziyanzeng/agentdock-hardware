# Prototype 2 CAD handoff

[中文](README.zh-CN.md) · [Native projects](../../pcb/prototype2/README.md) · [Kit BOM](../../bom/prototype2/validation-kit.md) · [Machine-readable handoff](handoff.json)

**CAD and BOM complete; physical validation pending.** Work remains on `hw/v0.2.0-voice`, based on `460e6fa`. This is a user-review handoff, not an authorization to merge, purchase or manufacture.

## Native checks and preserved history

KiCad **10.0.6** checked each project independently with all DRC severities and schematic parity enabled. No ignored DRC categories or individual exclusions are used in Prototype 2.

| Project | ERC errors / warnings | DRC errors | Reviewed warnings | Unconnected | Schematic parity | Evidence |
|---|---:|---:|---:|---:|---:|---|
| mainboard | 0 / 0 | 0 | 3 | 0 | 0 | [record](mainboard/evidence.json) |
| voice-a | 0 / 0 | 0 | 0 | 0 | 0 | [record](voice-a/evidence.json) |
| voice-c | 0 / 0 | 0 | 1 | 0 | 0 | [record](voice-c/evidence.json) |
| mic-a | 0 / 0 | 0 | 0 | 0 | 0 | [record](mic-a/evidence.json) |

The four warnings remain visible: three electrically overlapping, off-centre track-to-via joins and the SMD classification of the eFuse footprint containing plated thermal vias. [Each review](warning-review.json) binds exact item UUIDs to the PCB hash. Native clearance and connectivity pass; forcing the three joins to their via centres violates adjacent clearances. U5 is the TPS259630 eFuse with grounded exposed pad 9; U6 is the separate LDL1117 with its tab on 3V3_LOGIC.

[Independent audit](independent-audit.json) passes **280 checks**, covering all MCU pads, connector maps, A/C IDs, Hall paths, regulator isolation, ADC/filter topology, unused pins, schematic root paths, widths and all **46 frozen baseline hashes**. USB D+/D− copper is exactly preserved. [Routing review](../../docs/prototype2/routing-review.md) records the bounded width exceptions and local signals crossing the main ground layer; it does not claim an uninterrupted plane. Original Prototype 1 CAD, releases and procurement files are unchanged. Its separate legacy verification still reports its two known USB silkscreen warnings.

## GUI and review files

All four native projects were opened through computer use in the schematic editor, PCB editor and 3D Viewer. [GUI observations](gui-review.json) record what was inspected and their limits. The main FFC faces the free bottom edge; the board model has no observed collision with adjacent components. A is 60 × 60 mm and C is 60 × 100 mm; they share the electrical interface but have different mounting-hole patterns. J5/J6/J7 are fitted external slot contacts; the board-mounted latching switches are removed. Main/A/C carry Team 17, v0.2.0 / v0.2.1a / v0.2.1b and 20261022 using the inherited 1 mm bold / 0.25 mm stroke typography. The mic carrier includes its bottom sound port and explicit maximum-size model. Component dimensions and footprint pins are reviewed against the [source records](../../components/prototype2/README.md).

| Board | Schematic | Fitted assembly STEP | Top preview |
|---|---|---|---|
| Mainboard | [PDF](review/mainboard/schematic.pdf) | [STEP](review/mainboard/mainboard.step.gz) | [PNG](review/mainboard/top.png) |
| A | [PDF](review/voice-a/schematic.pdf) | [STEP](review/voice-a/voice-a.step.gz) | [PNG](review/voice-a/top.png) |
| C | [PDF](review/voice-c/schematic.pdf) | [STEP](review/voice-c/voice-c.step.gz) | [PNG](review/voice-c/top.png) |
| Mic carrier | [PDF](review/mic-a/schematic.pdf) | [STEP](review/mic-a/mic-a.step.gz) | [PNG](review/mic-a/top.png) |

STEP exports omit DNP components. Preview renders can display DNP models; the BOM controls assembly. These CLI exports are review aids, not screenshots of the GUI or fabrication files. [Export hashes](review/manifest.json) bind them to their native source files. Standard KiCad models are package illustrations; archived manufacturer STEP and explicitly labelled envelopes provide the documented mechanical evidence. Final caps/panel, latch motion, cable folding and microphone duct remain enclosure work.

## Electrical and procurement conclusions

- Keep the STM32G431RBT6 and LDL1117. A uses I²S2/DMA; C uses ADC2/DMA. Audio transport and host transcription are specified, not implemented.
- Analytical extension estimates are A **0.335 W**, C **0.375 W** at 5 V; reserve **0.4 W / 80 mA**. Motor holding current remains present during recording. The aggregate power result is conditional on the actual main 3.3 V load meeting the 0.2 A review line and the source granting sufficient USB-C current; intended full mode uses a verified 3 A source. These are budgets, not measurements.
- Filter calculation gives about **6.78 kHz** −3 dB and **44.07 dB** attenuation at 24 kHz. Clock, tolerance, DMA, USB and thermal calculations and assumptions are in [engineering](../../docs/prototype2/engineering.md) and [calculation data](calculations.json).
- Procurement/package review covers 32 new CAD MPNs with exact suffixes, MOQ1 packaging and indexed DigiKey availability. Stock is not reserved. SN74LVC14ADT replaces the unavailable ADR packaging; TPS7A2433 uses a reviewed 2.2 µF output capacitor. The selected 1 µF Murata part is available but NRND. Download failures and non-vendor models remain identified.
- Prototype 1 orders are not treated as receipt or spare inventory. School items remain uncollected and require a TA form. The validation kit is gross demand; reconcile physical allocation before ordering. Slot-control headers J5/J6/J7 are fitted. J8 remote record and AGC bypass remain DNP options.

## Reproduce and continue

```sh
python3 tools/hw.py verify --project prototype2 --record
python3 tools/prototype2/bom.py
# Use KiCad's bundled Python, which provides pcbnew:
"/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/3.9/bin/python3.9" tools/prototype2/audit.py
python3 tools/prototype2/export_review.py
python3 tools/prototype2/handoff.py
python3 tools/hw.py check
```

Use per-project `--project mainboard`, `voice-a`, `voice-c` or `mic-a` for native checks. `handoff.py` rejects stale native checks, BOM source hashes, independent audit, archived downloads and export hashes. Construction/migration scripts must not be rerun over edited CAD. Preserve changes in new commits; rollback with a revert commit, never a history rewrite.

Follow the [state/interface and bench-test contract](../../docs/prototype2/interface-and-validation.md): power-off swaps, point-to-point FFC continuity, seven slot combinations and conflict latching, 60-second recordings without frame loss, 30/50/80 cm speech, analog gain/frequency/clipping, three motors holding during recording, thermal steady state and off-state backfeed. All physical test result fields remain pending. User review precedes any main merge; firmware, procurement and fabrication are separate next actions.

The native design before this resize is preserved in the [02fcd8a snapshot](../../archive/revisions/prototype2/02fcd8a-before-compact-a/README.md). The [6–10 mm enclosure control proposal](../../docs/prototype2/enclosure-controls.md) uses a printed latch plus a normally-open detector; mechanism, final harness and physical validation remain pending.
