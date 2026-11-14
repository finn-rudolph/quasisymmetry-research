# M1 NOTES (vacuum, class (b) near a regular closed axis)

STATUS (14 Nov, start): analysis phase. Main finding so far (by hand, being written up):
the near-axis expansion of rank M_6 cannot by itself exclude class (b): on near-axis data for which the
near-axis QS (normal-form) system is solvable to order n, the symmetry field u gives an approximate kernel
vector of M_6 with non-zero 0-jet, so every 163-minor vanishes to that order (linear algebra over F[[r]]).
The hoped-for "leading coefficient = non-zero polynomial in data of order <= 2" is impossible on QS-consistent
data; certification is possible only where the near-axis system itself is obstructed (Garren-Boozer orders).
New positive lemma (Lemma A): on a regular axis, the strain of u (normalised u.B = 1) is
S = -(1/B0) [[kappa'/kappa, q0+tau],[q0+tau, -kappa'/kappa]] (Frenet frame, q0 = tr Hess_perp psi~ / 2),
so S != 0 somewhere on every closed axis (vacuum); also kappa > 0 everywhere on the axis.

## Plan
1. Write lemma_axis_strain.md (Lemma A, proof by hand) + exact/40-digit check on a helical vacuum field
   (Killing u: predicts tau_axis = -q0).
2. Write theorem.md: Proposition B (approximate kernel vector => minors vanish mod r^n, with valuation bound),
   Corollary (rank route dominated order by order by near-axis solvability), what survives.
3. Cheap illustration: defect of M_6 at an isodynamic jet (P1 seed B), lower bound for the r-valuation.

## Remarks on earlier evidence
- L4's near_axis_rank.txt: the values eps = 1e-1, 1e-3, 1e-5 are taken mod p, where "small" has no meaning;
  the run shows only that the minors are not identically zero along the helical family (hence non-zero for all
  but finitely many eps, so arbitrarily close to the helical axis). It says nothing about the r -> 0 order.
