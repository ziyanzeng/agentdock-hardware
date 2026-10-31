# 2026-10-30 — A14

[中文](2026-10-30-a14-side-clips-usb-tapped-seats.zh-CN.md)

This records Tom’s requirements and Codex implementation, without attributing physical tests or labor hours.

A14 restores left/right quick-release clips on both covers, with no cover-to-base glue. USB uses a recessed close-fitting aperture. Main, Voice and all four button PCBs use printed edge stops and top screws into owner-tapped seats. The body remains 246x158 mm, with a 57 mm one-piece base, cover top Z61 and display frame top Z115.

B-1 and B-2 each have two side clips, one left and one right; front/back walls have none. Remove cards and disconnect reader harnesses, press inward about 1.2 mm through side windows, and lift each side. Raise B-1 with H/L carriers/readers about 60 mm before moving forward; raise B-2 about 20 mm before moving rearward. Clip force, retention and fatigue remain unmeasured.

Use 4 M3x8 screws for Main, 4 M2.5x8 for Voice and 2 M2.5x8 for each button PCB: 16 screws total. M3 pilots are Ø2.50 mm and M2.5 pilots Ø2.05 mm, through the printed seat. No threads or underside nuts are modeled. Clean/tap before electronics installation. Lower Main 0.9 mm to the right, slide left into the Type-C aperture, then fasten from above. C-1 remains unglued and removable.

USB has a 4.6 mm recessed face with a 9.6x4.1 mm through aperture and nominal 14x8 mm plug-overmold clearance. It aligns to the current USB4085 native model without moving the PCB or connector. The actual cable is unmeasured.

The set contains 128 parts and 41 engraved major pieces on five plates, each printed once: 37 h 36 min 34 s / 561.05 g Generic PLA estimated. Final slices have no model warnings; only plate 2 has removable support under four outward C-1 locating shelves. The owner performs laboratory printing and electronics-free assembly; no print job or physical test occurred.

[Evidence](../../cad/assemblies/R31-simple/evidence/A14/): static clearance, cover removal, PCB insertion, FFC and motion reserves; local/private cloud reopen match. PCB and TA files are unchanged.

Repository checks: CAD catalog and whitespace checks pass. `tools/hw.py check` retains the existing generated-document drift in STATUS/README and their Chinese counterparts, plus stale electrical verification evidence. No PCB inputs or electrical verification records were changed in A14.
