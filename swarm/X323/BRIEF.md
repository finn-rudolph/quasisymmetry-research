# Lean proof lane X323 · the core of Proposition B (fixed modes at nonzero pairing)

**Rules:** `rules/lean/PROOF_LANE.md`, with `lean-pressure/README.md` (Large calculations, Proof checks) in place
of its end checks.

**Statements:**
- `QS.IsoFixedModes.core` (`QS/Proofs/IsodynamicFixedModesCore.lean`, a named `sorry` lemma of M318): for A4's
  adapted profile and every fixed n ≠ 0 and τ > 0, `modeSize ≤ C F^(3/2-τ)`. It is the only open obligation of
  Proposition B (`QS.IsodynamicJoinFixedModes`), hence of B4.4c and B4.4.
- **M318's branch is not merged into origin/swarm yet.** First run `git merge cd0aabd` (branch M318) in your
  worktree. Do not edit 34's files (`QS/Proofs/ZeroJoin*.lean`); put generalizations in new files.
- What it needs, from M318's [result](../M318/result.md): M181 §4 for A4's reference, i.e. the rows (B0) with
  errors, Lemma 4 (T), (M1)–(M4) and Gronwall. 34's `ZeroJoinFixed*` handles only A(t₀) = 0 and has no s₀/h rows
  and no Lemma 4.
- Sources: [M181 proof.md](../M181/proof.md) §4 (Proposition B) and [M181 REVIEW](../M181/REVIEW.md);
  [M287 proof.md](../M287/proof.md) and [its review](../M287/REVIEW.md); the statement's English version
  [statements/IsodynamicJoinFixedModes.md](../../lean-pressure/statements/IsodynamicJoinFixedModes.md).
- X322 (Astra persistent, `~/Code/mhd_wt/X322`) proves a close relative for B4.5: fixed-mode rows with a Gronwall
  integration (`QS.FlatFixed.body`; M321's `FlatFixed.flat_integration` is proved). Read its NOTES and reuse what
  fits; a shared lemma goes in its own file.

**Decisions already taken:**
- The plan for `QS.Rigidity` and its build hygiene: [plan.md](../../rounds/R25/rigidity_formalization/plan.md) §§1, 5.
  Proof modules import statements, definitions and cheap helpers only, never `QS.Proofs.AngularRigidity`.
- Frozen files stay unchanged (`lean-pressure/STATEMENTS.md`). `native_decide` stays forbidden.
- No local clean build. Build only your own targets from the cache. Lane X315 works on 13 and 20, so leave those alone.
- You may use every frozen statement through its `X.proof`, proved or still `sorry`.
- Cauchy–Kovalevskaya lives in `QS/Lib/` (the user): `QS.CauchyKovalevskaya` (X320's statement) is proved by M312
  except `QS.CK.quasilinearLocal`; `QS.CK.normalCoordinates` is proved (M315). Both are merged.
- Merged today: B4 up to named lemmas (M303–M310, M316), J2 up to three lemmas (M306), M313's `circularVacuumCollar`.
  B4.4c up to Proposition A (M317), B4.5's product chart (M319), E2b up to `FlatFixed.body` (M321), `unitStrengthCollar` up to `meridianArc` (M314), Proposition A (M326), `QS.CauchyKovalevskaya` (M324), J2 up to `shear_formula` (M322). Running: M318 (B4.4b, Proposition B), X321 (B4.5's high modes), M322,
  M323 (`shear_formula`), X322 (`FlatFixed.body`), M327 (meridian arc) and X323. The orchestrator writes to your `INBOX.md` when a neighbour's result
  matters to you.

**Small proofs:** none.

**Setup:** cores 14-15 (shared), memory 4 GB, worktree `~/Code/mhd_wt/X323`, time limit 5 h from the start in
`rounds/R25/LANES.md`.
