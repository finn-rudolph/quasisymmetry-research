# Lean proof lane M326 · Proposition A's four tests

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.IsoJoin.J_visible`, `delta_visible`, `quad_visible` and `obs_visible` (`QS/Proofs/IsodynamicJoinTests.lean`,
  named `sorry` lemmas of M317). Together they prove `QS.IsodynamicJoinTests` (Proposition A), the last open input of
  B4.4c besides Proposition B.
- Why they are open, and what is new: M317's [result](../M317/result.md), "Why open". 34's jet domain is typed by
  `Meridian.High.Join` with `ha : α c = 0`, which is false here; M287 estimates 1,000–2,000 new lines (P1–P10,
  G1–G6, V1–V7, `Layer₀` steps 2–4). The ring-level core is proved and unused: `QS/Proofs/IsodynamicJoinLayer.lean`.
- Proof: [M287 proof.md](../M287/proof.md) §§1.1–2, M181 §3, 34's `Tests` (`QS/Proofs/ZeroJoinHighLink.lean`);
  [M287 REVIEW](../M287/REVIEW.md) (Proposition A ACCEPTED); the statement's English version
  [statements/IsodynamicJoinTests.md](../../lean-pressure/statements/IsodynamicJoinTests.md).
- Generalize 34's files to α c ≠ 0 in new files; do not edit 34's. A copy that drops `ha` where it is not used is fine.

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Cauchy–Kovalevskaya lives in `QS/Lib/` (the user): `QS.CauchyKovalevskaya` (X320's statement) is proved by M312
  except `QS.CK.quasilinearLocal`; `QS.CK.normalCoordinates` is proved (M315). Both are merged.
- Merged today: B4 up to named lemmas (M303–M310, M316), J2 up to three lemmas (M306), M313's `circularVacuumCollar`.
  B4.4c up to Proposition A (M317). Running: M314 (`unitStrengthCollar`), M318 (B4.4b, Proposition B), M319, X321, M321 (B4.5's three lemmas), M322,
  M323 (J2's three lemmas), M324 (local CK), M325 (pairing-one witness) and M326. The orchestrator writes to your `INBOX.md` when a neighbour's result
  matters to you.

**Small proofs:** none.

**Setup:** cores 10-11 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M326`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
