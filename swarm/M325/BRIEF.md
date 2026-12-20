# Lean proof lane M325 · the pairing-one circular vacuum witness

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.IsoJoin.circularVacuum_one` (`QS/Proofs/IsodynamicJoinInputs_witness.lean`, a named `sorry` lemma of M313):
  X318's vacuum witness with pairing 1. It closes the witnesses of A4, B4.4c, Proposition A and Proposition B.
- Why it is open: M313's [result](../M313/result.md), "Why m = 1 is open". With pairing one the field has a toroidal
  part, unit strength on the join asks |∇ψ|² = R² − 1, so the meridian must stay in R > 1, and the circle's
  parametrization comes from an ODE. Any closed analytic meridian in R > 1 with explicit or analytic Cauchy data
  will do; the statement fixes no curve.
- M313's pairing-zero route (`QS/Proofs/CircularVacuum*.lean`, `QS/Defs/CircularVacuum.lean`) and the construction in
  `lean-pressure/statements/IsodynamicZeroPairingJoin.md`. X318's witness statements: [X318 result](../X318/result.md) and
  [its review](../X318/REVIEW.md).
- M314 meets the same kind of step (a meridian and an analytic normal flow, `~/Code/mhd_wt/M314/swarm/M314/NOTES.md`).
  If you need analyticity of an ODE solution, `QS.CK.quasilinearLocal` with no dependence on the s-derivative gives
  it; using it inherits only its `sorry` (M324 proves it).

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

**Setup:** cores 8-9 (shared), memory 4 GB, worktree `~/Code/mhd_wt/M325`, time limit 4 h from the start in
`rounds/R25/LANES.md`.
