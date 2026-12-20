# Lean proof lane M317 · B4.4c and Proposition A

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.IsodynamicNonzeroPairingJoin` (B4.4c), careful:
  [statements/IsodynamicNonzeroPairingJoin.md](../../lean-pressure/statements/IsodynamicNonzeroPairingJoin.md).
  Proof: [M287 proof.md](../M287/proof.md) §§1–2 and the Lean sketch
  [M287 review/layer0_orders.lean.txt](../M287/review/layer0_orders.lean.txt); [M287 REVIEW](../M287/REVIEW.md)
  (Prop A ACCEPTED; B4.4c carries the orbit at t₀ through `IsFamilyTranslation`).
- `QS.IsodynamicJoinTests` (Proposition A in 34's form), careful:
  [statements/IsodynamicJoinTests.md](../../lean-pressure/statements/IsodynamicJoinTests.md). Proof: M287 §§1.1–2,
  M181 §3, 34's `Tests` (`QS/Proofs/ZeroJoinHighLink.lean`).
- Use A4 and Proposition B through `QS.IsodynamicJoinInputs.proof` and `QS.IsodynamicJoinFixedModes.proof` (M316,
  M318).

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- The B4 split and its verdicts: [M280 result](../M280/result.md) and [its review](../M280/REVIEW.md). The statements
  as frozen: [X317 result](../X317/result.md) and [its careful review](../X317/REVIEW.md); [X318 result](../X318/result.md)
  and [its careful review](../X318/REVIEW.md).
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Merged: B1–B3, B4.1a–d (M303), B4.2, B4.3 and the B4 assembly (M304), B4.4a (M308), J1 (M305). Running: M306
  (J2), M307 (C), M310 (B4.5), and M316–M318 on X318's six statements: M316 (FiniteOrderFrontier_of, Inputs), M317
  (B4.4c, Tests), M318 (B4.4b, FixedModes). The witness collars (`circularVacuum`, `circularVacuumCollar`,
  `unitStrengthCollar`) wait for a Cauchy–Kovalevskaya lemma in `QS/Lib/` (X320): leave them alone. The orchestrator
  writes to your `INBOX.md` when a neighbour's result matters to you.
**Small proofs:** none (the witnesses wait for the Cauchy–Kovalevskaya lemma).

**Setup:** cores 10-11 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M317`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
