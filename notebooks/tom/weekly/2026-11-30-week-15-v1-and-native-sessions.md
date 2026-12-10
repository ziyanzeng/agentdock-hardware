# Week 15 — Bringing up V1 and connecting native session states

[中文](2026-11-30-week-15-v1-and-native-sessions.zh-CN.md) · [Semester index](README.md)

**Period:** 2026-11-30 – 2026-12-06 · **Author:** Ziyan Zeng (Tom)

**Date basis:** Dated source anchors; continuing work is summarized at week level.

## Objective

Move from isolated modules and digital designs to a working single-channel demonstration on the custom V1 board. The week covered power/debug access, NFC and motor diagnostics, host integration, and native-session state handling.

## Work and engineering reasoning

On November 30, the reported U5 joint repair and restored supply allowed the next bring-up stage. Using the connected J-Link, the workflow identified the STM32G431, backed up the original Flash, programmed a checked image, and independently verified the defined HEX bytes. USB enumeration succeeded, but the passive self-test still reported a VBUS digital failure. This kept the interlock diagnosis separate from programming success.

The December 1–2 records show mixed subsystem results. A loaded motor run issued 2,048 steps at a nominal 5 ms interval and recorded about 10.62 s, with page movement observed. A single Classic-compatible card also passed a backed-up write/read/restore operation on blocks 4 and 5. Later NFC initialization failures persisted through integration attempts and baseline reflashing. The successful isolated card test therefore did not prove the ASM route reliable.

I moved the demonstration toward manual physical zero and forward incremental motion after the Hall investigation remained unresolved. The host's position estimate is an issued-step estimate, with no Hall correction. The ASM V1 adapter used an ADP1 project record, whereas the final standalone console used an ADS1 session record. Keeping these paths distinct explains why a later console demonstration does not retroactively validate the earlier ASM attempt.

For the final console, the 32-byte ADS1 record stores a four-byte magic, a 16-byte session UUID, eight reserved zero bytes, and a CRC32. Names remain in the host registry. Card edits include a UID-bound backup and independent readback. GUI commands and agent actions share a serialized USB connection.

The native lifecycle path maps Running to 2, Waiting for input to 4, and Stopped to 0. The state reducer preserves outstanding input when a turn stops, ignores stale-turn events, and caches unselected sessions without moving the selected motor for them. Ordinary text questions require the explicit waiting-text signal; they are not automatically understood by the hook. Three software sessions can be registered, while the physical demonstration remains NFC1/Motor1.

## Result and next steps

The week produced the single-channel card/session demonstration and records of its actual limitations. The final transition logs support software-to-motor job completion, not full three-slot acceptance, automatic homing, cloud-context transfer, or independently measured angular accuracy. The next step was to organize the demonstrated behavior and remaining work for presentation and final reporting.

## Sources

- [V1 J-Link discovery and STM32CubeIDE preparation](../sources/semester-2026/session-2026-11-30-v1-jlink-preparation.md.txt)
- [V1 live terminal diagnostic demo](../sources/semester-2026/session-2026-12-01-v1-terminal-demo.md.txt)
- [Software behavior and recorded measurements](../sources/semester-2026/software-evidence.txt)
- [ADS1 codec source](../sources/semester-2026/v1-session-card.py.txt)
- [Lifecycle state reducer source](../sources/semester-2026/v1-lifecycle.py.txt)
- [Recorded V1 command log](../sources/semester-2026/v1-commands.jsonl)
- [Dated design decisions and contribution statements](../sources/semester-2026/design-decisions.txt)
