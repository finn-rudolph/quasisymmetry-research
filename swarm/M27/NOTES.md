# M27 notes: the finite statements (P_G), (U), (S), (R*) by structure

**Status (16 Nov 09:45):** started. Reading done (M25 theorem/result/NOTES, M24, M22, M21, M20 results, referee notes, JOBS.md).
Nothing proved yet in this lane.

**RESUME HERE:** (1) set up exact symbolic line system over Q in M27 (import swarm/M25/linesys.py, tower.py, realvars.py, phase.py,
pjet.py, pjet2.py by path); (2) umbilic line (U): closed-form level-5 conditions on the 7-dim phase space (k,k',k'',g,g',a,s),
look for factorisations / weights / first integrals; (3) zero-strain line (S) in coordinates adapted to the symmetric locus
(U_re, U_im); (4) (R*) via a normal form for W = 0 on the line; (5) (P_G).

## Plan / ideas (to be tested)
- Flat-metric form (hand, to be checked): coordinates (psi, t, chi) with u = d_t + d_chi, B = F d_chi,
  g = dchi^2/F + nu dt^2 + 2P dpsi dt + E dpsi^2, E nu - P^2 = 1/F, F = F(psi, chi - t); E is equivalent to flatness of g.
  Strain = (1/2) u(q) for the leaf metric q. On l (t = chi = 0): dpsi/dx = -a, nu = a^2/b^2, E = 1/a^2, P = 0.
  W = 0 on l <=> F_tautau(psi, 0) = 0.
- Zero strain on l: osculating Killing fields K_x (anti-invariant, 4-dim space), dK_x/dx = omega'(x) x (q - p_x);
  (S) <=> K_x constant. Hess(K_x chi)(p_x) = b alpha_z (e_x e_x - e_perp e_perp) (hand).
- Complex exceptional locus 4h^2 + k^2 = 0 <=> lambda = 3 conj(lambda) or conj(lambda) = 3 lambda, lambda = c_1'/c_1
  (i.e. c_1 proportional to conj(c_1)^3 in the complexified system). To be understood.

## Log
- 09:30 start; reading.
- 10:40 m27lib.py (drivers on M25's engine, outputs in M27/runs). e1_s0_complex.py: zero-strain slice at the COMPLEX locus
  h0 = +-i/2 (4h^2+k^2 = 0), a0 = 20, g0 = 29, p = 65521: U_re, U_im still in the radical at nominal stage 9. So with W != 0 the
  locus 4h^2+k^2 = 0 is not exceptional for (S) on this slice (CLAIM, one slice). All known complex exceptional points (M22: R(9);
  M24: B(9) on a = 0 with r = h, i.e. g = 0) have W = 0.
- 10:45 Hand: G_10 (coefficient of w in G) = -(1/4) conj(Q) c_1^2 conj(c_1), Q := lambda^2 - 4 lambda lambdabar - 2 lambdabar^2
  + lambda' + 2 lambdabar' - 24 gammabar_3 = 2g(a+i). Helicoid ODE (M24 Lemma ODE) in complex form:
  lambda' = lambda^2 (3 lambdabar - lambda)/(lambda + lambdabar); (3 lambdabar - lambda)(3 lambda - lambdabar) = 4(k^2 + 4h^2)... CHECK:
  (lambda - 3 lambdabar)(3 lambda - lambdabar) = -4(k^2 + 4h^2)?? (to be recomputed carefully; M22's locus is 4h^2 + k^2).
- 10:50 u2_umb_slice.py: umbilic slice reproduces M25 (3 conds at nominal stage 7, 8 at 8, 22 at 9; unit at 9).
