Last updated 2026-12-14 09:20 by lane M210 (Claude Opus 5.5)

# M210 result: companion 31, `QS.MagneticTimeAnalytic.proof`

No GAP.

## 1. Status

**31 `QS.MagneticTimeAnalytic.proof` (`lean-pressure/QS/Proofs/MagneticTimeAnalytic.lean`): proved except for one
named `sorry` lemma**, `QS.MagneticTime.exists_normScale` (`QS/Lib/MagneticTimeNorms.lean`). The frozen statement is
unchanged and keeps its full generality: any open `U`, no torus premise, trajectories on any open interval, any local
flow. `check.sh` passes; its status line reads
`QS.MagneticTimeAnalytic.proof  frozen  sorry: QS.MagneticTime.exists_normScale`.

Everything else in the route is proved: the Taylor transfer, the variational equation, the magnetic Taylor
recurrences R0/R1/R2 from the frozen `IsScalarMHD` fields, the norm bounds, the step estimates, the majorant
induction, and the analytic core `lieCoeff_bound`.

The witness `QS.MagneticTimeAnalytic_witness` was left to another lane. No frozen module and no other lane's file
was touched.

## 2. The open lemma: `exists_normScale`

```
theorem exists_normScale {U : Set E3} (hU : IsOpen U) {x₀ : E3} (hx₀ : x₀ ∈ U) :
    ∃ R K : ℝ, ∃ N : ℝ → (E3 → ℝ) → ℝ, 0 < R ∧ 0 ≤ K ∧ NormScale U x₀ R K N
```

`NormScale U x₀ R K N` asks for a family of seminorms `N r` on scalar functions, with one constant `K`, such that:

| field | statement (for `f, g, v` smooth on `U`) | used in |
|---|---|---|
| `nonneg`, `add`, `smul` | seminorm axioms | everywhere |
| `congr` | `EqOn f g U → N r f = N r g` | Steps (to rewrite by R1/R2 on `U`) |
| `mono` | `R/2 ≤ r ≤ r' ≤ R → N r f ≤ N r' f` | Core |
| `mul` | `R/2 ≤ r ≤ R → N r (f g) ≤ K N r f N r g` | Bounds (σ₂, mixed det, skew entries, `X·B`) |
| `sup` | `y ∈ ball x₀ (R/2) → |f y| ≤ K N (R/2) f` | Core (from norms back to pointwise bounds) |
| `divCurl` | `Σ_{a,b} N r (∂_b v_a) ≤ K (N (r+δ) (div v) + Σ_{a,b} N (r+δ) (∂_b v_a − ∂_a v_b) + δ⁻¹ Σ_a N (r+δ) v_a)` for `R/2 ≤ r`, `0 < δ`, `r + δ ≤ R` | Steps S1 (the only place the elliptic gain enters) |

Here `∂_b v_a y = fderiv ℝ v y (EuclideanSpace.single b 1) a`.

**Why it is open.** It is a real-analysis statement about Sobolev norms on cubes, and Mathlib has none of the
infrastructure it needs (Sobolev embedding, H^s algebra property, L² div–curl identity, cutoffs with derivative
bounds). It is independent of MHD and of the rest of the route. Every field is used.

**The intended instance and its proof.** These were checked by hand and are not formalized; there is no GAP. Take
a closed cube `Q(x₀, R) ⊆ U`, write `Q_r = Q(x₀, r)`, and set `N r f = Σ_{|β| ≤ 6} ‖∂^β f‖_{L²(Q_r)}`.

* `nonneg`, `add`, `smul`, `mono` are immediate. `congr` holds because `Q_R ⊆ U` and `U` is open, so all
  derivatives on `Q_r` agree.
* `sup` uses the one-dimensional bound `|h(t)| ≤ |mean h| + ∫|h'|`, iterated in the three coordinates of a cube of
  side ≥ R. This gives `|f| ≤ C Σ_{β ∈ {0,1}³} ‖∂^β f‖_{L¹(Q)} ≤ C' N f`.
* `mul` uses Leibniz. In each term at most 3 derivatives fall on one factor, so that factor goes in L^∞ by `sup`
  (needs 3 + 2 ≤ 6 derivatives), and the other stays in L². Constants are uniform for `r ∈ [R/2, R]`.
