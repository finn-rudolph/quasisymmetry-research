# Lean proof lane M327 · M186's meridian arc for the unit-strength witness

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.UnitShell.Existence.meridianArc` (`QS/Proofs/UnitShellExistence.lean`, a named `sorry` lemma of M314): the
  closed meridian, the profile germs and a local solution vanishing on the curve, for M186's analytic isodynamic
  shell. It is the last new obligation of `unitStrengthCollar` and so of `QS.FlatFrontierEstimates_witness`.
- Why it is open and what it needs: M314's [result](../M314/result.md): analytic solutions of the normalized profile
  system; the closing parameter v(e) (a parameter integral, IVT, monotonicity); the closed meridian from the two arc
  graphs, analytic across the turning points (signed square root), by arclength; the integrable arc solution near one
  point.
- Source: fact 0eb11dc3 and [M186 review/shell.md](../M186/review/shell.md), "What must hold at the join", "Closure and
  shear"; M186's [result](../M186/result.md).
- Analyticity of ODE solutions follows from `QS.CK.quasilinearLocal` with no dependence on the s-derivative; using it
  inherits only its `sorry` (M324 proves it). M325 (`~/Code/mhd_wt/M325`) needs the same step for its meridian: read
  its NOTES, and put a shared analytic-ODE lemma in `QS/Lib/` in its own file if neither of you has one yet.
- Smooth tools that may help: `QS/Lib/SmoothFlow*.lean`, `QS/Proofs/FlatFrontierMeridian.lean` (M319).

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Cauchy–Kovalevskaya lives in `QS/Lib/` (the user): `QS.CauchyKovalevskaya` (X320's statement) is proved by M312
  except `QS.CK.quasilinearLocal`; `QS.CK.normalCoordinates` is proved (M315). Both are merged.
- Merged today: B4 up to named lemmas (M303–M310, M316), J2 up to three lemmas (M306), M313's `circularVacuumCollar`.
  B4.4c up to Proposition A (M317), B4.5's product chart (M319), E2b up to `FlatFixed.body` (M321), `unitStrengthCollar` up to `meridianArc` (M314). Running: M318 (B4.4b, Proposition B), X321 (B4.5's high modes), M322,
  M323 (J2's three lemmas), M324 (local CK), M325 (pairing-one witness), M326 (Proposition A's tests), X322 (`FlatFixed.body`) and M327. The orchestrator writes to your `INBOX.md` when a neighbour's result
  matters to you.

**Small proofs:** none.

**Setup:** cores 2-3 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M327`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
