# AgentDock CAD

[中文](README.zh-CN.md)

This is the canonical Git-managed directory for native Fusion designs and subsequent mechanical prototypes. The hardware checkout's branch is `cad/mechanical-design`; the digital voice circuit remains based on `hw/v0.2.0-voice@03ce694` plus the recorded local mechanical work. This CAD branch does not merge or release electrical changes.

| Purpose | Path |
|---|---|
| Design details / current constraints | [Design map](DESIGN_MAP.md) |
| Revision reasons / rejected directions | [Design history](DESIGN_HISTORY.md) |
| Current conditional print package | [S01](prototypes/R29-integrable/slicing/S01-P1S-PLA-04/README.md) |
| Current whole-device review | [R30 A37 native archive](assemblies/R30-serviceable/native/AgentDock_R30_A37_JoinedGuideCorners.f3d) |
| Current isolated prototype work | [R29](prototypes/R29-integrable/) |
| Imported native file provenance | [Legacy registry](registry/legacy-native-files.json) |
| Open Fusion document inventory | [Session inventory](registry/fusion-open-documents.json) |
| Canonical Fusion script | [AgentDockCAD](tools/AgentDockCAD/AgentDockCAD.py) |
| Detector manufacturer drawing | [NKK FB](references/NKK_FB.pdf) |

[Download print ZIP / 下载试印包](deliverables/AgentDock_R29_S01_P1S_PLA_04.zip)

R30 A37 is the current whole-device review candidate; R26 remains a preserved historical input. R28 is retained as a historical experiment; its oversized button fixtures are not an installation candidate. R29 native files and print derivatives are experimental until their explicit checks and physical trials pass. A filename/revision alone is not an approval.

Native archives are preserved as `.f3d`/`.f3z`, byte-for-byte with source paths and SHA-256. The [live-session index](archive/live-session-2026-10-26/index.html) preserves all 153 documents that were open at cleanup, each exported separately before closing. Five later work documents were also preserved and closed, making 158 live-session exports in the index. No geometric deduplication was applied. The [disk-recovery registry](archive/2026-10-26-fusion-recovery/registry.json) additionally preserves 210 automatic-recovery files and 36 cloud-cache native files. These are history/recovery snapshots, not accepted revisions. Current R26 and R28 STEP exports are additionally stored as lossless `.step.gz`; decompress before importing. Earlier STEP outputs are reproducible from the corresponding native archive and are not all duplicated here. Manufacturer/reference geometry remains subject to its original provenance and license; do not represent nominal or public reference shapes as purchased-lot measurements.

For a new revision, create `prototypes/Rxx-name/` or `assemblies/Rxx-name/` with `native/`, `stl/`, `plates/`, `images/`, `evidence/`, and a bilingual README. Save the Fusion design locally into `native/`, preserve the prior revision, and export each physical print part separately. Record units, material assumptions, assembly instructions, actual purchase parts, constraints, checks and remaining physical tests. Keep electrical reference bodies out of print plates. Do not store G-code as a generic interchangeable output.

Run `python3 cad/tools/catalog.py --write` after a deliberate update, then `python3 cad/tools/catalog.py --check`. Stage only the intended CAD revision and documentation; review `git diff --cached --stat`, then commit locally. Explicit authorization and an SSH remote check are required before any push. Native CAD is binary: resolve conflicting edits by opening the competing designs in Fusion and making an explicit mechanical decision, not by a text merge.

The new entrypoint is `tools/AgentDockCAD/AgentDockCAD.py`. Register its containing directory in Fusion's Scripts and Add-ins dialog. `cad/operation.txt` selects a documented operation; scripts execute inside Fusion and create new designs. Existing AgentDockR01 registration currently bridges `r29_*` commands to this canonical file. The helper copies in `lib/` retain the original geometry routines; their historical entrypoints are not the current workflow. Direct B-Rep files are editable native solids, not a fully constrained parametric feature timeline.

## Session and binary-file policy

Open only the design needed for the current operation. Save a native archive into this directory, verify it, then close the document; reopen it later when needed. The R29 generator closes its own print-layout and read-only check documents immediately. Full session salvage is `r29_save_close`: it exports each complete design before closure and leaves failed/linked exports open for review.

Native/STEP/mesh archives use repository-local Git LFS (synchronized to the authorized remote CAD branch). After cloning, install Git LFS and run `git lfs pull` to obtain binary objects; Git pointer text is not a usable CAD file. Check `git lfs fsck` before handoff. The manifest hashes actual working files, not LFS pointer blobs. Explicit authorization is still required before a push.

Current assembly iteration: [R30 A37](assemblies/R30-serviceable/README.md) uses short pinless dovetail seams, aligned rear side supports, simpler flip frames and a base-front-wall microphone mount. This is an incomplete engineering candidate; its mounting audit remains open. R29/S01 remains the conditional isolated print handoff.

Dual-save workflow: [Git + Fusion policy](SYNC_POLICY.md) · [Cloud review index](CLOUD_INDEX.md). Use the same long-lived CAD branch for ordinary iterations.

Separate new [P02 flip-base joint coupon](prototypes/P02-flip-mount/README.md) and [conditional print package](deliverables/AgentDock_P02_A37_P1S_PLA_04.zip). P02 does not replace N3/B3; see [printability evidence](assemblies/R30-serviceable/PRINTABILITY.md) for the frame orientation study and A37 guide-corner repair.
