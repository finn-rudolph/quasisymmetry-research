# M314 result

**GAP: none.** No frozen statement changed. No `sorry` inside a proof. The forbidden check (`check.forbidden`) on all
ten lane files returns `[]`.

## Statement

`unitStrengthCollar` (private lemma in `lean-pressure/QS/Proofs/FlatFrontierEstimates_witness.lean`), and with it
`QS.FlatFrontierEstimates_witness.proof`, is **proved except for named `sorry` lemmas**:

| named lemma | where | new / inherited | why open |
|---|---|---|---|
| `QS.UnitShell.Existence.meridianArc` | `QS/Proofs/UnitShellExistence.lean:108` | new | M186's closure analysis (fact [0eb11dc3], `swarm/M186/review/shell.md` §§"What must hold at the join", "Closure and shear"). It needs: analytic solutions of the normalized profile system (`3P²/4 − P'/2 = 0`, …; Mathlib has no analytic ODE existence theorem, though `QS.CK.quasilinearLocal` would give one); the closing parameter `v(e)` (a parameter integral, IVT, monotonicity); the closed meridian built from the two arc graphs and analytic across the turning points (signed square root), parametrized by arclength; and the integrable arc solution `∇φ = (f, ±√c)` (commuting lifts) near one point. This is a real-analysis project of its own. The statement mentions no Cauchy–Kovalevskaya structure: it asks only for the curve, the profile germs and a local solution that vanishes on the curve and satisfies Grad–Shafranov and unit strength. I checked it against M186's normalization (`Φ = 1`, `P = p'`, `x_- > a`, `Δ*φ = −xP − a'/2`). It is true. |
| `QS.CK.quasilinearLocal` | `QS/Lib/CauchyKovalevskayaLocal.lean:34` | inherited (M312) | Local quasilinear Cauchy–Kovalevskaya. After the last merge of origin/swarm, M312 proves `QS.CauchyKovalevskaya` from it, and M315 proved `QS.CK.normalCoordinates`. |

All other steps are proved on `[propext, Classical.choice, Quot.sound]`. In particular, `QS.UnitShell.Valid.collar`
(a valid shell gives exactly the conclusion of `unitStrengthCollar`) has no `sorry` at all.

Since the 13:58 plan, these earlier named lemmas have been proved:
- `Valid.boozer`;
- `Existence.normalFlow`, now `QS.UnitShell.Flow.normalFlow`;
- the Grad–Shafranov calculus (`Valid.divergence_B`, `Valid.balance_B`);
- `Existence.meridian`. It now follows from `meridianArc`: I proved the unit normal `ν = ±J γ'`, its orientation
  along the arc gradient, and the normal derivative `√(ρ² − a(0))`, which unit strength forces through
  `|∂_νφ|² = |∇φ|² = ρ² − a(0)` on the curve.

## Checks (README "Proof checks")

- Revision `899577b` (branch M314; origin/swarm merged at 15:52 as `852fdcf`).
- Cached build: `swarm/sw lean-pressure M314 lake build QS.Proofs.FlatFrontierEstimates_witness` reported
  `Build completed successfully (5877 jobs)`. The only `sorry` warnings are `QS/Lib/CauchyKovalevskayaLocal.lean:34`
  and `QS/Proofs/UnitShellExistence.lean:108` (`meridianArc`).
- `check.py`: register and frozen hashes match (no problems, no missing rows), and the forbidden-construct filter
  finds no hits.
- Axiom audit: `lake lean scratch/M314.lean`, not committed. It runs `#print axioms` and walks the QS constants to
  their `sorryAx` leaves.
  - `QS.FlatFrontierEstimates_witness.proof`: `[propext, sorryAx, Classical.choice, Quot.sound]`. Its leaves are
    `QS.CK.quasilinearLocal` and `QS.UnitShell.Existence.meridianArc`.
  - `QS.UnitShell.exists_valid`: the same two leaves.
  - `QS.UnitShell.Flow.normalFlow`, `Existence.unitStrength`, `Existence.assemble`: leaf `QS.CK.quasilinearLocal`
    only.
  - `Existence.meridian`: leaf `Existence.meridianArc` only.
  - `QS.UnitShell.Valid.collar`, `Valid.boozer`, `Valid.equilibrium`, `Valid.label`, `Valid.bijective_χ`,
    `Existence.unit_extend`, `Flow.exists_setup`: `[propext, Classical.choice, Quot.sound]`.
- No module of the lane imports `QS.Proofs.AngularRigidity`. Lane X315's files were not touched. No lines are over
  100 characters.

## Modules (all under `lean-pressure/QS/Proofs/`)

- `UnitShell.lean`: the interface `QS.UnitShell` (δ, L, A, p, ψ, Y) and `UnitShell.Valid`. These are the 2-D analytic
  conditions in the meridian half-plane: Grad–Shafranov, unit strength `ψ_ρ² + ψ_z² + A(ψ)² = ρ²`, and flux
  coordinates `Y` that form the normal flow `∂ᵣY = ∇ψ/|∇ψ|²` from an arclength meridian.
- `UnitShellField.lean`, `UnitShellEquilibrium.lean`: the axisymmetric field `B = (K × ∇Ψ + A(Ψ)K)/|K|²`.
  `div B = 0`, `curl B × B = ∇p`, `|B| = 1`, rotation invariance and the Lie form.
