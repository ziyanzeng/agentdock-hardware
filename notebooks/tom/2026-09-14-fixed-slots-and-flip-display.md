# 2026-09-14 — Separating stationary NFC cards from the flip display

[中文](2026-09-14-fixed-slots-and-flip-display.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-14**, America/Chicago (UTC−05:00). Date basis: S03 is explicitly dated September 14 and its local creation/update times agree. Earlier discussion referenced by the document has no separately recovered minutes.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Proposal / design decision / calculation assumptions**.

## Objective and background

Refine the proposal so a user can associate a physical card with a software project while reading its status from across a room. Earlier card-moving interaction ideas complicated the card-to-reader relationship and mechanical envelope.

## Alternatives and reasoning

The revised direction keeps each NFC card stationary in a dedicated slot and gives each slot its own flip indicator. This decouples reliable RF alignment from motion. The card stores a project/context reference, not complete conversation history or an access credential; the computer resolves and authorizes the referenced data.

**Figure SYS-1 — reconstructed separation of responsibilities:**

```mermaid
flowchart LR
  Card[Stationary NFC card] --> Reader[Reader for its slot]
  Reader --> MCU[MCU and host link]
  Host[Project state on host] --> MCU
  MCU --> Motor[Independent flip mechanism]
```

The research still considered ESP32-S3, ST25R3916B or PN532, and tag capacity/format. A roughly 400-byte metadata target inside a proposed 512-byte serial frame was a budget, not a demonstrated full protocol. Tag usable memory must include NDEF overhead. The early mechanical concept considered six pages and a two-second transition; later proposal work changed the display/timing basis.

## Work completed and validation

An assistant-prepared proposal revision/research note and associated Word proposal were produced. A 5 V / 3 A source, 2.4 A continuous planning envelope and motor allocation were preliminary sizing choices. No motor torque, reader coexistence, tag write/read-back or whole-system current was measured in this evidence.

## Decisions, questions and next steps

Retain stationary card locations and independent indicators. Resolve actual state count, loaded transition time, home sensing, backlash and flap release before treating a motor as adequate. Recover or explicitly mark missing early meeting evidence; do not turn research alternatives into purchased parts. The September 17–18 revisions provide the next dated decision points.

## Sources

- [S03](sources/2026-09-14-proposal-revision.md.txt) — dated proposal revision and alternatives.
- [S06](sources/2026-09-17-5v-proposal.txt) and [S07](sources/2026-09-18-proposal.txt) — later revisions, not evidence that those changes already existed on September 14.
