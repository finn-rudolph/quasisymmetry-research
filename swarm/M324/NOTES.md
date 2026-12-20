STATUS 16:47 | now: end checks and result.md | since last: analyticAt_eval proved (FormalMultilinearSeries by total degree); eval_subst re-proved (commit 2934d1b had dropped its named sorry while adding eval_mpow, so the stale olean hid it); merged origin/swarm; targeted lake build passes; QS.CauchyKovalevskaya and QS.exists_circularVacuumSolution use only the standard axioms | next: result.md, commit, sync

## Layout (M324)
- `lean-pressure/QS/Lib/CauchyKovalevskayaLocal.lean`: `CK.quasilinearLocal` proved from `CK.quasilinearZero`
  (shift W = V − V₀, A = ∂_w G, B = G at w = V₀'; affinity via `affine_step`).
- `lean-pressure/QS/Lib/CauchyKovalevskayaKernel.lean`: `CK.quasilinearZero` (zero data, Vₜ = A(t,s,V)Vₛ + B(t,s,V))
  proved from `CK.formalSolution` (proved from `CK.phi_bound`) and `CK.sumSolves` (proved).
- `lean-pressure/QS/Lib/DoubleSeries.lean`: double series ℕ×ℕ → F, conv/mpow/subst/ds/dt/it/eval, weighted ℓ¹
  norms in ℝ≥0∞, submultiplicativity, binomial weight aʲbᵏ/C(j+k,j).
- `lean-pressure/QS/Lib/DoubleSeriesEval.lean`: sums of double series: products, powers, substitution,
  termwise derivatives, analyticity (`evalSeries`: power series grouped by total degree).

## Lesson
Check importers against a freshly built olean of the imported file. Kernel compiled against a stale
DoubleSeriesEval olean that still contained the deleted `eval_subst`; only `lake build` exposed it.

## Mathematics of phi_bound (the CK estimate)
w(j,k) = aʲ bᵏ / C(j+k,j). Vandermonde gives w(m₁+m₂) ≤ w(m₁)w(m₂). Key: for h = conv β g (ds f),
N(it h) ≤ (a/b)‖β‖ N(g) N(f), because w(j+1,k)(k₂+1)/(j+1) ≤ (a/b) w(j₁,k₁) w(j₂,k₂+1) ⇔
(k₂+1) C(n₁,j₁) C(n₂',j₂) ≤ (j+1) C(n+1,j+1) = (k+1) C(n+1,j), with n₁ = j₁+k₁, n₂' = j₂+k₂+1.
Also N(it h) ≤ a N(h), N(lift V) ≤ a + b + N(V). With ‖pₙ‖Rⁿ ≤ C: N(subst p (lift V)) ≤ 2C if a+b+ρ ≤ R/2.
So N(phi V) ≤ (a/b)·2C_A·ρ + a·2C_B ≤ ρ for b = ρ = R/8 and a small. No contraction is needed: phi raises
row agreement by one, so the iterates stabilize row by row (formalSolution).

## Run Lean fast
`lean-pressure/scratch/M324-lean.sh QS/Lib/X.lean [olean]` (direct lean with LEAN_PATH; `olean` writes the
.olean so that importers see it). Not in git (scratch/).
