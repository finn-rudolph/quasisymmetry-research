# M214 result

05 is proved. 06 and 07 are proved except for named `sorry` lemmas that give the geometry of the two
S6 rank-one controls. Four lemmas are open in total: 06 uses all four and 07 uses the two radial
ones. There is no GAP. `check.sh` passes at 273096f (see `check.txt`: 448 project files, 0 forbidden hits, build exit 0,
7502 declarations audited). Its rows read:
- 05 `frozen proved`;
- 06 `sorry: meridian_radial, meridian_vertical, rotChart_radial, rotChart_vertical`;
- 07 `sorry: meridian_radial, rotChart_radial`.

## Per statement

| # | statement | result | open lemmas (all in `QS/Proofs/CoreExampleControlsGeo.lean`) |
|---|-----------|--------|-------------------------------------------------------------|
| 05 | `QS.CoreActionExtension_witness` | proved | none |
| 06 | `QS.PrimitiveRanks_witness` | proved except named `sorry` lemmas | `meridian_vertical`, `rotChart_vertical`, `meridian_radial`, `rotChart_radial` |
| 07 | `QS.SingularDefectBounds_witness` | proved except named `sorry` lemmas | `meridian_radial`, `rotChart_radial` |

The three witness files contain only the assembled terms. The supporting work is in new modules
`QS/Proofs/CoreExample*.lean` (namespace `QS.CoreExample`). I edited no frozen module and no file of
another lane.

- **05** comes from `filling_sq`, `regular_sq_reversed`, `sqSpeed_unbounded`, `coreData_sq`
  (`CoreExampleSquare`) and M206's `hasCoreProducts_varying_sub`. All domain conditions are checked:
  - the label `s²` on `Ioo 0 (1/16)`;
  - the reversed rotation `-v`, `-K`;
  - the primitive `s + C`, with `A = -1` and `a = 1/(2√t)`;
  - the extended action with `-s - C`.
- **06 and 07, ranks 0 and 2**, are proved by computing the Hessians directly
  (`primitiveHessian_zero`, `primitiveHessian_neg_s`, `primitiveRank_neg_s = 2`; `CoreExampleRanks`).
- **06 and 07, rank one**: `hasRankOneFilling_vertical` and `hasRankOneFilling_radial` are proved
  from the four open lemmas below.

### The open lemmas

`vertSolid = vertAxi.starSolid (1/20) 10⁻⁶` and `radSolid = radAxi.starSolid (1/10) (1/20000)`.
Each is the set where `q > 0`, the meridian point `(t, z) = (R², z)` satisfies
`(t-1)² + z² < r²`, and `Ψ < b`. Each open lemma is the full proof of a named theorem stated as
follows.

- **`meridian_vertical`**:
  `∃ D, IsMeridianChart D (vertAxi.meridianSection (1/20) 10⁻⁶)`.
  `meridian_radial` is the same statement with `(1/10, 1/20000)`.
  - *Statement:* a smooth injective map of the open unit disk onto the meridian section, with
    bijective derivative.
  - *Use:* `isOpenSolidTorus_revolve` (proved) makes the solid of revolution an open solid torus.
    That gives `solid_*`, the `solid` field of `RankOneGeometry`.
  - *Why open:* the section is strictly star-shaped about `(1, 0)` (`vert_star`, `rad_star`, proved).
    Its boundary is the level `g = b` within the disk (`vert_boundary`, `rad_boundary`, proved).
    The intended proof has two steps:
    1. The implicit function theorem gives a smooth `2π`-periodic boundary radius `ρ(α)`.
    2. `y ↦ (1, 0) + σ(|y|, α)(cos α, sin α)` with `σ(τ, α) = τ(c + χ(τ)(ρ(α) - c))`, where
       `0 < c < min ρ` and `χ` is a smooth nondecreasing cutoff.

    Neither the implicit-function radius with smooth dependence nor the cutoff diffeomorphism
    exists in the project. Together they are several hundred lines of new 2D analysis, which did
    not fit in the lane.
- **`rotChart_vertical`**:
  `∀ t ∈ Ioo 0 10⁻⁶, ∃ X, vertAxi.IsRotChart (leaf (vertSolid \ Γ) vertAxi.psi t) X`.
  `rotChart_radial` is the same statement for `radSolid` with `Ioo 0 (1/20000)`.
  - *Statement:* an equivariant chart of each leaf with constant poloidal Boozer row. Equivariant
    means `X (θ, φ + v) = rotatePoint 0 north v (X (θ, φ))`. The chart must be `C¹`, have range
    equal to the leaf, have fibers exactly `SameAngle × SameAngle`, and be an immersion.
  - *Use:* `Axi.chart_of_rotChart` (proved) turns it into the `chart` field of `RankOneGeometry`.
    The toroidal row is always `(1, 1)` (`boozer_toroidal`). `‖B‖` depends only on `θ`
    (`phase_of_orbit`). Two midplane points of each leaf have different `‖B‖` (`varying_star`,
    from `vert_d0`, `rad_d0`).
  - *Why open:* write `X (θ, φ) = rot (φ + ν θ) (R θ, 0, Z θ)`. The rows then force:
    - the meridian velocity `λ (K × ∇Ψ)/√q`, with `λ = (b_θ - c_θ)√q/(|∇Ψ|² + 1)`;
    - a drift `ν' = (b_θ - c_θ)/(|∇Ψ|² + 1) + c_θ`.

    The two constants are fixed by closing the level curve in `2π` with zero net drift. This needs:
    - a periodic parametrization of a level curve that is not explicit (the same radius function
      as above, at level `t`);
    - an integral reparametrization and its inverse;
    - a periodic antiderivative for `ν`.

    I estimate this at days of work.

