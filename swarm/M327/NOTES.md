STATUS 17:24 | now: done, writing result.md | since last: arclength, profiles, curve equation, hodograph solution proved; merged origin/swarm (M324's quasilinearLocal), meridianArc and FlatFrontierEstimates_witness.proof axiom-clean | next: result.md, sync, end

# M327 notes (`QS.UnitShell.Existence.meridianArc`)

## State (17:24, revision after the merge ae75e3d)

- `QS.UnitShell.Existence.meridianArc` is proved. `#print axioms`: `[propext, Classical.choice, Quot.sound]`.
  The same holds for `QS.FlatFrontierEstimates_witness.proof`; its closure has no `sorry` declaration (checked with a
  closure walk in `$TMPDIR`, not committed).
- Before the merge, the only `sorry` in the closure was the inherited `QS.CK.quasilinearLocal`; M324 proved it.
- Files of the lane (all `module`, no `sorry`, no `set_option`):
  - `QS/Lib/AnalyticODE.lean`: analytic ODE solution, parametric primitive, analytic primitive (from CK).
  - `QS/Proofs/UnitShellMeridianCurve.lean`: the angle curve, closing parameter (IVT), periodicity, embedding,
    regularity, generic analytic arclength reparametrization `exists_arclength`.
  - `QS/Proofs/UnitShellMeridianHodograph.lean`: `fF`, `cF`, `commutator`, line-derivative helpers,
    `lift_defect_deriv`, `grad_solution` (hodograph inverse), `from_grad`, `integrable_solution`.
  - `QS/Proofs/UnitShellMeridianLocal.lean`: `Pf`, `denom_pos`, `profiles`, `c_eq`, `curve_equation`, `c_pos`,
    `localSolution`.
  - `QS/Proofs/UnitShellExistence.lean`: `meridianArc` assembled (M314's file; only that proof changed).

## Plan (16:25, kept for the record)

Explicit witness, M186's family at e = 1/2, m = 1 (roots -v, 1/2, 3/2 of the cubic in x = ρ²):
- `L = (1/4 + v + v²/4)^(-1/2)`, `P₀ = 2L`, `K₀ = L(1 - v/2)`, `a₀ = 3L²v/4`, `v ∈ (0,1)` closing.
- Curve by the angle t (signed square root built in): `ρ(t) = √(1 + cos t / 2)`,
  `z(t) = -(1/4) ∫₀ᵗ (v + cos τ)/√(1 + v + cos τ/2) dτ`. Closure `∫₀^π (v + cos)/√(…) = 0` by IVT
  (negative at v = 0 by pairing t, π − t; positive at v = 1).
- Arclength: `S(t) = ∫₀ᵗ |γ̃'|`, `T = S⁻¹` analytic (`Homeomorph.contDiff_symm_deriv` at `ω`).
- Profiles: `P = P₀/(1 - 3P₀ψ/2)` explicit; `(K, a)` from the analytic ODE (from `QS.CK.quasilinearLocal`).
- Local solution at t₀ = π/2: `M(ψ, t) = (ρ(t), z(t) + Y(ψ, t))`, `Y_ψ = 1/g(ρ(t), ψ)`, `Y(0, ·) = 0`
  (parametric primitive from CK), `φ = (M⁻¹).1` (analytic IFT). `Y_t = -ρ' f/g - z'` because its ψ-derivative is
  `ρ'(∂_ρ(1/g) + ∂_ψ(f/g)) = 0` (the commutator identity) and it holds at ψ = 0 (the curve equation).
  Then `∇φ = (f, g)`, unit strength `f² + g² + a = ρ²`, GS `Δφ = f_ρ − a'/2`.
