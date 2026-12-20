# Lean proof lane M322 · J2's meridian closure and middle profile row

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.JoinShear.meridian_closure` and `QS.JoinShear.profile_row_middle`
  (`QS/Proofs/IsodynamicJoinShearGeometry.lean`, named `sorry` lemmas of M306). Both need L0 and Step A on the actual
  field (M286 §§1–3): a flux polynomial with a flat remainder from `HasFluxStrengthJet`, and the first integral to
  first order.
- J2's proof: [M286 J2_leanready.md](../M286/J2_leanready.md) §§1–4 and §9, [M286 REVIEW](../M286/REVIEW.md), and
  [M280 proofs/B4.5_J1.md](../M280/proofs/B4.5_J1.md) for J1.6. M306's Lean ([result](../M306/result.md)):
  `QS/Proofs/IsodynamicJoinShear*.lean`, merged; the generic tools (azimuth lift, Lemma Cl, Chebyshev) are in
  `QS/Lib/`.
- J1 is proved (M305, [result](../M305/result.md)). Its planar lemmas in `QS/Proofs/IsodynamicJoinGeometryPlanar.lean`
  (`planar_close` and the steps before it) already derive J1.6.4's closure as a consequence: reuse them.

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
  and B4.5 up to three named lemmas (M310). J2 up to three named lemmas (M306). Running: M317 (B4.4c, Proposition A), M318 (B4.4b,
  Proposition B), M312–M315 (Cauchy–Kovalevskaya in `QS/Lib/` and the witness collars), M319–M321 on M310's three
  lemmas, and M322–M323 on M306's three. The orchestrator writes to your `INBOX.md` when a neighbour's result matters to you.
**Small proofs:** none.

**Setup:** cores 14-15 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M322`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
