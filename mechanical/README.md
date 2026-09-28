# Mechanical CAD

[R1 board and package STEP](agentslot_g431_R1_placement.step) was exported from the 50 × 100 mm KiCad board. It includes the candidate USB connector even though J2 is marked DNP.

- PCB outline: x = 50–100 mm, y = 50–150 mm in KiCad coordinates; nominal thickness 1.6 mm, four copper layers. The actual manufacturing stackup is pending.
- Proposed M3 NPTH centers: (55,55), (95,55), (55,145), (95,145) mm; hole diameter 3.2 mm. These are enclosure proposals.
- USB footprint is rotated 180° at (77.975,56.1) mm. Its local PCB-edge guide at y = 6.1 mm aligns with board y = 50 mm; the library body extends approximately 2.51 mm beyond that edge. The 50 × 100 mm target applies to the PCB substrate, not the entire connector/cable envelope.
- Motor, NFC-module and tag assembly CAD, enclosure and cable assemblies are not included. Package models in `../components/cad/` are KiCad library references with provenance; exact vendor/mechanical validation remains open.

Add future enclosure CAD here and keep the current STEP filename linked from the root README. Preserve a prior released revision through Git rather than multiplying unlabeled copies.
