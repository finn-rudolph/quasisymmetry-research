# Lean proof lane M324 · the local quasilinear Cauchy–Kovalevskaya theorem

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.CK.quasilinearLocal` (`QS/Lib/CauchyKovalevskayaLocal.lean`, a named `sorry` lemma of M312): the classical
  local Cauchy–Kovalevskaya theorem for a quasilinear first-order system with values in a finite-dimensional space.
  It is the only open obligation of `QS.CauchyKovalevskaya`. Keep its statement; a stronger lemma it follows from is
  fine. Put general power-series machinery in its own `QS/Lib/` files.
- Sources: M312's [result](../M312/result.md) and [proof.md](../M312/proof.md) §4 (the majorant proof and a
  formalization plan); Evans, *PDE*, §4.6.3, Theorem 2; Folland, *Introduction to PDE*, Theorem 1.25.

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Cauchy–Kovalevskaya lives in `QS/Lib/` (the user): `QS.CauchyKovalevskaya` (X320's statement) is proved by M312
  except `QS.CK.quasilinearLocal`; `QS.CK.normalCoordinates` is proved (M315). Both are merged.
- Merged today: B4 up to named lemmas (M303–M310, M316), J2 up to three lemmas (M306), M313's `circularVacuumCollar`.
  Running: M314 (`unitStrengthCollar`), M317, M318 (B4.4c, B4.4b), M319, X321, M321 (B4.5's three lemmas), M322,
  M323 (J2's three lemmas), M324 and M325. The orchestrator writes to your `INBOX.md` when a neighbour's result
  matters to you.

**Small proofs:** none.

**Setup:** cores 0-1 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M324`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
