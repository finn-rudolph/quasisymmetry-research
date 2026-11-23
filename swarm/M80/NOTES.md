Last updated 2026-11-23 11:20 by M80 (Claude Opus 5.5)

# M80 notes

Status (11:20): method built and first full pass at l = 2^61 - 1 (M76's eight orders, M76's decided set): every
point of F' that is integral above l reduces to a computed point; rank A_2 = 96 at every chart-type point; the
integrality obstructions and the low-rank (non-chart) points are excluded by local tropical tests. Rerunning floc.py
U1, U2 with the final code; then a second prime, write-up.

## Route (and why it differs from the map)

The map's exact resultants of factor pairs are too slow (timed: degree (23,41)x(21,37) pair 41 s, bigger ones
minutes; ~1000 big pairs). Instead (all exact statements, the computations mod a prime are exact over F_l):
1. Rank criterion: rho := rank of A_2(r, z) (A2-Macaulay K = 2 of M75's N, 153 rows) over Q(r, z) = 96, exact
   (`rho.py`: fraction-free elimination over Z[r, z], 96 pivots, pool empty; `runs/rho_K2.txt`). e_U is in the
   Q(r, z)-row space (Theorem B), so rank [A(p); e_U] <= 96 at every point p; hence rank A(p) >= 96 implies e_U in
   the row space of A(p) for all three U, and then for every A2 (evaluation, as in rootcheck.py).
2. Reduction: rank over Q(p) >= rank of the reduction at a prime P of Q(p) above l (p P-integral).
3. floc.py: for each factor phi of the base order: G = gcd_s prod_psi Res_z(phi, psi) mod l; its roots (all of F_l-bar,
   via fq_default) carry the reductions of the r-coordinates of the P-integral points of F' on phi; H(z) = gcd of the
   z-polynomials; every orbit: rank A_2 over E = F_q[z]/(h) (regular representation, nmod_mat).
4. tropint.py (global): a non-integral point of F' at P has valuation vector w on a ray of the tropical curve of a
   factor of EVERY order with a common edge root (ultrametric argument, all coefficients l-units, asserted). Left
   (all three U): w = (-1, -2) with T = r^2/z in {1/2, 3/8} (Phi = (2T - 1)(8T - 3)^5 exact, infpar.py) and
   w = (0, -1) at r = 2 (and r = 6/5 for U3).
5. Local tests at those points at infinity (tropint.py --infpar 1/2, 3/8; --infz 2, 6/5) and at the low-rank
   non-chart points (-8, 40), (0, 24), (0, 16) (tropint.py --at): no common ray with a common edge root -> no point
   of F' reduces there.

## Done

- rho = 96 exact (rho.py, 174 s).
- tropint (global) U1-U3: only the two directions above. Local tests: all pass (U1-U3) at (0,1/2), (0,3/8) [chart
  (1/r, r^2/z)], (2, oo), (6/5, oo); at (-8,40), (0,24), (0,16) for U1 (U2, U3 to do).
- floc U1 (old version, skipped r = 0, 2 lines): 37 orbits, rank 96 at all but (-8,40), (0,24), (0,16) (rank 39, 22).

## Next

- floc U1, U2 with the final code; local tests at every low-rank point; second prime (internal check);
  result.md.
