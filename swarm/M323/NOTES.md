STATUS 17:18 | now: end checks done (root build OK, axioms), result.md final; shear_formula proved up to 1 named lemma advance_first_variation_frame (FV + C.2 F3) | since last: C.2 F1/F2 and C.3 with X log omega proved (leaf_XG2, leaf_Xomega), advance_first_variation proved from the frame lemma; M322 merged | next: E-term (R omega = 0 on the join) as a helper if time, final sync by 18:05

# M323 notes

Target: `QS.JoinShear.shear_formula` (`QS/Proofs/IsodynamicJoinShearGeometry.lean`, M306's named lemma).
State (HEAD of branch M323): proved except for ONE named lemma in
`QS/Proofs/IsodynamicJoinShearTransfer.lean`:
* `advance_first_variation_frame` (M286 7.4-7.5 Lemma FV with C.1 and C.2 (F3)): the integrated
  t-derivative of the integrand of Theta equals w int (X omega - omega (Px/G^2 + A^2U/G^4)) * speed.
  `advance_first_variation` (the same in x, shearDensity) is proved from it with leaf_Xomega
  (17:14; C.3 via the quotient rule, F1 inner_gradient_xsq, F2 leaf_XG2).
Proved since 16:00: advance_eq_rotation (7.3), advance_hasDerivAt_integral (differentiation under the
integral), advance_hasDerivAt_density (from FV), and the FV/C.2/C.3 pieces shear_algebra (C.3),
shearDensity_eq, advanceDensity_eq, leaf_shear_integrand, inner_gradient_xsq (C.2 F1),
integral_deriv_periodic (FV beta term). M322 merged at 17:05 (meridian_closure, profile_row_middle
proved there); conflict only in the imports of IsodynamicJoinShearGeometry.lean, both kept.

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

To continue: `advance_first_variation_frame`. Missing: (i) the pointwise first variation along
gamma_t = X t (u0 + th k') with the projected speed |pi_perp gamma'| (frame N = BxZ/G, T = E x N, E;
d_t gamma = alpha N + beta T + eps E with alpha = w/G; the E-term vanishes since R omega = 0 on the
join by Cl; dN_T gives -alpha k |sigma|; the beta-term is a th-derivative, integral_deriv_periodic);
(ii) C.2 (F2) X(G^2) = F0 Xx + x Phi1 - 2 A A1 (needs X F = Phi1, X<B,Z> = A1 from the 1-jet and Cl
for |Z|^2 = x across S0) and (F3) l k = P x/G^2 + A^2 U/G^4 (from (N): nabla_B B = P G N_perp);
(F1) is inner_gradient_xsq, C.3 is leaf_shear_integrand.
