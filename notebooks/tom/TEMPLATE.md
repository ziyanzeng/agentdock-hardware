# Hardware session record template

[中文](TEMPLATE.zh-CN.md) · [Notebook rules](../README.md)

Copy to `YYYY-MM-DD-topic.md` and create its `.zh-CN.md` companion. Do not leave template prompts in a completed entry. Add the pair to the month index and `docs/translations.json`.

- Event date / timezone: record date and the basis for it; use a date range if needed.
- Recorded on: actual date; label delayed entries **Retrospective reconstruction**.
- Author and contributions: who decided, implemented, reviewed or measured; attribute assistants and shared documents. Unknown attendance or hours remain unspecified.
- Evidence classification: proposal / decision / implementation / calculation / software check / physical measurement.

## Objective and context

State the problem, starting revision, constraints and intended outcome.

## Discussion, alternatives and reasoning

Record alternatives and why one was selected or rejected. Number meaningful equations and diagrams; state input units, tolerances, assumptions and source applicability. A reconstructed figure must be labeled as such.

## Work completed

Describe actual changes, references and commit IDs. Separate planned work from work done.

## Verification and limitations

For a test, record board and firmware versions, wiring, instruments/settings, procedure, measured values, raw evidence and acceptance criteria. For simulation or CAD checks, identify tool/version and input/report hashes. If no physical test was done, say so.

## Decisions and open questions

State outcomes and rationale, pending decisions, named owner only if agreed, and dependencies. Link a later superseding entry rather than overwriting the original conclusion.

## Next steps

List the specific next experiment, review or implementation and evidence needed to close it.

## Sources

Use fixed commit links for tracked history. For external project evidence, record original path, source/capture times, hash and a portable copy or bounded excerpt. Link raw measurements. Do not infer an event from file time alone.

## Corrections

Append dated corrections with reasons and affected claims. Preserve what was originally believed; do not silently rewrite a result or backdate a commit.
