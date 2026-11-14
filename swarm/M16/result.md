# M16 result: formal jets of weakly quasisymmetric vacuum fields away from symmetry (vacuum class (b))

Setting and hypotheses. B = grad chi on an open set, chi harmonic (vacuum); weak QS (RHB) with C = u.B a non-zero
flux function (class (b) of L4/P1; automatic on tori with dense lines), normalised to C = 1; base point anywhere
(no G != 0 or dF ^ dG != 0 assumption is needed in this formulation). Jets at one point, real coefficients.
Evidence levels are stated per item. Code and logs in this directory (`vj.py` core, logs in `runs/`).

**Answer in one line.** Non-symmetric class-(b) vacuum jets exist through stage 9 (chi to degree 9, u to degree 8)
as a family of the generic dimension, and at stage 10 they are overdetermined by 5 conditions (count built on exact
transfer ranks and clean float ranks); no non-symmetric stage-10 jet was found (0 of 12 continuation paths, which
end on the symmetric locus or stall). This is one stage earlier than M2/M9's MHS class-(b) jets. Not a proof:
a non-generic 5-fold coincidence is not excluded.

## 1. Formulation: the witness system (proved, short)
With C = 1 and B = grad chi: L_u B^flat = d(u.B) = 0, so S_u B = 0 and u(|B|^2) = 2 B.S_u B = 0 follow from
[u,B] = 0. Hence class (b) locally is the bilinear system for (chi, u):
    Laplace chi = 0,   div u = 0,   [u, grad chi] = Hess(chi) u - (grad u) grad chi = 0,   u . grad chi = 1.
