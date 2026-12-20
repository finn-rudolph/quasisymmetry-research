# Lean proof lane M284 · the bridge B2 InnerVariation

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.InnerVariation` (B2), `QS/Statements/InnerVariation.lean`, careful:
  [statements/InnerVariation.md](../../lean-pressure/statements/InnerVariation.md),
  [df0ad718](../../knowledge/graph/df0ad718.md), [X186 proof](../X186/proof.md) §1, and plan §§1, 5 (P2; the shorter
  axis argument at the end of §1 is the planner's own and unrefereed).
- You may use every frozen statement through its `X.proof`, proved or still `sorry`; the `AxialStrength*` proofs
  are candidates for reuse.

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Bridge modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- How each bridge is meant to be used: [X316 result](../X316/result.md), "Readings and use by the proof lanes", and
  [its review](../X316/REVIEW.md), "Graph and other lanes".
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Locally, `lake build --no-build` lists 52 stale heavy targets (X316 result, Checks), so
  build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- Proof lanes running beside you on the other bridges: M282 (45 and B5), M283 (B1), M284 (B2), M285 (B3).
  The orchestrator writes to your `INBOX.md` when a neighbour's result matters to you.

**Small proofs:** none.

**Setup:** cores 0-1 (shared with M279), memory 4 GB, worktree `~/Code/mhd_wt/M284`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
