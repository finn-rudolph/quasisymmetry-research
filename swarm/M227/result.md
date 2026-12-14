# M227 result (after repair): X156 §3, `IsMixedArcState.false_of_place_mw`

GAP: none in X156 §3. The GAP was in the lane's own open library lemma. As first stated,
`exists_puiseux_coef` was **false**: it lacked `z ≠ 0` ([review](REVIEW_initial.md)). That is now
repaired as the review specified. Proving the corrected lemma is assigned to M234.

Earlier reports: [result_initial.md](result_initial.md) (first lane report) and
[REVIEW_initial.md](REVIEW_initial.md) (its review, with the Lean counterexample). Both are
unchanged. This file supersedes the first report where they differ, i.e. on the open lemma.

## Statement

[`QS.PeriodicMoment.IsMixedArcState.false_of_place_mw`](../../lean-pressure/QS/Proofs/MomentFieldDependence.lean#L42):
**proved except for one named general `sorry` lemma**, the corrected
[`QS.MomentField.exists_puiseux_coef`](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L214).
The frozen statement is unchanged. Its proof is `hs.false_of_place_mw_chart …`
([`MomentFieldDependenceState`](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L586)).
X156 §3 itself, the chart contradiction, is formalized without `sorry`; the review ACCEPTED it.

Check on the repair commit `724140b`: **PASS**, exit 0.
- Command: `SW_CORES=12-13 SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure M227 check.sh`, in a
  5120 MB scope.
- Register: 154 rows, 119 frozen, 505 project files, no hash mismatch.
- Forbidden constructs: 0 hits.
- Build: exit 0, 53 declarations use `sorry`. The new one is still
  `MomentFieldDependenceSeries.lean:214`.
- Axioms: 8254 declarations, only the allowed axioms.
- Frozen proofs: 22 proved, 51 open, the same as at the reviewed commit.
- Notes: the five "state review, but no file" notes predate M227.

Statement 10 (`QS.PeriodicMomentRigidity.proof`) has exactly two `sorry` dependencies:
`QS.MomentField.exists_puiseux_coef` (corrected here, assigned to M234) and
`QS.MomentField.exists_puiseux_order` (M212/M222). `QS.ZeroHessianCircle.proof` depends on these
two and on `QS.ZeroHessianMoments`.

## The repair

- Lemma: `(hz0 : z ≠ 0)` inserted before `(hz : ord z = -1)`
  ([line 220](../../lean-pressure/QS/Lib/MomentFieldDependenceSeries.lean#L220)). No other change
  to the statement.
- Caller: the only use, in `false_of_place_mw_chart`, now passes `hm0 hm`
  ([line 631](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L631)).
  - `hm0 : m ≠ 0` was already proved there, independently of the order
    ([line 609](../../lean-pressure/QS/Proofs/MomentFieldDependenceState.lean#L609)): `D m ≠ 0`
    for the state derivation, and derivations kill `0`.
- Why `z ≠ 0` is needed: `IsOrder` constrains only nonzero inputs and results, so `ord 0` is
  arbitrary and `ord z = -1` does not exclude `z = 0`. For `z = 0` the normalization
  `coef (-1) z = 1` contradicts additivity, which forces `coef (-1) 0 = 0`.
  - The first report inferred "`z` transcendental over `k`, since `ord z ≠ 0`". That inference
    silently used `z ≠ 0` and was invalid as stated.
- Docstrings were rewritten to match: the lemma docstring (hypotheses plus a five-step proof
  outline) and the module header of `MomentFieldDependenceSeries`.
- A stale comment was fixed: the overview of `MomentFieldDependence.lean` called
  `exists_order_pole` "open". It is proved (lane M218, `exists_isOrder_pole`); the review noted
  this.

## The corrected open lemma and its argument (reviewed)

Statement in words:
- Hypotheses:
  - `F ≤ K` is finitely generated over `ℝ` and contains `i` (`i² = -1`), `r` (transcendental over
    `ℝ`) and `z ≠ 0`.
  - Every element of `F` is algebraic over `ℝ(i, r, z)`.
  - `ord` is an order of `K` that vanishes on the nonzero elements of `ℝ(i, r)`, with
    `ord z = -1`.
- Conclusion:
  - A field `κ ⊇ ℝ` with a derivation `δ`.
  - Coefficients `coef : ℚ → F → κ` satisfying `IsSeriesCoef`, normalized by `coef (-1) z = 1`,
    with `δ (coef 0 r) = 1`. All coefficients are algebraic over `ℝ(coef 0 i, coef 0 r)`.
  - Maps `∂_r, ∂_z : F → F` with:
    - the chain rule `D f = D r ∂_r f + D z ∂_z f` for every derivation `D` of `K` killing `ℝ`
      and `i`;
    - `coef q (∂_r f) = δ (coef q f)`;
    - `OrdGe ord (∂_z f) (ord f + 1)` for `f ≠ 0`.

Why open: Mathlib has no Newton–Puiseux theorem. The lemma is general field theory: it contains no
mixed-arc equations.

I re-checked the outline in the docstring. Write `k = ℝ(i, r) ≅ ℂ(r)`.

1. `z ≠ 0` and `ord z = -1 ≠ 0` make `z` transcendental over `k`: a nonzero element algebraic
   over `k` has order `0` (`IsOrder.ord_eq_zero_of_isAlgebraic_of_mem`, `MomentFieldValuationBridge`).
   So `F/k(z)` is finite separable, and `F` is a function field of one variable over `k`.
2. On `F`, `ord` is a nontrivial valuation trivial on `k`, so it is discrete with value group
   `(1/e)ℤ`, since `-1` is a value.
   - Completion: `k_v((π))`. In characteristic 0 the coefficient field `k_v` can be chosen to
     contain `k`, and `k_v/k` is finite.
   - Write `z⁻¹ = u π^e` with `u` a unit. Embedding `k_v → k̄` and taking an `e`-th root of `u`
     gives `t` with `t^e = z⁻¹` and `F ↪ k̄((t))` over `k`.
   - In this embedding, `ord` is the `t`-order divided by `e`.
3. Set `κ = k̄` and let `coef q f` be the coefficient of `t^{eq} = z^{-q}` (zero unless `eq ∈ ℤ`).
   - The `IsSeriesCoef.mul` clause also holds when `ea ∉ ℤ` or `eb ∉ ℤ`: both sides are then 0.
   - `δ` is the unique extension of `d/dr` from `k` to `k̄`.
4. Coefficientwise `δ` and `d/dz = -(1/e) t^{e+1} d/dt` are derivations of `k̄((t))`. On
   `i, r, z` they agree with the coordinate derivations of `k(z)`, hence on `F` by separability.
   - So `∂_r` acts coefficientwise, and `∂_z` raises the `t`-order by at least `e`, i.e. `ord`
     by at least 1. `∂_z f = 0` is allowed through `OrdGe`.
5. Chain rule: `D|_F` and `D r ∂_r + D z ∂_z` are derivations `F → K` that agree on `ℝ, i, r, z`,
   hence on `F` by separability.

I found no further gap. The values of `ord 0` affect no other clause: `OrdGe` holds for `0` by its
left disjunct, and `lead`/`low` assume `f ≠ 0`.

The lemma differs from M222's open `exists_puiseux_order` (`MomentFieldPuiseux`):
- That lemma constructs a place, and its algebraic-independence hypotheses already exclude zero.
- This one starts from a given place.
A common Newton–Puiseux library would close both.

## What is proved (all without `sorry`)

This is unchanged from the [first report](result_initial.md#L43), and the review confirmed it with
its
[table](REVIEW_initial.md#L132):
- `IsChart.false`, with the affine case X156 (12) and the square-root case X156 (13)–(15);
- `false_of_subfield` and `IsMixedArcState.false_of_chart`;
- `isAlgebraic_over`, `ord_trivial_adjoin_I`, `false_of_bounded_Y` and `W_coef_data`.

## Route

There is no change from the [first report](result_initial.md#L65):
- "Compare at `r = ∞`" becomes polynomial identities in `ρ = coef₀ r`, refuted by `δ`.
- The square-root case uses only top coefficients of `Y`. The review checked this comparison.

## Frozen statements

No changes proposed. No frozen file was touched. The edits are confined to lane modules and to
comments in `MomentFieldDependence.lean`.

## Noticed

- `hE : 0 < E` is not needed in `false_of_place_mw` (linter warning, unchanged).
- Library statements over `IsOrder` that use `ord x` as a hypothesis should also assume `x ≠ 0`,
  because `ord 0` is unconstrained.
- `IsSeriesCoef` plus `IsDotCoef` is a small reusable interface for leading-coefficient arguments.
