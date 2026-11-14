# M3: the near-axis obstruction as a quadratic form in the non-circularity

Lead 3 of `reports/quasisymmetry.tex`, Section `sec:leads2` ("The near-axis obstruction as a quadratic form"),
not taken up so far. Aim: compute the fourth-order obstruction in closed form and decide whether it can vanish.
Protocol: `swarm/README.md` (sections "Round 2", "Round 3").

## What is known
- P2 (`swarm/P2/near_axis2.md`, `nae.py`, `obs*.py`; report Section "Near-axis expansion with the axis unknown"):
  near-axis expansion of a quasisymmetric MHS equilibrium about a regular axis, the axis curve among the
  unknowns. Linearised at axisymmetric seeds the system is short by 0, 1, 4, 8 functions of the toroidal angle at
  orders 2-5 (Garren-Boozer count). Second order solvable with a non-circular axis; at fourth order, along one
  family with two field periods, the least-squares minimum is 0.10 eps^2 in the axis amplitude eps (6.2e-5,
  2.6e-4, <= 1.0e-3 at 2.5%, 5%, 10%), in the second toroidal harmonic, with on-axis iota 0.216 + 14.6 eps^2:
  the fourth-order equations hold to first order in the non-circularity and fail at second order. Numerical,
  one family, a local minimum: not a proof. P2's solver was validated against pyQSC at second order only
  (pyQSC is not installed here; do not install packages).
- Garren-Boozer: QS near-axis is overdetermined from third order in general; the question here is the size and
  sign structure of the failure near a circular axis.

## Plan
1. Base state: the circular-axis (axisymmetric) near-axis solution to fourth order, with its free data (B0,
   eta-bar or elongation, iota0, pressure and current profiles at the needed orders). Perturb the axis by
   eps * (non-circularity: curvature/torsion modes with field-period symmetry n_fp) and expand every order of the
   near-axis system in eps to second order.
2. Order eps: the linearised near-axis system at the axisymmetric base; its kernel and cokernel per toroidal
   mode (closed form, SymPy). Order eps^2: project the quadratic forcing onto the cokernel, after using the
   freedom left at order eps. The result is a quadratic form Q(eps-modes; base data).
3. Check against P2's numbers (0.10 eps^2 and iota0 = 0.216 + 14.6 eps^2 for that family) before trusting it.
4. Decide: is Q definite for all base states, or does it vanish on special base states / special mode
   combinations? A zero locus would be a candidate family that survives fourth order (then continue it, e.g.
   to fifth order); definiteness is a theorem for nearly circular axes at fourth order (state its hypotheses:
   which definition of QS, which orders, smallness).
5. Write the derivation in `swarm/M3/quadratic_form.md`; verify every symbolic step numerically on P2's code.

## Output
`swarm/M3/NOTES.md` (summary at the top), `quadratic_form.md`, scripts. Import P2's code by path or copy it.
