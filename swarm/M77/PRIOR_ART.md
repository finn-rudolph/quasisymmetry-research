Last updated 2026-11-23 08:03 by the prior-art checker of M77 (Claude Opus 5.5)

# M77 prior-art check: the stage-10 quadratic obstruction on the nine-sheeted resonance cover (I48)

Checks: scripts in `prior/` (qexp's 2-jet tables, numerical ranks mod p, msolve), cores 8-11, at most 2.5 GB virtual
per process, 07:28-08:03 on 23 Nov. Logs in `prior/*.txt`; the one regenerable table `scratch/q2_L10.pkl` (git-ignored;
`prior/q2build.py 10 OUT`, 17 s, sha256 657a9cf118ac30daed3de29627a13e9f48d155e5b649f824f6cb9b8bf77ffba6, reproduced
byte-identical from a fresh build). Everything below is CLAIM (mod p, one engine: M31's qexp) unless said otherwise.
Script sha256 at the end of the check: q2build.py 81217783..., q2census.py 9efdc913..., q2ms.py 20fd7b35...,
q2vdim.py b9119667..., fgsing.py 53a8119d... (`sha256sum swarm/M77/prior/*.py`); the census logs were written by
q2census.py before its opt-in flags (COMP, COMPV, NOGUARD, DROP) were added; its default path is unchanged.

## The question, as agreed

I48 (`rounds/R10/IDEAS.md`; `swarm/M75/REVIEW.md` Open ends 4 and its Addendum): at each of the nine generic
normalized stage-10 resonant backgrounds (fact 90646929: X41's F = G = 0, finite free of rank 9 over the guarded
(h0, g0)-plane), is the class of Q(v, v) modulo [J10 | D_a J10 v | D_hg J10 v] nonzero, and where on the nine-sheeted
cover does it vanish? It would give the stage-10 local statement near the symmetric jets L "off a curve", and decide
the escape regime "a7 the lowest growing background" of M75 (verdict 11, Errors 2), whose other alternative (a kernel of
J10's v_s0 = 0 half at the limit point) fact b1f6d4ba removes on X41's chart (CLAIM, two primes).

## Closest earlier attempts

- **X41's prior-art check, item 4** (`swarm/X41/PRIOR_ART.md`, `swarm/X41/prior/second.py`,
  `prior/runs/second_L10_1_6_p65521.txt`): the four F_p-rational resonances over (1, 6) mod 65521: rank J10 = 18,
  [J | D_a J v] = 23, + Q(v, v) = 24, D_hg J v adds nothing: obstructed with (h0, g0) fixed and moving. 48 s per point.
- **X41 turn 1** (`swarm/X41/result_turn1.md` Sec. 3, `algebra_quadratic.py`, `structural_analysis.md` Sec. 8; REVIEW
  verdict 13, accepted in outline): the same ranks 18/23/24 EXACTLY at all nine over (1, 6), (h0, g0) fixed (every
  factor of the nonic mod 65521 and 65519, lifted by Nakayama); the fixed-pair germ is symmetric for every a7.
- **X41's conditional local lemma** (`structural_analysis.md` Sec. 1; REVIEW verdict 11, ACCEPTED): one normalized
  kernel, a resonance scheme smooth of codimension c with rank D R = c, and Q(v, v) outside im J + D_y J v exclude every
  non-symmetric formal/analytic/Puiseux arc. Sec. 2: the class is a vector, not a scalar (naive count 28 effective rows
  - 23 = 5 components); "a curve with moving h0, g0 requires a separate rank/support analysis". Sec. 6: the
  continuation criterion at a zero of the class, with the stage-9 template c = 1 (one scalar on a 2-dim Sigma9).
- **The stage-11 analogue** (X41 verdict 8, fact 812095de): ranks 21/29/30 at the 1612 constructed Gamma11 points
  (37-adic point and (2, 12) mod 47, Galois transport): the full stage-11 germ is symmetric there.
- **Fact 90646929** (X41 verdicts 9, 10): the nine, the free basis (`swarm/X41/candidate_free_basis.md`), S9; its
  note: "where the quadratic obstruction vanishes on this nine-sheeted cover is not computed". Open there: full
  normalized Sigma10 = constructed at special (h0, g0) (T/Qc/E branches, h0 = 0; X41's cluster jobs
  sigma10_hzero_unit_certificates and stage10_Qc_full_source are pending).
- **M75** (REVIEW verdict 11, Errors 2, Addendum; K78): M64's product coordinate turns stage-11 escape along L with a7
  (a6) the lowest unbounded background into a non-symmetric stage-10 (9) germ at a finite resonance, or a failure of
  the v_s0 = 0 half there; fact b1f6d4ba (J10's half injective on the chart, mod two primes), fact a2ecf21b (J9's half
  fails on a curve).
- Nobody computed the class away from (1, 6). Searched: `swarm/*/result.md`, `REVIEW.md`, `PRIOR_ART.md`, the R10
  bulletin, `knowledge/attempts.md` ((AX)(i): X41, M75 lines), `knowledge/methods.md` K75, K77, K78.

## What is new

The class on the whole cover (all (h0, g0), all nine sheets, the branch points of the cover), its zero set, and the
smoothness of the total resonance scheme with (h0, g0) moving, which X41's lemma needs and which X41 checked only at
(1, 6) and on the 1612-point orbit.

## Cheapest decisive first test (run)

Tool (`prior/q2build.py`, `prior/q2census.py`): the 1- and 2-jets in the 19 normal variables of qexp's 55 raw
conditions of stage <= 10 along L, tabulated once over Z[h0, g0, a2..a7] (23k and 39k terms); the sheets from X41's
P(a2), a3 = -V/U (gcd of F, G in a3 where U = 0) and the pivots for a4..a6 (`swarm/X41/runs/quadratic_elimination.json`,
`candidate_presentation.json`), a7 random (a product coordinate); then second.py's ranks by evaluation. Checks built
in: kernel dimension 1 with v_s0 != 0 and X41's low-normal relations (C) at every sheet. It reproduces second.py's four
points over (1, 6) mod 65521 exactly (same backgrounds, same ranks).

1. **Plane census** (`prior/census_L10_p{101,103,107,109,113,127}.txt`, 80-150 s each): every (h0, g0) in F_p^2 off
   h0 g0 (g0 + 6h0)(g0 + 8h0)(g0 + 16h0)(g0 - 2h0)(g0 - 8h0) = 0, every F_p-rational sheet: 68214 sheets in all, of
   which 668 branch points (fibre rank [J | D_a J v] = 22) and 612 coincidences of a2. **No sheet where the class
   vanishes, neither with (h0, g0) moving nor fixed.** Rank profiles: simple sheets J 18, [J | D_a J v] 23,
   [J | D_a J v | D_hg J v] 23, with Q(v, v) 24 (66934 + 612); branch points 22 -> 23 with D_hg J v -> 24 with Q (668).
   Never a kernel of dimension 2, never v_s0 = 0, never rank [J | D_y J v] < 23. A curve of zeros (I48's premise)
   would show about p hits per prime: **the zero set of the class contains no curve** (CLAIM, census at six primes; K20,
   K54: blind to finite sets without F_p-points and to components over special images). The total resonance scheme
   (h0, g0 moving) has rank D R = 5 = codimension at every census sheet, branch points included.
2. **Component structure** (`prior/components_L10_p101_h0-19.txt`, 1753 simple sheets): in one fixed frame (23 pivot
   rows and columns of [J | D_a J v] at the first sheet) 23 of the 32 cokernel coordinates of Q(v, v) vanish at every
   sheet, 9 do not. These 9 vanish in six groups on six different curves (rows T[4,1,0] (stage 9), T[3,2,1], D[5,1,0];
   T[1,2,3], D[1,3,2]; T[3,1,2]; T[3,3,0]; T[5,1,0]; D[3,2,1]), each at about 1/p of the sheets; two groups together at
   one sheet, three never. So the class is not a multiple of one scalar function (no curve common to its components):
   its zero set lies in the intersection of different curves, finite or empty; empty if, as X41 Sec. 2's count of five
   components suggests, more than two of them are independent (heuristic). Not X41 Sec. 6's stage-9 template (one
   scalar). The groups depend on the frame; the zero set of the class does not.
3. **Smoothness of X41's constructed surface** (`prior/fgsing.py`, `prior/fgsing.txt`): {F = G = 0} in
   (h0, g0, a2, a3) has no singular point over g0 (g0 + 6h0)(2h0 - g0) != 0 (h0 = 0 and the chart lines included),
   msolve [1] at 65521 and 65519 (5-12 s). With full = constructed this is the smoothness hypothesis of X41's lemma.
4. **Full fibre, one msolve system** (`prior/q2ms.py`, `prior/q2ms_points.txt`): unknowns a2..a6, v (v_s0 = 1),
   w (w_s0 = 0), beta = (beta_h0, beta_g0, beta_a2..a6), a7 fixed; equations J v = 0 and
   J w + sum beta_m (d_m J) v + Q(v, v) = 0 (48 unknowns, 110 equations). **[1] at (3, 5) mod 65521, (1, 6) mod
   65519, (1, 6) mod 101 (a branch point of the cover there) and on the special lines at (1, -6), (1, 2), (2, -16) mod
   65521 (12-14 s, 0.5 GB each)**: no point of the FULL normalized fibre (every sheet over the algebraic closure, any
   extra resonance included) where the class vanishes. Control without Q(v, v): not unit (346 elements). The same
   system on the line h0 = 1 with g0 symbolic: **unfinished** (SIGSEGV at the 2.5 GB virtual cap after 130 s). The
   plane input (h0, g0 symbolic, chart guard; 51 unknowns, 111 equations, 3.06 MB, lint clean) regenerates
   byte-identically: sha256 591c2339b6f77ba2d079290686057ceffd23cddc141d0995b30859bf8ba35aa2 (65521),
   a487d11d7a5fab7eead780719c923d0a46d191d3b8bbee73291973767ea1ffb9 (65519).
5. **Special lines** (`prior/special_lines_L10_p65521.txt`, 40 points each, constructed sheets): g0/h0 = -6, 2 (the
   cover's guards), -8, -16, 8, and h0 = 0 modulo the tail (column ni7 dropped: ranks 17/22/22 -> 23): obstructed at
   every sheet. On h0 = 0 without dropping the tail the kernel is 2-dimensional at every sheet (positive control).
6. **Full = constructed at F_p-points** (`prior/q2vdim.py`, `prior/vdim_L10_p101.txt`, 1598 s): the full normalized
   fibre {J10 v = 0, v_s0 = 1} (a7 fixed) has length exactly 9, the constructed length, at all 9500 guarded (h0, g0)
   in F_101^2 (msolve): no extra resonance component over a curve of the chart is visible (CLAIM, census at one prime;
   X41's open "full = constructed at special (h0, g0)" concerns finitely many curves' worth of special points, which
   a census at one prime sees only through their F_101-points).

## Reading

- I48 as posed is answered at census level, and its premise is wrong: the class does not vanish on a curve; it
  vanished at none of 68214 F_p-points, and its components have no common curve. The expected statement is not "off a
  curve" but **"everywhere" (the zero set Z empty), or off finitely many points**. What is not answered: Z for ALL
  (h0, g0) (two symbolic parameters), and anything exact over Q.
- Why it matters more than I48 said: if Z is empty on the chart, the resonance scheme is smooth there (item 3 plus
  full = constructed) and J10's v_s0 = 0 half is injective (b1f6d4ba), then **at every finite symmetric stage-10 jet
  over the chart the stage-10 germ is symmetric** (first order off Sigma10, X41's lemma on it). Since a failure of (i)
  at stage 11 truncates to one at stage 10 (s0 != 0), this gives the stage-11 local statement at EVERY finite point of L
  over the chart, the non-constructed points of Gamma11 (I47) included, and closes M75's a7-lowest escape regime there
  (the a8-lowest one is closed wherever J11's v_s0 = 0 half holds). Still local: neighbourhoods are not uniform in a;
  escape with a2..a6 lowest (I52, the stage-9 analogue for a6) untouched; it decides (i) at no point of D_ell.
- At the level reached here every ingredient is mod p: census (items 1, 5, 6), two primes on the constructed surface
  (item 3), two points of the full fibre (item 4), b1f6d4ba (two primes).

## Expected failure mode

- Memory: the all-parameter system (item 4) exceeded 2.5 GB already on one line. It needs either the cluster (the plane
  input is ready) or a reduction first: X41's chart-unit elimination of the high normals of v AND w
  (`swarm/X41/reduce.py`, replayed on [J | right-hand side]), the scaled chart variables (r, z, A, B) of
  `swarm/X41/scaled_chart.md` (M75/LEAVES went from SIGSEGV to [1] in 3-4 min this way), a4..a6 by X41's parameter-unit
  pivots. Without one of these the lane stalls at lines.
- Exactness over Q: K75 pencils need two components as explicit elements of the rank-9 algebra; their degrees are
  unknown and may be large; a Singular std over Q of a reduced system may not finish. Expect CLAIM (two primes) for the
  all-parameter statement, exact only at points (X41 Sec. 8's finite-algebra lifting) or on lines.
- Scope traps: special (h0, g0) where the full fibre has non-constructed points (smoothness unchecked there; X41's
  pending jobs), the line g0 = -6h0 where a sheet escapes to infinity (`swarm/X41/guard_escape.md`), h0 = 0 (tail).

## Required reading

This file and `prior/`; `swarm/X41/structural_analysis.md` Sec. 1, 2, 6-8; `swarm/X41/result_turn1.md` Sec. 1-4;
`swarm/X41/REVIEW.md` verdicts 2, 8-14 and Open ends; `swarm/X41/parameter_structure.md` Sec. 1-3;
`swarm/X41/candidate_free_basis.md`; `swarm/X41/scaled_chart.md`; `swarm/X41/guard_escape.md`; scripts
`swarm/X41/reduce.py`, `affine_reduce.py`, `algebra_quadratic.py`, `prior/second.py`. `swarm/M75/REVIEW.md` verdicts 1,
4-6, 11, Errors 2, Open ends 4, Addendum; `swarm/M75/m75lib.py`, `swarm/M75/review/leaf_gen.py`. Facts (`swarm/sw facts
show`): 90646929, b1f6d4ba, a2ecf21b, 5dcb6653, 812095de, a43ac028, 892a2711. Knowledge: K20, K54, K72, K75, K77, K78
in full; `knowledge/attempts.md`, (AX)(i), the X41 and M75 lines. `rounds/R10/IDEAS.md`: I48, I43, I47, I49-I52.

## Recommendation

**Launch changed** (Opus, max effort, computational, local plus one cluster request), or, if the near-L picture is not
worth 150 minutes now, do not launch and record the census answer in I48 and fact 90646929's note. The question as
posed is answered at census level: the class is nonzero on the whole cover at every tested point and its zero set
contains no curve. The brief therefore drops "locate the zero curve" and asks for the statement the test points to:
**the class has no zero on the cover over all of X41's chart (and the special lines), with two symbolic parameters,
mod two primes; exactly if feasible**, plus the smoothness and full = constructed hypotheses it needs, and the
consequences (the stage-10 local statement near L, hence stage 11 at every point of L over the chart including all of
Gamma11, and M75's a7-/a8-lowest regimes). Given up against the question: the norm of the class over the rank-9 basis
(there is no scalar class and no curve to describe); the stage-9 analogue (a6-lowest regime) stays outside, as does the
exact v_s0 = 0 half (I49, I50). The plane input of item 4 can go to the cluster at once (orchestrator's decision;
command in `MISSION.md`), in parallel with the lane's reduced formulation.
