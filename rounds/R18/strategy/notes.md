# S3 working notes (round 18 strategy)

Started 7 Dec 15:43. Read: COMMON.md, aim, LANES, KNOWN_THEOREMS, R17 RESULTS, S2's map and FOLLOWUPS,
M147 composition.tex (whole), X89 proof.md, M154 result §0-2, §7, M149 REVIEW (whole), N_periodic.md, facts
2f15dd88, 0e11e0c0, d1f7594a, 4b1dee36, 42a45e8c, e1b4e0f8, 4f93b5f8, 9ca6d183, 85a384b9, 8af2d63b.
Two read-only sub-agents: curve-half casework; dim/dominance/N=0 casework (their reports are summarised in §2 of
strategy.tex, with their file:line pointers kept there where load-bearing).

## Graph walk

`walk_graph.py` (S2's, path fixed, run from the scratchpad) from 2f15dd88: 30 facts; it still follows
[a282cf5c]'s evidence, i.e. the prime tree. The minimal route after R17 (M147 composition, (T) at h_F != 0 by
X89): about 19 facts (strategy.tex Fig. 1).

## Own tests (unrefereed): `weights.py` -> `weights.txt`

1. Every component of D and every row is homogeneous for the spatial dilation with the weights in the script
   (all 15 polynomials: one weight each). So the dilation weights of the 13 constants are right.
2. X89's radial grading (t,c,d,a,u,v:1; e:2; dl:0) = dilation + 3 x (a second, non-exact grading). Depth below the
   top at which each constant first appears, identical in all 8 rows and in D_u, D_v, D_e:
   hF 2, omG 2, omF 3, lGG 4, hFF 5, lFG 5, lFF 6, mGGG 6, mFGG 7, hFFF 8, mFFG 8, mFFF 9, hFFFF 11
   = dilation weight + 3 x jet weight (h_F^(n): n-1; log w derivatives of order n: n). Depth 1 is empty.
   So the top system is the profile-free model and every constant has positive weight. Pure numbers occur at
   depth 3 and 6, so the grading is a filtration, not a symmetry.
3. The depth-3 layer is not (omF - 4) x P3 globally; the depth-5 layer is not a function of k = 2lFG + omF omG.
4. Velocity grading (a,u,v:1, e:2): the only constant in the top forms of D and all eight rows is omF, and omF^j
   always carries a^(2j). D_u's top: e - u^2 - uv - a(u+v)/4 + (omF - 4) a^2/(16 tcd). So X88's
   G = (omF-4)/(16tcd) is the a^2 coefficient of the level-3 equation for Du (C3), and the velocity-leading system
   depends on the profiles only through G a^2. All four occurrences of omF - 4 in R17 Sec. 3 item 2 are at this
   boundary. At the t-grading (curvature poles), omG is already in the top forms of D_u, D_e and all rows.
5. k does not appear as a fixed ratio at velocity depth 1 either: it must come from the restriction to q.

## M149-b reasoning (summary; full text in strategy.tex §3)

- (R5) real at h_F != 0 [38754102] is local, sign-free in h_F, complex-algebraic; (P) is weaker than what is true.
- X67 [4f93b5f8]: closed embedded elliptic axes carry the flow X with h_F < 0, failing only (III) -> any identity
  needs R_0 with a data-dependent weight; [3ce08a68]: needs more than Ric(B,B) = 0; [d1f7594a]: helical flat tubes
  of nontrivial holonomy are elliptic and Killing -> identity must conclude Killing, not nonexistence.
- Helix test: at a helix with a periodic linear mode the condition on lambda(P*) is: in coker of zero-frequency
  linearisation, positive pairing with the harmonic-0 quadratic term. Second order is heavily overdetermined
  (66 x 9 at the six helices, inconsistent), so the cokernel is large and the condition can always be met at
  isolated helices. It filters candidates; it does not decide feasibility.
- Cheapest decisive (positive) test: linear search Df + sum lambda_ij D^j R_i = Da * D(a + dl t) at random
  constants; Da * D(a + dl t) = |a'|^2 on real data.

## Page counts (450 words/page, as M154 and S2)

M145 hierarchy 2658 w; X88 proof 2609 w (about 60 % needed); X78 proj6_surfaces 2477 w; M148 result 8601 w;
X89 proof 2648 w; curves at h_F != 0 6281 w (M154 §7) + constant_curvature 595 + zero_quadrupole 292;
surfaces after M154 about 8350 w; M147 7 pp, M156 10 pp; M152 lemma 2815 w + M155 addendum 1495 w.

## State at 16:09

`strategy.tex` builds with latexmk (8 pages; PDF gitignored). `weights.txt` sha256
a862cf0d665fb0770b945ea6ab4bd5e531e2c3dcb12b5de31c423fa00ba0299c. No gap found. Not done: the M149-b identity
search (beyond a cheap test; proposed as S3-4); cone enumeration from M154's face file (S3-1's first test).
