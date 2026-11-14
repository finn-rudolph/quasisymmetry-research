# M9 result: M2's chart jets are class (b) jets; where generic jets die and where class (b) jets die

Setting and hypotheses as in `swarm/M2/result.md` (QS-MHS in the one-system form, C(p) != 0, chart s-gauge (p, b, s)
with u = d_s, fixed slice C0 = .7, |u0| = 1, e_s(0) = u.grad|grad p|^2 = 1) and `swarm/P1/theoremA.md` (adapted
coordinates (psi, s, t) with u = d_s, B = d_t, normalised label (L_u B^flat = 0), data (E, F, b, w, C, p'), operator
M_N acting on the Taylor coefficients of v = d_s(E, F); R = {rank M_6 = 163}, Z = {rank M_6 <= 162}).
Evidence levels are stated per item. "Stage N" = the chart system truncated at X-degree N (M2).

**Answer in one line.** M2's non-symmetric jets are in Z from X-degree 9 on, with d_s(E, F) itself as the extra kernel
vector, because the chart system at stage N enforces Theorem A's identity M_{N-3} v = 0; generic (R) jets therefore die
at X-degree 9, not 11, and the family M2 continued to X-degree 10 is a family of class-(b) jets (at the base point, to
the order available). M2's end at X-degree 11 is thus an end of class-(b) jets: re-done with the correct rank (section
5), stage 11 adds 19 (not 22) independent conditions on the 6-dim (8 with C0, |u0| free) family, with a residual that
no direction of the family reduces by more than 1-29% to first order; same on an independent branch (numerical, local).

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
only in its top Raychaudhuri rows. Mechanism (degree bookkeeping, consistent with every run): at stage N the chart holds R3 to degree N - 2, so in
adapted coordinates (a formal change of coordinates fixing the base point) the five second-order equations of Phi hold
to degree >= N - 3 and the Raychaudhuri equation (the divergence of force balance, one derivative more than R3) to
degree N - 3 exactly. Since d_s Phi[y; pi] = L_y v (P1's identity), M_K v = 0 holds iff its Raychaudhuri rows (degree
<= K - 1) see d_s(Raychaudhuri) only to degree N - 4, i.e. iff K <= N - 3; the second-order rows never bind.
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

## 4. What this means for class (b) (interpretation)
- The referee's correction of M2 (`swarm/ORCH/referee_round3.md`, M2) assumed that generic (R) jets survive to X-degree
  10 and die at 11. In the chart they die at X-degree 9, the first stage at which the 8-jet of the data is a solution
  8-jet; this is exactly the depth of Theorem A (an 8-jet statement). M2's jets at X-degree 9 and 10 are class-(b)
  jets at the base point (rank M_6 = 162; at stage 10 also v in ker M_7), so M2's sentence "class (b) is not formally
  empty at degree <= 10" holds in this sense, and M2's end at 11 (heuristic) is an end of class-(b) jets.
- For a non-symmetric solution all the chart's compatibility conditions are conditions for v = d_s(E, F) != 0 to lie
  in ker M_K(J) at every level K with J itself a solution jet (for symmetric jets v = 0 and they vanish, which is M2's
  calibration). So the cascade M2 counted (about C(N-4, 2) new conditions per stage) is the class-(b) tower; the
  count says it closes at stage 11 on the branches tried.
- Class (b) is therefore not "a few extra conditions on top of a generic family": it is the only way non-symmetric
  jets continue past X-degree 8, it continues for two stages (9, 10) on every branch tried, and it is overdetermined
  at the third (section 5).
- Cross-check by M8 (bulletin 13:04): the exported stage-10 jet (`jets_Z_M2deg10.npz`) lies in M8's Z_2 of C4's V(B)
  system with u itself as the non-Killing witness (A_8(B) u = 0 to 9e-16): same conclusion in Cartesian form.
  M8 also finds (13:15-13:16) that O_2 is a 10 x 2 matrix and Z has codimension 9 among jets of direction fields, so
  class (b) is far from a single scalar condition; on solution jets of the chart it is nevertheless enforced
  automatically by stage 9 (part of the stage-9 conditions M2 counted), and met for two stages.

## 5. Degree 11: the stage-11 conditions at M2's stage-10 point (numerical; corrects M2's count)
`f11_cond.py`, `f11_rankcut.py` (exact elimination of levels > 6 as in M2, identity-free; logs in `runs/`).
- Rank of the stage-11 elimination matrix M (870 x 845): 805, with a clean gap (sigma_805/sigma_1 = 3.2e-11, then
  7e-17). M2's relative cut 1e-10 fell inside the tail and gave 802, hence "68 conditions, 22 new". Correct count: 65
  conditions on the 6-jet (as M2 counted at its stage-8 point), i.e. 19 new ones on top of the 46 of stage 10. The
  stage-10 count is clean (rank 572, gap 4.2e-10 | 7e-17; 46 conditions; pi_6(Z_10) is 6-dim, 8-dim with C0, |u0| free).
- Residual of the 65 conditions at the point: 0.0215 (in the true cokernel; including the round-off directions changes
  it by < 10% and would need high-level coefficients ~1e8).
- Differential of the projected residual along T pi_6(Z_10), by central finite differences of the exact projection
  (M2's projected "Kaufman" Jacobian is off by 100-150% here, since |r| >> sigma_min(M)): full rank, well conditioned,
  sv 1.3e-3 .. 7.6e-4 (fixed slice, 6 directions), 2.2e-3 .. 7.5e-4 (free slice, 8 directions).
- Best linear step: removes only 14% (fixed) / 29% (free) of the residual norm, with a step of 10.5 / 10.7 in the
  6-jet (whose coefficients are O(1-10)): the residual is mostly orthogonal to every direction of the solution
  manifold. So near this point the stage-11 system has no solution, and 19 independent conditions on a 6- (8-)
  dimensional manifold make one unlikely anywhere on the branch (overdetermined by 13 / 11). This is the end of
  class-(b) jets on M2's branch at X-degree 11 (numerical, local; a global search over pi_6(Z_10) was not done).
- Independent branch b1 (L5's N=4 start s1; stage 10 reached only in rescaled coordinates, `branch_rho.py`, rho = .3,
  |F| 9e-13; the float64 homotopy at rho = 1 had failed at its first step): its stage-10 jet is class (b) too (rank
  M_6 = 162, v in ker M_7 to 2e-16), pi_6(Z_10) is again 6-dim (46 conditions, clean gap), and stage 11 again adds 19
  conditions (rank 805, clean gap): residual 2.06 (rho = 1 norm; larger coefficients on this branch), FD differential
  full rank with sv .27 .. .17, and the best linear step removes 1% of the residual. Same conclusion as at M2's point.
  (Branch b2 reached stage 9, in Z; its stage 10 was not retried.)

## Files
`m9lib.py` (converter, float builder), `test_builder.py`, `load_check.py`, `analyse.py`, `struct_check.py`,
`tower.py`, `export_jets.py` (+ `jets_Z_M2deg10.npz`), `branch.py`, `branch_rho.py`, `f11_cond.py`, `f11_rankcut.py`,
`f11_multistart.py` (dead end); logs and jets in `runs/`.