None of the four lemmas is in doubt. The facts that decide them are proved: the star shape, the
boundary bounds, the regularity of `Ψ` off `Γ`, compactness and the image of the label.

## GAPs

None.

## Route departures from the source

- **05: generic transformations instead of a new computation.**
  - `CoreExampleSigned` handles the reversal `Φ(σ v)`, `σ K`, `σ Ψ + C`, `σ A`, `σ a` of regular,
    extended and free actions and of action primitives.
  - `CoreExampleRelabel` relabels fillings and actions by a smooth monotone bijection of intervals
    (`IsRelabel`, `filling_relabel`, `regularAction_relabel`, `extendedAction_relabel`).
  - 05 is these two transformations applied to M192/M206's varying example with `f = (·)²`.
- **Rank-one controls: Grad–Shafranov once, in general.**
  - `CoreExampleAxisym` treats every `Ψ = c₀(R²) + c₁(R²) z² + c₂(R²) z⁴ + c₃(R²) z⁶` (`Axi`).
    It shows that `4 t Ψ_tt + Ψ_zz = t` (`Axi.GS`) gives:
    - `curl (rankOneField Ψ) = cross north`;
    - force balance with `p = p₀ - Ψ`;
    - the tangent, pairing and decomposition identities;
    - smoothness;
    - the axial Hessian.
  - `vertAxi.psi = verticalPrimitive` and `radAxi.psi = radialPrimitive` (`CoreExampleControls`).
  - `Axi.hasRankOneFilling_of` (`CoreExampleRankOneFill`) assembles `HasRankOneFilling` from a
    `RankOneGeometry` record.
- **The solid is a star-shaped sublevel set.** I do not follow X157's series for the disk. The
  solid is `{Ψ < b}` within a meridian disk of radius `r` (`CoreExampleStar`).
  - `rankOneGeometry_of_star` proves the label fields of `RankOneGeometry` from two sets of
    inequalities: the star inequality `IsStar` along rays and the boundary bound `IsBoundary`. The
    proved fields are the image, regularity, compact leaves, enclosure and shrinking.
  - Connectedness comes from the chart.
  - The inequalities are proved for both controls (`CoreExampleControlsGeo`). The radial bounds use
    `log t ≤ t - 1`, `1 - 1/t ≤ log t` and the monotonicity of `(t+1) log t + 2 - 2t`.
- **Boozer chart.** The chart is not the geometric `(meridian angle, φ)` chart. The two Boozer rows
  together would force `|∇Ψ|` to be constant on each leaf. A `θ`-dependent toroidal drift is
  necessary, as in X157's radial gauge `l = φ + f`.

## Proposed changes to frozen statements

None. All three witnesses appear to hold as stated.

## Noticed

- **Reusable for `RankOneCircle_witness`.** `UnitControl` (`QS/Defs/RankOneExamples.lean`) repeats
  the conjuncts of `HasRankOneFilling` and adds `HasPrimitiveSignature`. Available pieces:
  - `hasPrimitiveSignature_vertical` and `hasPrimitiveSignature_radial` prove the signature;
  - `rankOneGeometry_vertical`, `rankOneGeometry_radial` and `Axi.hasRankOneFilling_of` supply
    `W`, `b` and the filling;
  - that lane needs the same four open lemmas.
- **Generic lemmas worth reusing:**
  - `isOpenSolidTorus_revolve`: any solid of revolution with a smooth meridian disk chart. It
    generalizes M192's `solidChart`.
  - `Axi.boozer_toroidal` and `Axi.phase_of_orbit`: in any rotation-equivariant chart of
    `rankOneField Ψ`, the toroidal Boozer row is `(1, 1)` and the strength is a function of `θ`.
  - `IsRelabel` with `filling_relabel` and `*_relabel`, and `regularAction_signed` and
    `extendedAction_signed`: label changes and orientation reversal for any witness.
  - `finrank_range_line` and `finrank_range_plane`: ranks of the Hessian.
- **Where `d₀(1) = 0` is needed:** the star-shaped reduction (`rankOneGeometry_of_star`) uses only
  `c₀(1) = 0`. The condition `d₀(1) = 0` (`Ψ` vanishes to first order on `Γ`) enters only in
  `Axi.hasRankOneFilling_of`, through `B = K` on `Γ` and the axial Hessian.
