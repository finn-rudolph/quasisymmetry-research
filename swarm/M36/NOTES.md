# M36 NOTES

**Status (17 Nov, about 12:10 workstation time): the brief's question is answered at stage 9.** Results in
`result.md`, statements and proofs in `theorem.md`.
(1) PROVED (computer-assisted, Krawczyk test in ball arithmetic, `cert9.py`; uses guide Prop. 4.2): a real stage-9 jet
at an axis-type point with W(0) = -0.4566, strain s1 = -0.3824 and P = 0.4759 exists (hyperbolic type), and one of
ELLIPTIC type (Hess_perp psi positive definite, det 1.0324; P = 0.1212, u11 = -0.2830, W(0) = -5.505); so (AXG'_9) is
FALSE, also for elliptic second jets, and M32's Theorem G needs a statement at stage >= 10, naturally (AXG_10).
(2) NUMERICAL: the stage-9 variety has a second real 3-dimensional family Y' (besides the invariant family Y_inv):
smooth of dimension 26 = 3 + 23 in normal form, image V' in the parameter 5-space 3-dimensional, of high degree, many
sheets over (T, u12, u21); Y' meets {P = u11 = 0} in a curve of non-invariant jets, crosses {W0 = 0} and reaches
{S(0) = 0}.
(3) NUMERICAL, stage 10: none of 186 sampled real points of Y' (S(0) != 0) extends (exact linear test, defect 4.7e-7 ..
3.7e-3 against 1e-14 at stage 9), also next to W0 = 0; the defect is small where the strain is small; a direct search
(52 starts) finds no real stage-10 jet with W0 != 0 and S(0) != 0 (it finds one with W0 = 0 and strain: the W = 0
family). (AXG_10) is open.
(4) The exact route of the brief (symbolic second jet, slices of the total space, msolve) does not pay: over a fixed
triple with (P, u11) symbolic the reduced system has 20 equations, 22 variables, degree 19, 28205 terms.
Nothing is running. Large files in `runs/` (t2_3_m1*, > 2 MB) are not committed; regenerate with the commands in Sec. 5.

Next steps (for whoever continues): (a) (AXG_10) on Y' and on Y_inv: structure (M37), or certified lower bounds of the
stage-10 defect on compact pieces of Y'(R) with interval arithmetic (the test is linear, Lemma 1); the behaviour of
the defect as W0 -> 0 is the place where a proof must use W != 0. (b) A path-faithful tracker (certified steps) for
`mono.py`, then monodromy to saturation over one triple: degree and irreducible components of the stage-9 variety over
C. (c) The same engine (`jetsys.py`, `jetlib.py`) at GENERIC points (u(0) = (a, 0, 1)) is a cheap tool for the general
stage-10 question; not tried. (d) An exact mod-p confirmation of Y' needs a better formulation than Sec. 5's.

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

## 3. Tools added (10:30-11:10)

- `jetlib.py`: `Solver(L, chart, fixpar, cplx)` (charts: 'k' kappa = 1; 'W' scale fixed by T + u12 = 1, k free, so W0 != 0
  unless k = 0; 'u11'), staged Gauss-Newton, tangent space by dilation-scaled SVD, `walk` (random walk on the variety).
- `e1_fibre.py`: all five parameters fixed at the second jet of `real_jet9_a`: 1 of 30 real starts converges, to the
  base jet itself (nullity 23 = only the free directions: the jet is isolated over its second jet). Fibre degree of
  Y' -> V' not determined this way (too few successes).
- `mono.py`: monodromy over the parameter 3-space (T, u12, u21): square 680 x 680 system (23 free directions frozen by
  a pivoted QR), complex path tracking along closed loops; orbit = fibre of one irreducible component. Running.
