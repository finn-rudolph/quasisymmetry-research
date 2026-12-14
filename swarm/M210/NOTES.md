STATUS 10:15 | now: done — 31 proved, no sorry; check.sh PASS (`QS.MagneticTimeAnalytic.proof frozen proved`) | since last: Sobolev embedding H² ⊂ C⁰ on balls proved (`QS/Lib/MagneticTimeEmbedding.lean`, ball_sup_le), sobN_sup_ball proved; result.md final | next: —

## Lane M210 · 31 `QS.MagneticTimeAnalytic.proof`

`QS.MagneticTimeAnalytic.proof` is proved with no `sorry` in its cone (10:09, ab33c56).

10:00–10:09: `QS/Lib/MagneticTimeEmbedding.lean`: `taylor2_segment` (2nd-order Taylor with integral remainder
along segments, by parts), `d1_le`/`d2_le` (coordinate bounds), `setIntegral_le_sqrt` (Cauchy–Schwarz),
`integral_comp_affine` (∫ h(s z + c) = s⁻³ ∫ h), `inner_bound`, `avg_bound` (Fubini + ∫₀¹(1−t)^{-1/2} = 2),
`l2_sum_le` (Minkowski), `ball_sup_le`. Then `sobN_sup_ball` in Sobolev with K = (1+2R+8R²)/√|B_{R/2}|.

09:15–09:50: `QS/Lib/MagneticTimeDivCurl.lean` (L² identity ‖Dw‖² = ‖div w‖² + ½‖Dw−Dwᵀ‖² for C²
compactly supported fields, interior estimate with a cutoff, loss 15M² with |∂χ| ≤ M) and
`QS/Lib/MagneticTimeSobolev.lean` (recursive scale N₀ = L²(B_r), N_{k+1} f = N_k f + Σ_c N_k ∂_c f;
all NormScale fields; div–curl by induction on k; `exists_cutoff` via smoothTransition of |y−x₀|²;
Leibniz split `sobN_mul_split`: N_n(fg) ≤ 3ⁿ(‖f‖_{C^a} N_n g + N_n f ‖g‖_{C^b}), a + b = n).
`exists_normScale` moved from Norms to Sobolev and is now proved from `sobN_sup_ball`.

Files (all new, lane M210):
* `QS/Lib/MagneticTimeSeries.lean`: factorial derivative bounds ⇒ AnalyticAt (Taylor remainder). proved.
* `QS/Lib/MagneticTimeTaylor.lean`: `lieCoeff B n` (b₀ = id, bₙ₊₁ = Dbₙ·B); γ⁽ⁿ⁾ = bₙ∘γ;
  variational equation and ∂ₜⁿ DₓΦₜ = Dbₙ(Φₜ)∘DₓΦₜ for any smooth joint flow on open D. proved.
* `QS/Lib/MagneticTimeFormal.lean`: formal Lie series of matrix fields; `formal_det` (Liouville to all
  orders) and `formal_skew` (vorticity invariant to all orders). proved.
* `QS/Lib/MagneticTimeNorms.lean`: `NormScale` structure + seminorm helpers.
* `QS/Lib/MagneticTimeDivCurl.lean`: L² div–curl identity, interior estimate. proved.
* `QS/Lib/MagneticTimeEmbedding.lean`: Sobolev embedding H² ⊂ C⁰ on balls (`ball_sup_le`). proved.
* `QS/Lib/MagneticTimeSobolev.lean`: H⁶ scale on balls, `exists_normScale`. proved.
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

`sobN_sup_ball` (by hand, no GAP): for y ∈ B̄_r, average the second-order Taylor formula
f(y) = f(z) + Df(z)(y−z) + ∫₀¹(1−t)D²f(z+t(y−z))[y−z]² dt over z ∈ B_r. Substituting w = z + t(y−z)
(Jacobian (1−t)³, image ⊆ B_r by convexity) and Cauchy–Schwarz bound the D² term by
|B_r|^{-1/2}(2r)² ∫₀¹(1−t)^{-1/2} dt Σ‖∂_i∂_j f‖_{L²(B_r)}; |B_r| ≥ |B_{R/2}| gives uniformity.
