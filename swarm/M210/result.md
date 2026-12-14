Last updated 2026-12-14 10:15 by lane M210 (Claude Opus 5.5)

# M210 result: companion 31, `QS.MagneticTimeAnalytic.proof`

No GAP.

## 1. Status

**31 `QS.MagneticTimeAnalytic.proof` (`lean-pressure/QS/Proofs/MagneticTimeAnalytic.lean`): proved**, with no
`sorry` anywhere in its dependency cone. `check.sh` passes on the last commit and reports
`QS.MagneticTimeAnalytic.proof  frozen  proved`. Axioms: only `Classical.choice`, `Quot.sound`, `propext`.

The frozen statement is unchanged and keeps its full generality: any open `U`, no torus premise, trajectories on any
open interval, any local flow.

The witness `QS.MagneticTimeAnalytic_witness` was left to another lane. No frozen module and no other lane's file
was touched.

## 2. The route

The magnetic Taylor recurrences R0/R1/R2 are proved from the frozen `IsScalarMHD` fields. They are transferred to
factorial bounds `|∂_b (bₙ)_a| ≤ n! K ε ρⁿ` near each point, through an abstract scale of seminorms (`NormScale`) and
a majorant induction. Taylor's theorem then gives analyticity of trajectories and flow derivatives. The analysis
interface `NormScale` is instantiated by an `H⁶` scale on balls, and everything it needs is proved here, including:

* an `L²` div–curl identity;
* an interior estimate with cutoffs;
* the algebra property;
* a Sobolev embedding `H² ⊂ C⁰` on balls.

### Files (all new, prefix `MagneticTime`)

Library (reusable, not about MHD):

* `QS/Lib/MagneticTimeSeries.lean` — `analyticAt_of_iteratedDeriv_bound`: smooth on a ball with
  `‖f⁽ⁿ⁺¹⁾‖ ≤ C (n+1)! ρⁿ⁺¹` ⇒ analytic at the centre (Taylor remainder; radius `min (r/2) (1/(2ρ))`).
* `QS/Lib/MagneticTimeTaylor.lean` — `lieCoeff B n` (b₀ = id, bₙ₊₁ = Dbₙ·B) for any normed space:
  * `γ⁽ⁿ⁾ = bₙ ∘ γ` along integral curves;
  * the variational equation `hasDerivAt_flow_fderiv` for any jointly smooth flow on an open `D ⊆ ℝ × E`;
  * `∂ₜⁿ DₓΦₜ = Dbₙ(Φₜ) ∘ DₓΦₜ` (`iteratedDeriv_flow_fderiv`).
* `QS/Lib/MagneticTimeFormal.lean` — formal Lie series of matrix fields (`IsLieSeries`: `X₀ = I`,
  `(k+1)Xₖ₊₁ = L Xₖ + Xₖ X₁`):
  * `formal_det`: `tr X₁ = 0` ⇒ `det(Σ tᵏXₖ) = 1` to all orders;
  * `formal_skew`: transport of `Ω = X₁ − X₁ᵀ` ⇒ `PᵀP' − P'ᵀP = Ω` to all orders.
* `QS/Lib/MagneticTimeMajorant.lean` — `Σ 1/(i²(n−i)²) ≤ 16/n²`, the triple sum ≤ 256/n², and `majorant_induction`.
* `QS/Lib/MagneticTimeNorms.lean` — the interface `NormScale U x₀ R K N` (seminorm axioms, `congr`, `mono`, `mul`,
  `sup`, `divCurl` with one δ⁻¹ loss) and seminorm helpers.
* `QS/Lib/MagneticTimeDivCurl.lean` — the identity `Σ_{a,b} ∫(∂_b w_a)² = ∫(div w)² + ½ Σ_{a,b} ∫(∂_b w_a − ∂_a w_b)²`
  for compactly supported C² fields on `E3` (`integral_divCurl`, by integrating by parts twice). Also the interior
  estimate `interior_divCurl` with a cutoff `χ`, where `|∂χ| ≤ M` and the loss is `15 M²`.
* `QS/Lib/MagneticTimeEmbedding.lean` — `ball_sup_le`, the Sobolev embedding on a closed ball `B = B(x₀, r) ⊆ U`:
  `|B| |f y| ≤ √|B| (‖f‖ + 2r Σ_c ‖∂_c f‖ + 8r² Σ_{c,d} ‖∂_d∂_c f‖)`, with norms in `L²(B)`. The proof:
  1. Average the second-order Taylor formula `taylor2_segment` over `z ∈ B`.
  2. For fixed `t`, substitute `w = (1−t)z + ty`. The Jacobian is `(1−t)³` and the image lies in `B` by convexity.
  3. Apply Cauchy–Schwarz (`inner_bound`).
  4. Use Fubini and `∫₀¹ (1−t)^{-1/2} dt = 2` (`avg_bound`).
  5. Use Minkowski `l2_sum_le`.
