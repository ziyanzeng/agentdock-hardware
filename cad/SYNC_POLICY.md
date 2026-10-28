# CAD version control and Fusion review storage

[中文](SYNC_POLICY.zh-CN.md) · [Cloud review index](CLOUD_INDEX.md)

The long-lived branch is `cad/mechanical-design`. Normal Rxx/Axx iterations are commits on this branch; revision labels remain in model filenames and design history. A new branch is reserved for a substantial design divergence. The former local name `cad/r29-integrable-prototypes` was renamed; the interrupted push did not create that remote branch. The first successful push of the new name contained commit `926cc69` and its ancestry, including 575 Git LFS objects. This is not a merge into main.

Git records native archives, generators, exports, assumptions, check evidence and change reasons. The existing private Fusion project **AgentDock → CAD Review** supplies native model access for review. Cloud storage does not replace Git, and a local commit without a successful push does not provide remote synchronization.

## Required sequence for every maintained revision

1. Check the branch, working tree and the last recorded Fusion cloud version. Preserve unrelated work. If someone edited the cloud document after the recorded version, open it, export its native archive into a new revision and reconcile explicitly before generating a successor.
2. Duplicate the current registry-selected native into a separately named working document. Edit or replace parts in place; remove superseded geometry from the copy. Never accumulate hidden prior assemblies. Only registered current references may be hidden. Use `revision_copy.py`; legacy append-and-hide assembly builders are disabled. Work in only the necessary document. Export a revision-named `.f3d` or `.f3z` into `cad/assemblies/…/native/` or `cad/prototypes/…/native/`. Keep prior revisions. Record input versions, changes and validation limits in paired English/Chinese notes.
3. Add its relative path, SHA-256 and destination folder to `registry/cloud-sync-plan.json`. Run `r29_cloud_sync` through the canonical Fusion entrypoint. Existing entries with matching content and cloud version are reused; changed local content under the same name or a changed cloud version requires reconciliation, not an automatic overwrite.
4. Wait for Fusion cloud processing to complete. Record the cloud file ID, version ID/number, private review URL and source hash in `registry/fusion-cloud-map.json`. For the primary review candidate, reopen from cloud and compare native geometry summaries with the local archive. Verify the usable model, not only an upload request. Save/export any edits, then close the document.
5. Update the cloud index and design history. Regenerate the CAD catalog, check it, review staged changes, and commit only the intended CAD/documentation work. Push normally to the confirmed SSH remote `git@github.com:ziyanzeng/agentdock-hardware.git`, branch `cad/mechanical-design`, under the user's standing authorization for normal CAD pushes in this conversation. Never force push or merge into main as part of this routine.
6. Verify remote HEAD equals the intended commit. Report any incomplete cloud processing or Git push separately; do not call a one-sided save synchronized.

## Folder and evidence conventions

- `01_Current_Assembly`: whole-device review candidates. The selected design is recorded in `registry/current-design.json`; existing older cloud candidates are preserved. A candidate is not a manufacturing release.
- `02_R29_Prototypes`: N3 card-slot and B3 selector assemblies, internal views, print layouts and spring alternatives.
- `90_History`: prior named R01–R28 designs, rejected variants, and prior R30 candidates. Existing root-level cloud designs remain intact.
- Recovery/cache/session duplicates remain in Git's preservation registries. They are excluded from routine cloud review navigation; the initial synchronization plan covers 71 named native archives, not all recovery snapshots.

`r29_cloud_probe` inventories the existing project; `r29_cloud_sync` performs sequential native uploads without keeping designs open; `r29_cloud_verify` checks the historical A04/N3/B3 files; `r29_cloud_verify_current` selects the whole assembly from the current registry. These are explicit operations, not a background synchronization service. `DataFolder.uploadFile` imports the native archive into Fusion cloud storage; the map records the exact input hash. A cloud re-export can have different container bytes, so reopened geometry checks compare visible body names, bounds, volume and solid/lump summaries, not byte identity or full topology.

Cloud links retain project access control. This workflow does not enable anonymous/public sharing. Review and printed-fit acceptance remain separate.
