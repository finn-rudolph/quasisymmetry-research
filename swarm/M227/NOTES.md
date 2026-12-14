STATUS 13:59 | now: check.sh on the full chain | since last: affine case X156 (12) and square-root case X156 (13)-(15) proved; false_of_place_mw now rests only on the general open lemma exists_puiseux_coef | next: check.sh, result.md

# M227 notes

## Plan

X156 §3 needs leading-coefficient calculus at the place over `m = ∞` (coefficients in the algebraic
closure of ℂ(r), `d/dr` acting termwise). Isolate this as ONE general open library lemma
(`exists_puiseux_coef`, file `QS/Lib/MomentFieldDependenceSeries.lean`): coefficient maps
`coef : ℚ → F → κ` on the state field `F` into a differential field `(κ, δ)`, additive,
leading-term multiplicative, nonzero at the order, zero below, `d/dr` termwise, `∂_z` raising
orders, chain rule, coefficients algebraic over ℝ(ι, ρ). Then prove X156 (7)–(15) from it and
M219's lemmas.

## Layout (all under lean-pressure/QS)

- `Lib/MomentFieldDependenceSeries.lean`: `IsSeriesCoef`, coefficient lemmas, `coef_cubic`,
  `IsDotCoef`, OPEN `exists_puiseux_coef`.
- `Proofs/MomentFieldDependenceChart.lean`: `IsChart` (abstract chart: (7), (8), N² + Y² = 4w²r,
  e w² N = -4(Y + iN), W/Φ orders, sign), X156 (9), (10), `affine_false` polynomial lemma.
- `Proofs/MomentFieldDependenceCore.lean`: `IsChart.false` from M219's `leading_coeff_alternatives`
  and (10): affine with st = 0 or 3ℓ = n (closed here), or square root.
- `Proofs/MomentFieldDependenceAffine.lean`: `IsChart.affine_false` (X156 (12)), proved.
- `Proofs/MomentFieldDependenceRoot.lean`: `IsChart.root_false` (X156 (13)-(15)), proved.
- `Proofs/MomentFieldDependenceTransport.lean`: `false_of_subfield` (chart on a subfield).
- `Proofs/MomentFieldDependenceEquations.lean`: (7), (8), e-equation from the mixed-arc state.
- `Proofs/MomentFieldDependenceState.lean`: algebraicity over ℝ(i, r, m), triviality on ℝ(i, r),
  Step 1 (Y has a pole, via (4) and `forcing_orders_of`), W leading coefficient, dot property,
  sign split, main `false_of_place_mw_chart`.

## Observations

- X156's square-root case argues "(σ+μ)Y/2 only if ℓ = n − ℓ" using lower coefficients of Y; route
  here uses d(Y/w) = Y(1/(2rw) + 4/w²) + rB/(Yw) with B = (Y²/r)˙/2, only top coefficients.
- Affine-case and (10) comparisons "at r = ∞" are polynomial identities in ρ (degree count).

## Square-root case bookkeeping (as formalized)

q = ord Y < 0, τ = min(0, 1 - n - q). (14) gives ord B ≥ τ. In the second equation of (8)
(times N) the terms have orders: (J'/w)˙N ≥ τ + q, (σ+μ)-term exactly 2q (coefficient
-(σ+μ)ιc(ω+8ρ)/ω², nonzero unless σ+μ = 0), rBN/(Yw) ≥ τ, ieAN ≥ q (coefficient 2ιG), W = -n.
2q < -n ⇒ σ+μ = 0 (order 2q). q > -n impossible (order -n; subcase 2q = -n is a degree count in ρ).
So q ≤ -n, τ = 0, σ+μ = 0; then B₀ = 32E - 32ρ/7 and P ιG = -64 W_q ω², P = -192/7 ρ² + ….
