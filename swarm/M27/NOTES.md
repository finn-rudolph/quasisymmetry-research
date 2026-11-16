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
