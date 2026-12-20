# Lean proof lane M305 · J1 isodynamic join geometry

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.IsodynamicJoinGeometry` (J1), `QS/Statements/IsodynamicJoinGeometry.lean`, careful:
  [statements/IsodynamicJoinGeometry.md](../../lean-pressure/statements/IsodynamicJoinGeometry.md).
- Proof: [M280 proofs/B4.5_J1.md](../M280/proofs/B4.5_J1.md) and its review.

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- The B4 split and its verdicts: [M280 result](../M280/result.md) and [its review](../M280/REVIEW.md). The statements
  as frozen: [X317 result](../X317/result.md) and [its careful review](../X317/REVIEW.md).
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Proof lanes running beside you on B4: M303 (B4.1a–d), M304 (B4.2, B4.3), M305 (J1), M306 (J2), M307 (C),
  M308 (B4.4a and the open witnesses). M282 has proved 45 from 41 and B1–B5 (branch M282, merge pending its cluster
  build). The orchestrator writes to your `INBOX.md` when a neighbour's result matters to you.

**Small proofs:** none (M308 takes the witness).

**Setup:** cores 4-5 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M305`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
