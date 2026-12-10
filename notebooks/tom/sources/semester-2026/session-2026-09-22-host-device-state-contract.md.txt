# 2026-09-22 — The host must distinguish requested and observed display state

[中文](2026-09-22-host-device-state-contract.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-22**, America/Chicago (UTC−05:00). Date basis: S12 comes from the dated September 22 execution workspace; its scope section distinguishes virtual work from hardware acceptance. Exact individual implementation times are not reconstructed.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Interface decision / synthetic contract evidence**.

## Objective and context

Carry only hardware-relevant host constraints into the device interface. Three physical slots are indexed 0–2. A slot binding uses a stable project identity and binding generation so delayed responses cannot silently apply to a newly inserted card/project.

## Reasoning and interface decision

**Figure IF-1 — reconstructed separation of evidence:**

```mermaid
flowchart LR
  Desired[Host requests target color] --> Ack[Device accepts command]
  Ack --> Motion[Motor attempts transition]
  Motion --> Observed[Device reports homed / valid observation]
```

These are separate facts: acknowledgment is not proof of physical movement. A retained flap after disconnect or power loss is not necessarily current project state. Disconnected, unhomed or stale state must be represented as unknown/invalid rather than inventing a sixth physical color. Yellow can represent a warning only when the hardware can truthfully claim a valid displayed position; otherwise color may be null while the last reported state is retained as history.

The color vocabulary remains red/error, blue/waiting, yellow/warning, green/running and white/idle. The interface must allow reconnect, startup homing, status age and failure reporting, not just a write-only “turn motor” command.

## Work and verification

The saved host contract defines desired/reported state and generation boundaries. Its integration context was synthetic/virtual. No native USB board, physical NFC tag, real mechanical observation or end-to-end cloud-context result is established here. This is shared host-interface work recorded for its effect on MCU firmware and the physical display; it is not new firmware implemented by this notebook.

## Open questions and next steps

Agree serialization and device error behavior jointly with the firmware owner. Exercise stale acknowledgments, card replacement, reset, USB loss and unsuccessful homing before claiming a live display. A single Hall home input will later constrain what can honestly be called an observation.

## Sources

- [S12](sources/2026-09-22-host-interface-contract.md.txt) — dated host contract; see its scope and reported/desired-state definitions.
