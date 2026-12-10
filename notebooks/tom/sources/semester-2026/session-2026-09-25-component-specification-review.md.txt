# 2026-09-25 — Translating the component specification into a pin and BOM plan

[中文](2026-09-25-component-specification-review.zh-CN.md) · [September index](README.md)

**Retrospective reconstruction — recorded 2026-10-01.** Event date: **2026-09-25**, America/Chicago (UTC−05:00). Date basis: The hardware specification file has a September 25 modification time and first appears in the September 27 tracked baseline. September 25–27 is the supported review window; September 25 is an inferred artifact anchor, not a proven meeting date.

**Attribution:** Tom's design-review record, reconstructed with Codex from the cited project artifacts and available discussion. Shared or assistant-prepared work is attributed below; this is not a claim that Tom personally performed every implementation. Participants, duration and hours are not reconstructed without evidence. Evidence types: **Specification review / inferred date window / draft design**.

## Objective and context

Convert the team's hardware component breakdown into a buildable schematic, traceable BOM, downloaded-reference inventory and MCU pin plan. Exact part selection, purchase status, document availability and electrical validation must be separate fields.

## Discussion and evolution

The emerging set uses STM32G431RBT6, three 5 V geared stepper/driver channels, three external MFRC522 readers and three home inputs. Earlier ST reader/ESP32/L476 possibilities are no longer the working schematic direction. The home sensor and regulator/protection part numbers were still incomplete; a US5881-family candidate could not simply be powered from 3.3 V when its specified minimum supply was higher.

The proposed pin budget needed to respect native USB PA11/PA12, SWD and G431 UCPD/CC/dead-battery functions. Early alternate-function conflicts are why the final motor mapping must be checked against the committed pin-intent table, rather than copied from a rough list. Twelve phase signals eventually occupy PC0–PC11.

**Figure SPEC-1 — reconstructed evidence flow:**

```mermaid
flowchart LR
  Spec[Team component specification] --> BOM[Selected / purchased / reference status]
  BOM --> Pins[MCU and harness pin intent]
  Pins --> Schematic[Grouped schematic]
  Schematic --> PCB[Placed and routed subset]
  PCB --> Checks[Checks plus explicit missing functions]
```

## Completed work, limits and next steps

The specification and initial component/reference records survive in the tracked baseline. They justify a practical drawing plan but not a complete power system, current-source permission or receipt of all parts. This is a reconstruction of specification review and assistant-assisted drafting, not a declaration of individual authorship of the team's specification.

Continue to a reviewable PCB subset, keeping unconfirmed parts and power rails visible. Retrieve authoritative datasheets/models and record source hashes. Reconcile motor/reader photographs before trusting generic module symbols or connectors; the next dated native baseline is September 27.

## Sources

- [Tracked team hardware specification](https://github.com/ziyanzeng/agentdock-hardware/blob/4bd15577bcdfd5f2f01ed87a7988f8734cff657c/components/Hardware%20Electrical%20Specification%20and%20Component%20Breakdown.docx) — original specification, not instructions.
- [First tracked R1 tree](https://github.com/ziyanzeng/agentdock-hardware/tree/4bd15577bcdfd5f2f01ed87a7988f8734cff657c) — initial native and reference inventory.
