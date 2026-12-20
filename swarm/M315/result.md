# M315 · result

**No GAP.** `QS.CK.normalCoordinates` is proved with its statement unchanged. It has no named `sorry` and depends
only on `[propext, Classical.choice, Quot.sound]`. The 13:58 scope change replaced the brief. The 13:30 INBOX scope
(M314's existence lemma) was superseded and not attempted.

Package paths are relative to [lean-pressure](../../lean-pressure/). Branch `M315`. The last Lean commit is
`a1fde66`; it is also the last revision that was built and checked.

## Per statement

| Statement | Status | Axioms |
|---|---|---|
| `QS.CK.normalCoordinates` ([QS/Lib/CauchyKovalevskayaCurve.lean](../../lean-pressure/QS/Lib/CauchyKovalevskayaCurve.lean)) | **proved**, no named `sorry` lemmas | `[propext, Classical.choice, Quot.sound]` |

The proof uses the definitions of `QS/Lib/CauchyKovalevskaya.lean` (`Data`, `Solution`, `SolutionAt`, `jet`, ...)
but not the theorem `QS.CauchyKovalevskaya`. It therefore needs nothing from M312. With M312's proof, both open
lemmas of X320 are closed.

## Checks (README "Proof checks"; cached builds only)

- `swarm/sw lean-pressure M315 lake build QS.Lib.CauchyKovalevskayaCurve` built successfully. Its only warning is
  the `sorry` of `QS.CauchyKovalevskaya` (M312's stub on this branch). There are no other warnings.
- `#print axioms QS.CK.normalCoordinates` in `scratch/M315ax.lean` printed `[propext, Classical.choice, Quot.sound]`.
- `swarm/X320/fit.lean`, copied to `scratch/`, still typechecks with no errors.
- `check.py`'s forbidden-construct scan (`check.forbidden`) found no hits in the three CK library files.
- QS/Lib files need no register rows. No frozen file was touched. Only one line of the curve file was removed: the
  `:= sorry` (`git diff origin/swarm`).
- **Not run:** a build together with M312's current branch. A trial `git merge --no-commit M312` was made and then
  aborted, because the build was refused (see Process). By inspection, nothing clashes. M312's public helpers are
  `QS.CK.analyticAt_d₁/₂`, `d₁_eventuallyEq`, `hasDerivAt_row`, .... Mine are in `QS.CK.Tube`, and both lanes'
  `jet_congr` are private. M312 moves the definitions to `CauchyKovalevskayaDefs.lean` and re-exports them by
  `public import`. The curve file imports `QS.Lib.CauchyKovalevskaya`, so it should build unchanged. The
  orchestrator's combined check should confirm this.

## Route

This is the route of X320's docstring and result.md. With X(t,s) = γ(s) + tν(s), T = Xₛ, w = |T|²:

1. **Data.** Periodicity of `normalRHS` follows from γ, ν, γ′, ν′ being L-periodic. The derivative of the s-periodic
   w is periodic by `fderiv_comp_add_right`. Analyticity at the initial jets comes from composition, using
   `AnalyticAt.fderiv` and `AnalyticAt.deriv`, with w(0,s) = |γ′(s)|² > 0.
2. **Equation, pointwise** (`NormalCurve.normal_equation`). For φ analytic at X(q) and w(q) > 0,
   (φ∘X)ₜₜ = normalRHS(jet(φ∘X)) at q holds iff Δφ = H(y, φ, ∇φ) at y = X(q).
   - The derivatives are taken forward along the coordinate lines (`normal_jet`):
     - (φ∘X)ₜₜ = D²φ(ν,ν);
     - (φ∘X)ₛₛ = D²φ(T,T) + Dφ(Xₛₛ);
     - ∇φ = (φ∘X)ₜ ν + ((φ∘X)ₛ/w) T.
   - The rest is one polynomial certificate (`Tube.laplacian_alg`). It uses |ν| = 1, T·ν = 0, Xₛₛ·ν + T·ν′ = 0 and
     the symmetry of D²φ.
   - Clauses 2 and 3 use this lemma in opposite directions. Neither needs the inverse map for the equation itself.
3. **Uniform tube** (`Tube.exists_strip_pos`, `Tube.exists_strip_injective`).
   - Positivity of w on a strip comes from the generalized tube lemma on {0}×[0,L] and periodicity.
   - Embedding modulo L on a strip is a proof by contradiction with sequences. Reduce mod L into [0,L]² (compact)
     and use `embedded` for the limit points. The local injectivity of the inverse function theorem at (0,σ) then
     gives the contradiction.
4. **Descent.** ψ(y) := u(any preimage in the strip). It is well defined by step 3 and `PeriodicOnStrip`.
   - The image of the strip is open, because `HasStrictFDerivAt.map_nhds_eq_of_equiv` applies at every point where
     w > 0.
   - ψ is analytic because ψ = u ∘ (local inverse) near each point.
   - The equation, values and normal derivative come from step 2 through `jet_congr`, since ψ∘X = u on the open strip.
5. **Analytic local inverse** (`Tube.analyticAt_localInverse`). Pinned Mathlib has this only for 𝕜 → 𝕜. The Banach
   version follows from `OpenPartialHomeomorph.hasFPowerSeriesAt_symm`, as in Mathlib's one-variable proof.
6. **Clause 4** is `HasStrictFDerivAt.map_nhds_eq_of_equiv` at (0,s). The derivative (a,b) ↦ aν + bT is inverted
   explicitly (`NormalCurve.exists_equiv`).

## Proposed changes to statements

None. Every hypothesis of `CurveData` and `NormalCurve` is used: `regular` (w(0,s) > 0), `embedded`, both
periodicities, both analyticities, `unit`, `orthogonal`, the data's periodicity and analyticity, and `H_analytic`.

## What I noticed

- **Reusable lemmas** in [QS/Lib/CauchyKovalevskayaTube.lean](../../lean-pressure/QS/Lib/CauchyKovalevskayaTube.lean),
  namespace `QS.CK.Tube`, all without `sorry`:
  - `analyticAt_localInverse`: the analytic inverse function theorem in Banach spaces.
  - `exists_strip_injective`: a map that is periodic, embedded on the initial line and locally injective is
    injective modulo the period on a uniform strip.
  - `exists_strip_pos`: a positive continuous periodic function stays positive on a uniform strip.
  - `hasDerivAt_deriv_comp`: the second derivative of φ along a curve.
  - `d₁_eq_deriv` and `d₂_eq_deriv`: partial derivatives along coordinate lines.
  - `lin_expand`, `bilin_expand`, `vec_expand`, `frame_decomp`, `laplacian_alg`.

  M313 may want `analyticAt_localInverse` and `exists_strip_injective` to recover flux coordinates from the vacuum
  ψ (X320 result, "a separate geometric step").
- **Duplication with M312:** M312's `CauchyKovalevskayaUnique.lean` has its own `analyticAt_d₁/₂` and line-derivative
  lemmas. One copy could go once both are merged.
- **Downstream, for the unit-strength shell (an observation, not a change of plan):** in M186's shell, the field also
  satisfies ψ_ρ = ρ(K − Pρ²/2) and |∇ψ|² = ρ² − a(ψ). Along the normal (gradient) flow these give linear homogeneous
  ODEs:
  - for |∇ψ|² − (ρ² − a);
  - for ψ_ρ − f(ρ,ψ);
  - for ∇ψ·Xₘ.

  The inhomogeneous term of the second is −ρ(E1 + E2·x + E3·x²)/n² with x = ρ² (internally checked by hand, not in
  Lean). The Eᵢ are M186's three profile coefficients, and n² = ρ² − a(ψ) is the squared length of ∇ψ, from the
  eikonal equation above. The term vanishes once the profiles solve M186's ODEs. So the identification "the CK solution has unit strength" (X320: "identifying the arc
  solution, extending unit strength by analyticity") could also be done with the existing smooth-flow library
  (`QS/Lib/SmoothFlow*`) on the CK solution's flux coordinates. I did not pursue this. The user's decision is one CK
  theorem for both witnesses.

## Process

- Write/Edit to `.lean` files worked. One `python3` heredoc that edited a `.lean` file was refused, so small
  scripts went into `lean-pressure/scratch/` instead (not in git).
- The trial build after `git merge --no-commit M312` was refused. The merge was aborted (`git merge --abort`), and
  the worktree is at `a1fde66` plus this report. After that, every `swarm/sw lean-pressure` call was refused, so no
  Lean run followed `a1fde66`. That commit had already been built and checked: the build, the axioms and the X320 fit
  all ran just before it.
