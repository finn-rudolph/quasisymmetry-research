# M7: closed field lines around a regular axis, solved order by order

Open item 5 of `reports/quasisymmetry.tex`, Section "What is open after round 2"; continues L2
(`swarm/L2/NOTES.md`, SUMMARY items 1-5, `closed_line_near_axis.md`). Aim: confirm or refute the order-4
obstruction (order 5 for planar axes) of weakly quasisymmetric MHS equilibria with closed toroidal field lines
around a regular axis, with |B| varying along the axis, as a resolved result rather than a count. Protocol:
`swarm/README.md` (sections "Round 2", "Round 3").

## What is known
- Reformulation (accepted by the orchestrator, re-derived): MHS + weak QS (W) + closed lines is equivalent to a map
  X(rho, theta, z) with d_z|X_theta|^2 = 0, d_theta g_theta z = 0, d_theta Jac = 0, d_theta d_z g_rho theta = 0 and the
  z-mean radial balance. The common period of the lines of a surface follows from L1's lemma.
- Branch with B0 varying on the axis (lead 2's branch): lines close after one turn, curvature zero at the extrema
  of B0 (inflection points), no symmetric member. Order-n condition Phi_n with identically vanishing top harmonic;
  cumulative count 3, 3, 1, -1, -5 after Phi_2..Phi_6 (planar reflection-symmetric axis: 2, 2, 1, 0, -2),
  confirmed by Galerkin rank: formally overdetermined from order 4 (5 planar). Heuristic (nonlinear genericity
  not proved). The branch analysis and the derivation of Phi_n were not redone by the referee.
- Not achieved: a nonlinear confirmation. Galerkin solves ignore the pointwise conditions at the inflection points;
  oversampled least squares is truncation-limited at order 1.
- Shell (lead 8): the twisted elliptic pinch bent on a shell is obstructed at first order in the curvature unless
  the twist is uniform and locked; untwisted planar bendings have J.B = 0 (excluded class).

## Plan
1. A smooth solver for the tower: frame components, exact ODE solves per order in z, data = axis curve and B0
   profile as unknowns, the inflection points handled analytically (local expansions there, matched), so that
   each order is a well-posed linear problem with a finite-dimensional cokernel.
2. Order 4 (non-planar) and 5 (planar): compute the obstruction as numbers converging with resolution; if they
   are non-zero for every choice of the remaining free functions (sample the free data), record the obstruction;
   if a choice makes them vanish, continue to the next order.
3. Optional, if time remains: L2's shell item (ii): other straight seeds (C1's homogeneous stream functions
   r^(m+1) h(theta), non-elliptic loops), and whether the J.B != 0 twist modes die at second order.
4. Write the result in `swarm/M7/result.md`, stating the definition met (weak QS (W), not Boozer).

## Output
`swarm/M7/NOTES.md` (summary at the top), `result.md`, scripts. Import L2's code by path or copy it.
