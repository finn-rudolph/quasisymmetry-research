# Lean proof lane M319 · the B4.5 product chart

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.FlatFrontierCollar.exists_productChart` (`QS/Proofs/FlatFrontierCollar.lean`, a named `sorry` lemma of M310):
  B4.5 §1 "Product chart", §4 choice 1. What is open is listed in M310's result: the meridian of the join by
  arclength, the flow of ∇ψ̄/|∇ψ̄|² uniformly near the join, the chart identities, injectivity modulo (L, 2π) and an
  invertible differential. The ODE part is in `QS/Lib/SmoothFlow*` (M198, M285).
- The B4.5 proof: [M280 proofs/B4.5.md](../M280/proofs/B4.5.md) with [B4.5_E1b.md](../M280/proofs/B4.5_E1b.md),
  [B4.5_E2b.md](../M280/proofs/B4.5_E2b.md), [B4.5_O4.md](../M280/proofs/B4.5_O4.md),
  [B4.5_expansions.md](../M280/proofs/B4.5_expansions.md); verdicts in [M280 REVIEW](../M280/REVIEW.md) (E1a, E1c,
  G, S.7, E2a and Σ accepted in outline: say where a step needs more than the text gives); the rows in
  [M288 rows_identities.md](../M288/rows_identities.md) and [its review](../M288/REVIEW.md).
- M310's Lean ([result](../M310/result.md)): `QS/Proofs/FlatFrontier*.lean`, merged. Its R files (layers A and K, the
  E1b slow factor) are proved and wait to be used.
- Use J1, J2 and C through their `.proof`. J1 and C are proved; J2 (M306) is running.

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- The B4 split and its verdicts: [M280 result](../M280/result.md) and [its review](../M280/REVIEW.md). The statements
  as frozen: [X317 result](../X317/result.md) and [its careful review](../X317/REVIEW.md); [X318 result](../X318/result.md)
  and [its careful review](../X318/REVIEW.md).
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Merged: B1–B3, B4.1a–d, B4.2, B4.3 and the B4 assembly, B4.4a, the B4.4 assembly and A4 (M316), J1 (M305), C (M307),
  and B4.5 up to three named lemmas (M310). Running: M306 (J2), M317 (B4.4c, Proposition A), M318 (B4.4b,
  Proposition B), M312–M315 (Cauchy–Kovalevskaya in `QS/Lib/` and the witness collars), and M319–M321 on M310's three
  lemmas. The orchestrator writes to your `INBOX.md` when a neighbour's result matters to you.
**Small proofs:** none.

**Setup:** cores 4-5 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M319`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
