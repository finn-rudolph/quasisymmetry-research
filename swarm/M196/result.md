# M196 result · Smooth joint Boozer charts (companion 01)

**No GAP.** No proposed change to frozen statements.

## Status per statement (`swarm/sw lean-pressure M196 check.sh`, PASS on the last commit)

| statement | status |
|---|---|
| `QS.JointBoozerAtlas.proof` (`QS/Proofs/JointBoozerAtlas.lean`) | proved except for the one named lemma `QS.JointBoozer.flow_smooth` |
| `QS.JointBoozerAtlas_witness.proof` (`QS/Proofs/JointBoozerAtlas_witness.lean`) | proved, no `sorry` |

Axioms (check.sh, step 4 and status table): `QS.JointBoozerAtlas_witness.proof` uses only `propext`,
`Classical.choice`, `Quot.sound`. `QS.JointBoozerAtlas.proof` uses these and `sorryAx`, which enters only
through `QS.JointBoozer.flow_smooth` (status line: `frozen sorry: QS.JointBoozer.flow_smooth`). Parts 2
(`leaf_change`, `family_change`) and 3 (fixed phase line) do not use it. Part 1 (`local_family`) is
proved from it.

### The open lemma `QS.JointBoozer.flow_smooth` (`QS/Proofs/JointBoozerFlow.lean`)

This is general ODE theory, independent of the project. Mathlib has uniqueness (Gronwall) and existence
with smoothness in time (Picard–Lindelöf), but it lacks smooth dependence on the initial point. The lemma
says that along a trajectory over `[0, T]` of a field `W` that is `C^∞` on an open `Ω` in a
finite-dimensional space, the flow exists on `(-δ, T+δ) × N` for a neighbourhood `N` of the initial point.
There it is jointly `C^∞`, stays in `Ω` and solves the ODE. ORCH assigned it to lane M198. I proved no
part of it. The statement, verbatim from `swarm/M196/NOTES.md`:

```lean
theorem flow_smooth {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    {Ω : Set E} (hΩ : IsOpen Ω) {W : E → E} (hW : ContDiffOn ℝ ∞ W Ω) {x₀ : E} {T : ℝ} (hT : 0 ≤ T)
    {γ : ℝ → E} (hγ : ∀ τ ∈ Set.Icc 0 T, HasDerivWithinAt γ (W (γ τ)) (Set.Icc 0 T) τ ∧ γ τ ∈ Ω)
    (h0 : γ 0 = x₀) :
    ∃ N ∈ 𝓝 x₀, ∃ δ > 0, ∃ φ : ℝ × E → E, ContDiffOn ℝ ∞ φ (Set.Ioo (-δ) (T + δ) ×ˢ N) ∧
      ∀ x ∈ N, φ (0, x) = x ∧ ∀ τ ∈ Set.Ioo (-δ) (T + δ),
        φ (τ, x) ∈ Ω ∧ HasDerivAt (fun τ => φ (τ, x)) (W (φ (τ, x))) τ
```

Once M198 proves it, under any name, the `sorry` becomes a one-line application and nothing else in
01 changes.

Uses (both in `QS/Proofs/JointBoozerLocal.lean`):
* `T = 1`, `E = ℝ² × E3`, `W(a, x) = (0, W_a x)` (`frameVec`, smooth on `ℝ² × V`). The transport
  `G(t, a)` is the time-one map, so it is smooth (`contDiffAt_transport`). Identification uses
  `eq_of_ode`, which is uniqueness on `[0,1]` from `C¹` alone (the trajectories have compact images).
* `T = 0` (the trajectory is the initial point). The flow of `∇s/|∇s|²` gives a smooth curve of base
  points `x_t ∈ S_t` (`exists_base_curve`).

## Route and where it departs from the source

Frame (`JointBoozerFrame`): `W(β, γ) = (βB + γ ∇s×B)/|B|²` is the tangent field with Boozer values
`(β, γ)`. In a joint chart, `DX(u)v = W(P v)` with the constant row matrix `P` (`chart_fderiv`).

1. **leaf_change** (`JointBoozerChange`). Two charts are compared by ODE uniqueness along rays
   (`eq_of_frame`, Lipschitz on the compact leaf). The period lattice then makes `P_X⁻¹P_Y` integral,
   and the reverse change makes it unimodular. The source says "the differentials agree" and uses
   covering theory implicitly; we use uniqueness.
2. **family_change** (`JointBoozerFamily`). The rows of a family are continuous in `t`. So the integral
   matrix `L_t` is continuous and hence constant on the interval (`eq_of_int_valued`). The translation
   is lifted smoothly by the inverse function theorem for `(t,u) ↦ X_t u` (`exists_smooth_preimage`).
3. **fixed phase line** (`JointBoozerPhase`). On one chart, two primitive phases agree up to sign
   (`phase_unique`, Bezout). Local constancy along a family comes from uniform continuity on the compact
   fundamental square (`phase_local`), not from the Fourier coefficients of X162. Connectedness of `D`
   then fixes the pair. Only continuity of the family is used.
4. **local_family** (`JointBoozerLocal`). Source: "local choices of origins and transported cycles give
   smooth families." We take arbitrary charts `Y_t` on each leaf and the smooth base curve `x_t`. The
   transport is `G(t, a) = Y_t(y_t + P_t⁻¹ a)`, the time-one flow of `W_a`, and it is smooth. Its set
   of periods `{a : G(t, a) = x_t}` is the lattice `P_t(2πℤ²)`. Then:
   * The inverse function theorem (`LevelMap.exists_section`) continues a basis of the lattice at `t₀`
     to smooth periods `a₁(t), a₂(t)`.
   * They stay a basis by compactness of `[0,1]²` plus local injectivity of `G` near `(t₀, 0)`
     (`eventually_lattice`) and a fractional-part argument (`isUnit_of_frac`). No homotopy or covering
     theory is used.
   * `X_t(u) = G(t, (u₁a₁(t) + u₂a₂(t))/2π)` equals `Y_t ∘ changeAngles L_t y_t` with `L_t`
     unimodular. So it is a joint chart (`isJointChart_of_periods`, from `isJointChart_changeAngles`).
