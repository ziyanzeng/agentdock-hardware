# A17–A18: insertion beams, open rear and eight-state color printing

[中文](2026-10-30-a17-a18-beams-open-eight-colors.zh-CN.md)

Event and record date: 2026-10-30, America/Chicago. Tom specified structure, state count and color batching; Codex implemented CAD, packing and digital checks. Evidence classes: owner decision, implementation, calculation and software check. No physical measurements or assumed hours.

A18 removes the rear cover B-2 and leaves the rear upper area open. The integral 246×158×57 mm base and front cover B-1 remain unchanged. B-1 retains its exposed upper side paddles: press inward about 1.2 mm, lift 20 mm and withdraw. No cover adhesive.

A17 changes F-1/F-2/F-3 from butt joints to 3.5 mm end tenons in D/E through mortises. Tenons are 3×5 mm and holes 3.3×5.3 mm, with 0.15 mm clearance per face. F rises 1.2 mm to retain a 1.05 mm lower web. Assemble D/F/shaft/leaves/E/G outside the base, then secure the frame feet using the existing method. The six F joints use no adhesive; the completed frame spacing captures them. Update the nine D/E/F parts together.

Each display now contains eight leaves and two eight-hole disks at 45° pitch. Three displays use 24 leaves instead of 72. N double-sided leaves create N cyclic display states, each composed from adjacent leaves. Eight positions allow six intended states plus two reserves; artwork remains unassigned. The 20/24/60-tooth gears, D-shaped bores, shafts, motors and PCB interfaces are unchanged. Each state requires 45° drum / 135° motor-output travel; nominally 1536 half-steps at 4096 half-steps per motor turn. Firmware was not changed. Loaded flip dynamics and homing phase still require calibration.

NFC remains base-mounted with two Ø2.4 mm printed pins through the header-end holes into L's Ø3 mm bores, a bottom shelf and four M2.5×8 foot screws per H/L pair. The nominal 34 mm used-hole spacing is not measured on the actual board lot. Other PCBs retain screw or screw-actuated edge-clamp mounting; 54 retention screws total. Plain pilot holes are owner-tapped. Cards retain 32×58×3.28 mm, 0.64 mm skins and a 2 mm centered-tag cavity. FFC, header/wiring reserves, button heights and the recessed USB interface are unchanged.

The selected set is 76 printed pieces, including 37 engraved major parts, 24 leaves and 15 small drivetrain pieces. Plates 1–3 are blue; plates 4–5 combine orange parts, all flip leaves and NFC card halves. Every plate uses one color. X1C / 0.4 mm / Generic PLA retains A16's uniform-speed profile, 0.16 mm layers and 12 mm³/s flow cap. Total estimate: **32 h 38 min 43 s / 550.02 g**; no printer job was sent.

Fusion visual review, native/cloud reopening, unchanged-interface checks, six eight-hole disks, eight unique leaf angles per module, F insertion checks and slicer bounds pass. All five slices have zero model warnings. These are digital results, not physical fit, adhesion, strength, RF/audio or powered acceptance. The owner will dry-assemble the full print in the laboratory.

Next: owner prints and dry-assembles in the laboratory, checking insertion joints, release and eight-leaf drums; powered work later calibrates homing, 45° indexing and leaf release.

[Native/delta evidence](../../cad/assemblies/R31-simple/evidence/A18/) · [F joints](../../cad/assemblies/R31-simple/evidence/A17/beam-joints.json) · [Slicing/hashes](../../cad/assemblies/R31-simple/manufacturing/A18-open-eight-color/evidence/) · [Cloud map](../../cad/registry/fusion-cloud-map.json)

The full-repository `hw.py check` reports generated root README/STATUS drift and stale electrical verification evidence. These remain unresolved outside this mechanical change; KiCad verification was not rerun. The CAD catalog check passes.
