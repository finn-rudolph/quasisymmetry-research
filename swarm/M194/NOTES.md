STATUS 03:20 | now: proving zero_speed_of_band, defect_transport_of_band | since last: Lib/Vector3, Lib/PeriodicMean, Proofs/AngularDefectFlow, Band, main proof all build; main theorem depends on these 2 named sorry lemmas | next: leaf-constant dp/ds lemma, Bλ formula

# M194 notes

## Plan (route)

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