- `UnitShellChart.lean`: leaves, regular label and the chart `χ(r, m, φ) = lift(Y(r, m), φ)`, with a bijective
  differential.
- `UnitShellBoozer.lean`: `Valid.boozer`. The Boozer angle is the normalized primitive of `κ(Y_m)ρ²/|∇ψ|²`, inverted
  smoothly in both variables by the inverse function theorem (`Boozer.reparam`). The toroidal shift is
  `ν = cθ + ∫₀^μ Aκ/|∇ψ|²`.
- `UnitShellFamily.lean`: the joint family `X t (θ, ζ) = lift(W(t, θ), ζ + ν(t, θ))` and the rotation orbit.
- `UnitShellCollar.lean`: `Valid.collar` assembles `FlatCollar.Valid`.
- `UnitShellFlow.lean`: `Flow.normalFlow`, the normal-flow flux coordinates, from Cauchy–Kovalevskaya with no ODE
  flow theory.
- `UnitShellExistence.lean`: `meridianArc` (named), `meridian` (the normal and its orientation), `unitStrength`
  (X320's application), `unit_extend` (identity theorem), `profiles`, `assemble` and `UnitShell.exists_valid`.
- `FlatFrontierEstimates_witness.lean`: `unitStrengthCollar := (UnitShell.exists_valid).collar`.

## Departures from the source route

1. **Interface.** I work in 2-D normal-flow flux coordinates (`UnitShell.Valid`) and build the 3-D field, label,
   chart and Boozer family once from them.
2. **Unit strength** is proved near one point of M186's integrable arc and extended to the whole collar by the
   identity theorem on the connected component (`unit_extend`). This is the same idea as M186's "agreement with the
   integrable solution on an open set", made local.
3. **Normal flow without ODE theory.** M186 uses "a plane normal flow `r_ψ = N/G`". Mathlib has no smooth dependence
   of ODE flows on initial data, so I construct the flow by Cauchy–Kovalevskaya:
   - In the normal coordinates `X(t, s) = γ(s) + tν(s)`, the flow lines of `∇ψ` are graphs `s = m + v(t, m)` with
     `v_t = c(t, m + v)`, where `c = ⟨∇ψ, X_s⟩/(|X_s|²⟨∇ψ, ν⟩)`.
   - Differentiated once, this is the periodic problem `v_tt = c_t + c_s v_t`, `v = 0`, `v_t = c(0, ·)`, which is in
     the form of `QS.CauchyKovalevskaya`.
   - The first-order equation is recovered because `v_t − c(t, m + v)` has zero `t`-derivative and vanishes at
     `t = 0`.
   - The flux is strictly increasing along each flow line, with uniform bounds by compactness and periodicity. One
     inversion gives `Y(r, m)`. Smoothness comes from the inverse function theorem (`Flow.contDiffOn_inv_fst`).
   - The open image comes from the local diffeomorphism. Embedding modulo the period comes from M315's
     `exists_strip_injective`.
4. **Boozer coordinates** are reduced to a 2-D statement (`Valid.boozer`) and proved by a normalized primitive and
   the inverse function theorem.
5. **Coordinates in the 3-D calculus.** The Grad–Shafranov calculus uses the coordinate atoms `c` and `c_z` (in
   `UnitShellEquilibrium`) to avoid relations with `√q`.

## Proposed changes to frozen statements

None.

## Noticed

- The `FlatCollar` chart forces the flux-coordinate chart of a rotational collar to be the normal (gradient) flow,
  hence the `flow` field of `UnitShell.Valid`.
- **Worth reusing.**
  - `QS.UnitShell.Flow.normalFlow` is general. Take a closed analytic `NormalCurve` that is a level curve of a
    function analytic on an open neighbourhood, with `⟨∇ψ, ν⟩ > 0` on it. Then it gives smooth flux coordinates of
    the normal flow, periodic and embedded, with open image.
  - Its helpers are general too: `Flow.contDiffOn_inv_fst` (smooth inverse in one variable), `Flow.exists_strip_pos'`
    (positivity on a uniform strip for functions continuous only on a strip), `Flow.exists_lower_bound` and
    `Flow.exists_transport` (flow lines by CK).
  - Also `Boozer.reparam` (smooth monotone periodic reparametrization) and `Boozer.contDiffOn_prim` (smooth
    parametric primitive).
  - The axisymmetric equilibrium calculus (`UnitShellField`, `UnitShellEquilibrium`) applies to any
    Grad–Shafranov solution with unit strength.
- **Hypotheses not needed.** `normalFlow` needs neither nonvanishing `∇ψ` on all of `U` nor separate
  immersion and embedding data: a `NormalCurve` with `⟨∇ψ, ν⟩ > 0` on the curve suffices. Unit strength is needed only
  on an open set meeting the curve.
- The inherited Cauchy–Kovalevskaya theorem is used twice: in `unitStrength`, through `normalCoordinates`, and in
  `Flow.exists_transport`. Its proof (M312) closes both.
- M319's smooth `exists_meridian` and `exists_arclength` (`QS/Proofs/FlatFrontierMeridian.lean`) and
  `QS/Lib/SmoothFlowCompact.lean` arrived at 15:31. I did not use them: `meridian` needs an analytic curve, and the
  normal flow is now built from CK.
