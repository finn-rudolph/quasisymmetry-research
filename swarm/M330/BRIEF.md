# Lean proof lane M330 · the harvest of M279's arithmetic for X313's ending

**Rules:** `rules/lean/PROOF_LANE.md`, with the paths of `lean-pressure/README.md`: write in `lean-pressure/` and
`swarm/M330/`.

**Task.** Bring into `swarm` the modules of the ended lane M279 that do not depend on the route chosen for 19π:
- the evaluators;
- the four certificates;
- the conversions;
- the pole step;
- the chains (full speed, half speed and the 4/3 conic);
- the Lib helpers they use;
- their generators in `gen/` and their register and `CALCULATIONS.md` entries.

Route (a)'s bridge (`ProjectedBridge*`, `ProjectedBridgeInputs`) stays on branch `M279`. The user set route (a) aside
as an interim port; it remains the fallback for 19π's proof.
- **Sources:**
  - a copy of branch `M279`'s 27 new files and of its `result.md`, `result_1.md` and `REVIEW.md` (verdicts, the
    b₀₃ = 0 point) in [m279/](m279/), with their paths;
  - the [plan](../../rounds/R25/X313_ending/plan.md), §4 ("What M279 provides") and §5;
  - X313's [certificates](../X313/certificates.md) and [REVIEW](../X313/REVIEW.md).
- **Frozen statements you may use:** all rows of the [register](../../lean-pressure/STATEMENTS.md). This lane proves
  no new statement. It moves checked arithmetic and its lemmas into `swarm`, so that the proof writers of 26C, 23F,
  23H and 19π can import them.

**Decisions already taken** (the user, 21 Dec):
- X313's shorter ending is formalized; this harvest is part of it.
- Calculations go in `QS/Data/`, applications in `QS/Proofs/`. Every retained calculation needs a generator,
  commands, hashes and its `CALCULATIONS.md` entry.
- `CompatibleOn` (b₀₃ = 0) holds in 23F, 23H and 19π.
- The statement lane X325 is writing the new statements (D1, D2 and 26C first). Name and place the harvested modules
  so that they fit X325's definitions. The orchestrator writes X325's drafts and frozen statements to your
  `INBOX.md` as they come. Where a module would need a definition X325 has not frozen yet, keep the module's own and
  say so in `result.md`.
- No local clean build: build only your own targets from the cache. M279 measured its chains locally at 38 s, 64 s
  and about 8 s, with 2–2.3 GB.

**Small proofs:** as the harvested modules need.

**Setup:** cores 10-11, memory 4 GB, worktree `~/Code/mhd_wt/M330`, time limit 3 h from the start in
`rounds/R25/LANES.md`.
