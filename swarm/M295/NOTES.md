STATUS 11:25 | now: exact exclusion runs (mirror tower two-jet test) + write-up of Theorem A | since last: no example found; mirror tower E1,E2 derived and checked exactly (tower.py); Theorem A (trig-polynomial lines force grad phi in the wire+entire mirror class); K=1 class symmetric; quadratic and single-mode cubic h excluded for all amplitudes | next: cubic/wire families, K=1 check script, result.md

# M295 notes

Start 10:39 EST, deadline 14:39 EST (20 Dec 2026).

## Hand analysis so far (all CLAIM, by hand, not yet checked by script)

1. **Vacuum is a shape problem.** The harmonic field tangent to a torus S is unique up to scale, so "vacuum + QS on
   S" is a condition on S alone. R-type on S reads G := Hess Phi(grad Phi, grad Phi) = 0 on S (the infinity-Laplacian
   of Phi vanishes on S). Locally near any analytic S a solution exists (Cauchy-Kovalevskaya with d_n Phi = 0); the
   whole difficulty is regular continuation to the axis. For Phi = phi + h, h a harmonic polynomial odd in y
   (reflection-closed class, all lines closed), an R-type torus lies in the algebraic surface {N = 0}, N = r^6 G.
2. **K = 1 line-time class is symmetric.** X = x0(y) + a(y) cos tau + b(y) sin tau, B = X_tau/|X_tau|^2 in class K
   forces: centres on a curve, ellipse in its normal plane; then the volume condition forces a straight centre
   line; then either all lines are uniform circles (B = grad phi) or confocal ellipses in parallel planes (2D
   field, translation symmetric). So one line-time harmonic allows no nonsymmetric field at all.
3. **Force-free = monoenergetic flow.** B.grad B = -grad Q, div B = 0 gives an equilibrium with p = -E (orbit
   energy). Constant pressure iff all orbits have the same energy; then |B|^2 = 2(E - Q) is explicit.

## Dead ends (with reason)

- Homogeneous (scale-invariant) fields: candidates come in open families of lines, so a shell, so symmetric.
- Fields with all lines circles and |B| constant on each: the torus is a "normal-circle surface" of a centre
  curve; no handle on the interior continuation.
- B = B_sym + (term vanishing on S): in the elliptic classes (vacuum, linear Beltrami) unique continuation kills it.