Equivalent chi-only form: u = e/W, e = grad F x grad G, W = det(gF, gG, g chi); then div u = 0 <=> Q := det(gF, gG, gW)
= 0 (C constant on flux surfaces; NOT implied by L4's T = 0), and [u,B] = 0 is automatic once T = 0.
Syzygy: div[u,B] + B(div u) = 0 (C(L-1,2) per level, active at solutions). Symmetric <=> u Killing <=> S_u == 0.
Levels: chi_k -> k, u_k -> k+1; every bilinear monomial of a level-L equation has level sum L+1, so stage L
(all levels <= L) is affine in the levels > L/2 (M2's exact elimination). Gauge: 3 rotations, x-scaling (weighted
homogeneity: level-l unknowns ~ lam^(l-1)), chi-scaling (u -> u/mu): 5 dimensions.

## 2. Exact structure (exact mod p = 67108859; `test2.py`, `transfer.py`)
- Symbol at level L (constant coefficients, depends on the 1-jet only): kernel L+5 (L >= 2), cokernel = C(L-1,2)
  syzygies + C(L-2,2) genuine integrability conditions (1, 3, 6, 10, 15, 21, 28, 36 at L = 4..11).
- Transfer: the level-(L-1) symbol kernel (dim L+4) enters the level-L genuine conditions only through X_{L-1} (x) X_2,
  with rank exactly L-1 for L = 6..11 at generic (X_1, X_2) (L = 4: 1, L = 5: 3; at the axisymmetric seed L-3):
  5 "junk" directions per level are invisible one level up.
- Calibration: exact axisymmetric and translation-invariant seeds solve every stage (|F| = 0 mod p); at the
  axisymmetric seed the linearised kernel projected to chi d-jets has dim 2d+6 = the symmetric directions (L4's
  V1, 2d+7 with the constant), and the next-stage conditions vanish with differential of rank 12-13 (`calib1.py`).

## 3. Non-symmetric jets through stage 9 (numerical, clean gaps; `cont.py`, `run1-3.py`, `nexttest.py`, `rank1fix.py`)
Continuation from random low-stage starts (min-norm Gauss-Newton with exact Jacobian, apolar row/column scaling,
predictor-corrector homotopy from the padded lower solution, M2's scheme): stage-L solutions with rank =
#eq - C(L,3) and dim T Z_L = 28, 35, 40, 42, 40, 33 (L = 4..9) = the generic count; strain eigenvalues +-sigma != 0
(sigma = |S_u(0)|/|grad u(0)| up to .95), non-degenerate. Conditions of the next level on T' = {tangent vectors with
frozen 1-jet} (exact derivative there): level 8 rank 15 = full, level 9 rank 21 = full (2 jets), level 10 rank 23 of
28 at three stage-9 jets, the defect being exactly the 5 junk directions of level 9.
Caveat (own error, corrected): derivatives along 1-jet directions must account for the moving cokernel projector
and syzygy functionals (`dtrue.py`); with P frozen I first reported rank 27 (withdrawn), with the full dP F term rank 24
at level 9 (> 21, inflated by frame tilt that vanishes only at zeros). Ranks on T' avoid both.

## 4. The count at stage 10 (count; ingredients exact or clean)
The 28 level-10 genuine conditions c_10 are affine in X_9, constant along the 5 junk directions of K_9, and covariant
under the 5-dim gauge group. Hence pi_9(Z_10) minus the symmetric locus is invariant under 5 junk translations and
5 gauge motions (dim >= 10 if non-empty), while the 28 conditions can have rank <= 33 - 10 = 23 there: c_10 is a
section of a rank-28 bundle over the 23-dim quotient Z_9/(junk, gauge) (equivalently 19 conditions on the 14-dim
W_8/G after eliminating the 9 effective X_9 directions). Generic expectation: no zeros; overdetermined by 5. The same
bookkeeping at level 9 gives 21 conditions on a 30-dim base and predicts dim W_8 = 19, as observed. For any
hypothetical stage-10 jet, stage 11 adds 36 conditions of which X_10 can absorb 10 (exact transfer rank): 26 more.
On the symmetric locus the conditions are degenerate (rank 12-13), which is why symmetric jets survive.

## 5. Search at stage 10 (numerical)
12 continuation paths (seeds 0-3, 10-14, 20-27): 5 reached stage 9 or 10 only by landing ON the symmetric locus
(S_u = 0 to degree 5-6 at 1e-15, kernel pattern 2d+6), the others stalled at stages 8-10, typically drifting to
G0 = B.grad F(0) ~ 0 or dF ^ dG ~ 0; two stage-10 near-solutions do not converge (|F| 5e-7, 4e-5).
Constrained Gauss-Newton on the gauge-fixed Z_9 with the exact Jacobian and a fair objective c_n = P F_top/|X_2|^9
(|B(0)| = 1) from the strongly non-symmetric d22 (sigma .95): 1.6e-7 -> 6.2e-8 in 4 steps, then crawling.
Pitfall: normalising by |F_top| lets the solver inflate the absorbable part through X_9 (exact GN then halves the
objective per step while level-9 coefficients double: a root at infinity, `runs/gn2_k22.txt`); the earlier LM decrease
6e-2 -> 7e-5 (`runs/cgn_g22.txt`) was of this kind and is not evidence.

## 6. Near-axis tower about a 3D axis (second aim): not run here
P2's tower costs about an hour per resolution step (P2/obs7 logs); not attempted in this session. Related evidence
from M13 (numerical): exact vacuum fields near precise QA have a Boozer-breaking floor ~rho_max^4 (third order met,
fourth order obstructed), consistent with M10's vacuum count (balanced at third order, -3 functions at fourth).
By Section 4, a vacuum QS field with nested tori would need non-generic jets at every point near the axis.

## Next steps
1. Make Section 4 a theorem: show that c_10 restricted to W_8 x (K_9/junk) has no zero off Sym, e.g. by exhibiting
   5 conditions whose restriction is a non-vanishing function on W_8/G, or by an exact (mod p) search of the
   23-dim base along rational curves through exact F_p-points of Z_9 (needs F_p-points of Z_9: nonlinear).
2. If a 5-fold coincidence locus exists, it is a class-(b)-type special stratum: look for it with deflation of Sym
   and of the degenerate strata G0 = 0, dF ^ dG = 0 (where continuation paths accumulate).
3. Near-axis (M10 Sec. 5): P_4^vac with a free non-planar axis, then the P_5^vac floor versus nf (P2's obs7.py with
   I = p' = 0, G const, beta = 0).

## Files
`vj.py` (system, exact/float), `seeds.py`, `test1.py`, `test2.py` (+`test2_L9.txt`), `transfer.py`, `calib1.py`,
`cont.py` (Newton, homotopy, track, analysis, gauge generators), `run1.py`-`run3.py` (logs `runs/run3_*.txt`, jets
`runs/*_L*.npy`), `nexttest.py`, `rank10.py`, `dtrue.py`, `rank1fix.py`, `cgn.py`, `gnfull.py`, `gn2.py`.
