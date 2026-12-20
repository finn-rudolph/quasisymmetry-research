STATUS 16:04 | now: shear_formula proved up to 2 named lemmas (advance_eq_rotation 7.3, advance_hasDerivAt_density FV/C.1-C.3) | since last: C.4 fully proved: meridian_loop, first return (meridian_same_orbit 3D + loop_return_height 1D via loop angle) | next: scope FV / 7.3, #print axioms, result.md

# M323 notes

Plan (route departs from M286 7.1-7.2):
* q_B(t) := -c(t)(k')/c(t)(k) with k = (N, M), k' integral, det(k', k) = k'.1*M - k'.2*N = 1.
  Then c1 c2' - c2 c1' = w^2 q_B' with w = c(t0)(k) (Binet-Cauchy); no b-rows, no D needed.
  (M286: y = (c2,-c1)/D, tau0 = det(y,k) = w/D, beta = det(k',y) = -c(k')/D, q_B = beta/tau0.)
* Theta(t) := int_0^{2pi} omega(gamma_t) |pi_perp gamma_t'| dtheta, gamma_t(th) = X_t(u0 + th k'),
  omega = <B,Z>/(rho |B x Z|), pi_perp v = v - <E,v>E (meridian projection of the velocity).
* Named lemma `advance_eq_rotation` (M286 7.3): on (t0-delta, t0), Theta = 2 pi sigma q_B + C.
* Named lemma `advance_deriv` (M286 7.4-7.5 Lemma FV, C.2-C.4): Theta'(t0) = w (2/|P|) shearIntegral.
* 1D closure: equal on a left interval and both differentiable at t0 => equal derivatives.
* Assembly: shear = sigma w^3/(pi |P|) * shearIntegral.
