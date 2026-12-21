# M324 result

GAP: none.

## Statements

- `QS.CK.quasilinearLocal` (`lean-pressure/QS/Lib/CauchyKovalevskayaLocal.lean`): **proved**, statement unchanged.
  It is derived from the stronger zero-data kernel `QS.CK.quasilinearZero`.
- `QS.CauchyKovalevskaya` (the brief's root): **proved**. `quasilinearLocal` was its only open obligation, so its
  dependency closure is now free of `sorry`.
- No named `sorry` lemmas remain, none new and none inherited. This lane's files contain no `sorry`.

## Checks (revision ecdb29a = lane work 6f267bf merged with origin/swarm be473a4)

- Cached `lake build QS.Lib.DoubleSeries QS.Lib.DoubleSeriesEval QS.Lib.CauchyKovalevskayaKernel
  QS.Lib.CauchyKovalevskayaLocal QS.Lib.CauchyKovalevskaya QS.Lib.CauchyKovalevskayaCurve
  QS.Lib.CauchyKovalevskayaTube QS.Lib.CauchyKovalevskayaWitness QS.Proofs.CircularVacuumExistence`:
  build completed successfully (5173 jobs). There were no errors and no `sorry` warnings, only linter warnings
  (unused section variables, one unused hypothesis name).
- `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for each of these: `QS.CauchyKovalevskaya`,
  `QS.CK.quasilinearLocal`, `QS.CK.quasilinearZero`, `QS.CK.formalSolution`, `QS.CK.sumSolves`,
  `QS.DS.analyticAt_eval`, `QS.DS.eval_subst`, and the downstream roots `QS.exists_circularVacuumSolution` and
  `QS.CK.normalCoordinates`.
- Frozen files are unchanged. The lane changed only `QS/Lib/CauchyKovalevskayaLocal.lean` (proof, imports,
  docstring) and added three files under `QS/Lib/`. No `native_decide`, axiom, `set_option`, instance or
  `haveI` was added. Every new file starts with `module`. No file imports `QS.Proofs.AngularRigidity`.
- I did not run `check.sh` itself. Following the brief, the README "Proof checks" workflow replaces it, and the
  orchestrator runs it on the merged batch.

## Route (departs from `swarm/M312/proof.md` §4)

- **Reduction.** W(t,s) = V(t, s₀+s) − V₀(s₀+s) satisfies Wₜ = A(y)Wₛ + B(y) with W(0,·) = 0. Here y = (t,s,W),
  A = ∂_w G and B = G, both taken at P(y) = (y.1 + (0,s₀), y.2 + V₀(s₀+s), V₀'(s₀+s)). The affinity
  hypothesis turns A·Wₛ + B back into G(·, V, V₀' + Wₛ) (`affine_step`).
- **Kernel `quasilinearZero`.** It holds for any complete E, with A and B analytic at 0. It uses no explicit
  majorant solution and no contraction. Instead it works with weighted ℓ¹ norms on coefficient sequences
  ℕ×ℕ → E, using the binomial weight aʲbᵏ/C(j+k,j).
  - That weight is submultiplicative (Vandermonde). It makes f ↦ ∫₀ᵗ β(g, ∂ₛf) bounded with factor (a/b)‖β‖, and
    ∫₀ᵗ gains a factor a.
  - The Picard map phi = ∫₀ᵗ ∘ rhs raises row agreement by one, so the iterates stabilize row by row
    (`formalSolution`).
  - An a priori bound keeps every iterate in a ball (`phi_bound`). The limit sequence therefore converges on a
    square, and summing it gives the solution (`sumSolves`).
- **Evaluation side** (`QS/Lib/DoubleSeriesEval.lean`):
  - Cauchy products, Cauchy powers and formal substitution commute with summation.
  - Termwise derivatives come from `hasDerivAt_tsum_of_isPreconnected`.
  - Analyticity comes from an explicit `FormalMultilinearSeries` grouped by total degree (`evalSeries`,
    `hasFPowerSeriesOnBall_eval`).

## Proposed changes to frozen statements

None.

## Noticed

- In `quasilinearLocal`, `[FiniteDimensional ℝ E]` is used only to get `CompleteSpace E`. The kernel
  `quasilinearZero` is stated for any Banach space.
- The analyticity of G is needed only at the base point, as stated. The solution's domain is a square
  Ioo(−ε,ε) × Ioo(s₀−ε, s₀+ε), so ε = η.
- These lemmas are worth reusing:
  - `QS/Lib/DoubleSeries.lean`: weighted ℓ¹ calculus of double series, and the CK estimate `wnorm_it_conv_ds_le`.
  - `QS/Lib/DoubleSeriesEval.lean`: `eval_conv`, `eval_mpow`, `eval_subst`, `hasDerivAt_eval_fst/snd`,
    `hasFPowerSeriesOnBall_eval` (a convergent double power series is analytic on the square).
- History note: commit 2934d1b ("eval_mpow, eval_subst proved") accidentally deleted the named lemma
  `eval_subst` instead of proving it. A stale olean hid this from my direct checks, so the Kernel file does not
  compile at 2934d1b–470c5b6. Commit 6f267bf proves `eval_subst` and fixes this. Only the history is affected; the
  final revision builds.
- I finished well before the time limit because no named lemma was left to work on.
