# Week 03 — Learning the PCB workflow and separating ASM

[中文](2026-09-07-week-03-cad-and-asm-baseline.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-09-07 – 2026-09-13 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Build the tools and software baseline needed to develop AgentDock independently. My work combined the schematic/PCB assignment with separating a project-specific host application from the existing Concurrent Project Manager codebase.

## Work and engineering reasoning

The September 8 and 11 assignment records cover the schematic-to-board workflow: symbol and footprint selection, electrical net intent, USB connections, routing widths, and accessible probe pads. The useful lesson was that a visually plausible drawing is insufficient. Pin numbers must agree with footprints, the routed board must preserve the intended nets, and test points must remain accessible after assembly. These habits later became important when diagnosing the custom board.

On September 13, I settled on Agent Session Manager as the name for the host software adapted to this project. The peripheral belongs alongside the project-management workflow; it does not replace the native agent runtime. The early ASM history preserves the migration from an existing application, so inherited frontend/backend code remains part of the provenance rather than being counted as entirely new course work.

Separating the host repository also reduced the risk of confusing development data, synthetic examples, and the live upstream project. The application could retain useful UI and API foundations while its purpose shifted toward project/session identity and hardware-facing state. The later clean-root history does not contain every early design discussion, so the preserved migration records matter when describing the software's origin.

## Result and next steps

The result was practical experience with PCB authoring and an identifiable host-software direction. The assignment snapshot is separate from the custom AgentDock mainboard, and the software baseline is separate from a connected-device demonstration. Next, I needed to formalize the system proposal, choose the controller and power approach, and define how ASM would communicate with the firmware owner.

## Sources

- [2026-09-08 — Learning the course schematic and PCB workflow](../sources/semester-2026/session-2026-09-08-cad-methods.md.txt)
- [2026-09-11 — Assignment snapshot: USB, routing widths and probe pads](../sources/semester-2026/session-2026-09-11-cad-submission.md.txt)
- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
- [Early concept and ASM naming](../sources/semester-2026/concept-excerpts.json)
