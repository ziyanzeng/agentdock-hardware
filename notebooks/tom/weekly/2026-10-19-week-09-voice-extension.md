# Week 09 — Designing the voice extension and separating board revisions

[中文](2026-10-19-week-09-voice-extension.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-10-19 – 2026-10-25 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Develop the additional voice/control interaction into an electrical design while maintaining the original mainboard as a distinct build. The October 21–23 source history records the transition from options and sourcing to multiple board designs and review packages.

## Work and engineering reasoning

I developed a shared-microphone interaction in which the computer handles transcription and playback. Physical session selectors would choose the target sessions, and the recording action would freeze that target set. This avoids changing the destination midway through an utterance. A single external USB-C connection remained a packaging goal, so the extension had to fit the existing power and host architecture.

The PCB work compared a digital I²S microphone path with an analog microphone/ADC path. These were alternative daughterboard configurations, not two simultaneously active audio systems. The design sequence included a mainboard interface and MCU remap, a remote microphone carrier, separate voice-board schematics, placement, routing, and source-bound electrical checks. The digital Voice A board was then compacted and controls were moved toward enclosure-mounted contacts.

Procurement and assembly documentation also needed revision control. I reconciled the original board's order information and separated v0.1.0 and v0.2.0 BOM views using reference designators. Describing each component's circuit role helped turn a shopping list into an assembly/debugging reference. A prototype review package was prepared for the TA, with board quantities and design files kept distinguishable.

## Result and next steps

The result was completed digital design work for the voice extension and clearer electrical/parts documentation. It did not establish an assembled audio feature. The next challenge was mechanical integration: microphone placement, cable entry, selector travel, board service access, and print-friendly joints. Those requirements led directly into the R29/R30/R31 enclosure work rather than being treated as cosmetic additions after the PCB was finished.

## Sources

- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
- [Dated design decisions and contribution statements](../sources/semester-2026/design-decisions.txt)