* `divCurl`: let `w = χ ∂^β v` with χ = 1 on `Q_r`, `supp χ ⊆ Q_{r+δ}` and `|Dχ| ≤ C/δ`; a product of 1-D bumps
  will do. On ℝ³, `‖Dw‖₂² = ‖div w‖₂² + ½ Σ ‖∂_b w_a − ∂_a w_b‖₂²` (integrate by parts twice). Because the cutoff
  multiplies after differentiating, `div w = χ ∂^β div v + Dχ·∂^β v` and the same holds for the curl. So only
  first derivatives of χ appear, and the loss is exactly one power of δ⁻¹. Sum over `|β| ≤ 6`.

Any other scale with these properties would do: the Lean route uses only the interface. Suggested analysis lanes:

1. `sup` together with `mul`.
2. The L² div–curl identity for compactly supported smooth fields on `E3`, plus the cutoff on cubes. These give
   `divCurl`.
3. The assembly into `NormScale` for the concrete `N`.

## 3. The route (files, all new, prefix `MagneticTime`)

Library (reusable, not about MHD):

* `QS/Lib/MagneticTimeSeries.lean` — `analyticAt_of_iteratedDeriv_bound`: a function that is smooth on a ball with
  `‖f⁽ⁿ⁺¹⁾‖ ≤ C (n+1)! ρⁿ⁺¹` there is analytic at the centre (Taylor remainder; radius `min (r/2) (1/(2ρ))`). Also
  `analyticOnNhd_of_iteratedDeriv_bound`.
* `QS/Lib/MagneticTimeTaylor.lean` — `lieCoeff B n` (b₀ = id, bₙ₊₁ = Dbₙ·B) for any normed space:
  * `γ⁽ⁿ⁾ = bₙ ∘ γ` along integral curves;
  * the variational equation `hasDerivAt_flow_fderiv` for any jointly smooth flow on an open `D ⊆ ℝ × E`;
  * `∂ₜⁿ DₓΦₜ = Dbₙ(Φₜ) ∘ DₓΦₜ` (`iteratedDeriv_flow_fderiv`);
  * `fderiv_lieCoeff_succ`.
* `QS/Lib/MagneticTimeFormal.lean` — formal Lie series of matrix fields, `IsLieSeries`: `X₀ = I`,
  `(k+1)Xₖ₊₁ = L Xₖ + Xₖ X₁`.
  * `formal_det`: `tr X₁ = 0` ⇒ `det(Σ tᵏXₖ) = 1` to all orders, in solved form.
  * `formal_skew`: the transport `LΩ + ΩX₁ + X₁ᵀΩ = 0` of `Ω = X₁ − X₁ᵀ` ⇒ `PᵀP' − P'ᵀP = Ω` to all orders, in
    solved form.
  * Both are proved by an induction on coefficients. They use `(m+1)dₘ₊₁ = L dₘ + tr(X₁) dₘ`, and the same for
    `Vₘ = Σ_{i+k=m+1}(k−i)XᵢᵀXₖ`, with explicit antidiagonal reindexing.
* `QS/Lib/MagneticTimeMajorant.lean` — `Σ 1/(i²(n−i)²) ≤ 16/n²`, the triple sum ≤ 256/n², `Dᵐ ≤ 6(D − D/n)ᵐ`, and
  `majorant_induction`: from the step inequality, `(R−r)ⁿ μₙ(r) ≤ ε Lⁿ/n²`.
* `QS/Lib/MagneticTimeNorms.lean` — the `NormScale` interface, `exists_normScale` (open), and seminorm helpers.

MHD part:

* `QS/Proofs/MagneticTimeRecurrence.lean`. With `Xₙ = jac B n = D(bₙ/n!)`:
  * `isLieSeries_jac` gives `(k+1)Xₖ₊₁ = L Xₖ + Xₖ X₁`.
  * `trace_jac_one` gives `tr X₁ = div B = 0`.
  * `vorticity_transport`: the force balance gives `DB·B = ∇H` with `H = p + |B|²/2`. So `2X₂ = L X₁ + X₁²` is
    half of Hess H and is symmetric, which is exactly the transport of `Ω`.
  * Hence (R1) `trace_jac_rec` and (R2) `skew_jac_rec`. Also (R0) `lieCoeff_succ_apply`: `aₙ₊₁ = XₙB/(n+1)`.
