STATUS 09:09 | now: 31 rests on 1 named lemma (exists_normScale), check.sh PASS (8924ab1) | since last: R1, R2 proved (formal_det, formal_skew, Lie-series recursion, div B = 0, vorticity transport) | next: result.md, cleanup

## Lane M210 · 31 `QS.MagneticTimeAnalytic.proof`

`QS.MagneticTimeAnalytic.proof` depends on one named `sorry` lemma:
* `QS.MagneticTime.exists_normScale` (`QS/Lib/MagneticTimeNorms.lean`): H⁶-on-cubes analysis interface
  (algebra, sup, monotonicity, interior div–curl estimate with one δ⁻¹ loss).

Files (all new, lane M210):
* `QS/Lib/MagneticTimeSeries.lean`: factorial derivative bounds ⇒ AnalyticAt (Taylor remainder). proved.
* `QS/Lib/MagneticTimeTaylor.lean`: `lieCoeff B n` (b₀ = id, bₙ₊₁ = Dbₙ·B); γ⁽ⁿ⁾ = bₙ∘γ;
  variational equation and ∂ₜⁿ DₓΦₜ = Dbₙ(Φₜ)∘DₓΦₜ for any smooth joint flow on open D. proved.
* `QS/Lib/MagneticTimeFormal.lean`: formal Lie series of matrix fields; `formal_det` (Liouville to all
  orders) and `formal_skew` (vorticity invariant to all orders). proved.
* `QS/Lib/MagneticTimeNorms.lean`: `NormScale` structure + `exists_normScale` (sorry) + seminorm helpers.
* `QS/Lib/MagneticTimeMajorant.lean`: Σ1/(i²(n−i)²) ≤ 16/n², triple ≤ 256/n², Dᵐ ≤ 6(D−D/n)ᵐ,
  `majorant_induction`. proved.
* `QS/Proofs/MagneticTimeRecurrence.lean`: `jac`; R0; Lie-series recursion `isLieSeries_jac`;
  `trace_jac_one` (div B = 0); `vorticity_transport` (force balance via Hess H symmetric);
  R1 `trace_jac_rec`, R2 `skew_jac_rec`. proved.
* `QS/Proofs/MagneticTimeBounds.lean`: N-bounds of σ₂, mixed det, skew entries, X·B. proved.
* `QS/Proofs/MagneticTimeSteps.lean`: step estimates S1–S4. proved.
* `QS/Proofs/MagneticTimeCore.lean`: `lieCoeff_bound` from R1, R2, exists_normScale. proved.
* `QS/Proofs/MagneticTimeAnalytic.lean`: 31 from `lieCoeff_bound`. proved.

Exact checks: `check_recurrences.py` (R1/R2, n ≤ 5, ABC + helical equilibrium + control) ok;
`check_formal.py` (formal_det/formal_skew, n ≤ 4, generic polynomial data + controls) ok.

Satisfiability of the interface (checked by hand, 09:08): with N r f = Σ_{|β|≤6} ‖∂^β f‖_{L²(Q_r)},
the div–curl field follows from ‖Dw‖² = ‖div w‖² + ½‖Dw − Dwᵀ‖² for w = χ ∂^β v, χ = 1 on Q_r,
supp χ ⊆ Q_{r+δ}, |Dχ| ≤ C/δ. The cutoff multiplies ∂^β v after differentiation, so only Dχ enters:
exactly one power δ⁻¹. Algebra: Leibniz, low-order factor (≤ 3 derivatives) in L^∞ via H² ⊂ L^∞ on
cubes of side ≥ R. No GAP.
