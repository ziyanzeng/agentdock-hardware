# 2026-09-29 — Visible-lead protection and complete two-option relayout

[中文](2026-09-29-leaded-protection-and-full-relayout.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-29**, America/Chicago (UTC−05:00). Date basis: 2714c3b was authored 10:08:18 and committed 10:08:45 Chicago. Procurement availability is a dated lookup, not a live stock claim today.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Authorized redesign / implemented layout / dated procurement research**.

## Objective and context

Make solder-paste assembly more inspectable and use the extra width coherently. Tom rejected simply extending the outline 10 mm beyond the old right-hand holes and requested the motor connectors at the new right edge, with MCU/USB recentered and functional groups preserved.

## Component decisions and consequences

TPS259470's small underside-terminal package was replaced with TPS259630DDAR SOIC-8 PowerPAD for visible perimeter leads. This is not pin-compatible, and the thermal pad remains hidden and must be soldered. Because the new eFuse does not retain the former active reverse-blocking function, LM74700QDBVTQ1 plus AO3404A were added before it. Exposed leads improve inspection; they do not eliminate thermal-pad/stencil review.

The Buck candidate changed from unavailable AP63203 to TPS62160DGKT in VSSOP-8 with 2.2 µH SRP4020TA inductor. This was an authorized functional redesign, not a drop-in footprint swap. The LDO branch retained LDL1117S33R SOT-223; its tab is 3.3 V output, not GND. Supplier links/lookup evidence were recorded, with later purchasing quantities checked separately.

## Layout implementation

**Table LAY-1 — coordinates in mm, KiCad board coordinate system:**

| Item | New placement basis |
|---|---|
| Outline | x=50–110, y=50–150 |
| Mounting holes | (55,55), (105,55), (55,145), (105,145) |
| MCU | approximately (80,80) |
| USB | physical center x=80; footprint origin (82.975,56.1), 180° |
| Motor headers | x=106.5; y=85,106,127 |

Moving the body center and footprint origin are not interchangeable. Central space was assigned to actual power blocks while motor resistor groups and supply decoupling relationships were retained. Both option studies were rebuilt on a clearly named modeling branch; the original frozen baseline was preserved.

## Verification, limits and next steps

Native routing/review artifacts accompany the commit, but no assembly inspection, temperature or supply-protection test was performed. Visible pads cannot prove correct current limit or reverse leakage. Continue an independent power-chain review and improve schematic readability so TA review can assess connections rather than chase labels.

## Sources

- [Placement and package changes](https://github.com/ziyanzeng/agentdock-hardware/blob/2714c3b997100e738c30b433bf15a47e2f38d423/proposals/power-options/relayout.md).
- [Dated supplier evidence](https://github.com/ziyanzeng/agentdock-hardware/blob/2714c3b997100e738c30b433bf15a47e2f38d423/proposals/power-options/procurement.md).
- [S15: user-decision excerpts](sources/conversation-decisions-excerpt.txt) — retrospectively captured; dates come from the other evidence.
