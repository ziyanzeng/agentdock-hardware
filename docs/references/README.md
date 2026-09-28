# Original inputs and reconciliation

[中文](../zh/references.md) · [Current architecture](../architecture.md) · [Decisions](../decisions.md)

- [Hardware Electrical Specification and Component Breakdown.docx](Hardware%20Electrical%20Specification%20and%20Component%20Breakdown.docx): original Architecture v4 proposal. Preserve it as supplied; it is not the current pin contract.
- [TS-24BYJ48A-25 drawing](290-028-1_ts-24byj48a-25-pxw.pdf): supplied motor reference. It does not establish the dimensions or gearing of the purchased ELEGOO 28BYJ-48 bundle.

R1 review supersedes the original example motor GPIO allocation, ambiguous USB mapping, generic SWD connector assumption, direct-3.3 V US5881 assumption and automatic reuse of HSE parts. Exact power/protection parts, module connector order and mechanical dimensions remain unresolved. The current authority is the native design, reviewed interface plan and BOM, with their explicitly stated limitations.

Manufacturer PDFs and library models are indexed in [components](../../components/INDEX.md). Keep primary manufacturer links, identified mirrors and package-level library provenance distinct.
