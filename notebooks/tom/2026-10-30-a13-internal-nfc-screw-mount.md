# 2026-10-30 — A13 enclosed readers and removable PCBs

[中文](2026-10-30-a13-internal-nfc-screw-mount.zh-CN.md) · [Current CAD](../../cad/assemblies/R31-simple/README.md)

Date uses America/Chicago. Tom requested more enclosure width to keep all RC522 modules inside a dedicated lane, then specified screw-mounted Main and Voice PCBs for maintenance. Codex implemented the model and print changes; no physical tests, personal labor or hours are attributed to Tom.

A13 begins from a separately named copy of cloud-checked A12. The base changes from 246×124 to 246×158 mm; displays move rearward by 34 mm. Readers lower 16 mm to Z10–50, 7 mm below the cover underside. Headers, sockets and 8 mm wire bends remain inside. Cards retain centered tags, 0.64 mm skins and a 2 mm cavity, growing to 32×58 mm with 12 mm exposed grips.

Main uses 4 M3x12/M3 nut pairs; Voice uses 4 M2.5x14/M2.5 pairs. PCB holes and support heights remain unchanged. Through-holes and underside hex pockets replace pegs; front feet move clear of the nuts. C-1 becomes an unglued, three-bump removable beam. Tool paths and vertical PCB extraction after cover/control/beam removal and harness disconnection pass.

Static intersections, motion reserves, card withdrawal and unchanged FFC clearance against changed solids pass. There are still 128 printed parts on five plates, predicted 132948 seconds / 555.64 g. Base-only support disabling leaves its under-7 mm nut-pocket bridges accessible; other process settings remain. All final plates have no model warnings or support toolpaths. Local and private Fusion v1 reopened solid summaries and two reference meshes match without hidden old geometry.

Evidence is in [A13 evidence](../../cad/assemblies/R31-simple/evidence/A13/) and [printing instructions](../../cad/assemblies/R31-simple/manufacturing/A13-internal-nfc/README.md). PCB/TA files are unchanged. No print dispatch, fastener purchase, physical or RF test occurred.

Repository-wide checks retain A12’s existing four generated-document drift findings and stale PCB evidence. This iteration changes no PCB inputs and does not rerun electrical verification. CAD-specific checks are recorded separately.
