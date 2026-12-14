# M228 result

06 and 07 are proved. No `sorry` remains in either witness, and there is no GAP. The four open
lemmas of M214 are now proved:
- `meridian_vertical` and `meridian_radial`;
- `rotChart_vertical` and `rotChart_radial`.

`check.sh` of `lean-pressure` passes at ada2aa4 (see `check.txt`). It reports 154 rows, 0
forbidden hits, build exit 0, and 8237 declarations audited. Its rows read:
- `QS.PrimitiveRanks_witness.proof` `frozen proved`;
- `QS.SingularDefectBounds_witness.proof` `frozen proved`.

`#print axioms` gives `[propext, Classical.choice, Quot.sound]` for both witness proofs and for:
- `hasRankOneFilling_vertical` and `hasRankOneFilling_radial`;
- `rankOneGeometry_vertical`.

## Per statement

| # | statement | result |
|---|-----------|--------|
| 06 | `QS.PrimitiveRanks_witness` | proved |
| 07 | `QS.SingularDefectBounds_witness` | proved |

The four lemmas in `QS/Proofs/CoreExampleControlsGeo.lean` keep their statements. Each is now a
single application of a generic theorem about any `Axi` that satisfies `Good`, `c0 1 = 0`,
`0 < r`, `r² < 1`, `IsStar r` and `IsBoundary r b`. The controls keep the original examples,
domains and normalizations:
- the vertical control has `r = 1/20`, `b = 10⁻⁶`;
- the radial control has `r = 1/10`, `b = 1/20000`.

Only `CoreExampleControlsGeo.lean` changed among existing files. The changes are two imports,
the four lemma bodies, their docstrings and the section comment. All consumers are unchanged, and
no frozen file or file of another lane was touched.

New modules, all `QS/Proofs/CoreControl*`, about 1200 lines:

- **`CoreControlInverse`**: `CoreControl.exists_smooth_inverse`. An injective smooth map of an
  open subset of `ℝ × ℝ` with bijective derivative has a smooth inverse on its image. The inverse
  is injective with bijective derivative. The proof uses Mathlib's inverse function theorem
  (`ContDiffAt.to_localInverse`, `HasStrictFDerivAt.localInverse_unique`).
- **`CoreControlMeridian`**: `Axi.exists_meridianChart`. Let `v = (q - 1, z)`. Then
  `F = v / √(|v|² + b - g)` (`Axi.merF`) maps the meridian section bijectively onto the unit
  disk, with injective derivative. The chart is `F⁻¹`.
  - Injectivity and surjectivity reduce to one function along the ray through `y`:
    `ψ(s) = s²(1 - |y|²) + g((1, 0) + s y) - b`. It is strictly increasing by `IsStar`, and
    `IsBoundary` makes it change sign before radius `r`.
  - The derivative is `h ↦ h/√w - (w'(h)/(2w√w)) v`. It is injective because
    `2(b - g) + ∇g·v > 0`.
- **`CoreControlLevel`**: `Axi.isLevelRadius`, for every `0 < t < b`. It gives a smooth
  `2π`-periodic polar radius `ρ` of the level `g = t` about `(1, 0)`, unique in `(0, r)`
  (`IsLevelRadius`).
  - Existence comes from the intermediate value theorem on each ray, and uniqueness from `IsStar`.
  - Smoothness comes from M208's `CoreAction.exists_implicit_root` and the uniqueness.
- **`CoreControlLeaf`**: `Axi.exists_rotChart`. On the leaf `t` the chart is
  `X(θ, φ) = frame (φ + G θ) √(m₁(a θ)) 0 (m₂(a θ))`, with `m(α) = (1 + ρ cos α, ρ sin α)`.
  - `μ = g_z m₁'/(2m₁) - 2 g_q m₂'` and `N = 4 q g_q² + g_z² = |∇Ψ|²`.
  - Tangency gives `(cos α g_q + sin α g_z) · 2 m₁ μ = -ρ N`, so `μ < 0` by `IsStar`.
  - The meridian runs with weight `w = -μ(N + 1)/N > 0`, so `a = reparam w` (M192's
    `FillingExampleReparam`).
  - `G θ = β θ - ∫₀^{a θ} μ`, with `β` the mean of `μ`.
  - The poloidal row is `(β, β + κ)`, with `κ > 0` the mean of `w`. With the toroidal row `(1, 1)`
    (`Axi.boozer_toroidal`), the determinant `-κ` gives the immersion (`injective_of_boozer`).
  - Range, fibers, `C¹` and the orbit property follow M192's `chart` proofs. The meridian curve
    is generic here instead of a circle.

## Remaining open lemmas

None.

## GAPs

None.

## Route departures

- **Meridian chart.** It follows the referee's inverse construction (M214 REVIEW). It does not
  use M214's plan of a boundary radius with a smooth cutoff. No cutoff or boundary
  parametrization is needed, and the inverse function theorem is applied once, in general form.
- **Leaf chart.** It uses the referee's construction with a different parametrization.
  - The level is parametrized by the polar angle `α` through the smooth radius `ρ(α)`, not by
    arclength.
  - The weight `w dα = -μ(N + 1)/N dα` equals the referee's `(1 + |G|²)/|V| dℓ` up to the
    constant `D`.
  - The drift `G` is M192's periodic shift, `ν = G`.
  - No ODE solution and no explicit inverse of an arclength integral are needed beyond M192's
    `reparam`.

## Proposed changes to frozen statements

None.

## Noticed

- **Reusable for 12 (`RankOneDisk_witness`) and 16 (`RankOneCircle_witness`).** Their
  `UnitControl` repeats the filling conjuncts for the same `verticalPrimitive` and
  `radialPrimitive`. `rankOneGeometry_vertical`, `rankOneGeometry_radial` and
  `Axi.hasRankOneFilling_of` now carry no `sorry`. They supply `W`, `b`, the filling, the core
  data, `dΨ ≠ 0` off `Γ` and the Hessian, so those lanes need no geometry lemma. The extra
  conjuncts are `HasPrimitiveSignature` (`hasPrimitiveSignature_*`, M214) and the `RankOne.Covers`
  and disk data.
- **Generic lemmas.** These hold for any star-shaped axisymmetric primitive (`Axi` with `IsStar`,
  `IsBoundary`):
  - `Axi.exists_meridianChart`;
  - `Axi.isLevelRadius`;
  - `Axi.exists_rotChart`;
  - `CoreControl.exists_smooth_inverse`, which needs only an open subset of `ℝ × ℝ`.
- **Hypotheses actually used.**
  - The meridian chart needs `c0 1 = 0` and `b > 0` only for the center point.
  - The leaf chart uses `c0 1 = 0` only to start the intermediate value theorem on each ray.
  - Neither uses `d0 1 = 0` or the Grad–Shafranov identity.
- **Explicit Boozer constants.** On each leaf the poloidal row is `(β, β + κ)`, where `β` is the
  mean over `α` of `μ` and `κ` is the mean of `-μ(N + 1)/N`.
- **Build time.** One rebuild of `CoreControlLeaf` took 840 s of wall time, of which 45 s was user
  CPU and 4.6 min system time. The memory pressure was machine-wide. Normal builds take 5–10 s.
