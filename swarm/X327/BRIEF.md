# Lean proof lane X327 · cleanup: delete the dead text

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/X327/`.

**Task:** cleanup 3 of the [redundancy census](../../rounds/R25/lean_redundancy_census/README.md) ("Cleanups worth
doing", row 3, and §1 "Unused declarations"; the evidence is in its `unused_decls.txt` and `summary.txt`). Remove:
- the 10 dead modules, unwiring the imports that still name them;
- the 409 unreached declarations that no live code names (`mentioned` = `no`).

Leave the 367 named on a `simp`, `dsimp` or `unfold` line unless a build shows them unneeded. Leave the 159 named
elsewhere, and the structure projections and constructors.
- The census measured use from the six top roots only. Everything that any statement's proof, any witness or
  `QS/Tests/` uses must stay, because `check.sh` builds and checks all of them. The census counts 25 such
  declarations.
- The census was written by an agent and has not been refereed: check its claims as you go.

**Frozen statements you may use:** every row of the [register](../../lean-pressure/STATEMENTS.md). Change no
statement file and no frozen Defs: proofs only.

**Decisions already taken** (the user, 21 Dec):
- The goal is readability and maintenance, a goal in its own right.
- Leave alone:
  - the files of 23, 25, 26 and 29 (X313's shorter ending retires them);
  - the new files of the lanes on that ending (X325, M329, M330);
  - the join families (34's `ZeroJoin*` and this round's `JoinInputs*`, `IsodynamicJoin*`, `IsodynamicZeroJoin*`,
    `IsoTest*`, `IsoFixed*`). Lane X326 is merging them.
- In generated files of `QS/Data/`, change the generator, not the file, and update hashes and `CALCULATIONS.md`.
- No local clean build: build only your own targets from the cache. 41, 43, 44 and `QS.Proofs.Rigidity` build only
  on the cluster, since the local cache lacks 25's clock modules. The orchestrator runs the integrated `check.sh`
  on the cluster before merging.

**Small proofs:** none.

**Setup:** cores 2-3, memory 4 GB, worktree `~/Code/mhd_wt/X327`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
