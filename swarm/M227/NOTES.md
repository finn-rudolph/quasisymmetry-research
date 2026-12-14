STATUS 14:16 | now: done; result.md written | since last: z ≠ 0 repair committed (724140b); check.sh PASS with LEAN_NUM_THREADS=1, 22 proved / 51 open unchanged; corrected exists_puiseux_coef argument re-checked, no gap | next: none, lemma proof is M234's (INBOX absent)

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

## Session 2 (repair after REVIEW_initial)

- Review: `exists_puiseux_coef` was false as stated, since `IsOrder` leaves `ord 0` free
  (`z = 0`, `ord 0 = -1` contradicts `coef (-1) z = 1`). The initial report wrongly inferred
  transcendence of `z` from `ord z = -1`.
- Repair: `(hz0 : z ≠ 0)` before `hz`; the caller in `false_of_place_mw_chart` passes `hm0 hm`
  (`hm0` was already proved there). Docstring rewritten as a five-step outline: transcendence via
  `ord_eq_zero_of_isAlgebraic_of_mem`, discrete place `(1/e)ℤ`, completion `k_v((π))` → `k̄((t))`
  with `t^e = z⁻¹`, uniqueness of derivations on the separable extension, chain rule.
- Re-checked the outline against `IsSeriesCoef`: `mul` holds for `ea, eb ∉ ℤ` (both sides 0);
  `d/dz = -(1/e) t^{e+1} d/dt` raises `ord` by at least 1; the coefficient field may be chosen
  over `k` (char 0). No gap found. Proof is M234's.
- Stale comment fixed: `exists_order_pole` is proved (M218), not open.
