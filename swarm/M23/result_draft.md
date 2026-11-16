# M23 result (PRELIMINARY, 15 Nov 2026, being extended; NOTES.md has the log)

Scope: formal near-axis (Boozer) expansions about a regular axis, X28's Theorems A/B (`swarm/X28/theorem.md`), with
eta nu != 0 and kappa > 0. "Passes order n" = the level-n conditions of X28 hold (physical quasisymmetry through order
n, P_(n+1) completable). Formal expansions are not fields; no convergence is claimed anywhere. Normalisation: g = 1
(arclength), eta = 1 (scaling); nu is the helical transform per unit length.

## Proved (exact computer algebra over Q plus written arguments; `theorem.md`)

1. **Quadrupole variables (Lemma 1).** P = kappa'/kappa - nu sigma, T = tau + nu/kappa^2 (with current: tau - I2) are
   the components of the normal Hessian of the vacuum potential on the axis in the Frenet frame; the Riccati equation
   becomes kappa'' = 2P kappa' - (P^2 - P' + nu^2) kappa + nu^2/kappa^3 - 2 nu T/kappa. In a parallel frame first
   order is a linear (AKNS-type) system for the Hasimoto curvature.
2. **Second order (Theorem 2).** Q2 = (8/3) Theta'' + lower order, Theta = (P^2 + T^2)/2, fully explicit (44 terms).
3. **Third order, vacuum (Theorem 3).** The conditions are equivalent to: (kappa, kappa', P, P', P'', T, T') is an
   orbit of an explicit rational vector field (T'' from Q2, P''' from C3) lying in one explicit polynomial hypersurface
   Xi-hat = 0 (1698 terms; `runs/xi_polys.txt`). So an axis passing third order is determined by 7 numbers and the
   prescribed constants, and must satisfy xi_k = X^k(Xi-hat) = 0 for all k.
4. **Helices are isolated (Lemma 4)** on a non-empty Zariski-open set of the helix family (exact rank at 6 rational
   helices).
5. **Zero-quadrupole axes, vacuum (Lemma 5).** P = T = 0: kappa^2 = A + B cos(2 nu s), tau = -nu/kappa^2 (Bishop
   curvature vector on a centred ellipse). They satisfy the second-order condition identically (with b2 = u^2/2) and
   never the third-order condition unless they are helices. Closed non-planar members exist (numerical closure 1e-13),
   so explicit closed non-planar axes pass second order exactly.

## Exact symbolic, direct-substitution verification in progress

6. **With pressure and current the zero-quadrupole class passes third order** for every (nu, A, I2) with explicit
   constants (p_psi(0) = nu(2(A^2 - 1) I2^2 nu - A nu + 4 I2)/2, ...), on X28's particular beta branch. Closed members
   exist (for I2 = 0 they are the vacuum curves of item 5). So third order does not exclude closed non-planar axes
   in MHS.
7. **Fourth order on the class** holds iff two explicit polynomials F4(nu, A, I2), D4(nu, A, I2) vanish; real solution
   curves exist (not for I2 = 0). Closure along these curves and the fifth order: in progress.

## Open

- Vacuum, third order, general axes: whether the invariant set of item 3 contains anything but helices. The count
  (15-dimensional extended space, one condition per derivative order) puts a decision at Taylor order ~15-20; the
  float64 search (`search_local.py`) is inconclusive by construction. No sign-definite period integral was found.
- The secondary item (flux-torus identity from M21's strain form) was not started.
