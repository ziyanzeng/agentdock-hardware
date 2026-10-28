# CAD continuation rules

- Work on the long-lived `cad/mechanical-design` branch. Track ordinary iterations with commits and revision-named files. Create another CAD branch only for a substantial design divergence; do not create one for each Rxx/Axx revision.
- Keep native Fusion archives, generators, derivatives, evidence and paired English/Chinese design notes under `cad/`.
- Save every maintained model revision both locally and to the existing private Fusion project `AgentDock`, under `CAD Review`. Record the local SHA-256, cloud file ID, cloud version and review URL in `registry/fusion-cloud-map.json`. A queued upload is not completion: require `isComplete` and record verification.
- Use `SYNC_POLICY.md` and its Chinese counterpart for the exact dual-save sequence. Check cloud versions before overwriting or continuing; preserve user edits from either side.
- Open only the designs needed now. Export/save, verify, then close each design. Do not accumulate documents during bulk synchronization.
- The user explicitly authorized normal pushes of the CAD work branch in this conversation, then renamed that same branch to `cad/mechanical-design`. Confirm the SSH destination before pushing. This does not authorize a force push, merge into main, unrelated changes, or public sharing of Fusion files.
- Preserve recovery and superseded files as history; they are not accepted manufacturing revisions. Digital checks and cloud/Git synchronization do not establish physical validation.

- Start each iteration by copying the current native to a separately named document; edit/replace parts in place. Never keep superseded assemblies as hidden geometry. Only explicitly registered current references may remain hidden. Use `revision_copy.py`; old append-and-hide builders are disabled. Preserve prior files externally in Git and private Fusion.