5. **Witness** (`JointBoozerWitness`, `JointBoozerReparam`). Uses M192's resonant charts at radius
   `√t`. Their smoothness in `t` comes from a new general lemma on `C^∞` parametric integrals
   (`QS/Lib/ParametricIntegral.lean`, `contDiffOn_paramIntegral_infty`) plus the inverse function
   theorem for the reparametrization. A shear `changeAngles !![1,-m;0,1] 0` normalizes the phase pair.

Ports and dependencies: no general code is ported. `QS/Lib/ParametricIntegral.lean` is new and depends
only on Mathlib (`intervalIntegral.hasFDerivAt_integral_of_dominated_of_fderiv_le`). M192's
`FillingExample*` modules are used read-only. `FillingExampleCalculus` imports only `QS.Defs.Space` and
Mathlib. No later result (02 onwards) is used.

## Noticed

* Given `coefficients`, the `immersion` field of `IsJointChart` is needed at one point only. The
  differential is `v ↦ W(P v)` with a constant row matrix `P`, and `W(β, γ) = 0` only for
  `β = γ = 0`. So injectivity at one `u` means `det P ≠ 0`, which gives it at every `u`
  (`chart_det_ne_zero`, `chart_fderiv`).
* The fixed phase line needs only continuity of the families, not smoothness.
* `leaf_change` needs compactness of the leaf only for a Lipschitz bound. `eq_of_ode` shows that
  uniqueness needs no global bound.
* Part 2 uses only `C¹` of the charts (`IsJointChart.contDiff`), as frozen.
* Lemmas worth reusing (all in `lean-pressure/QS/`):
  * For 02:
    * `actionVector_change` (`JointBoozerActionVector`): for two primitive representations
      `(X, M, N)` and `(Y, M', N')` of one leaf, `DY(v)(N', M') = ε DX(u)(N, M)` whenever
      `X u = Y v`, with one sign `ε = ±1` for the whole leaf. This is the leafwise consistency in
      "Angular description and orientation". The vector depends only on the point
      (`fderiv_eq_of_eq`).
    * `angular_description_transfer`: if `K(X₀ u) = DX₀(u) k₀` and `Φ_v(X₀ u) = X₀(u + v k₀)` with
      `k₀ = ε₀(N₀, M₀)` for one primitive representation, then the same holds for every primitive
      representation `(X, M, N)` of the leaf with `k = ε(N, M)`, `ε = ±1`. This reduces the
      "Angular description" of 02, and its check in the witness, to a single chart per leaf.
    * Frame identities (`JointBoozerFrame`): `inner_frameField` (`B·K = A`),
      `cross_frameField` (`B × K = a ∇s`), `inner_gradient_frameField` (`K s = 0`),
      `normSq_smul_frameField` (`F K = A B + a ∇s × B`), for `K = W(A, a)`.
    * `sign_const_of_family`: if a continuous `K` is `± DX_t(u) k` on every leaf of a joint family on
      a connected open set, one sign works on the whole set (the orientation clause of 02).
    * `strength_add_actionVector`: `|B|` is invariant along `(N, M)` in a chart with primitive
      phase `(M, N)`.
    * `phase_change_pair`: the explicit pair `(M L₀₀ - N L₁₀, N L₁₁ - M L₀₁)` after a change.
    * `hasDerivAt_chartFlow`: in a chart, the flow of `W_a` is `u ↦ u + τP⁻¹a`. This is the action
      `Φ_v(X u) = X(u + v k)`.
    * `fderiv_angleStep`, `chart_fderiv`, `chart_rows` (canonical rows `rowB`/`rowC`).
    * `contDiffAt_rowB`, `contDiffAt_rowC`: the rows of a smooth family are smooth in `t`, as needed for
      the profiles `A, a`.
    * `LevelMap` (`JointBoozerFamily`): the inverse function theorem with the label as a coordinate
      (`exists_section`, `exists_injOn`, `exists_local_inverse`). `levelMap_of_family`.
    * `contDiffOn_orbit`: if `Φ_v(X_t u) = X_t(u + v k)` in a joint family on `D`, then
      `(v, x) ↦ Φ_v x` is `C^∞` on `ℝ × (V ∩ s⁻¹D)`. This is the smoothness of the action in 02,
      given local families.
    * `eq_of_ode`, `exists_smooth_preimage`, `isJointChart_changeAngles`, `phase_unique`,
      `phase_change`, `phase_local`, `chart_has_phase`.
  * For witnesses: `isJointChart_changeAngles` with `shear`, `contDiffOn_paramIntegral_infty`, and
    `contDiffOn_reparam_res` (the IFT reparametrization of the resonant family).
  * General: `isUnit_of_frac` (an integral 2×2 matrix with no fractional solutions is unimodular),
    `eq_of_int_valued`, `coeffs_eq_zero`, `eventually_lattice`.

## Files (all new, M196)

`QS/Lib/ParametricIntegral.lean`, `QS/Proofs/JointBoozer{Frame,Change,Phase,Family,Compose,Flow,Local,
ActionVector,Reparam,Witness}.lean`, plus the two proof files `JointBoozerAtlas.lean` and
`JointBoozerAtlas_witness.lean`. They contain no frozen-file change, no `axiom` and no local instance.
