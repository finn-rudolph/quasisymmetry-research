Last updated 2026-11-23 09:35 by S1 (Claude Opus 5.5)

# S1 notes: physics behind the (AX) structure

Status: started 09:24; budget until 11:55. Exploration lane, no bulletin (brief's special rules).

## Plan (in order)
1. Dictionary of the (AX) parameters in near-axis physics variables, derived from the project's own normal form
   (M71 Lemma 3, guide Sec. 5-6) and checked by sympy: k0 = axis curvature kappa; h0 = transverse quadrupole
   chi_xz; g0 = 2 (tau + h0)?? (U22 quotes M40: tau = g0/2 - h0); s0 <-> sigma' of Landreman-Sengupta's sigma eq.
2. Map the special loci (D_ell, v = 0, g = 0, h = s, g = 2h, h = 0, s = 0, ratios g/h) into these variables.
3. First test: put a published near-axis QS design (LS19 Sec. 5.1, vacuum QA) into (h0, g0, s0) coordinates.
4. Counting: Garren-Boozer per-order balance vs the point-jet level count (guide table).
5. Mechanisms (GC symmetry, Grad, max principle) and where physics is lost in the chain.

## Working derivation (to be checked)
- At x0 (k = 1, b = 1, a = 0): Hess chi = [[0,k,-h],[k,0,0],[-h,0,0]] (M71 L3), so the transverse field-line
  linearisation in the Cartesian (x = normal n, z) plane is Hess_perp chi = [[0,-h],[-h,0]].
- u - B/B^2 = (grad psi x B)/B^2 (since u.B = 1, B x u = grad psi): its transverse 1-jet is the Hamiltonian flow of
  psi, a rotation of the flux ellipse with frequency mu, mu^2 = det Hess_perp psi = g v / 4.
  With Boozer normalisation psi = (iota - N) psi_tor / G: mu = 2 pi (iota - N) / L_axis (B0 = 1).
  => D_ell (g v > 0) <=> mu real: elliptic axis <=> real relative rotational transform; hyperbolic <=> mu imaginary.
- Ellipse aspect A = a_n / a_b = sqrt(g / v) (= etabar^2 / kappa^2 of LS19 at sigma = 0).
- In the Frenet frame (n, b): B's transverse flow M_B = [[0, tau + h],[h - tau, 0]] (if tau = g/2 - h, M_B_nb = g/2);
  u's transverse flow M_u = M_B + D = [[0, 0],[2 s, 0]] (pure shear): s = 0 <=> u carries the Frenet frame rigidly
  (as a screw motion does) <=> sigma'(phi0) = 0 in LS19's sigma equation.
