# M203 result: companion 04 `QS.AxialStrength`

**GAP: none.** No gap found in the source. Its X72 v5 step is replaced here by a shorter argument
(see "Route").

## Statements

| statement | status |
|---|---|
| `QS.AxialStrength` (04), proof `QS.AxialStrength.proof` in `lean-pressure/QS/Proofs/AxialStrength.lean` | **proved**, no `sorry` anywhere in its dependency tree |

- `#print axioms QS.AxialStrength.proof` gives `[propext, Classical.choice, Quot.sound]`.
- `swarm/sw lean-pressure M203 check.sh` gives PASS on the last commit: 0 forbidden hits, and the
  row `QS.AxialStrength.proof frozen proved`.
- No named `sorry` lemma remains. The witness `AxialStrength_witness` was left to its own lane.
- No frozen file was changed. Helper modules, all in namespace `QS.Axial` and all sorry-free:
  `AxialStrengthLeaves`, `AxialStrengthAxis`, `AxialStrengthCurve`, `AxialStrengthTangent`,
  `AxialStrengthCore`, `AxialStrengthFlow`.
- Library used: M194 `QS.Lib.Vector3`, `QS.Lib.FrenetCross`, M198 `QS.Lib.SmoothFlowBasic` (local
  flow with continuous dependence, uniqueness).

## Route (notation `F = |B|²`, `G = B·∇F`, `Z_F = B × ∇F`)

1. **Undivided identity.** Apply `dF` to `F K = A B + a ∇s × B` and use `K F = 0`. This gives
   `A(s) G + a(s) Z_F s = 0` on the punctured solid, with no division (`pairing_mul_add_speed_mul`).
2. **Pressure** (`pressure_critical_on_axis`, `pressure_eq_on_axis`). `dp = 0` on Γ:
   from each core point, two opposite rays meet every small leaf, and `p` is constant on leaves.
   `p` is constant on Γ by `B·∇p = 0` along the axis orbit. This step is independent of the action
   and of `G`.
3. **Pairing near the core** (`pairing_eventually_ne_zero`), proved **before** and
   **independently of** `G = 0`.
   - Suppose `A = 0` on arbitrarily small leaves. Then `Z_F` is tangent to those leaves.
   - Tangency lemma `cross_field_eq_zero_of_tangent_leaves`: a continuous `Z` tangent to arbitrarily
     small leaves is parallel to `B` on Γ. Proof: a maximum principle for
     `φ = ⟨w, y−x₀⟩ − M|y−x₀|²` on `inside t ∩ closedBall`, with Lagrange multipliers from Mathlib.
   - At a curved point of the axis, force balance and `dp = 0` show that `Z_F` is not parallel to `B`
     (`cross_drift_field_ne_zero`). This is a contradiction.
4. **`G = 0` on Γ** (`field_strength_eq_zero_on_axis`). Steps 1 and 3 give the potential form
   `G = k(s) Z_F s` below some `t₁`, with `k = −a/A` continuous.
   - **Curved points** (`field_strength_eq_zero_of_potential_curved`). Two-sign maximum principle
     (`exists_leaf_fderiv_pos` for `±Z_F`): every small leaf has points near `x₀` with `Z_F s > 0`
     and others with `Z_F s < 0`. Since `G = k(t) Z_F s` on that leaf, `G` takes both signs (or 0)
     near `x₀`, so `G(x₀) = 0`.
   - **Straight arcs** (`AxialStrengthFlow`). Set `R = ∫_{t₁} k` and `ρ = R∘s`, so `Z_F ρ = G`
     off the core.
     - (i) `potential_cauchy`: the integral curve of `Z_F` from a curved point `a` leaves Γ at once,
       because `Z_F(a) ⊥ B(a)` and Γ has a tangent cone at `a`. Along this curve `R∘s` is Lipschitz,
       since `|G|` is bounded there. By intermediate values its labels fill a whole end of `I`. So `R`
       is Cauchy at the core end.
     - (ii) At a point `x₀` inside a straight arc, `Z_F = 0` on the arc. By continuous dependence and
       compactness, integral curves from nearby off-core points stay near `x₀` for a fixed time `τ`.
       By backward uniqueness at rest points they never reach Γ. Along them `ρ` changes by
       `τ G(c) ≈ τ G(x₀)` (mean value theorem), while `R` varies less at small labels. Hence
       `G(x₀) = 0`.
   - Limits of curved points follow by continuity.
5. **Axial data from `G = 0`** (`hasAxialStrength_of_field_strength_eq_zero`).
   - `F = F₀` on Γ.
   - `∇F = 2 DB·B = 2F₀ c` (force balance and `dp = 0`).
   - A curved point exists: with a constant tangent, `⟨T₀, γ⟩` would increase strictly along the
     closed orbit.

### Departures from the source

- **Pairing (step 3).** X162 §2 says "Z_F would preserve each of them and its flow moves a off the
  axis". Here this is replaced by a maximum principle with Lagrange multipliers, and no flow is used.
  The pairing lemma also no longer uses `G = 0` or the axial data.
- **`G = 0` (step 4).** X72 v5 (S6 App. C, X72/REVIEW verdict 5) is proved in the source with the
  coarea formula, the divergence theorem for `G Z_F`, a `B`-invariant leaf measure and the
  exponential bound on `v`. Here it is replaced by the potential form `G = k(s) Z_F s` and
  - a maximum principle at curved points,
  - short integral curves of `Z_F` at straight arcs.

  No integration over leaves is used.
