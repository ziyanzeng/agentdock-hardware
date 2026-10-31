# A20 · Plate 02 mount repair

[中文](2026-10-31-a20-plate02-mount-repair.zh-CN.md)

Event and record date: 2026-10-31, America/Chicago. Tom supplied plate-02 support-removal/RC522 fit feedback and photos, and froze in-progress 01/03. Codex implemented CAD, packing, slicing and digital checks. Starting point A19, parent commit `765ef2e93709de6797a4cd7db47d2676d62495e6`. No invented hours or physical test results.

Tom reported difficult support removal and fragile NFC pin roots after completing plate 02. The opposing clamp also blocked the RC522 rear header/solder area, while Hall recesses trapped support. A20 replaces only H-1/2/3, L-1/2/3, N-1/2/3 and P-1/2/3: **12 blue parts in one repair plate, estimated 4:30:59 / 61.71 g**. Reuse D-3, E-3 and R-1 from the completed plate 02. Plates 01 and 03 remain unchanged while printing; A19 orange 04/05 are also unchanged.

H's two pin roots join continuous ribs across the backplate, increasing the original 2×2 mm arms to 4.4×3.5 mm and 4.4×5 mm. The Ø2.4 mm pin axes, sockets and base-foot datums remain. Print pins upward, with removable support on the broad rear face. Each L rear wall gains an 18×26 mm side-open header relief, through 3.2 mm thickness; the PCB bottom shelf and both locating sockets remain.

N becomes a flat 2.5 mm C clamp with plain through holes and external screw heads; it prints without support. P loses its projecting top lip and opens its shelf screw-head seats to the edge. Keep the existing two M2×8 clamp screws and two M2×10 shelf screws per station. Clamp heads move 1.79 mm outward, retaining nominal 3.95 mm pilot engagement. The Hall PCB/package and magnet positions are unchanged.

The editable Bambu project contains 36 support blockers covering all 30 screw bores and six locating sockets. P uses manual support confined to 15 external regions; H/L retain accessible rear support. The actual sliced support paths clear the bores and six upward pins. Small horizontal bores may sag and can be drilled clear, as requested. Preserve these modifiers and orientations if reslicing. X1C / 0.4 mm / Generic PLA retains the existing uniform-speed settings; no print job was dispatched.

All other native solids and both FFC meshes remain unchanged. A19's 12 leaves per module, 30° indexing, 0.68 mm leaf thickness, lower vertical home leaf and 2° upper bias remain; physical Hall-window-to-displayed-home calibration is still required. The assembly still contains 88 printed pieces. This ZIP is a repair supplement, not a complete fresh-build set.

Fusion visual review, static interference, card withdrawal, native/private-cloud reopening and frozen-file identity pass digitally. Bambu Studio shows the final toolpath at 4 h 31 min and 61.71 g. A20 has not been physically printed: support release, pin strength, RC522 fit and Hall retention remain open. Digital checks do not establish reliable flip motion or powered homing.

[Geometry](../../cad/assemblies/R31-simple/evidence/A20/) · [Slice checks](../../cad/assemblies/R31-simple/manufacturing/A20-plate02-repair/evidence/) · [Cloud reopen](../../cad/registry/cloud-reopen-qa.json)
