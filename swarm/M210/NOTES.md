STATUS 08:37 | now: 31 reduced to 3 named lemmas, check.sh PASS (204a282) | since last: Taylor transfer, flow variation, step estimates, majorant induction all proved | next: prove R1/R2 (recurrences) via the flow

## Lane M210 · 31 `QS.MagneticTimeAnalytic.proof`

`QS.MagneticTimeAnalytic.proof` depends only on three named `sorry` lemmas:
* `QS.MagneticTime.trace_jac_rec` (R1, `QS/Proofs/MagneticTimeRecurrence.lean`): det recurrence.
* `QS.MagneticTime.skew_jac_rec` (R2, same file): skew (vorticity) recurrence.
* `QS.MagneticTime.exists_normScale` (`QS/Lib/MagneticTimeNorms.lean`): H⁶-on-cubes analysis interface.

Files (all new, lane M210):
* `QS/Lib/MagneticTimeSeries.lean`: factorial derivative bounds ⇒ AnalyticAt (Taylor remainder). proved.
* `QS/Lib/MagneticTimeTaylor.lean`: `lieCoeff B n` (b₀ = id, bₙ₊₁ = Dbₙ·B); γ⁽ⁿ⁾ = bₙ∘γ;
  variational equation and ∂ₜⁿ DₓΦₜ = Dbₙ(Φₜ)∘DₓΦₜ for any smooth joint flow on open D. proved.
* `QS/Lib/MagneticTimeNorms.lean`: `NormScale` structure + `exists_normScale` (sorry) + seminorm helpers.
* `QS/Lib/MagneticTimeMajorant.lean`: Σ1/(i²(n−i)²) ≤ 16/n², triple ≤ 256/n², Dᵐ ≤ 6(D−D/n)ᵐ,
  `majorant_induction`. proved.
* `QS/Proofs/MagneticTimeRecurrence.lean`: `jac`, `sigma2`, `mixedDet`; R1, R2 (sorry); R0 proved.
* `QS/Proofs/MagneticTimeBounds.lean`: N-bounds of σ₂, mixed det, skew entries, X·B. proved.
* `QS/Proofs/MagneticTimeSteps.lean`: step estimates S1–S4. proved.
* `QS/Proofs/MagneticTimeCore.lean`: `lieCoeff_bound` from R1, R2, exists_normScale. proved.
* `QS/Proofs/MagneticTimeAnalytic.lean`: 31 from `lieCoeff_bound`. proved.

Exact check of R1/R2 for n ≤ 5: `swarm/M210/check_recurrences.py` → `check_recurrences.txt` (ok).

Plan for R1/R2: local flow Φ near y (M198 `QS.SmoothFlow`), M(t) = DₓΦₜ(y) with
∂ₜᵏM(0) = Dbₖ(y) (have it). det M = 1 by Liouville (M' = DB·M, tr DB = 0); skew identity from
symmetry. Then Taylor polynomial argument to extract coefficients.
