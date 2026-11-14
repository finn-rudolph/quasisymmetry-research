# M1 NOTES (vacuum, class (b) near a regular closed axis)

STATUS (14 Nov, FINAL, returning: mission answered with "what survives"). Files: theorem.md (answer, Prop. B, Cor. C),
lemma_axis_strain.md (Lemma A), lemma_A_check.py/.txt (exact sympy), seedB_defect.txt (two primes).
Answer: the near-axis expansion of rank M_6 cannot exclude class (b). Prop. B (proved, linear algebra over F[[r]]):
an approximate kernel vector v with M v = 0 mod r^n0, v(0) outside the 5 symbol-kernel vectors, forces every
163-minor to vanish to order n0 + d0 - 1 (d0 = defect at r = 0). Near a closed axis, u = d_s y gives such a v on all
near-axis data consistent to order n (n0 >= n - a), because Lemma A makes the strain of u non-zero on an arc of the axis.
So minors can be non-zero only where the near-axis normal-form system is already unsolvable, and c_K = 0 is implied
by solvability at order K - d0 + a + 2: the rank route only transcribes near-axis solvability conditions. What survives:
the near-axis weak-QS vacuum expansion about a closed axis from order 3 on (Garren-Boozer; lead 3 / M3).
Lemma A (proved): S|_axis = -(1/B0)[[kappa'/kappa, q0+tau],[q0+tau,-kappa'/kappa]], q0 = -(B0/2) t.curl u; kappa > 0;
S not identically 0 on a closed axis. Equals Landreman-Sengupta first order (any helicity); helical axis tau = -q0.
Next steps for a successor: (1) referee Lemma A, Prop. B, Cor. C; (2) do not pursue the rank route near the axis;
(3) a vacuum near-axis obstruction at order 3 could be set up frame-free from Lemma A's first-order relations
(no Boozer coordinates, weak QS), as a complement to M3's MHS work. Not done: explicit J(r) and an exact valuation.

## Done
1. Lemma A (proved by hand; exact sympy checks) `lemma_axis_strain.md`, `lemma_A_check.py/.txt`: strain of the
   normalised symmetry field on a regular axis, Frenet form S = -(1/B0)[[kappa'/kappa, q0+tau],[q0+tau,-kappa'/kappa]],
   q0 = tr(Hess psi~)/2 = -(B0/2) t.curl u; kappa > 0 on the axis; S not identically 0 on a closed axis (else helix
   with tau = -q0 != 0). Checks: matrix algebra; equals S from Landreman-Sengupta-Plunk first-order QS (any helicity,
   sigma eq. eliminates sigma'); helical vacuum axis tau = -q0. Symmetric cases: axisym. vacuum q0 = 0 <=> L4 Lemma 3.
2. Isodynamic seed B (P1's rigid_rank.py 7 B): rank M_6 = 155 (defect 8, kernel vectors in every degree incl. 0),
   N=7: 226 of 235. Seed A: 163 / 235 as recorded by P1.

## Plan (remaining)
1. (done) Write lemma_axis_strain.md (Lemma A, proof by hand) + exact/40-digit check on a helical vacuum field
   (Killing u: predicts tau_axis = -q0).
2. Write theorem.md: Proposition B (approximate kernel vector => minors vanish mod r^n, with valuation bound),
   Corollary (rank route dominated order by order by near-axis solvability), what survives.
3. Cheap illustration: defect of M_6 at an isodynamic jet (P1 seed B), lower bound for the r-valuation.

## Remarks on earlier evidence
- L4's near_axis_rank.txt: the values eps = 1e-1, 1e-3, 1e-5 are taken mod p, where "small" has no meaning;
  the run shows only that the minors are not identically zero along the helical family (hence non-zero for all
  but finitely many eps, so arbitrarily close to the helical axis). It says nothing about the r -> 0 order.