* `QS/Lib/MagneticTimeSobolev.lean` — the instance `exists_normScale`:
  * `R = ε/2` with `ball x₀ ε ⊆ U`;
  * `N r f = sobN x₀ R 6 r f`, where `sobN 0 r f = ‖f‖_{L²(B(x₀, min r R))}` and
    `sobN (k+1) r f = sobN k r f + Σ_c sobN k r (∂_c f)`.

  Its fields are proved as follows:
  * **Seminorm, `congr`, `mono`:** directly. Minkowski is proved via the discriminant.
  * **`divCurl`:**
    * at `k = 0`, from `interior_divCurl` with the smooth radial cutoff `exists_cutoff` (`smoothTransition` of
      `|y − x₀|²`, `|∂χ| ≤ 8 sup|smoothTransition'| / δ`);
    * for `k + 1`, by induction on `k`, since derivatives commute with div and curl (symmetry of `D²v`).
  * **`sup`:** `sobN_sup_ball` (from `ball_sup_le` and `|B_r| ≥ |B_{R/2}|`) gives `|f| ≤ K_s sobN 2` on `B_r`,
    uniformly in `r ∈ [R/2, R]`, with `K_s = (1 + 2R + 8R²)/√|B_{R/2}|`.
  * **`mul`:** the Leibniz split `sobN_mul_split`:
    `N_n(fg) ≤ 3ⁿ (‖f‖_{C^a} N_n g + N_n f ‖g‖_{C^b})` for `a + b = n`. With `a = b = 3` and `‖·‖_{C³} ≤ K_s sobN 5`
    this gives `sobN 6 (fg) ≤ 2·3⁶ K_s sobN 6 f sobN 6 g`.

MHD part:

* `QS/Proofs/MagneticTimeRecurrence.lean` — `Xₙ = jac B n = D(bₙ/n!)`.
  * `isLieSeries_jac`: `(k+1)Xₖ₊₁ = L Xₖ + Xₖ X₁`.
  * `trace_jac_one`: `tr X₁ = div B = 0`.
  * `vorticity_transport`: `DB·B = ∇H` with `H = p + |B|²/2`, so `2X₂ = L X₁ + X₁²` is half of Hess H and is
    symmetric.
  * (R1) `trace_jac_rec`, (R2) `skew_jac_rec`, (R0) `lieCoeff_succ_apply`.
* `QS/Proofs/MagneticTimeBounds.lean` — `N`-bounds for σ₂, the mixed determinant, skew entries, and `X·B`.
* `QS/Proofs/MagneticTimeSteps.lean` — the step estimates S1 (div–curl), S2 (R1), S3 (R2) and S4 (R0).
* `QS/Proofs/MagneticTimeCore.lean` — `lieCoeff_bound`: near each `x₀ ∈ U`, `‖bₙ₊₁‖, ‖Dbₙ₊₁‖ ≤ C (n+1)! ρⁿ⁺¹` on
  `ball x₀ (R/2)`. Explicit constants:
  * `A = K² + K³ + 1`, `ε = 1/(30000 A)`;
  * `L = 648K²β + R μ₁(R)/ε + 1`, `ρ = 2L/R`.
* `QS/Proofs/MagneticTimeAnalytic.lean` — 31 from `lieCoeff_bound` and Taylor.

Exact checks (sympy, rational arithmetic):

* `swarm/M210/check_recurrences.py`: R1/R2 for n ≤ 5 on an ABC field and a helical equilibrium with non-constant
  pressure. A control fails R2 as it should.
* `swarm/M210/check_formal.py`: `formal_det` and `formal_skew` for n ≤ 4 with generic polynomial data.

## 3. Where the route departs from the source

* **Norms.** Sobolev `H⁶` norms on nested balls instead of Hölder norms, as in the plan's "magnetic time without
  Schauder estimates". The analysis is isolated behind `NormScale`.
  * Balls replace the cubes suggested earlier. The radial cutoff is simpler, and the embedding is proved by Taylor
    averaging, which needs only convexity.
  * The elliptic gain comes from the exact `L²` div–curl identity and a cutoff. Only `Dχ` enters, so the loss is one
    δ⁻¹.
* **R1/R2.** S6 lines 624–630 read them off `det DΦₜ = 1` and `skew((DΦₜ)ᵀ∂ₜDΦₜ) = skew(DB)` along the flow. Here they
  are proved formally from the coefficient recursion, with no flow and no Taylor extraction.
* **Vorticity transport.** It is derived from the frozen `balance` field through `H = p + |B|²/2`.
* **Majorant.** `ε Lⁿ/n²` with weight `(R−r)ⁿ`, where S6 lines 638–644 use `(R−r)ⁿ⁻¹`. This is bookkeeping only.

## 4. Proposed changes to frozen statements

None.

## 5. Noticed

* **Hypotheses not needed for 31.**
  * The trajectory fields `interval` and `nonempty` are not used.
  * The flow fields `initial` and `add` are not used.
  * The premise `(magneticTimes D x).Nonempty` is not used.
  * From `IsScalarMHD`, `solenoidal` enters only R1; `balance` and `pressure_smooth` enter only R2 (through H).
* **Stronger conclusion.** The bound is uniform near each `x₀ ∈ U`: every trajectory and flow derivative through
  `ball x₀ (R/2)` is time-analytic with radius at least `min(r/2, 1/(2ρ))`, with the explicit `ρ` above.
* **Lemmas worth reusing** (none is about MHD):
  * `analyticAt_of_iteratedDeriv_bound`, `hasDerivAt_flow_fderiv`, `iteratedDeriv_flow_fderiv`;
  * `formal_det`, `formal_skew`, `majorant_induction`;
  * `integral_divCurl`, `interior_divCurl`;
  * `ball_sup_le` (H² ⊂ C⁰ on balls in ℝ³ with explicit constant), `taylor2_segment`, `avg_bound`, `l2_sum_le`;
  * `exists_cutoff`, `sobN_mul_split`.
