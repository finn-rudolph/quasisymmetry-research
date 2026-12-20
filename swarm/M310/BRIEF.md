# Lean proof lane M310 · B4.5 the flat frontier

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.FlatFrontier` (B4.5), `QS/Statements/FlatFrontier.lean`, careful:
  [statements/FlatFrontier.md](../../lean-pressure/statements/FlatFrontier.md).
- Proof: [M280 proofs/B4.5.md](../M280/proofs/B4.5.md) with [B4.5_E1b.md](../M280/proofs/B4.5_E1b.md),
  [B4.5_E2b.md](../M280/proofs/B4.5_E2b.md), [B4.5_O4.md](../M280/proofs/B4.5_O4.md) and
  [B4.5_expansions.md](../M280/proofs/B4.5_expansions.md); the verdicts per part in [M280 REVIEW](../M280/REVIEW.md)
  (E1a, E1c, G, S.7, E2a and Σ are accepted in outline: say where a step needs more than the text gives).
- The rows R.1–R.6 and Lemma G: [M288 rows_identities.md](../M288/rows_identities.md) §§1–5 and the layer-A Lean file
  [M288 lean/FlatRows.lean](../M288/lean/FlatRows.lean) (compiles; see [M288 REVIEW](../M288/REVIEW.md), "What the
  proof writer for B4.5 should work from", for what remains and the recommended route). Calculations go in `QS/Data/`.
- Use J1, J2 and C through `QS.IsodynamicJoinGeometry.proof`, `QS.IsodynamicJoinShear.proof` and
  `QS.FlatFrontierEstimates.proof` (M305, M306 and M307 are proving them now).

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- The B4 split and its verdicts: [M280 result](../M280/result.md) and [its review](../M280/REVIEW.md). The statements
  as frozen: [X317 result](../X317/result.md) and [its careful review](../X317/REVIEW.md).
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Proof lanes running beside you on B4: M303 (B4.1a–d), M304 (B4.2, B4.3), M305 (J1), M306 (J2), M307 (C),
  M308 (B4.4a and the open witnesses), M310 (B4.5). M304 has proved B4.2 and B4.3 and assembled B4 (merged). M282 has proved 45 from 41 and B1–B5 (branch M282, merge pending its cluster
  build). The orchestrator writes to your `INBOX.md` when a neighbour's result matters to you.

**Small proofs:** none (M308 takes the witness).

**Setup:** cores 12-13 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M310`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
