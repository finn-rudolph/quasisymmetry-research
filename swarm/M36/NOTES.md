# M36 NOTES

**Status (17 Nov 09:45):** started. Reading done (M32 result/theorem/NOTES/cluster README, exporters gx1/gx2/gx7, guide
Sec. 2.4, 4, 5.2-5.6, 6). Nothing decided yet.

## 0. Observations before computing

- COUNT CAVEAT (changes the expectation of the brief): "5 parameters + 9 unknowns - 11 equations = 3 = dim of the
  invariant family" only says that the invariant family has the expected dimension. For a system with the half-turn
  parity (odd variables v = (odd kernel coordinates, P, u11), even variables e) the odd equations are
  M(e) v + (cubic and higher in v) = 0, a SQUARE system in v for given e (M32: 6 x 6 or 7 x 7 after reduction); generic
  count: besides v = 0 there are finitely many nonzero branches v(e), and the 5 even equations then cut a 3-fold Y' out
  of the 8-dimensional even space. So a second 3-dimensional component Y' with (P, u11) != 0 is what a naive count
  PREDICTS, unless the structure forbids it. M32's Lang-Weil statistics (26 general fibres without F_p-point) do not
  test this: a random second jet lies under a 3-fold with probability p^-2.
- Feasibility: M32's reduced system at a FIXED second jet (9 unknowns, 11 equations, degrees 5..11; high degree in
  c3_6, c3_7 because the greedy elimination used "unnatural" pivots) already exceeds 2.2 GB in msolve. A total-space
  slice (11 variables, 11 equations) is far heavier. So: (a) numerical search first, (b) exact work on better
  formulations, (c) cluster job for the slice.
- Dilation symmetry chi(x) -> chi(lambda x)/lambda, u(x) -> u(lambda x): level-n coordinates have weight n-1, the
  six second-jet numbers (P, T, u11, u12, u21, k) weight 1; k = 1 is a dehomogenisation. Other charts: u11 = 1 (then
  S != 0 and "not of symmetric type" hold automatically, no Rabinowitsch variable), P = 1.
- Normal-form symmetries: half-turn sigma about e_x: (P,T,u11,u12,u21) -> (-P,T,-u11,u12,u21); reflection y -> -y:
  (P,-T,u11,-u12,-u21).

## 1. Plan

1. `jetsys.py`: float / complex / mod-p / high-precision engine for stage-L jets in plain coefficient space (bilinear
   index structure), normal form at an axis-type point. Gauss-Newton search for REAL and complex stage-9 jets with
   u11 != 0 or P != 0, W0 != 0, S != 0. Cross-check against M32's exporter mod p.
2. If such jets exist: dimension of the component (rank of the Jacobian), image in parameter space, real points,
   stage 10. If none is found: say what that is worth.
3. Symbolic-second-jet model (mod p) for exact slices; cluster job for the total-space slice.

## 2. (AXG'_9) is FALSE over R (CLAIM, numerical to 1e-59; 17 Nov 10:15)

- `jetsys.py`: stage-L jet equations in plain coefficient space, bilinear with integer structure constants (written
  from guide Def. 4.1; `v1_jetsys_check.py`: all rows agree with a sympy computation on random integer jets; kernel
  n+5 / cokernel (n-2)^2 per level reproduced; complex example of the guide is an exact zero).
- `search9.py`: stage-by-stage Gauss-Newton (levels 3..L; least-squares completion + random kernel element + GN on the
  stage-n subsystem) from random real second jets, normal form k = 1, B0 = u0 = e_z. Stage 8: always converges.
  Stage 9: 16 of 24 starts (seed 2) converge to REAL stage-9 jets with (P, u11) != (0, 0), S != 0, W0 != 0
  (`runs/s9_seed2.npz`); e.g. (P,T,u11,u12,u21) = (0.4759, -0.0500, -0.3824, 0.1642, 0.0103), W0 = -0.4566.
- `ana9.py`: at all 16 points the Jacobian (706 free unknowns) has nullity 26 = the expected dimension (33 - 7) with a
  gap of 1e5..1e8, and the projection of the null space to the 5 parameters has rank 3: locally the solution set is a
  smooth 3-fold (times free directions) whose image in parameter space is 3-dimensional, NOT inside {P = u11 = 0}.
- `refine.py` (mpmath, 70 digits): the first jet refines to max |residual| 9e-67 over ALL 765 equations;
  `runs/real_jet9_a.json`; `v2_verify_jet.py` (independent dictionary-polynomial check from the definition):
  residuals <= 1.6e-59, W(0) = det(grad F, grad G, B) = -0.4566 = -4 (T + u12), s1 = -0.3824, s2 = 0.0872.
- So the stage-9 variety Y has (at least) a second 3-dimensional component Y' with real points over second jets that
  are not of symmetric type. Theorem G needs (AXG'_L) with L >= 10.