* `QS/Proofs/MagneticTimeBounds.lean` — `N`-bounds for σ₂, the mixed determinant, skew entries and `X·B`.
* `QS/Proofs/MagneticTimeSteps.lean` — the step estimates S1 (div–curl), S2 (R1), S3 (R2) and S4 (R0).
* `QS/Proofs/MagneticTimeCore.lean` — `lieCoeff_bound`: near each `x₀ ∈ U`, `‖bₙ₊₁‖, ‖Dbₙ₊₁‖ ≤ C (n+1)! ρⁿ⁺¹` on
  `ball x₀ r`. Explicit constants:
  * `A = K² + K³ + 1`, `ε = 1/(30000 A)`;
  * `L = 648K²β + R μ₁(R)/ε + 1`, `ρ = 2L/R`;
  * `r = R/2`, `C = 9Kε + (9K²εβ₀ + Kβ₀)/ρ`.
* `QS/Proofs/MagneticTimeAnalytic.lean` — 31 from `lieCoeff_bound`. Trajectories use `γ⁽ⁿ⁾ = bₙ ∘ γ`; flows use
  `∂ₜⁿDₓΦₜ = Dbₙ(Φₜ)DₓΦₜ` with `‖DₓΦₜ‖` bounded near `t₀`; then Taylor.

Exact checks (sympy, rational arithmetic):

* `swarm/M210/check_recurrences.py` checks R1 and R2 for n ≤ 5 on an ABC field and on a helical equilibrium with
  non-constant pressure. A control fails R2 as it should: divergence-free but not an equilibrium.
* `swarm/M210/check_formal.py` checks `formal_det` and `formal_skew` for n ≤ 4 with generic polynomial data, plus
  controls.

## 4. Where the route departs from the source

* **Norms.** It uses Sobolev H⁶ norms on nested cubes instead of Hölder norms, as in the plan's "magnetic time
  without Schauder estimates". All analysis is isolated in the one interface `NormScale`.
* **R1/R2.** S6 lines 624–630 read them off `det DΦₜ = 1` and `skew((DΦₜ)ᵀ∂ₜDΦₜ) = skew(DB)` along the actual flow.
  Here they are proved formally from the coefficient recursion (`IsLieSeries`). This needs neither the existence of
  the flow nor Taylor extraction.
* **Vorticity transport.** It is derived from the frozen `balance` field through `H = p + |B|²/2`: `D(DB·B)` is the
  Hessian of H, hence symmetric.
* **Majorant.** The majorant is `ε Lⁿ/n²` with weight `(R−r)ⁿ`, where S6 lines 638–644 use `(R−r)ⁿ⁻¹`. This is a
  bookkeeping choice; the combinatorics are `Σ1/(i²(n−i)²) ≤ 16/n²` and the triple sum ≤ 256/n².

## 5. Proposed changes to frozen statements

None.

## 6. Noticed

* **Hypotheses not needed for 31.**
  * The trajectory fields `interval` (OrdConnected) and `nonempty` are not used.
  * The flow fields `initial` and `add` are not used.
  * The premise `(magneticTimes D x).Nonempty` in the flow part is not used.
  * From `IsScalarMHD` everything is used: `solenoidal` only in R1, `balance` and `pressure_smooth` only in R2
    (through H).
* **Stronger conclusion.** The bound is uniform: near each `x₀ ∈ U` the radius of time-analyticity of every
  trajectory and flow derivative through `ball x₀ (R/2)` is at least `min(r/2, 1/(2ρ))`, with the explicit `ρ`
  above. `lieCoeff_bound` states this uniformly.
* **Lemmas worth reusing.**
  * `analyticAt_of_iteratedDeriv_bound`: Cauchy-type bounds give analyticity, for any normed space.
  * `hasDerivAt_flow_fderiv` and `iteratedDeriv_flow_fderiv`: the variational equation for any smooth joint flow.
  * `formal_det` and `formal_skew`: formal Liouville and vorticity invariants, for any `IsLieSeries`.
  * `vorticity_transport`, `isLieSeries_jac`, `majorant_induction`, and `sum_conv_le` / `sum_conv3_le`.
