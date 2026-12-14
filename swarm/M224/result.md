# M224 result

**No GAP.** The 09 witness `QS.ZeroHessianMoments_witness` is proved except for two named
`sorry` lemmas:
- `exists_meridianLabel`, the convergent label of X154 at `k = 2`;
- `exists_rotChart_of_star`, the equivariant leaf chart. This is M214's `rotChart_*` for this
  label.

The frozen statement is unchanged. The field, the pressure, all signs, both `ε = ±1` and the shear
choice `m ≡ 1` are used as stated.

`check.sh` passes at the last commit (see `check.txt`). Its row reads:
- `QS.ZeroHessianMoments_witness.proof`, `frozen`, sorry: `QS.ZeroMomentExample.exists_meridianLabel`,
  `QS.ZeroMomentExample.exists_rotChart_of_star`.

## Per statement

| # | statement | result |
|---|-----------|--------|
| 09 | `QS.ZeroHessianMoments_witness` | proved except two named `sorry` lemmas (below) |

## The witness

`p = p₀ − 32v³/3` and `Ψ = εv²`, with field `B = rankOneField Ψ = (K × ∇Ψ + K)/R²` and
`K = e_z × x`. The label is `v = f(R², z)`, `A = 1`, `a(t) = 2εt`, `F₀ = A₀ = 1`, `Ψ₀ = 0`,
`η(l) = (cos l, sin l, 0)`, the period is `2π` and `m ≡ 1`. The moments are `E = 1/4`,
`λ₀ = γ = 0`, `(α, β) = (4ε, −4ε)` and quartic `(a₄, …, e₄) = ε(4, −2, 4/3, −1, 1)`.

The solid is `{0 < R², (R² − 1)² + z² < r², v < b}` with `b = r²/16`, for `r` small.

Proved, all in new modules `QS/Proofs/ZeroMomentExample*` (namespace `QS.ZeroMomentExample`):

