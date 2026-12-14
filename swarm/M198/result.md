# M198 result · Smooth dependence of local flows

**No GAP.** No proposed change to frozen statements. The open lemma `QS.JointBoozer.flow_smooth`
is proved, so companion 01 (`QS.JointBoozerAtlas.proof`) is now proved.

## Status (`swarm/sw lean-pressure M198 check.sh`: PASS, exit 0, on commit 03e543d)

| statement | status |
|---|---|
| `QS.JointBoozer.flow_smooth` (`QS/Proofs/JointBoozerFlow.lean`, the named open lemma) | **proved**: `:= QS.SmoothFlow.flow_smooth hΩ hW hT hγ h0` |
| `QS.JointBoozerAtlas.proof` (01) | **proved** (check status table; `#print axioms`: `propext`, `Classical.choice`, `Quot.sound`) |
| `QS.JointBoozerAtlas_witness.proof` | **proved** (unchanged; same three axioms) |

Check details: register and hashes 78 rows, 48 frozen, all match. Forbidden constructs: 0 hits.
The build exits 0. The 20 declarations that use `sorry` are all stubs outside M196/M198 files. The
axiom audit covers 2217 declarations and finds only the allowed ones. No `sorry` occurs in
`QS/Lib/SmoothFlow*.lean`, `QS/Tests/SmoothFlowTests.lean` or `JointBoozerFlow.lean`.

Edited outside the new library: only `JointBoozerFlow.lean`, namely the import of
`QS.Lib.SmoothFlowGlobal`, the proof of `flow_smooth` and its two comments. No frozen file changed.

## The library (`lean-pressure/QS/Lib/SmoothFlow*.lean`, namespace `QS.SmoothFlow`)

The library depends only on Mathlib and ports nothing from `lean/`.
`IsFlow W Ω ψ a b N` means: for `x ∈ N`, `ψ (0, x) = x`, and for `τ ∈ (a, b)`,
`ψ (τ, x) ∈ Ω` and `∂τ ψ (τ, x) = W (ψ (τ, x))`. Its conclusion is exactly the shape that
`flow_smooth` requires.

| file | main results |
|---|---|
| `SmoothFlowBasic` | `eqOn_Ioo_of_ode`, `eqOn_Icc_of_ode`: uniqueness for a field that is `C¹` near the trajectories, with no global Lipschitz bound. `IsFlow.eqOn` says two flows agree on a common domain. `exists_local_flow`: a continuous local flow near `p ∈ Ω` with values in `Ω` (Picard–Lindelöf through Mathlib's `FunSpace`, keeping the ball bound that Mathlib's existence theorems drop). `IsFlow.neg_time` reverses time. |
| `SmoothFlowDeriv` | **Variational equation.** `hasFDerivAt_flow_snd`: if `M` solves `∂τ M = DW(ψ) ∘ M`, `M(0, x) = 1` (`IsVariation`), then `M (τ, x)` is the derivative of `x ↦ ψ (τ, x)`. This needs only `W ∈ C¹` and `ψ` continuous. `hasFDerivAt_flow` gives the joint derivative `(s, v) ↦ s • W(ψ) + M v`. |
| `SmoothFlowLocal` | `exists_local_flow_contDiff n`: a `C^n` local flow near every point, by induction on `n` through `varField W (y, M) = (W y, DW(y) ∘ M)` on `E × (E →L[ℝ] E)`. |
| `SmoothFlowGlobal` | **Continuation.** `step_flow` is one continuation step. `exists_flow_along n` gives a `C^n` flow on `(-δ, T+δ) × N` along a compact trajectory (supremum argument). `contDiffOn_of_isFlow n`: every flow of a smooth field on `(a, b) × N` (`a < 0 < b`, `N` open) is `C^n` there. `flow_smooth` is the requested theorem. |
| `SmoothFlowProps` | `contDiffOn_infty_of_isFlow`. `IsFlow.add_time`: the group law. `IsFlow.first_integral`: if `DF(y)(W y) = c` on `Ω`, then `F (φ (τ, x)) = F x + c τ`; take `c = 1` for a label along `∇s/|∇s|²`, `c = 0` for a conserved quantity. |
| `SmoothFlowVariation` | `isVariation_fderiv`: the derivative `D_x φ` of a flow solves the variational equation. With `hasFDerivAt_flow_snd`, the variational equation characterises the derivative. |
| `SmoothFlowBox` | `fderiv_flow_zero`: the strict derivative at time 0 is `(s, v) ↦ s • W x + v`. `flow_box`: `X (t, v) = φ (t, p + L v)` has strict derivative `(s, v) ↦ s • W p + L v` at `(0, 0)`. Mathlib's `HasStrictFDerivAt.toPartialHomeomorph` then gives the local product of an orbit and a section. |

**Concrete tests of the hypotheses** (`QS/Tests/SmoothFlowTests.lean`). `flow_smooth` is applied to
three explicit trajectories:
* `W x = x` on `ℝ` along `exp` on `[0, 1]`;
* the rotation `(x, y) ↦ (-y, x)` along `(cos t, sin t)` on `[0, 2π]`, a long trajectory that needs
  the continuation steps;
