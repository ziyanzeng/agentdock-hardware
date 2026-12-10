# Week 14 — Continuing software and mechanical integration preparation

[中文](2026-11-23-week-14-integration-preparation.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-11-23 – 2026-11-29 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Approximate phase placement within continuing development; see the date note in the index.

## Objective

Use the ongoing software and structural-development period to prepare for custom-board bring-up. This is an approximate phase account between the November 20 power investigation and the dated November 30 programming session, based on my confirmation that development continued despite the missing weekly notes.

## Work and engineering reasoning

The software integration problem was to make individual operations observable and bounded. A useful bring-up sequence begins with device identity and passive status, then checks the conditions required to enable a load. This separates a USB connection problem from a firmware command problem, and both from an actuator or reader problem. The diagnostic interface needs to expose the failing stage and preserve the returned response for comparison.

The mechanical thread was keeping the one-module trial useful for the actual demonstration: motor attachment, page movement, reader placement, and access to the harness all interact. Structural improvements must leave room to plug and remove connectors and to work on the PCB without dismantling unrelated parts. The earlier F01 and A05B packages provided different reference points: one isolated the mechanism, while the other represented broader enclosure integration.

For programming preparation, the important interface was SWD: target reference/selection, data, clock, ground, and reset must be identified by connector pin and net, not inferred from wire color alone. This period's preparation is described as a workflow and design focus; the successful target identification, Flash backup, and USB enumeration are specifically recorded on November 30.

## Result and next steps

The continuing work concentrated the next session on a staged path: restore and check power, establish target access, preserve the existing Flash, program a known image, verify it, then examine passive USB status before enabling loads. No new voltage measurement or completed hardware test is assigned to this otherwise sparsely dated week. The next dated checkpoint would determine which part of that sequence had actually passed.

## Sources

- [R32-F01-P01 single-module validation printing](../sources/semester-2026/session-2026-11-19-r32-f01-single-plate.md.txt)
- [V1 power bring-up: low 3.3 V rail](../sources/semester-2026/session-2026-11-20-v1-power-bringup.md.txt)
- [V1 J-Link discovery and STM32CubeIDE preparation](../sources/semester-2026/session-2026-11-30-v1-jlink-preparation.md.txt)
- [Software behavior and recorded measurements](../sources/semester-2026/software-evidence.txt)