| module | content |
|---|---|
| `Label` | `IsSignedLabel` (what X154 gives in space), `SignedSolid`, `SignedCharts` |
| `Circle` | `η`: unit speed, `k = 1`, `N = −η`, `L = e_z`, `τ = 0`, closed, range `Γ` |
| `Field` | `B` smooth, `B·K = 1`, `B = K` on `Γ`, rotation equivariance |
| `Balance` | `curl B = 16εvK`, `(curl B) × B = ∇p` (needs `ε² = 1`); `div rankOneField Ψ = 0` for every `C²` `Ψ` off the axis; `IsEquilibrium` |
| `Current` | `λ = 16εv/F`, `λ = dλ = 0` on `Γ`, `V = e_z` on `Γ`, `d(Vλ)(w) = 32ε w₂` on `Γ` |
| `Quartic` | `iteratedFDeriv` on the diagonal is the iterated directional derivative; `D⁴(εv²)[d⁴] = 6ε(D²v[d,d])²` where `v = dv = 0` |
| `Moments` | `HasPhysicalMoments` with the data above, for every `ε` |
| `Filling` | rank-zero signature, regular label, extended action (M206's `isRegularAngularAction_rot`), `IsAngularFilling`, `HasCoreData` |
| `Meridian` | `mer x = (R², z)`; `curl rankOneField(g ∘ mer) = ((4t g_tt + g_zz)/t) K`; meridian label ⇒ `IsSignedLabel` |
| `Star` | Taylor star data from the Hessian (`exists_starData`); every field of `SignedSolid` except the solid torus and the connected leaves (port of M214's `rankOneGeometry_of_star`) |
| `Chart` | the meridian section is a smooth disk (`exists_meridianChart_of_star`, port of M228's `CoreControlMeridian`) |
| `Leaf` | from an equivariant leaf chart: toroidal row `(1, 2εt)`, phase `(1, 0)`, varying strength for small `r`; assembly `IsMeridianLabel.exists_signedSolid` |

## Remaining open lemmas

### `exists_meridianLabel` (`ZeroMomentExampleMeridian`)

```lean
theorem exists_meridianLabel : ∃ (D : Set (ℝ × ℝ)) (f : ℝ × ℝ → ℝ), IsMeridianLabel D f
```

`IsMeridianLabel D f` states X154 (88) at `k = 2` for `Ψ = f²` in the coordinates `(t, z) = (R², z)`,
where `Δ* = 4t∂ₜₜ + ∂zz`:
- `D` is open, contains `(1, 0)` and lies in `t > 0`;
- `f` is smooth on `D`;
- `4t ∂ₜₜ(f²) + ∂zz(f²) = 16 t f` on `D`;
- `f(1, 0) = 0`, `df(1, 0) = 0` and `D²f(1, 0)(a, b) = a₁b₁/2 + 2a₂b₂`, which is `v = (R − 1)² + z² + O₃`.

**Why it is open.** It is X154 (87)–(89). The unique formal solution `v = x² + y² + w` of (89),
with `G = 8(1 + x)²`, converges by the majorant series and the analytic implicit function theorem.
Neither is in Mathlib in usable form.

**How it is used.** With `v = f ∘ mer`:
- `IsMeridianLabel.isSignedLabel` gives `curl B = 16εvK` (force balance) and the 2-jet on `Γ`
  (signature, `α`, `β`, quartic);
- the Hessian at `(1, 0)` gives the whole small solid.

Only the PDE, smoothness and the 2-jet at the core are used.

### `exists_rotChart_of_star` (`ZeroMomentExampleLeaf`)

```lean
theorem exists_rotChart_of_star (h : IsMeridianLabel D f) (hs : IsStarData D f r b) {ε : ℝ}
    (hε : ε = 1 ∨ ε = -1) {t : ℝ} (ht : t ∈ Set.Ioo 0 b) :
    ∃ X : ℝ × ℝ → E3, LeafRotChart (leaf (mSolid f r b \ Γ) (fun x => f (mer x)) t)
      (rankOneField (prim ε fun x => f (mer x))) (fun x => f (mer x)) X
```

`LeafRotChart` is M214's `Axi.IsRotChart` for the field `B` and the label `v`. It asks for a chart
of the leaf `v = t` that is:
- `C¹`, onto the leaf, with fibers exactly the `2π` shifts, and an immersion;
- equivariant, with the rotation as longitude translation (`HasAngularOrbit … X 1 0 1`);
- of constant poloidal Boozer row `(B·X_θ, ⟨∇v, B × X_θ⟩/|∇v|²)`.

It is stated for every star data `(r, b)`. No smallness is needed.

**Why it is open.** It is M214's `rotChart_*` for this label. M228 proved those for M214's `Axi`
(`CoreControlLevel`, `CoreControlLeaf`, about 750 lines). The same construction applies:
- On the leaf, `B = (c K × ∇v + K)/R²` with `c = 2εt ≠ 0`, the rotational field of the
  primitive `c v`.
- The level curve is given by its smooth polar radius. It comes from `IsStarData.star` and the
  implicit function theorem (M208's `CoreAction.exists_implicit_root`, as in M228).
- The meridian weight `w = −μ(N + 1)/N` has the sign of `c`. For `ε = −1`, use the weight `−w`
  in M192's `reparam`.
- The drift is `G θ = βθ − ∫₀^{aθ} μ`.

The port replaces `A.Pv`, `A.Zv` by `c·pt f`, `c·pz f` along the level. It did not fit in this
lane's time.

**How it is used.** `signedCharts_of_rotChart` turns such a chart into the `SignedCharts`
representation:
- the toroidal row `(1, 2εt)` is proved: `B·K = 1` and `B × K = ∇(εv²)`;
- the phase `(1, 0)` is proved;
- the varying strength is proved: for `r ≤ r₀`, `|B| ≤ 1` at the outer midplane point and
  `|B| > 1` at the inner one, from `‖df(c₀ + k)‖ ≤ M‖k‖`.

`IsMeridianLabel.exists_signedSolid` then gives:
- the connected leaves (the range of the chart);
- the hypothesis `hrep` of M206's `isRegularAngularAction_rot`, hence `IsAngularFilling` and
  `HasCoreData`.

## Route departures

- **Label in space.** The label is reached from its meridian form, not posited in space. The
  open lemma is the plain PDE in `(t, z)`. The formula `curl rankOneField(g(R², z)) =
  ((4t g_tt + g_zz)/t) K` (`curl_rankOneField_mer`) turns it into the spatial current
  `curl B = 16 v K`.
- **Assembly.** It follows M214's rank-one assembly (`RankOneGeometry`, `rankOneGeometry_of_star`,
  `IsRotChart.rep`) with label `v` instead of the primitive.
  - The leaves are levels of `v`, not of `Ψ = εv²`.
  - `SignedCharts` allows a general `M`, `N`, `ε₀`. The proof uses `(1, 0, 1)` for both signs.
- **Star data.** M214 checked `IsStar` and `IsBoundary` by explicit inequalities. Here they come
  from the Hessian at the core:
  - `df(c₀ + k)k ≥ ‖k‖²/4` from the little-o derivative of `df`;
  - `f(c₀ + k) ≥ ‖k‖²/8` by monotonicity along rays;
  - `b = r²/16`.
- **Varying strength.** M214 used an explicit bound `4Ψ_t² ≤ s/(1 + s)`. Here it is
  `‖df(c₀ + k)‖ ≤ M‖k‖` with `r ≤ min(δ/2, 1/2, 1/(36M² + 1))`.
- **Meridian chart.** It is M228's `CoreControlMeridian` with `A.g` replaced by `f`.
  - The generic inverse step `exists_smooth_inverse` is repeated from M228's `CoreControlInverse`.
    It depends only on Mathlib's inverse function theorem, audited.
  - M228 is not merged into this branch. After the merge, the copy can be replaced by
    `QS.CoreControl.exists_smooth_inverse`.
- **Quartic.** On the diagonal, `iteratedFDeriv` is written as iterated directional derivatives
  (`iteratedFDeriv_eq_dirD`). This gives `D⁴(εv²)[d⁴] = 6ε(D²v[d, d])²` without multilinear
  algebra.

## Proposed changes to frozen statements

None.

## Noticed

- `HasPhysicalMoments` holds for every real `ε`. Only force balance needs `ε² = 1`.
- `α`, `β` and the quartic depend only on the 2-jet of `v` on `Γ`. The solid needs only the
  Hessian. No higher coefficient of X154's series enters the witness.
- `div rankOneField Ψ = 0` for every `C²` `Ψ` off the axis (`divergence_rankOneField`).
- The formula for `curl rankOneField(g(R², z))` holds for every smooth `g` and is reusable. M214's
  `Axi` computations are the polynomial case.
- For any primitive of the form `Φ(v)`:
  - the toroidal Boozer row is `(1, Φ'(t))`, since `B × K = ∇Ψ`;
  - the strength is `(1 + |∇Ψ|²)/R²`.
- M214's star solid and M228's meridian chart need only the following of the primitive:
  - smoothness near the closed disk;
  - the value at the core;
  - the star and boundary inequalities.

  `ZeroMomentExampleStar` and `ZeroMomentExampleChart` are that generic version, in
  `f : ℝ × ℝ → ℝ`. A generic leaf chart would close both lanes' open geometry.
- Memory: under the 4 GB cap the full build killed `QS.Lib.PressureQuarticStagePuN` (exit 137)
  when two modules ran in parallel. Building that module alone, and running `check.sh` with
  `LEAN_NUM_THREADS=1`, passes (ORCH's advice).
- `$TMPDIR` is shared between sessions on this machine. Temporary logs need lane-unique names.
