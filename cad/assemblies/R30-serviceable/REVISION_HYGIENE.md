# Revision hygiene — current-only model files

[中文](REVISION_HYGIENE.zh-CN.md)

The owner reported that successive designs contained all prior iterations and Fusion was slowing down. Earlier generators exported distinct revision files but also retained superseded components by hiding them inside each successor. Those are separate problems: separate filenames did not prevent embedded geometry from accumulating. The workflow is corrected here.

## Current verification — A38

The current file is [AgentDock_R30_A38_FFCAccess.f3d](native/AgentDock_R30_A38_FFCAccess.f3d), 18,260,051 bytes. Fresh native reopen checks on 2026-10-27 verified both the local archive and private Fusion v1: 480 top-level / 1,447 total occurrences, 2,751 visible bodies, **zero hidden occurrences and zero hidden bodies**. Visible geometry summaries match; the archive SHA-256 is unchanged. The 64-body routing reference kept during A35 cleanup was subsequently removed in A38 after the ribbon study rejected it. The current hidden-reference allowlist is empty.

Cloud reopen verification now checks the local hash and the current-only geometry policy on both copies, as well as visible geometry summaries. The current model was not edited or re-exported for this check. All verification documents were closed; Fusion returned to Home with zero open designs. See `../../registry/cloud-reopen-qa.json`.

Use the current file above for review. Earlier revision files intentionally preserve their historical state; they are not the starting point for further iteration. Component names may still carry the revision where a currently used part originated. The measured file-size reduction is not a measured frame-rate improvement.

## A35 preservation and cleanup

The modified open `AgentDock_R30_A15_FrontMic` review was exported, ZIP-checked and hashed before closure; its separate native is `../../archive/review-session-2026-10-27/before-cleanup-015838.f3d`. The archived user review is not silently merged into A35. A34 and every earlier original remain unchanged. Only a newly imported A34 copy was cleaned and exported as A35.

| Measure | A34 | A35 |
|---|---:|---:|
| Native bytes | 36,255,760 | 19,058,294 |
| Top-level occurrences | 723 | 499 |
| All nested occurrences | 2,337 | 1,466 |
| Component definitions | 2,224 | 1,467 |
| Visible body summaries | 2,796 | 2,796 |
| Hidden top-level occurrences | 215 | 1 |

457 explicit occurrence deletions include obsolete nested parts and ten empty construction containers; this is not the count of distinct design revisions. Deleting a parent also removes its subtree. File size is down 47.4%. Current fitted electronics and their package detail remain. At A35, the only intentionally hidden occurrence was `AD-R30A15_FFC_CORRIDOR_REFERENCE`, the then-current microphone cable-space reservation with 64 bodies. It is not an obsolete design or printable cable. Existing part names containing older revision labels identify the origin of still-used parts; they do not mean an old complete assembly remains.

Visible body path/name, bounds, volume, solid status and lump count compare equal before/after, and after native reopen. The hidden routing reserve also compares equal. This check does not establish exact topology, physical fit or frame-rate improvement. The recorded single import times are diagnostic observations, not a controlled performance benchmark. A34 mechanical checks remain applicable to the unchanged geometry; no new mechanical acceptance is claimed.

## Required future editing method

1. Read `registry/current-design.json`, verify its local hash and recorded Fusion cloud version. Preserve any newer cloud/user edits separately before reconciling.
2. Import a separate copy of that current archive and rename the document for the next revision before editing. Never start from an old generator's hard-coded parent.
3. Edit the existing part/component at its original location. A replacement removes the superseded body from the copy; it does not hide an old assembly or add a second full revision. Add components only for actual new parts; remove retired ones.
4. Export the new revision to a new native filename, compare the intended changes, reopen and verify it, then sync it to private Fusion. Keep history in separate native files, Git commits and the design notes. Keep one normal CAD branch.
5. Save and close the working document. Do not leave history files or batch operations open.

`revision_copy.py` provides `begin_revision`, `replace_body_in_place`, `check_current_only` and `finish_revision`. The current hidden-reference allowlist is explicit in the registry; hidden geometry outside it is rejected. The canonical entrypoint blocks the old append-and-hide assembly builders. Their source remains as historical evidence. A disposable independent-copy check exercises rename, same-component replacement and rejection of an unexpected hidden part; it is closed without publishing a new design revision. Direct B-Rep editing remains the actual model type, not a claimed parametric timeline.

Evidence: `evidence/A35/cleanup-result.json`, `geometry-check.json`, `removed-occurrences.json`, `saved-session.json`, `workflow-check.json`, and the current cloud map/reopen registry. User review and clean current file receive separate cloud records. All physical and R30 print-release gates remain open.

Historical A35 storage verification: A35 and the preserved A15 review both completed private Fusion processing; the index then had 103 native files. A35 cloud v1 was reopened and matches all 2,796 local visible body summaries. The copy/rename/in-place replacement and hidden-history rejection check passed; no test revision was saved. All working documents are closed.