- `e2_sample.py`: random-walk samples of the real variety (for interpolating the image V' in parameter space). Running
  (`runs/samp_A.npz`).
- `e3_stage10.py`: stage-10 search in the chart W (written, not yet run).
- Stage 10, chart k, 12 starts (`runs/s10_seed3.txt`): one jet found, with W0 = 0, P = 0 (T = -u12), u11 = 0.35,
  nullity 34: a jet of the W = 0 stratum with strain (such jets are known to exist: X7); nothing with W0 != 0.
- OBSERVATION used by the stage-10 test: in the equations of levels <= 10 no product of two unknowns of level >= 7
  occurs, so with the levels <= 6 frozen the stage-10 system is LINEAR in the unknowns of levels 7..10. Hence
  "a stage-9 jet extends to stage 10" is a linear consistency test on its 6-jet, and the 23 free directions of the
  stage-9 variety (levels 7, 8, 9) enter affinely.

## 4. First structure results on Y' (11:10-11:45)

- Interpolation (`e4_interp.py`, 221 real samples from 8 independent starts): NO polynomial relation of degree <= 5
  among (P, T, u11, u12, u21) on the samples, in any parity class (smallest relative singular values 1e-7 at degree 5,
  the usual Vandermonde decay, no exact null vector). So the image V' is not cut out by low-degree equations.
- Monodromy over the triple (T, u12, u21) (`mono.py`): loops with |T + u12| constant (W0 away from 0). First closed
  loop from `real_jet9_a` (P = 0.476, u11 = -0.382) ends at ANOTHER point over the same triple with complex
  (P, u11) = (0.358+0.080i, 0.215+0.333i): the cover Y' -> (T, u12, u21)-space has degree > 1 and V' is multi-sheeted
  over the 3-space. Technical: the 23 free directions (levels 7-9; the stage-9 system is linear in them) must be
  recentred (minimum-norm solution of the linear system for levels 7..9) along the path, otherwise the frozen slice
  degenerates and the point runs to infinity; loops through T + u12 = 0 hit poles.

## 5. Stage-10 defect on Y', monodromy count, exact slice attempt (10:40-11:00 workstation time)

(Clock note: the session started 09:32; times in Sec. 2-4 above are about one hour too late.)
- `e5_defect.py` (`runs/defect_a.txt`): walks from 16 real stage-9 jets (12 steps each). rho_9 <= 4e-14 everywhere
  (the linear consistency test reproduces "is a stage-9 jet"); rho_10 lies between 2.6e-6 and 3.7e-3 at all points
  with W0 != 0: none of the sampled 6-jets extends to stage 10. One walk (start 6) ran into W0 = 0: there
  rho_10 = 1e-14, i.e. the jets with W0 = 0 and strain DO extend to stage 10 (the W = 0 family, known since X7).
  So the closure of Y' meets {W0 = 0}, rho_10 -> 0 as W0 -> 0, and the guard W0 != 0 is essential at stage 10.
- `mono.py` (`runs/mono_a2.txt`): over the triple of `real_jet9_a` every successful loop so far gives a NEW point of
  the fibre (7 new points in 11 loops, complex (P, u11), all different). The fibre of Y' over a triple is large; the
  tracker is not path-faithful (the same loop with two step controls ended at two different points), so the count is
  a lower bound for the number of stage-9 jets over the triple, not a statement about one irreducible component.
  Endpoints must be filtered by the full residual (one end point had 8e-4: off the variety).
- Exact slice attempt: M32's `gx7_export_sym.py` / `gx8_reduce_sym.py` (copied here unmodified so that output lands in
  `swarm/M36/runs`) at (T, u12, u21) = (2, 3, -1) with (P, u11) symbolic, mod 32003: after constant-pivot elimination
  20 equations in 22 variables, degrees 7..19, up to 28205 terms (`runs/t2_3_m1_red.ms`, 5 MB, not committed).
  The unknowns of levels 5-7 enter linearly with pivots that are polynomials in (P, u11, ...). Far beyond msolve at
  3 GB; not a sensible cluster job in this form.

## 6. Certificate (11:15 workstation time)

