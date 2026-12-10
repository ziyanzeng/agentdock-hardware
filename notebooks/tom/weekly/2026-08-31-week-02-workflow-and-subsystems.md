# Week 02 — Refining the card and host workflow

[中文](2026-08-31-week-02-workflow-and-subsystems.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-08-31 – 2026-09-06 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Approximate phase placement within continuing development; see the date note in the index.

## Objective

Continue turning the physical-project-selector idea into responsibilities that software, electronics, and mechanics could implement separately. This week is an approximate phase allocation of the continuing development work; the August concept discussion and later proposal provide the surrounding design anchors.

## Work and engineering reasoning

The software thread centered on the relationship between a physical card, a project record, and an active agent session. These are different objects: a card is a reusable selector, a project can outlive one conversation, and a running session changes state over time. Keeping these identities separate would let the host change a binding without rewriting unrelated project information.

The interface also needed distinct actions for selecting work and displaying its state. An insertion event should identify the selected work, while later status updates should reach the correct indicator without requiring the user to repeatedly remove and insert the card. This raised practical questions about duplicate reads, removal detection, reconnecting the host, and what the display should retain when the computer is unavailable.

The mechanical thread was the arrangement of readers, cards, and moving parts. A moving card is visually expressive, but it makes reader distance and mechanical travel depend on one another. Separating identity sensing from the visible indicator would reduce that coupling; the fixed-card and separate-flip-display choice is documented later on September 14. I use that later decision to explain the design problem, without assigning its completion to this earlier week.

## Result and next steps

The continuing work connected the interaction concept to host data flow and packaging constraints. It did not establish a new test result or a completed firmware feature. The next concrete steps were the CAD/PCB coursework, a named host application, and a proposal with explicit subsystem boundaries. The benefit of this phase was making clear which questions belonged to the host and which required a physical prototype.

## Sources

- [Early concept and ASM naming](../sources/semester-2026/concept-excerpts.json)
- [2026-09-14 — Separating stationary NFC cards from the flip display](../sources/semester-2026/session-2026-09-14-fixed-slots-and-flip-display.md.txt)
