# M15: class (b) at chart stage 11

Follows M2 (`swarm/M2/result.md`), M9 (`swarm/M9/result.md`, `NOTES.md`) and M8 (`swarm/M8/result.md`); referee notes
in `swarm/ORCH/referee_round3.md` (sections M2, M8, M9; the M9 section corrects the M2 note). Aim: decide whether
non-symmetric quasisymmetric equilibrium jets with C != 0 in the chart end at X-degree 11, i.e. whether the main
open case (class (b), which by M8 is the whole non-symmetric problem away from generic symmetric jets) is formally
empty in the chart's regularity class. Protocol: `swarm/README.md` (sections "Round 2", "Round 3", "Round 3,
continued").

## What is known (numerical, CLAIM; float with clean gaps)
- Chart (p, b, e) and s-gauge (p, b, s) (L5, M2): stage N is affine in coefficients of level > N/2 (exact
  elimination; M2's `m2lib.py`); extension = linear algebra; homotopy with exact-Jacobian corrector works.
- M9: chart stage N enforces exactly M_{N-3} v = 0 (v = d_s(E, F), Raychaudhuri rows binding). R-jets end at X-degree
  9; non-symmetric jets at X-degree 9, 10 are in Z (class (b)), verified on 4 branches.
- Stage 11 at M2's degree-10 point: elimination rank 805, 19 new conditions on the 6-dim family pi_6(Z_10) (8 with C0,
  |u0| free); residual 0.021 in the cokernel, full-rank differential, best linear step removes <= 29%. Branch b1: the
  same (1%). Local evidence only.

## Plan
1. Global search of pi_6(Z_10) for stage-11 solutions: the family is low-dimensional (6-8), so sample it widely
   (many branches from varied C0, |u0|, low data; homotopies inside Z_10), minimise the 19 stage-11 conditions over
   it, and map the minimum value over the family. A zero = a class-(b) jet surviving to X-degree 11 (continue to 12).
2. Exact version: at rational (or mod p) points of Z_10, compute the stage-11 conditions exactly (M2's exact
   elimination is linear algebra; a mod-p Newton or rational reconstruction for the low jet), so an obstruction is a
   certified non-zero number and the forcing M_{N-3} v = 0 is an exact statement.
3. Why the tower closes at M_8 (P1 / M8 terms: Z_L of codimension 9, 25, 48 for levels 8, 9, 10): relate the stage-11
   count to M8's codimensions.
4. Write the result with exact hypotheses (C != 0, chart regularity: dp, db, de independent or u.grad e != 0) in
   `swarm/M15/result.md`.
Output: `swarm/M15/NOTES.md` (summary at the top), scripts. Your cores are 12-15. Import M2's and M9's code by path.