- **Order.** The source proves `F` constant before `A ≠ 0`. Here `A ≠ 0` comes first, and it is used
  to divide.
- The source's two-term form `Z_F s = C(s) G` with arbitrary `C` is not proved at straight arcs. It is
  not needed, because 04 only uses `C = −A/a` with `A ≠ 0`, which is the potential form.

## Items of the brief

- **Scope.** The input is any action on `U \ Γ` (`IsRegularAngularAction (U \ Γ) …`). The proof
  uses no action data across the axis and no label there. `s` is used only on `U \ Γ`, and
  `inside t` is used only as the filling defines it.
- **Constant pressure** is included. `p` enters only through force balance, smoothness and constancy
  on leaves. No hypothesis needs `p` to be nonconstant.
- **Uses of estimates on the small leaves.** All are qualitative: no bound on `∇s`, leaf areas or
  volumes is used.
  - (a) `pressure_critical_on_axis`. Opposite rays meet each leaf `t ≤ t₁` (`exists_leaf_on_ray`,
    from `frontier (inside t) ⊆ leaf t`, `enclosed`). It uses only that `p` is constant on leaves.
  - (b) Pairing tangency lemma. Uses `eventually_disjoint_inside` (from `shrinking`) and, on
    `inside t ∩ closedBall` for small `t`, compactness of leaves and `∇s ≠ 0` for the multiplier.
  - (c) Curved points. Same as (b) with two signs (`exists_leaf_fderiv_pos`), on leaves below
    `min(t₂, t₃, t₁)`.
  - (d) Straight arcs and the Cauchy step. Use only that `inside t` is a neighbourhood of Γ
    (`enclosed`), `s '' (U\Γ) = I`, and smoothness of `s` off Γ.

## Proposed changes to frozen statements

None.

## What I noticed

**Hypotheses of 04 that are not needed.**
- From `IsRegularAngularAction`, only these are used: `decomposition`, `strength_deriv`,
  `no_common_zero`, and continuity of `A, a` on `I` (from `pairing_smooth`, `speed_smooth`).
  - So 04 holds for any field `K` on `U \ Γ` with `F K = A(s) B + a(s) ∇s × B` and `K F = 0`, where
    `A, a` are continuous on `I` with no common zero.
  - More simply, it holds for any such `A, a` with `A(s) G + a(s) Z_F s = 0` on `U \ Γ`.
  - The circle action, orbits, orientation, invariances, `[K,B] = 0`, `div K = 0`, the primitive
    and `radial` are not used.
- From the filling, these are not used: `solid`, `angular`, `label.tangent` (`B·∇s = 0`),
  `label.connected` and `equilibrium.solenoidal`.

**Stronger conclusions.**
- `A ≠ 0` on small leaves holds without `G = 0`.
- `dp = 0` on Γ holds for every filling, with no action.
- `∫ a/A` converges at the core end of `I` (`exists_limit_integral_speed_div_pairing`). This is the
  continuous extension of 05's `ρ`, since `dρ = (a/A) ds` off the core.
- X72 v5 holds in potential form for any `k` with an antiderivative
  (`field_strength_eq_zero_of_potential`).

**Lemmas worth reusing (05–07).**
- `AxialStrengthLeaves`: `frontier_inside_subset`, `eventually_disjoint_inside`, `dense_compl_core`,
  `exists_leaf_near`, `exists_leaf_on_ray`, `two_rays`, `fderiv_eq_zero_of_leafwise` (a function
  constant on Γ and on each small leaf has zero differential on Γ; 05's `dρ|Γ = 0` and `dΨ|Γ = 0`
  follow this pattern once differentiability is known).
- `AxialStrengthAxis`: `eq_on_axis_of_fderiv_field_eq_zero`, `fieldCurvature_eq_general`,
  `inner_fieldCurvature_field`, `gradient_strengthSq_eq`, `cross_drift_field_ne_zero`,
  `exists_curved_on_axis`.
- `AxialStrengthCurve`: `closedCurve_exists_int_of_eq`, `closedCurve_tangent_cone`,
  `axis_tangent_cone`.
- `AxialStrengthTangent`: `cross_field_eq_zero_of_tangent_leaves`, `exists_leaf_fderiv_pos` (maximum
  principles near the core for any continuous field).
- `AxialStrengthCore`: `pairing_mul_add_speed_mul`, `pressure_critical_on_axis`,
  `hasAxialStrength_of_field_strength_eq_zero`, `pairing_eventually_ne_zero`,
  `field_strength_eq_zero_of_potential_curved`, `field_strength_eq_zero_of_speed_zeros` (no longer
  used by 04).
- `AxialStrengthFlow`: `drift_eq_zero_of_straight`, `hasDerivAt_potential_comp`,
  `exists_potential_slope`, `potential_cauchy`, `field_strength_eq_zero_of_potential(_straight)`,
  `action_potential`, `integral_speed_div_pairing_cauchy`,
  `exists_limit_integral_speed_div_pairing`, `exists_limit_of_cauchy_lower`.

**Not covered here, for 05.**
- Curvature positive at **every** core point. The source gets it by transporting `dF ≠ 0` with the
  extended action. On a straight arc `Z_F = 0` and `∇F = 0`, and nothing in 04 excludes such arcs.
- Smoothness of `ρ` across Γ.

**Bookkeeping.** Two early NOTES status times (06:55, 07:32) were wrong guesses; the real times were
about 05:55 and 06:00. A later status line corrects this.
