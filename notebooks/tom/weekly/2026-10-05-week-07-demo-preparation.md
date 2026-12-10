# Week 07 — Preparing the breadboard demonstration and parts requests

[中文](2026-10-05-week-07-demo-preparation.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-10-05 – 2026-10-11 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Turn the selected design into a practical one-slot test setup and close the immediate parts-request gaps. In parallel, design-review feedback motivated investigation of additional useful physical interaction.

## Work and engineering reasoning

The October 6 procurement work checked the MyECE draft against the school request template and inventory candidates. The work preserved required value, tolerance, package, and dielectric rather than treating any similar capacitor as an interchangeable part. The prepared school-form copy contained four lines and 29 pieces; this was a completed local form, not proof of delivery.

I confirmed availability of the Nucleo, RC522 reader, motor/driver, Hall parts, magnets, and general lab materials. The mechanical flip assembly was still being made. This distinction shaped the demonstration sequence: prove an isolated reader and motor interface before expecting loaded flipping or calibrated homing. The electrical plan also kept 3.3 V logic separate from the motor's 5 V power path and required a common ground.

By October 11, the firmware repository contained a Nucleo NFC test project and staged diagnostics. My contribution focused on bench preparation, diagnostic tooling, and integration of build/test evidence; Achintya's initial test project and build fixes remain separately attributed. A useful diagnostic reports the stage at which initialization or communication fails instead of reducing every failure to “card not detected.”

The interaction-design thread explored ways to add meaningful HCI functionality after feedback about hardware complexity. Voice and physical controls were investigated as possibilities; their later PCB design belongs to the following development phase.

## Result and next steps

The outcome was a clearer parts and test path, with the available modules separated from unfinished mechanics. The next step was to connect NFC presence to a bounded motor action, improve operator-visible diagnostics, and refine an enclosure that could accommodate real connectors and service access.

## Sources

- [E-Shop request and breadboard readiness](../sources/semester-2026/session-2026-10-06-eshop-request-and-demo-readiness.md.txt)
- [School request candidate selection](../sources/semester-2026/session-2026-10-07-school-request-candidate-selection.md.txt)
- [Git history and version boundaries](../sources/semester-2026/git-history.txt)
- [Dated design decisions and contribution statements](../sources/semester-2026/design-decisions.txt)
