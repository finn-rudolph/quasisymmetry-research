STATUS 03:30 | now: done | since last: name clashes with M195 FrenetCross resolved (3 reused, cross_cross_eq -> cross_cross_eq_left); check.sh PASS with 03 and 08 proved | next: none

# M194 notes

`QS.AngularDefect` (companion 03) is proved in `lean-pressure/QS/Proofs/AngularDefect.lean` with no
`sorry`. See [result.md](result.md) for the report; the first pass is kept in first_pass.md.

Integration with companion 08 (M195): `cross_swap`, `inner_cross_self_left/right` come from
`QS/Lib/FrenetCross.lean`; my left triple product is `cross_cross_eq_left`. To find clashes between
libraries, intersect the declaration names of two environments (my modules vs every other module);
a per-module build does not catch them, only the audit's combined import.

## Files (dependency order)

| File | Content |
|---|---|
| `QS/Lib/Vector3.lean` | components of `cross`, `curl`, `divergence`; triple products; `cross_cross_eq_left`; curl as antisymmetric derivative; `divergence_add/smul/cross/congr`; `curl_gradient_eq_zero`; `divergence_curl_eq_zero`; regularity of `curl`, `gradient`, `cross` |
| `QS/Lib/PeriodicMean.lean` | `integral_period_shift`; `integral_eq_of_hasDerivAt_period` (integration by parts over a period); `hasDerivAt_weighted_shift` |
| `QS/Lib/LevelDeriv.lean` | `exists_level_curve` (1D inverse function theorem); `level_deriv_eq`: a function constant on levels of a regular `s` has `dp(∇s)/|∇s|²` constant on each level |
| `QS/Proofs/AngularDefectFlow.lean` | `IsFreeCircleAction.*`: invariance, period, chain rule for invariant functions, variational equation `hasDerivAt_fderiv_apply`, `hasDerivAt_pullback_form`, smoothness and derivatives of orbit integrals |
| `QS/Proofs/AngularDefectCurrent.lean` | equilibrium helpers; `IsEquilibrium.curl_eq` (J = λB + F⁻¹ B×∇p); `IsEquilibrium.fderiv_parallelCurrentCoeff` (Bλ = dF(B×∇p)/F² from div J = 0) |
| `QS/Proofs/AngularDefectBand.lean` | Part 1: Cartan, averaged, lie_eq, means, fluctuation, K r_h, zero speed, Bλ invariance, B h = 0, `regularDefect_of_band` |
| `QS/Proofs/AngularDefect.lean` | Part 2: density of Γᶜ, extension of identities, Γ invariant, `vanish_on_axis`; `QS.AngularDefect.proof` |

## Route (as implemented)

Part 1 (band V):
- smoothness: `ContDiffOn.parametric_intervalIntegral` (Mathlib) on `V ×ˢ [0,2π]`, integrand composed with `Prod.swap`.
- pullback derivative: d/dt [B(Φ_t y)·DΦ_t(y)u] = (L_K α)_{Φ_t y}(DΦ_t(y)u), via the symmetric second
  derivative of `uncurry Φ` (`ContDiffAt.isSymmSndFDerivAt`).
- pointwise Cartan: L_K α = dA + (A/F)dp + λ dΨ from J = λB + (B×∇p)/F, Kp = 0 (leaf pressure + flow),
  ∇Ψ = B×K.
- averaged: integrate the pullback derivative over [0,2π]; A, F, p, Ψ invariant; Φ_{2π} = id.
- lie_eq: Cartan minus averaged.
- fluctuation and potential_mean: one 1D integration-by-parts lemma on a periodic orbit function.
- potential_deriv: r_h(Φ_t x) = -(1/2π)∫_t^{t+2π}(u-t)g(u)du, differentiate.
- Bλ = dF(B×∇p)/F² (div J = 0, div(X×Y), curl ∇p = 0, div(fX)).
- zero speed: dA + (A/F)dp = 0 on the leaf, dp/ds constant on the leaf (1D inverse function), two
  strengths -> A' = 0 = dp/ds; then Bλ = 0 on the leaf, K ∥ B there, so λ̄ = λ, h = 0.
- Bh = 0: Bλ̄ = mean(Bλ) (differentiation under the integral) and Bλ is Φ-invariant (a≠0: formula
  Bλ = P A (BF)/(a F²); a=0: Bλ = 0 on the leaf).

Part 2 (solid U): smoothness on U as above; identities by density of U\Γ (Γ = range of C¹ curve,
`Differentiable.dense_compl_range_of_finrank_lt_finrank`); h = r_h = 0 on Γ: Γ is Φ-invariant, h
constant along γ (Bh = 0), so h = mean h = 0.
