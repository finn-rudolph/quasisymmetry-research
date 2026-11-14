# M14 NOTES (C4's Conjecture T: twisted, curved strong QS is Killing)

STATUS (14 Nov, start). Reading done (C4 NOTES/lemmas, M8 result, referee M8, Burby et al. admissibility).
No result yet.

## Formulations (by hand, to be checked)
Data: Euclidean R^3, unit n, alpha = n^flat, tau = n.curl n != 0 (alpha contact), Reeb R = curl n/tau,
nu = n - R = -(n x kappa)/tau (in xi = ker alpha; nonzero iff kappa != 0), w = [n, nu] = [R, nu] (in xi).
Strong QS without |B|: u with L_u n = 0, L_u alpha = 0 (<=> S_u n = 0 given [u,n]=0), div u = 0.
(F1) Cartesian, polynomial, first order: unknowns (u, n):  |n|^2 = 1, S_u n = 0, div u = 0, [u, n] = 0
     (7 independent equations, 6 unknowns; gauge = Euclidean motions + u -> const u).
(F2) Burby: tr S = 0, det S = 0, (L_u S) adj(S) = 0 (u alone; n = ker S).
(F3) normal form x(p,s,t): u = x_s, n = x_t; |x_t| = 1 and x_t.x_p, x_t.x_s, det(x_p,x_s,x_t) independent of s
     (4 eqs, 3 unknowns); Killing <=> all x_i.x_j independent of s.  p = flux label (span(u,n) integrable).
(F4) frame (n, nu, w): structure functions metric-free and u-invariant; c_12^3 = 1, c_13^1 = c_23^1 (Reeb);
     metric g = alpha^2 + P b^2 + 2Q b e + W e^2, PW - Q^2 = m^2 (m invariant): only P = |nu|^2 = k^2/tau^2 and Q
     can depend on s.  u(P) = 0 <=> kappa.S.kappa = 0.

## Frenet frame identities (by hand)
e3 = n, e1 = kappa/k, e2 = n x e1.  Then L_u e3 = 0, L_u e2 = -l e2, L_u e1 = l e1 + b e2 with l = u(ln k), and
S = [[-l, -b/2, 0], [-b/2, l, 0], [0, 0, 0]] in (e1, e2, e3).  Killing <=> l = b = 0.

## Plan
E1 homogeneous test: n with a 2-dim Euclidean symmetry (n(x), n(r)) and all frame invariants constant -> 3-dim
   symmetry algebra -> candidate non-Killing u.  (sympy)
E2 linearise (F1) at known non-Killing degenerate solutions (screw pinch div n = 0; Beltrami straight field kappa = 0;
   C4's P1/P2 untwisted): do first-order deformations switch on all three invariants?  (jets mod p)
E3 nonlinear formal analysis of (F1) on the twisted, curved, div != 0 branch (order by order, mod p).
Proof attempts in parallel (frame/Cartan, F4).
