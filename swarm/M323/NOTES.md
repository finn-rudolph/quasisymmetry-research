STATUS 16:56 | now: shear_formula proved up to 1 named lemma advance_first_variation (FV identity, C.1-C.3) | since last: 7.3 fully proved (advance_known_leaf, winding_integral, advance_continuousOn); Theta differentiable under the integral (advance_hasDerivAt_integral); origin/swarm merged | next: scope FV, end checks at 18:05, result.md

# M323 notes

Target: `QS.JoinShear.shear_formula` (`QS/Proofs/IsodynamicJoinShearGeometry.lean`, M306's named lemma).
State (HEAD of branch M323): proved except for two named lemmas in
`QS/Proofs/IsodynamicJoinShearTransfer.lean`:
* `advance_eq_rotation` (M286 7.3): on (t0-delta, t0), Theta = 2 pi sigma q_B + C.
* `advance_hasDerivAt_density` (M286 7.4-7.5 Lemma FV with C.1-C.3): Theta'(t0) = w int shearDensity * speed.
Everything else is proved (axioms: propext, Classical.choice, Quot.sound only).

Files:
* `QS/Proofs/IsodynamicJoinShearTransfer.lean` (new): rotation number, advance, Binet-Cauchy quotient,
  Lemma Cl in 1D, `meridian_loop` (planar system with constant time change mu, first return),
  `meridian_same_orbit` (3D: equal (rho, z) => theta in 2 pi Z), `meridian_integral` (C.4),
  `advance_hasDerivAt` (glue), `shear_formula_of` (assembly, kappa = sigma w^3/(pi |P|)).
* `QS/Proofs/IsodynamicJoinShearLoop.lean` (new, 0 sorry): `loop_angle`, `loop_integral`,
  `loop_return_height` (1D, all without ODE uniqueness).
* `QS/Proofs/IsodynamicJoinShearGeometry.lean`: import + body of `shear_formula` only.
* `QS/Proofs/IsodynamicJoinGeometry.lean` (J1): `public` on rot_eq_on_join, bracket_on_join,
  inner_fderiv_G_B, tangent_decomp (statements unchanged). M322 makes rot_eq_on_join public too.

Route (departs from M286 7.1-7.2):
* q_B(t) := -c(t)(k')/c(t)(k) with k = (N, M), k' = (i, j), det(k', k) = iM - jN = 1 (Bezout).
  c1 c2' - c2 c1' = w^2 q_B' with w = c(t0)(k) (Binet-Cauchy); no b-rows, no D.
* Theta(t) := int_0^{2pi} omega(gamma_t) |pi_perp gamma_t'| dtheta, gamma_t(th) = X_t(u0 + th k'),
  omega = <B,Z>/(rho |B x Z|).
* On S0, DX k' = mu B + nu R with constant mu, nu (Boozer rows + tangent_decomp): the time change is
  constant. C.4 in one variable via the angle phi (cos phi = (2x-a-b)/(b-a)); first return via the
  height z = <gamma - o, e> (z' = -mu (K - P x/2)) and the Rodrigues form of the Z-orbit.

To continue: the two named lemmas. 7.3 needs the field-line azimuth lift on known leaves
(QS.exists_azimuth_lift), R-invariance of A/(|B|^2 rho^2) and an integer winding. FV needs
differentiation under the integral in t (joint smoothness of X) and the C.2 identities on S0.