* `W x = x⁻¹`, smooth only on `Ω = (0, ∞)`, along `√(1 + 2t)` on `[0, 1]`.

## Route, and where it departs from the plan

The plan (`implementation.md`, Flows and action) offers two routes: a Banach implicit function
theorem on paths, or iterating the variational system. I took the second. That route avoids
showing that superposition operators on path spaces are smooth.

1. **`C¹` with the variational equation.** Grönwall's inequality for approximate trajectories
   (`dist_le_of_approx_trajectories_ODE_of_mem`) compares `ψ (τ, x₁ + h)` with
   `ψ (τ, x₁) + M(τ) h`. The error term is a uniform first-order Taylor bound of `W` on a compact
   thickening of the trajectory, via uniform continuity of `DW` and the mean value inequality.
   Uniform closeness of nearby trajectories follows from the tube lemma
   (`IsCompact.eventually_forall_of_forall_eventually`). Joint differentiability follows from
   Mathlib's `hasStrictFDerivAt_uncurry_coprod`. Negative times use time reversal.
2. **`C^n` locally by induction.** The flow of `varField W` started at `(x, 1)` is `C^n` by
   induction. Its first component is the flow of `W`, and its derivative is the second component,
   so the flow is `C^(n+1)`.
3. **Continuation**, by a supremum over the good times in `[0, T]`. Uniqueness gives
   `φ (s, x₀) = γ s`. The local flow at `γ (sup)` then extends past the supremum.
4. **`C^∞` on one fixed domain.** The local existence time of the `C^n` flow may shrink as `n`
   grows. So the `C^0` flow along `γ` is fixed first. At each point `(t₁, x₁)` it agrees, by
   uniqueness, with the `C^n` flow along its own trajectory on `[0, t₁]`. Points with `t₁ < 0`
   use the field `-W`. This step is not in the plan's sketch.

Uniqueness everywhere comes from Lipschitz bounds on compact images, as in M196's `eq_of_ode`. No
global Lipschitz bound, completeness of the field or covering argument is used.

## Applications in regular bands, and what remains for 01

* **01: nothing remains.** M196's `local_family` (`JointBoozerLocal`) used `flow_smooth` twice:
  with `T = 1` for the transport `G(t, a)` of the frame fields on `ℝ² × E3`
  (`contDiffAt_transport`), and with `T = 0` for the base curve along `∇s/|∇s|²`
  (`exists_base_curve`). Both are now unconditional, and the status table lists 01 and its witness
  as proved. This was the plan's first acceptance item: a local smooth family (regular band
  trivialization) for 01.
* **02:** M196's `contDiffOn_orbit` (smoothness of the action given local families) no longer
  depends on any `sorry`.
* **05 (local product of an orbit and a section):** `flow_box` supplies the local diffeomorphism
  near the base point, and `IsFlow.add_time` supplies the conjugation `X (t + s, v) = φ (s, X (t, v))`.
  What 05 still needs on top is not flow theory: injectivity modulo the period `2π` (freeness and
  compactness) and the global orbit product.
* **33–35** (X172: "supporting flow, smooth section and inverse function arguments"): the flow
  part is available. Smooth sections come from Mathlib's inverse function theorem and M196's
  `LevelMap`.

## Noticed

* `flow_smooth` holds without `hT : 0 ≤ T`. For `T < 0` the identity map with
  `δ ≤ -T/2` satisfies the conclusion vacuously. The hypothesis is harmless.
* `hasFDerivAt_flow_snd` and `hasFDerivAt_flow` need only `W ∈ C¹` and a continuous flow.
  `exists_flow_along n` assumes `C^∞` for simplicity; `C^(n+1)` would do.
* `FiniteDimensional` enters through compact thickenings, through the Lipschitz bound on compact
  sets, and through completeness of `E × (E →L[ℝ] E)` for Picard–Lindelöf.
* Mathlib traps met here:
  * Mathlib's `IsPicardLindelof` existence theorems do not export the bound that keeps the solution
    in the ball, which is needed when `W` is smooth only on `Ω`. `exists_local_flow` re-derives
    it from `FunSpace.compProj_mem_closedBall`.
  * In this Mathlib, `HasDerivAt` dot-notation can resolve to `HasFDerivAtFilter` lemmas
    (`.prodMk`, `.sqrt`). Use the explicit names `HasDerivAt.prodMk` and `HasDerivAt.sqrt`.
* Reusable for 02 and 05: `isVariation_fderiv`, a step towards Liouville's formula for the
  "spatial Jacobian determinant one" of 05. Mathlib has no derivative of `det`, so Liouville
  itself would be new work. Also `IsFlow.first_integral`, `IsFlow.add_time`, `flow_box` and
  `contDiffOn_of_isFlow`.

## Files (all new except `JointBoozerFlow.lean`)

`lean-pressure/QS/Lib/SmoothFlow{Basic,Deriv,Local,Global,Props,Variation,Box}.lean`,
`lean-pressure/QS/Tests/SmoothFlowTests.lean`, edits to `lean-pressure/QS/Proofs/JointBoozerFlow.lean`.
1185 lines in total. No `axiom`, `sorry`, local instance or `set_option`.