- `cert9.py`: Krawczyk test in ball arithmetic (python-flint arb, 400 bits) for the square system of theorem.md
  Prop. 3 (624 row-basis equations incl. all Laplace rows, exact ranks over Z, + 56 Phi-conditions; 26 coefficients
  frozen): PASSED (8 s): |G(z0)| <= 3.6e-60, ||I - Y DG(Z)|| <= 8.8e-7, |K(Z) - z0| <= 8.8e-47 < r = 1e-40.
  So a real stage-9 jet with P = 0.4759.., u11 = -0.3824.., W(0) = -0.4566.. exists: theorem.md Theorem 4
  (computer-assisted; uses guide Prop. 4.2 through Prop. 3). (AXG'_9) is false.
- theorem.md written (Lemma 1, count, Prop. 3, Theorem 4, claims C1-C5, consequence for Theorem G).
- Stage-10 search in chart W (`runs/s10W_seed11.txt`, in progress): limits are S(0) = 0 jets, k -> 0, stalls near
  symmetric type; nothing with W0 != 0 and S != 0.

## 7. Symmetric-type second jets; stage 10 in chart W (11:30-11:50 workstation time)

- `e6_symtype.py` (P = u11 = 0 fixed, general starts, 30 trials, 20 converged): 8 jets with S(0) = 0 (nullity 32-34);
  8 jets of nullity 26 / parameter rank 3 whose odd part on levels <= 6 is < 1e-11: the invariant family Y_inv
  (so the plain engine reproduces M32's family and its dimension); 4 non-invariant jets (odd part 0.1-0.4 of the
  low levels) with s2 != 0, W0 != 0, nullity 24, parameter rank 1: the curve Y' cap {P = u11 = 0}.
  CAVEAT on the "odd" columns printed by search9 / jetlib.describe: they include the free directions of levels 7-9
  (random kernel elements), so they are large also for invariant reduced points; use the levels <= 6 only.
- `e3_stage10.py --chart W` (40 starts): 4 jets with S(0) = 0 (u11 = 0, u12 = -u21; nullity 37); 1 spurious
  "jet" with k = -0.0028: level profile 1, 7e-2, 5e-3, 3e-4, 2e-5, 1e-6 for levels 2..7: a small perturbation of the
  uniform field chi = z with u = e_z + (2D divergence-free field), where everything is small in absolute terms;
  singular values continuous down to 1e-16, no solution after rescaling. Everything else stalls. No stage-10 jet
  with W0 != 0, S != 0.
- For M37: `runs/samp_A.npz` (Q = second jets of 221 real points of Y', LOW = their coefficients of levels <= 5) and
  `runs/defect_a.npz` (rec = P, T, u11, u12, u21, W0, rho_9, rho_10 at 197 points).

## 8. Monodromy final count, complex search (12:00-12:10)

- `mono.py`, 60 loops over the triple of `real_jet9_a` (`runs/mono_a2.txt`, `runs/mono_a.npz`): 39 loops failed,
  21 closed; of the 21 end points 10 are verified stage-9 jets over the base triple (all equations < 1e-9), pairwise
  different complex (P, u11) (distance > 0.11), none equal to the start; 11 had left the variety (the square pivot
  subsystem has spurious zeros; filter by the full residual). The tracker needs certified steps before the orbit can
  be trusted as ONE component.
- Complex starts at stage 9 (`e3_stage10.py --L 9 --chart k --complex`, `runs/s9c_seed7.txt`): 8 of 16 converge, all
  with nullity 26, parameter rank 3, complex (P, u11) != 0: the same local type as Y'.
- Cleaned `runs/`: debugging scripts and the exact-slice files t2_3_m1* removed (regenerate:
  `swarm/sw run M36 swarm/M36/gx7_export_sym.py --p 32003 --L 9 --tag t2_3_m1 -- 2 3 -1`, then
  `swarm/sw run M36 swarm/M36/gx8_reduce_sym.py t2_3_m1 --mode full`).

## 9. CORRECTION (12:20): what the walk of Sec. 5 reached

The 11 points of `defect_a` with rho_10 ~ 1e-14 have u11 = s2 = 0 (and W0 = 0): the walk ran into the locus S(0) = 0,
not into "W0 = 0 with strain". Sec. 5's sentence "the jets with W0 = 0 and strain DO extend ... rho_10 -> 0 as
W0 -> 0" is wrong as an inference from that walk. Facts: (i) a stage-10 jet with W0 = 0 and strain exists (direct
search, `runs/s10_seed3.txt` trial 1: P = 0, T = -u12 = 0.0112, u11 = 0.352, nullity 34); (ii) on Y' the defect does
NOT tend to 0 at W0 = 0: the walk of start 16 crosses W0 = 0 with strain (0.076, -0.060) and rho_10 = 4.7e-7 at
|W0| = 3e-5, like its neighbours at |W0| ~ 1e-3; (iii) rho_10 correlates with the size of the strain (Spearman 0.5)
and vanishes where the walk reached S(0) = 0. theorem.md C4 and result.md item 7 are corrected.

## 10. Elliptic type (12:30)

- All 16 jets of `s9_seed2` are of hyperbolic type (det Hess_perp psi < 0); of the 224 samples of `samp_A`, 37 are
  elliptic. `e7_elliptic.py` rebuilds full jets from stored samples (second jet held fixed, levels <= 5 from the file,
  levels 6-9 by least squares + Gauss-Newton): `runs/ell.npz` (2 jets, det Q = 1.03, 0.97).
- `refine.py` -> `runs/real_jet9_ell.json` (residual 2.5e-61), `v2_verify_jet.py` (now also prints Hess_perp psi(0)
  from grad psi = B x u): positive definite, det 1.0324; `cert9.py`: KRAWCZYK TEST PASSED (`runs/cert9_ell.txt`).
  theorem.md Theorem 4'.

## 11. Check of guide Prop. 4.2 in this engine (12:40)

`v3_prop42_check.py`: for n = 5..9, on random real stage-(n-1) jets (axis-type normal form) the (n-2)^2 cokernel
conditions of the level-n system are c = L phi with phi = [Phi]_(n-4), L fixed of rank binom(n-2,2) (relative error
<= 1e-13 on test samples): ALL OK. This is the only outside input of Theorems 4, 4' (through Prop. 3).

## 12. Stage-10 test on the invariant family (12:50)

`e5_defect.py runs/symtype.npz --idx 5 6 7 10 11 14 16 17 2 12 --steps 0`: at the 8 real invariant stage-9 jets
rho_9 <= 6e-14 and rho_10 = 5.9e-8 .. 3.8e-3 (none extends: (AX)(i) at 8 real points, independent of the mod-p
engines); at the non-invariant jets 2 and 12 over symmetric type rho_10 = 2e-4, 1e-3. Nothing is running.

## 13. M37's slice, numerically (13:00)

`jetlib.Solver(..., lincon=[({name: coef}, value), ...])` now takes linear conditions on the second jet.
`e8_base.py x y t`: base point (P + u11, T + u12, T + u21) fixed, (u11, T) free. At the base point of jet A, 50 real
starts: 4 converge: one S(0) = 0 jet (nullity 31, rho_10 = 7e-15) and three jets with strain, isolated (nullity 23),
(u11, T) = (0.566, -0.007), (0.298, 0.199), (0.395, 0.365), rho_10 = 1.4e-3, 1.9e-5, 8.7e-6 (`runs/base_a.txt`,
`runs/base_a.npz`). Low success rate (8 %): more starts or complex starts would find more branches.
Nothing is running.
