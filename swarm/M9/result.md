# M9 result: M2's chart jets are class (b) jets; where generic jets die and where class (b) jets die

Setting and hypotheses as in `swarm/M2/result.md` (QS-MHS in the one-system form, C(p) != 0, chart s-gauge (p, b, s)
with u = d_s, fixed slice C0 = .7, |u0| = 1, e_s(0) = u.grad|grad p|^2 = 1) and `swarm/P1/theoremA.md` (adapted
coordinates (psi, s, t) with u = d_s, B = d_t, normalised label (L_u B^flat = 0), data (E, F, b, w, C, p'), operator
M_N acting on the Taylor coefficients of v = d_s(E, F); R = {rank M_6 = 163}, Z = {rank M_6 <= 162}).
Evidence levels are stated per item. "Stage N" = the chart system truncated at X-degree N (M2).

**Answer in one line.** M2's non-symmetric jets are in Z from X-degree 9 on, with d_s(E, F) itself as the extra kernel
vector, because the chart system at stage N enforces Theorem A's identity M_{N-3} v = 0; generic (R) jets therefore die
at X-degree 9, not 11, and the family M2 continued to X-degree 10 is a family of class-(b) jets (at the base point, to
the order available). M2's end at X-degree 11 is thus an end of class-(b) jets on that branch (heuristic, see 3).

## 1. Conversion and checks (numerical; code validated)
`m9lib.convert` maps a chart jet to P1's adapted jets: label psi(p) with m = dpsi/dp, m_p/m = (D - C_p)/C (this makes
L_{m u} B^flat = 0), u_P1 = m u, C_P1 = m C, p'(psi) = 1/m; transversal (p(psi), b = 1, s = 0); flow of B in chart space
by Picard series; q(psi, s, t) = Phi_B^t(gamma(psi)) + (0, 0, m s); x = X(q); metric g_ij = x_i . x_j; E, F from the
adjugate. Checks: det g = 1, b and w s-free, C and P = w_t - b_psi functions of psi only, P = 1/m, all to degree >= 7
(the order of the truncation). `build_matrix3` is P1's `rigid_rank.build_matrix` for s-dependent backgrounds; on
random integer s-free jets it agrees with P1's mod-p builder entry by entry (0 mismatches of 4900, `test_builder.py`).
Symmetric control (M2's Killing-u jets sym_N8, sym_N9): P1's six Ricci numerators vanish (1e-14 .. 1e-8 by degree),
d_s(E, F) = 3e-10, rank M_6 = 163, M_7 = 235 (as at P1's seed A).

## 2. The chart forces Z from X-degree 9 (numerical, round-off clean; mechanism exact)
| chart jet | rank M_6 | sigma_163/sigma_1 (R = .3) | sigma_162/sigma_1 | M_6 v / (|M_6| |v|) | |v(0)| |
|---|---|---|---|---|---|
| stage 8 (ts_t8a_N8) | 163 (R) | 3.0e-7 | 3.9e-7 | 4e-5 (top Raychaudhuri rows only: 6e2) | 2.0 |
| stage 9 (pol_s9_N9, mpmath-refined) | 162 (Z) | 4.7e-17 | 1.1e-7 | 6e-17 | 2.2 |
| stage 10 (fh_fs10_N10, mpmath-refined) | 162 (Z) | 1.3e-17 | 4.2e-10 | 2e-17 | 3.3 |
(sigma_164..168 ~ 1e-18: the 5-dim symbol kernel of Lemma S.) The same holds at three random points of the stage-9
solution manifold (low jet moved by .05, full jet by .5; `struct_check.py`). In general, stage N enforces exactly
M_{N-3} v = 0: stage 9 gives M_6 v = 0, stage 10 gives M_7 v = 0 (1.7e-17), and in each case the next operator fails
only in its top Raychaudhuri rows. Mechanism: the chart system holds to degree N - 2 (R3), so the adapted jets satisfy
P1's normal form, hence Phi = 0, to the degree that d_s Phi = M v needs; the identity d_s Phi[y; pi] = L_y v is P1's.
Since v(0) = d_s(E, F)(0) != 0 (E_s(0) = 1), a kernel vector with non-zero 0-jet exists, so the 8-jet is not in R.
The e-chart (L5's chart, `convert(..., uflow=True)`) behaves the same: L5's own degree-8 jet `pol_e8_N8` (another
branch) is in R (sigma_163/sigma_1 = 1.4e-6, M v fails only in the top Raychaudhuri rows), while the degree-9 jet
`pol_e9_N9` and the degree-8 image `s2e_from_s9_N8` of the s-gauge degree-9 solution are in Z (|M v| ~ 5e-16 rel.).
M2's homotopy from `pol_e8_N8` to e-chart degree 9 diverged (M2, dead ends): what Theorem A predicts for an R-jet.
Consequence: every chart jet of X-degree >= 9 that is non-symmetric at first order lies in Z; jets with 8-jet in R
exist only as truncations of X-degree <= 8.

## 3. P1's kernel tower at the stage-10 jet (numerical, clean gaps)
`tower.py`: M_3 .. M_5 exactly as at seed A (ranks 27, 58, 105; projections of the kernel on degree <= K:
[2,6,8,13], [2,6,7,7,12], [2,2,2,2,2,7], the 2-dim "v0-family"); M_6: rank 162, kernel = g_6 + <v>; M_7: rank 234,
kernel = g_7 + <v>; M_8: rank 325, kernel = g_8 (the top coefficients that would extend v are not constrained before
stage 11). So at the base point the class-(b) structure predicted by P1 (R25) is seen: O_2 is singular with v(0) in its
kernel, and v extends level by level, one level per chart stage.
Rank increments at this Z-jet: 5 -> 6: +57 (seed A +58), 6 -> 7: +72 (= +72), 7 -> 8: +91 (seed A: +90). At the last
step all of ker M_7 (6-dim) is obstructed, but this jet is flat only to the order stage 10 gives, short of what the
row syzygies of M_8 need, so the step 7 -> 8 here says nothing about squareness (M8: squareness of the O_2 step is
structural); it only shows that v's extension to level 8 is not automatic before stage 11.

## 4. Degree 11 (in progress)
Z-membership is automatic for chart jets from stage 9, so "class-(b) jets beyond X-degree 11" is the same question as
M2's: do non-symmetric chart jets exist at stage 11? Runs: `f11_multistart.py` (several starts spread over the
stage-10 solution manifold, free slice, coordinates rescaled by rho = .3), `branch.py` (independent branches from L5's
other N = 4 solutions).

## Files
`m9lib.py`, `test_builder.py`, `load_check.py`, `analyse.py`, `struct_check.py`, `tower.py`, `f11_multistart.py`,
`branch.py`; logs in `runs/`.
