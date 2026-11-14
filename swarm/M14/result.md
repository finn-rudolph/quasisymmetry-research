# M14 result: C4's Conjecture T (strong QS without |B|, twisted case)

Status 14 Nov.  Exact statements are mod p (67108859; second prime 33554393 where stated).  Scripts in `swarm/M14`.

## 1. Conjecture T is false as stated (exact, two primes)
Pairs (n, u) independent of z with twist tau, curvature kappa, div n and n(u.n) all non-zero and S_u != 0 exist
(derivation and checks: `counterexample.md`).  Chart ubar = d_s, nbar = d_t, X_t = T/h, X_s = aT + bN, a = F(s)g(t) + G(t);
non-constant F forces a Riccati equation F' = c2F^2 + c1F + c0 and three regular ODEs for (h, G, b): a finite-dim
family (`zfam.py`, `zjet.py`); if |nbar| is constant, F is an arbitrary function (`zfam2.py`).  Cartesian residuals of
|n|^2 - 1, S_u n, div u, [u, n] vanish to degree 7-8 at both primes.  tau = -n3^2 (G/g)'/j, div n = j'/j.
B = Phi(psi) n / j(t) is a strong-QS field with J.B != 0 and |B| non-constant on the flux surfaces.  All members have
the Killing symmetry d_z of n; flux surfaces are graphs.  Force balance: impossible on the arbitrary-F branch.

## 2. Lemma F (proved by hand, `lemma_tori.md`)
Strong QS on a solid torus of nested flux tori (dense irrational), div n and u.n not identically zero on any torus:
every global frame symmetry of n (L_xi n = 0, L_xi n^flat = 0, div xi = 0) is a constant multiple of u.  For analytic
n, Killing symmetries are global, so in class (b) n has no Killing symmetry even locally: the counterexamples of
Sec. 1 (and rotation/screw analogues) are irrelevant there.  What class (b) needs is the rank-2 refinement
T'': twist, curvature, div n != 0, non-degenerate frame (n, nu, [n,nu]), frame symmetry algebra R u => u Killing.
(Local non-Killing second symmetries with monodromy are not covered by Lemma F.)

## 3. Jet structure (exact; `tj.py`, `explore1.py`, `explore2.py`, `symb2.py`, `test_families.py`)
System F1 = {|n| = 1, S_u n = 0, div u = 0, [u, n] = 0} (first order, quadratic).  Symbol kernel 2l + 8 at every level,
one genuine third-order integrability condition (C(l-1,2) conditions at level l, the syzygy d_z(d_x E_x - d_y E_y) of
the [u,n]-rows in the eigenbasis of S_u(0)).  The completed symbol shrinks with lookahead (admissible new parameters per
level 11, 4, 3, 2 for lookahead 1..4 at consistent generic data).  Exact jets of screw pinch, Beltrami+contact and C4's
P1' pass every level (validation); random greedy data die at level 5-6, which only reflects the low dimension of the
solution variety, not T''.

## 4. Rank-2 deformations of the counterexample family (exact mod 67108859, formal, truncated)
At a Riccati-family point (`zjet.py`; tangent space of all levels 0..M, `tangent.py`, `symtest*.py`, `second.py`,
`rank2.py`):
- 5-jet tangent space of the truncated variety W_M: 17 at M = 11 and 12 (stable; M = 7..10 gave 54, 49, 40, 26 at L=5..).
- Frame symmetry algebra of n there: span(u, d_z); V(n) = Killing + u + structural junk.
- 14 of the 17 directions keep a Killing (= frame) symmetry of n to first order; the other 3 are z-linear drift modes
  (family parameters varying along z) and keep none.  Along them the first-order variation of dtau ^ d(div n) is
  non-zero (rank 2), while it vanishes on the symmetric directions.
- Second order: W.Q(v, v) = 0 identically for generic tangent vectors at M = 11 and 12 (W_M smooth at the point);
  junk-junk products enter only above level 12, so the test is exact at these truncations.
Reading: rank-2 deformations very probably branch off the translation-invariant family, i.e. T'' fails at least
formally near it.  Not proved: obstructions beyond second order or beyond level 12.  Second prime 33554393 (M = 11): identical counts.

## 5. Consequence for class (b)
Without force balance the twisted case does not close by the frame/symmetry argument: Conjecture T is false, and
its rank-2 refinement (the only version relevant on nested tori, Lemma F) is doubtful near the translation-invariant
family.  A proof of class (b) must use force balance (M9/M15's chart) or global topology.  Suggested next steps:
(a) construct the rank-2 'modulated' family (parameters P(z) with P' in the admissible drift space D(P)) to high order
and test force balance on it; (b) higher-order / deeper-level obstruction tests (M = 13, 14); (c) the homogeneous case
(non-unimodular Lie algebra R x_M R^2, M = [[0,a],[-1,c]], c = -div n) for completeness.
