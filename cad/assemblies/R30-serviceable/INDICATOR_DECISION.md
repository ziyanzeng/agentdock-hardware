# A40 — remove light guides; keep board LEDs internal

[中文](INDICATOR_DECISION.zh-CN.md) · [Electrical evidence](evidence/A40/indicator-audit.json) · [Native](native/AgentDock_R30_A40_NoLightGuides.f3d)

Owner decision, 2026-10-28: board LEDs are for debugging only. Exposed indicators must be separate, wired through-hole LEDs if the existing electrical design supports them. The owner rejects light pipes, optical receivers and windows because of assembly, sourcing and practical performance concerns. This supersedes the earlier requirement for five external indicator points.

## What the existing circuit actually provides

Fresh KiCad XML netlists and PCB pad/net extraction cover the selected digital-MIC mainboard, Voice A and MIC-A source in the `prototype2-modular-voice` worktree. SHA-256 and net nodes are in the evidence directory. The extraction emitted font-cache and wx initialization warnings; outputs parsed successfully and connector counts/hashes were checked. Sources were not changed.

| Object | Verified provision | Mechanical consequence |
|---|---|---|
| Voice A D1–D7 | Seven board-mounted 0805 LEDs, each through its 1 kΩ series branch | All remain internal debugging lights |
| SLOT1/2/3, VALID, QUAL, HEARTBEAT | No dedicated external LED connector | No corresponding panel indicator |
| REC_LED | Main J13 pin 22 → Voice J1 pin 22; signal to the board LED branch | FFC signal is not a separate lamp harness/interface |
| Current mainboard | Two board LEDs; no J12 | No external VALID lamp provision |
| Historical v0.1 mainboard | J12 VALID_LED_A/GND existed, then was removed in modular generation | Historical connector cannot justify a lamp in the selected design |
| MIC-A | No indicator LED | No panel light |

There is no existing complete wired through-hole status-light design in this baseline. A40 therefore has **zero external status LEDs**. No piggyback wires, replacement LED BOM, drive-current changes or new connectors are introduced. Board LEDs and their native electronic package bodies remain. Firmware's board diagnostic outputs are not deleted by this mechanical change.

## Mechanical change and assembly

Create an independently named copy of A39. Delete five long rods, five short windows and three printed receivers: **13 optical components**. Fill the five front-right cover apertures at X140/151/166/181/196, Y69, from Z68 to Z72 mm, leaving the external surface flush. No plugs or separate filler pieces are required in the printed cover.

The three receivers shared Voice A mounting screws. Their removal must not leave long screws suspended above the board. Lower those three heads to the existing PCB top Z13.51 mm and use M2.5×10 at all four positions. Keep the four base bosses, accessible nut channels and M2.5 nuts. The nominal CAD shaft tips stop at Z3.51, above the Z3 floor. Actual board thickness, screw/nut engagement and clamp torque still require verification; the nominal PCB is 1.6 mm while imported substrate geometry is 1.51 mm.

Assembly becomes nuts → PCB on four bosses → four board screws. There are no optical rods to cut/polish, transparent materials to source, optical adhesive joints to cure, or windows to install. Front/rear cover service and the base-front-wall MIC remain separate. Voice PCB extraction with its complete wiring still needs qualification; removal of optical hardware alone does not complete that audit.

## Verification and release status

Native checks compare every untouched body summary and the MIC reference mesh, check changed screw/filler solids for intersections, probe all five apertures through the full cover thickness, sample the added cover material through its existing 66-position removal path and sample four screw extractions. Reopen the exported archive locally and in private Fusion, checking current-only geometry on both. Raw results, counts and hashes are in `evidence/A40/` and the cloud registry; the status files, rather than this intended procedure, determine completion.

Completed result: 2,734 untouched body summaries and the MIC mesh match; 2,738 B-Rep bodies remain. Changed static checks, all five fill probes, 66 cover-addition samples and 100 screw-extraction samples pass. The 18,251,705-byte local archive and cloud v1 reopen match, with zero hidden geometry and zero documents left open by verification. These checks do not measure printed clamp strength or actual operator access.

Earlier A29 optical studies and P03 cover slices are historical evidence. **P03 front-right slicing does not represent A40's sealed cover and must be regenerated before printing that part.** R29/S01 isolated latch trials and P02 mounting coupons are unchanged. No whole-enclosure print release, electrical acceptance or physical test is claimed. A future external lamp design would require an explicit circuit/interface revision and exact LED/harness/mount dimensions; it must not restore light guides.
