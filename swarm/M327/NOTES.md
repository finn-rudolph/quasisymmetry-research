STATUS 16:35 | now: proving the named lemmas of the curve file | since last: AnalyticODE.lean proved (CK only), meridianArc assembled from named lemmas in UnitShellMeridian{Curve,Local}.lean, builds | next: closure, curve facts, arclength, profiles, integrable solution

# M327 notes (`QS.UnitShell.Existence.meridianArc`)

## Plan (16:25)

Explicit witness, M186's family at e = 1/2, m = 1 (roots -v, 1/2, 3/2 of the cubic in x = ρ²):
- `L = (1/4 + v + v²/4)^(-1/2)`, `P₀ = 2L`, `K₀ = L(1 - v/2)`, `a₀ = 3L²v/4`, `v ∈ (0,1)` closing.
- Curve by the angle t (signed square root built in): `ρ(t) = √(1 + cos t / 2)`,
  `z(t) = -(1/4) ∫₀ᵗ (v + cos τ)/√(1 + v + cos τ/2) dτ`. Closure `∫₀^π (v + cos)/√(…) = 0` by IVT
  (negative at v = 0 by pairing t, π − t; positive at v = 1).
- Arclength: `S(t) = ∫₀ᵗ |γ̃'|`, `T = S⁻¹` analytic by Mathlib's analytic inverse
  (`OpenPartialHomeomorph.analyticAt_symm`, `ContDiffAt` at `ω`).
- Profiles: `P = P₀/(1 - 3P₀ψ/2)` explicit; `(K, a)` from the analytic ODE (from `QS.CK.quasilinearLocal`).
- Local solution at t₀ = π/2: `M(ψ, t) = (ρ(t), z(t) + Y(ψ, t))`, `Y_ψ = 1/g(ρ(t), ψ)`, `Y(0, ·) = 0`
  (parametric primitive from CK), `φ = (M⁻¹).1` (analytic IFT). `Y_t = -ρ' f/g - z'` because its ψ-derivative is
  `ρ'(∂_ρ(1/g) + ∂_ψ(f/g)) = 0` (the commutator identity) and it holds at ψ = 0 (the curve equation).
  Then `∇φ = (f, g)`, unit strength `f² + g² + a = ρ²`, GS `Δφ = f_ρ − a'/2`.
