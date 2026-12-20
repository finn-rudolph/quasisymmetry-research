# Lean proof lane M282 · the assembly of QS.Rigidity (45) and the bridge B5 QuasisymmetricMarking

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.Rigidity` (45), `QS/Statements/Rigidity.lean`, careful:
  [statements/Rigidity.md](../../lean-pressure/statements/Rigidity.md),
  [X186 proof](../X186/proof.md) §1 and [result](../X186/result.md), [M274 REVIEW](../M274/REVIEW.md) (the pressure
  step), plan §1 (the assembly, B6 and the union) and §5 (P0 and final).
- `QS.QuasisymmetricMarking` (B5), `QS/Statements/QuasisymmetricMarking.lean`, careful:
  [statements/QuasisymmetricMarking.md](../../lean-pressure/statements/QuasisymmetricMarking.md), M274 REVIEW "5 and 8",
  and the proof of 42 [PreferredHelicity](../../lean-pressure/statements/PreferredHelicity.md).
- You may use every frozen statement through its `X.proof`, proved or still `sorry`: in particular 41
  `QS.AngularRigidity` and B1–B4.
- Patterns: `QS/Proofs/PressureRigidity.lean` (`PressureRigidity_of`), `ProfileForceFree*` (`of_rotation`),
  X316's [fit.lean](../X316/fit.lean).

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
- Keep the assembly lemma free of 41's proof. The final module `QS/Proofs/Rigidity.lean` imports 41's proof: write it,
  but build it on the cluster only, from the verified cache `run-33707756-0`. Write that request per `rules/LANE.md`.

**Small proofs:** none.

**Setup:** cores 12-13 (shared with M283), memory 4 GB, worktree `~/Code/mhd_wt/M282`, time limit 4 h from the start in
`rounds/R25/LANES.md`; a pause for the cluster does not count.
