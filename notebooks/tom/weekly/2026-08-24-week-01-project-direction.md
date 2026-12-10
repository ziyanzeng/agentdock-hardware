# Week 01 — From concurrent projects to a physical interface

[中文](2026-08-24-week-01-project-direction.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-08-24 – 2026-08-30 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Identify a senior-design problem that comes from my own workflow and requires meaningful hardware. Managing several agent-assisted projects made it difficult to see which session needed attention without repeatedly switching windows. A dedicated physical interface could make selection and attention state visible beside the computer.

## Work and engineering reasoning

On August 27, I explored possible projects and pushed the discussion toward sensor interaction rather than another software dashboard. I considered how NFC could associate a reusable physical object with a project. The card would carry an identifier and small metadata; the computer would retain the larger project record. This kept the card format practical and avoided treating a tag as a storage device for an entire agent context.

I developed an early toaster-like interaction: insert or press a card to select a project, then use mechanical position to signal activity or a request for attention. The initial discussion considered up to six projects. That was an exploratory capacity, before the later three-slot design. I also distinguished a physical indicator from another full monitor: the device would expose a small amount of actionable state while leaving detailed work on the main screen.

For the software connection, I proposed pre-chat and post-chat hooks calling an API in a host control service. This established the signal direction: agent activity becomes a host state update, then a physical indication. These were architectural ideas at this point, not the native-hook implementation demonstrated in December.

## Result and next steps

The outcome was a concrete use case and an initial project-description draft. The central engineering questions became card detection, stable session identity, a controllable mechanical display, and the connection between software state and actuator commands. Next, I needed to reduce the concept to a buildable number of slots and decide which parts of the interaction should move mechanically. No circuit or working mechanism was established in this first concept discussion.

## Sources

- [Early concept and ASM naming](../sources/semester-2026/concept-excerpts.json)
