# M227 result: X156 §3, `IsMixedArcState.false_of_place_mw`

GAP: none. X156 §3 goes through as written. One imprecision in the square-root case is avoided
(see "Route").

## Statement

`QS.PeriodicMoment.IsMixedArcState.false_of_place_mw` (`QS/Proofs/MomentFieldDependence.lean`):
**proved except for one named general `sorry` lemma**, `QS.MomentField.exists_puiseux_coef`
(`QS/Lib/MomentFieldDependenceSeries.lean`). The frozen statement is unchanged; the proof is
`hs.false_of_place_mw_chart …` (`QS/Proofs/MomentFieldDependenceState.lean`).

`check.sh` passes on the last commit. Statement 10 (`QS.PeriodicMomentRigidity.proof`) now has
exactly two `sorry` dependencies, both Newton–Puiseux: `QS.MomentField.exists_puiseux_coef` (this
lane) and `QS.MomentField.exists_puiseux_order` (M212/M222). `ZeroHessianCircle.proof` also depends
on these two and on its own `ZeroHessianMoments`.

### The open lemma `exists_puiseux_coef` (Newton–Puiseux with the coefficient derivation)

Hypotheses: `F ≤ K` finitely generated over `ℝ`, containing `i` (`i² = -1`), `r` (transcendental
over `ℝ`) and `z`; every element of `F` algebraic over `ℝ(i, r, z)`; `ord` an order of `K`, trivial
on `ℝ(i, r)`, with `ord z = -1`. Conclusion: a field `κ ⊇ ℝ` with a derivation `δ`, coefficient maps
`coef : ℚ → F → κ` (`IsSeriesCoef`: additive; `coef (a+b) (fg) = coef a f · coef b g` when
`ord f ≥ a`, `ord g ≥ b`; nonzero at `ord f`; zero below; `coef 0 c = c` on `ℝ`), `coef (-1) z = 1`,
`δ (coef 0 r) = 1`, every coefficient algebraic over `ℝ(coef 0 i, coef 0 r)`, and maps
`∂_r, ∂_z : F → F` with the chain rule `D f = D r ∂_r f + D z ∂_z f` for every derivation `D` of `K`
killing `ℝ` and `i`, `coef q (∂_r f) = δ (coef q f)`, and `ord (∂_z f) ≥ ord f + 1`.

Why open: Mathlib has no Newton–Puiseux theorem. The lemma is standard and true. `F` is a function
field of one variable over `k = ℂ(r)` (`z` is transcendental over `k`, since `ord z ≠ 0`). The place
embeds `F` in `k̄((z^{-1/e}))`, with `κ = k̄` and `δ` extending `d/dr`. Termwise `d/dr` and `d/dz`
agree with the coordinate derivations of `k(z)`, which extend uniquely to the separable extension
`F`. The docstring gives this outline.

Use: applied once with `z = m` to the state field `F = ℝ(i, w, m, x, y, h)`. The hypotheses
come from §2 (`hdim`, `halg`), and `ord` is trivial on `ℝ(i, r)` because it is trivial on `ℝ(w)`.

It differs from M222's open `exists_puiseux_order` (`MomentFieldPuiseux`). That lemma constructs a
place for two constants `s, t`. This one starts from a given place, has one constant `r`, and gives
the coefficients and their derivation. Both are Newton–Puiseux; a common library proof would close
both.

## What is proved (all without `sorry`)

- `MomentFieldDependenceChart`: the abstract chart `IsChart` (equations (7)–(8),
  `N² + Y² = 4w²r`, `e w² N = -4(Y + iN)`, orders of `Φ`, `W`, the sign `coef_q N = ι G`), and
  X156 (9), (10).
- `MomentFieldDependenceCore`: `IsChart.false`, the case split (11) via M219's
  `leading_coeff_alternatives` and (10).
- `MomentFieldDependenceAffine`: X156 (12), both affine shapes.
- `MomentFieldDependenceRoot`: X156 (13)–(15), the square-root shape.
- `MomentFieldDependenceTransport`: the chart on a subfield `F ≤ K` closed under `D`, with
  `d = D/D r`.
- `MomentFieldDependenceEquations`: (7), (8) and the `e`-equation from `IsMixedArcState`
  (`K = 16g`, `σ = -4λ - 8C`, `μ = -8C`, `W = T' + ζΦ`).
- `MomentFieldDependenceState`, the state side:
  - `F` is algebraic over `ℝ(i, r, m)`, and `ord` is trivial on `ℝ(i, r)`.
  - X156 "`Y` has positive degree": if `Y` is bounded, then `p` is a unit and `h` is bounded via
    `p' = i(h-2y)p - w/4`, so (4) bounds `R`, against `ord R = -n` (`forcing_orders_of`).
  - `ord N = ord Y`, `ord(D m/D r) = 0`, and the dot property from the chain rule.
  - The choice of the sign of `i`.
  - The leading coefficient of `W` (`n = 3, 2, 1`: `W_n = 4p₃(E-r)`, `12p₂(E-r)`,
    `12p₁(E-r) - α`).

## Route (departures from X156)

- "Compare at `r = ∞`" in (10), (12) and (15) becomes a polynomial identity in `ρ = coef₀ r`,
  refuted by applying `δ` (`affine_false`, `cubic_lead_eq_zero`).
- Square-root case: X156 says "(σ+μ)Y/2 could reach [degree n−ℓ] … requires ℓ = n − ℓ", which
  tacitly uses lower Puiseux coefficients of `Y`. The formal proof uses only top coefficients:
  - `B = (Y²/r)˙/2` gives `Ẏ = rB/Y + Y/(2r)` and `(Y/w)˙ = Y(w+8r)/(2rw²) + rB/(Yw)`. So the
    `(σ+μ)` term of the second equation of (8), times `N`, has exact order `2q`, with coefficient
    `−(σ+μ)ιc(ω+8ρ)/ω²` (`ω + 8ρ = 4(E+ρ) ≠ 0`).
  - With `τ = min(0, 1−n−q)` from (14), comparing orders `2q` and `−n` gives `ℓ ≥ n` and
    `σ+μ = 0`. The subcase `2ℓ = n` is a degree count in `ρ`.
  - (15) then reads `P ιG = −64 W_ℓ ω²` with `P = −192/7 ρ² + 384E/7 ρ + 64E² + 4K`.
  - If `ℓ > n`, then `P = 0`: impossible.
  - If `ℓ = n`, then `G ∈ ℂ(c)(ρ)`, against `G² = −4cρ` (M219 `sq_ne_mul_of_mem_adjoin`).

  This replaces "the left side tends to 2/7, the right side equals 2 or grows like √r".
- Uses M219's `eq_zero_of_euler`, `euler_linear`, `deriv_eq_zero_of_deriv_mul_deriv`,
  `leading_coeff_alternatives` and `sq_ne_mul_of_mem_adjoin`.

## Frozen statements

No changes proposed.

## Noticed

- `hE : 0 < E` is not needed in `false_of_place_mw`.
- `IsSeriesCoef` plus `IsDotCoef` is a small reusable interface for leading-coefficient
  arguments (`coef_cubic`, `ordGe_of_coef_termwise`, `ord_eq_of_coef`).
- `MomentFieldDependenceState.W_coef_data` and `false_of_bounded_Y` may serve other places over
  `m = ∞`.
