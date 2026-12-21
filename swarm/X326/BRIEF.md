# Lean proof lane X326 · cleanup: one join library

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X326/`.

**Task:** cleanup 1 of the [redundancy census](../../rounds/R25/lean_redundancy_census/README.md) ("Cleanups worth
doing", row 1, and §4 "This round's candidates"; the evidence is in its `copy_families.txt`, `text_overlap.txt` and
`dup_classes.txt`).
- This round rebuilt 34's zero-pairing join machinery (`ZeroJoin*`) for the general setting: M316's `JoinInputs*`,
  M317, M318, M326's `IsoTest*` (a generated port), X323's `IsoFixed*`, and M307/M310.
- State the shared lemmas once, in the general setting, and let both uses consume them. Remove the copies.
- The census was written by an agent and has not been refereed: check its claims as you go.

**Frozen statements you may use:** every row of the [register](../../lean-pressure/STATEMENTS.md). Change no
statement file and no frozen Defs: proofs only. The proofs of 34 and of the B4 companions may change.

**Decisions already taken** (the user, 21 Dec):
- The goal is readability and maintenance, a goal in its own right. Build time and peak memory must not get worse:
  measure the modules you touch, before and after.
- Leave alone:
  - the files of 23, 25, 26 and 29 (X313's shorter ending retires them);
  - the new files of the lanes on that ending (X325, M329, M330);
  - deleting unreached declarations outside your families. That is lane X327's task, and it leaves your families
    to you.
- No local clean build: build only your own targets from the cache. 41, 43, 44 and `QS.Proofs.Rigidity` build only
  on the cluster, since the local cache lacks 25's clock modules. The orchestrator runs the integrated `check.sh`
  on the cluster before merging.

**Small proofs:** as the refactor needs.

**Setup:** cores 0-1, memory 4 GB, worktree `~/Code/mhd_wt/X326`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
