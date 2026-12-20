# M327 result

GAP: none.

## Statements

- `QS.UnitShell.Existence.meridianArc` (`lean-pressure/QS/Proofs/UnitShellExistence.lean`, M314's named lemma):
  **proved**, statement unchanged. It was the last new obligation of `unitStrengthCollar`. Both roots below
  depend on it:
  - `QS.FlatFrontierEstimates_witness.proof`: its dependency closure now contains no `sorry`.
  - `QS.UnitShell.Existence.meridianArc` itself.

  Until M324's merge, their only `sorry` was the inherited `QS.CK.quasilinearLocal`. M324 has proved it, and I
  merged `origin/swarm` (ae75e3d).
- No named `sorry` lemmas remain, none new and none inherited. The lane's files contain no `sorry`.

## Checks (revision ae75e3d = lane work 6c651ba merged with origin/swarm 748aec1)

- Cached `lake build QS.Proofs.UnitShellExistence QS.Proofs.FlatFrontierEstimates_witness` succeeded (5899 jobs).
  It reported no errors and no `sorry` warnings. The only warnings were linter warnings in
  `QS/Lib/CauchyKovalevskayaKernel.lean`, which is not a file of this lane. Build times per module:
  - `UnitShellMeridianCurve`: 9 s
  - `UnitShellMeridianHodograph`: 11 s
  - `UnitShellMeridianLocal`: 3 s
  - `UnitShellExistence`: 3 s
- `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for each of these:
  - `QS.UnitShell.Existence.meridianArc`
  - `QS.FlatFrontierEstimates_witness.proof`
  - `QS.UnitShell.Meridian.integrable_solution`, `.arclength`, `.exists_closing`, `.profiles`
- I also walked the dependency closure (with a throwaway script outside `QS/`, not committed) and listed every
  declaration whose own value uses `sorryAx`. For both roots the list is empty. Before the merge it was exactly
  `[QS.CK.quasilinearLocal]`.
- I searched the lane's files for the forbidden list of `lean/README.md` and found nothing: no `set_option`,
  `axiom`, instance or metaprogram. Every new file starts with `module`. No file imports
  `QS.Proofs.AngularRigidity`. Frozen files are unchanged.
- I did not run `check.sh`. Following the brief, the "Proof checks" workflow of `lean-pressure/README.md` replaces
  it, and the orchestrator runs it on the batch.

## Files

- `QS/Lib/AnalyticODE.lean` (new, shared): three results, all from `QS.CK.quasilinearLocal`:
  - `exists_solution`: a local analytic solution of `y' = F(t, y)`;
  - `exists_param_primitive`: an analytic `Y` with `Y_t = h`, `Y(0, ·) = 0`;
  - `analyticAt_primitive`: the primitive of an everywhere analytic function is analytic.
- `QS/Proofs/UnitShellMeridianCurve.lean` (new): the meridian by angle, the closing parameter, periodicity,
  embedding, regularity, and the arclength reparametrization.
- `QS/Proofs/UnitShellMeridianHodograph.lean` (new): `fF`, `cF`, the commutator identity, the line-derivative
  helpers, the hodograph solution (`grad_solution`), the equations from the gradient (`from_grad`), and
  `integrable_solution`.
- `QS/Proofs/UnitShellMeridianLocal.lean` (new): the profiles, the closed form of `c` at flux 0, the curve
  equation, and `localSolution` at `t = π/2`.
- `QS/Proofs/UnitShellExistence.lean`: only the proof of `meridianArc` changed.

## Route, and where it departs from the source (M186 `review/shell.md`, M314 `result.md`)

- **One explicit member of M186's family**, at `e = 1/2`, `m = 1`. The roots of the cubic in `x = ρ²` are
  `-v, 1/2, 3/2`. With `L = (1/4 + v + v²/4)^(-1/2)` the initial values are `P₀ = 2L`, `K₀ = L(1 - v/2)` and
  `a₀ = 3L²v/4`.
- **Angle parametrization instead of two arc graphs joined at the turning points.** The curve is
  `x = 1 + cos t/2`, `ρ = √x`, `z = -(1/4)∫₀ᵗ (v + cos τ)/√(1 + v + cos τ/2) dτ`. This builds in the signed square
  root, so the curve is analytic across both turning points with no join argument.
  - It is regular: `ρ' = 0` only where `cos t = ±1`, and there `z' ≠ 0`.
  - It is embedded modulo `2π`: `ρ` fixes `cos t`, and the odd height vanishes only on `πℤ`, because its
    cumulative integral has strict sign on `(0, π)`.
- **Closing parameter.** By the IVT, `∫₀^π (v + cos)/√(1 + v + cos/2) dt` is negative at `v = 0` (pair `t` with
  `π - t`) and positive at `v = 1`. M186's uniqueness (monotonicity) is not needed and not proved.
- **Arclength.** The arclength `S` is analytic (`analyticAt_primitive`) and strictly increasing with
  `S(t + 2π) = S(t) + S(2π)`. Its inverse `T` is analytic by `Homeomorph.contDiff_symm_deriv` at `ω`.
  `exists_arclength` is stated for any regular, periodic, analytic plane curve that is embedded modulo its period.
- **Profiles.**
  - `P = P₀/(1 - 3P₀ψ/2)` is explicit.
  - `(K, a)` solve the normalized system, solved for the derivatives, through `AnalyticODE.exists_solution`. The
    denominator is nonzero by `2K₀ - a₀P₀ = L(1 - v)(2 + 3v + v²)/(4(1/4 + v + v²/4)) > 0`.
- **Curve equation.** At flux 0, `c = ρ² - a₀ - f² = L²(x + v)(1/4 - (x - 1)²) = (L sin t/2)²(1 + v + cos t/2)`
  (`c_eq`). This gives `z' = -ρ' f/√c` on `sin t > 0` and `c > 0` at `t = π/2`.
- **Integrable solution (hodograph).** M186 only says that "the commuting lifts give a solution". Here:
  - `φ` is the first component of the analytic local inverse of `M(ψ, t) = (r(t), z(t) + Y(ψ, t))`, where
    `Y_ψ = 1/√c(r(t), ψ)` and `Y(0, ·) = 0`.
  - The defect `Y_t + r' f/√c + z'` vanishes:
    - its ψ-derivative is `r'(∂_ρ(1/√c) + ∂_ψ(f/√c)) = r'(2f_ψc - c_ρ - f c_ψ)/(2c^{3/2})`, which uses mixed
      partials, `QS.CK.d₂_d₁`;
    - that numerator is zero by `commutator`;
    - at ψ = 0 the defect is zero by the curve equation.
  - Differentiating `φ ∘ M = fst` along rows and columns then gives `∇φ = (f, √c)`.
  - The inverse is analytic by `Tube.analyticAt_localInverse`.
- **Equations from the gradient** (`from_grad`). Unit strength is `f² + c + a = ρ²`. Grad–Shafranov is
  `Δφ = f_ρ + f_ψ f + c_ψ/2 = f_ρ - a'/2 = f/ρ - ρ²P - a'/2`.

## Proposed changes to frozen statements

None.

## Noticed

- **The commutator identity is exact.** `2f_ψc - c_ρ - f c_ψ = 2ρ(e0 + ρ²e1 + ρ⁴e2)`, where e0, e1, e2 are the
  three normalized profile equations, so integrability is precisely the normalized system. Grad–Shafranov and unit
  strength do not need the system: `from_grad` derives them from `∇φ = (f, √c)` alone.
- **`c > 0` holds on the whole moving arc** `0 < t < π`, not only at `π/2`, by the closed form. The arc solution
  exists near every point of the arc; `localSolution` uses `π/2`.
- **Lemmas worth reusing:**
  - `QS.AnalyticODE` (shared, in `QS/Lib/`, as the brief asked).
  - `Meridian.exists_arclength`, the generic analytic arclength reparametrization. It could move to `QS/Lib/`.
  - `Meridian.grad_solution`, which is generic in the profiles and in the curve.
  - `analyticAt_invSqrt` and the row/column derivative helpers.
- **Timing.** This session started at 16:38, after the previous session's API error. I ended at about 17:30,
  well before the time limit, because no named lemma remains to work on.
