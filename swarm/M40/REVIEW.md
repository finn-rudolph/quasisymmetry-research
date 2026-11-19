Last updated 2026-11-19 00:34 by the referee of M40 (Claude Opus 5.5)

# M40 review (round 8): the re-centring mechanism behind (AX)(i) and (ii-a)

Read in full: MISSION.md, PRIOR_ART.md, result.md, theorem.md, NOTES.md; M37 `theorem.md` (Lemma H, Prop. T); M32
`theorem.md` (Lemmas 2 and 5, Prop. 6, Cor. 7); the dossier, Sec. 2 (statement of (AX)); X37 `result.md` and `REVIEW.md`;
scripts `m40_engine.py`, `m40_point.py`, `m40_slice.py`, `m40_red.py` (reduce_even), `m40_ext10.py`, `t4_k40.py`,
`t8_ext10.py`, `t9_Eq_ext10.py`, `t14_failpoint.py`, `t15_Eq_k40.py`, `t16_bruteforce.py`, `x1_velocity_check.py`.
Reruns used a scratch copy of `swarm/{M40,M31,M21,M16}` and `qslib` (`.../scratchpad/ref_M40/`) on cores 16-19. Every
process stayed under 3 GB, and all have finished. Nothing in the repository was written except this file. My own
scripts (not in git): `mine/check_free.py`, `free_det.py`, `free_pi.py`, `full_tangent.py`.

## Verdicts

1. **Lemma 1** (theorem.md Sec. 1): at a second jet of symmetric type, for polynomial (chi, u) satisfying the equations
   of level <= 3: P'(0) = q + 4hs, s1'(0) = -q + (g - 4h)s, d_xz u_x(0) = -q - 2hs, tau = g/2 - h, kappa' = |B|' = 0.
   **ACCEPTED.**
   - Steps (1)-(5) re-derived by hand: 2 S B = d(u.B) - [u, B]; the x-derivatives of (S B)_x and [u, B]_x; the Frenet
     frame from grad F = 2 h B.
   - `x1_velocity_check.py` rerun: ALL OK (30 s).
   - (1.1) re-derived (Im z' = 2 (T - tau) s1, T - tau = -g/2).
   - Remark 1.2 (q - (g - 4h)s = kappa''/kappa) needs Lemma 2 (b) along the field line of a jet to first order. Grade:
     accepted in outline. Nothing below uses it.
2. **Theorem 2 + Corollary 2.1** (Sec. 2): if an invariant y in N_9 is the truncation of some J in N_10 (J not
   necessarily invariant), then v(y) = (q + 4hs, -q + (g - 4h)s) lies in Pi(y). **ACCEPTED** (implication; it rests on
   M37 Prop. T and M32 Lemma 5, both ACCEPTED).
   - Prop. T is used within its hypotheses: L = 9 >= 3, y in normal form with kappa = 1, J in N_10.
   - Frame: Prop. T normalises "the normal part of grad F". Since grad F = 2 (B.grad) B, this is the Frenet normal of
     the field line, the frame of Lemma 1. The normalised u11 is n.S n.
   - Normalisation: because P(0) = s1(0) = 0, the kappa- and |B|-normalisations do not enter the (P, u11)-components at
     first order. The lane's argument through kappa' = |B|' = 0 is also right.
   - The parity step is correct. It is not even needed, since the even part of T_y N_9 has dP = du11 = 0.
3. **Theorem 3** ((R) => (AX)(i), (ii-a), Sec. 3): **ACCEPTED as an implication.** Direction and hypotheses are right
   (the dossier's Sec. 2 gives the statement); the converse is not claimed.
   - (R_A)(h, g, s) with s != 0 excludes every stage-10 jet, invariant or not, over an invariant stage-9 jet over
     (h, g, s).
   - (R_A)(h, g, 0) and (R_B)(h, g) give u_0''(0) = 0 for invariant stage-10 jets with g != 0.
   - (R) over R suffices, and (R) over C implies (R) over R.
   - Quantifier gap. (R_A) speaks of ALL invariant stage-9 jets. That includes every value of the five even kernel
     coordinates of levels 7-8 that occur in no stage-9 condition (e7_4, e8_0, e8_2, e8_5, e8_6 at (1,6,1)). Two of
     them, e7_4 and e8_6, enter M (columns Pp, q11, o3_3; referee check). The lane's pointwise tests set them to 0
     (`m40_point.full_point`).
   - Referee check of that gap: at random values of these coordinates, det M on 28 fixed columns, Pi(y) and "v in Pi"
     did not change at any orbit tested. Tested: rank M = 28 at all 4 orbits of (1,6,1) mod 32003, with det constant
     at its two small orbits; det constant at five orbits of (2,-4,0) mod 32003; Pi and "v in Pi" unchanged at the
     three rank drops (1,3,39), (1,2,16), (1,3,22) mod 53. So the gap has no effect where tested; a proof is missing.
   - The "one mechanism" reading is accepted as an interpretation consistent with (1.1): v(y) = 0 iff (Re z, Im z') is
     stationary at the crossing, (i) and the nr2-half of (ii-a) are its two components, and the ni2-half is a stage-9
     statement.
4. **Identifications** (result.md Sec. 2). **ACCEPTED** as identifications: exact mod p on one slice in two engines,
   plus one slice over Q.
   - q = 2 nr2 at (1,6,0) mod 32003: reproduced. `t4_k40.py 32003 1 6` ran M31's engine with Singular (std/fglm, 58 s)
     against the lane's engine with msolve. The squarefree parts (degree 338) are equal and the sign control fails, as
     it should (2.5 min in all).
   - r = -2 ni2, from the 55 real jets of (1,6,1) against M32's list: not rerun (10 min CRT). It agrees with the
     prior-art checker's derivation (PRIOR_ART.md, check 3).
5. **(R) on 20 slices** at 32003 and 65521, every jet transversally rigid, chart B empty (result.md 4.1). **CLAIM (two
   primes).**
   - Reruns: (2,6,0), (5,-4,1), (1,5,-2) and (1/3,7/5,2/7) at 65521 (10-12 s each); (1,6,1) mod 32003 (535 points in 4
     orbits, rank M = 28 at each). All as reported.
   - Passing to C needs good reduction (equal point counts), which theorem.md l. 59 omits.
6. **(R_B) fails at stage 9; stage 10 excludes those jets.** At stage 9, chart B (s = 0, q = 0, r != 0) is non-empty at
   finitely many parameters on 6 lines: g0 = 6 (irreducible of degree 336 at 32003), h0 = 1, g = -8h, g = h, g = 3h,
   (1,2) + t (3,-5). At every such point no jet extends to stage 10, at both primes. **CLAIM (two primes, two engines).**
   - K40 leg reproduced: `t15_Eq_k40.py 65521 11923 6 11924 6` (M31 engine + Singular, 3.5 min). Chart B / chart A
     have vdim 1 / 337 at h0 = 11923 and 0 / 338 at 11924.
   - These are an independent engine and method for X37's second chart on these lines.
   - g = -16h is not a chart-B line (Errors 1).
7. **E_det is non-empty** (det M = 0 at non-symmetric invariant jets). Rank drops at 2 of 101 points of g0 = 6 mod 101,
   18 of 746 census points (plane h = 1) and 16 of 913 (plane s = 0) mod 53. **CLAIM (two small primes).** The norm
   N(t) is non-constant mod 101 and the dimension count expects such points, so E_det is very likely non-empty over C.
   Not proved.
8. **(R_A) fails at (1,3,39) mod 53, and no jet of that slice extends to stage 10** (result.md 4.3). **CLAIM (one small
   prime).** Exact mod 53, reproduced four ways:
   - `m40_slice.py` reports FAIL (8 s);
   - `t14_failpoint.py`: rank [C | v_P c_P + v_u c_u] = rank C = 26;
   - `t16_bruteforce.py` (M16's full Jacobian, odd rows): dim Pi = 1 and v = (42, 22) in Pi;
   - the referee's `full_tangent.py`: all 645 rows of M16's stage-9 system, no parity split, free coordinates non-zero.
     It gives dim pi_2(T_y N_9) = 1 = dim Pi, with v in Pi.

   `t8_ext10.py 53 1 3 39`: none of the 536 jets extends (46 s). M41 (`NOTES.md`, 23:02) gets [1] at stage 10 there in
   M31's engine.

   Missing: a characteristic-0 statement. One F_53-point cannot exclude a component of E_T that exists only in
   characteristic 53 (KNOWLEDGE K20, K22; K17 concerns degenerate branches and does not bear on this). The point count
   536 shows that 53 is a good prime for the stage-9 variety, not that it is good for E_T. An E_T point at a second
   prime is needed. For (ii-a), "(R) is false in general" already stands through (R_B) (item 6).
9. **Real jets** (result.md Sec. 6).
   - The 535 jets of (1,6,1) are transversally rigid mod 32003 (reproduced, item 5), hence so are the 55 real ones
     (CLAIM; good reduction).
   - The t18 real scan (exact, 50 digits) was not rerun.
   - The real question (det M at real invariant jets with g s != 0) is **open**, as stated.
   - The float64 dead end is confirmed and is worse than stated (Errors 5).
10. **Sizes, the E_det-by-norm proposal, no cluster request** (Sec. 5): reasonable; the counts are labelled heuristic.

## Errors and overstatements

1. result.md l. 61 and l. 81, and the "7 lines" summary: g = -16h is not a chart-B line.
   - On 16h + g = 0, q = 0 forces r = -(16h + g) e3_2/3 = 0 (NOTES 22:15; X37's stage-5 row). The lane's own
     `runs/t9_lines2.txt` shows u_y'' = 0 at all 17 orbits of that line, at both primes.
   - So chart B is empty there at stage 9 and (R_B) holds. The 248 points are non-symmetric jets with q = r = 0.
   - The chart of `t7_Eq.py` / `t9_Eq_ext10.py` (e3_2 != 0) is r != 0 only off 16h + g = 0.
   - Correct statement: chart B is non-empty at stage 9 on 6 lines and empty at stage 10 on all 8 lines tested (with
     h = 0 and g = -16h).
2. theorem.md l. 197 and result.md l. 81 define E_q as "non-symmetric, q = 0", without r != 0, while the case table
   (theorem.md Sec. 4) uses chart B. Use E_q = {non-symmetric invariant stage-9 jets with s = 0, q = 0, r != 0}.
3. Scope of the failure statements.
   - result.md l. 7 ("isolated parameter points") and l. 85 ("false for (i) as well"): for (ii-a) the failure set E_q is
     a curve (two large primes, two engines); for (i) it rests on one F_53-point (CLAIM, one small prime).
   - theorem.md l. 205: the reduction of the support to E_T ∪ E_q is proved (Theorem 2). "A curve" and "finitely many
     further points" are the heuristic count of Sec. 5.
4. Stale or loose wording.
   - theorem.md l. 35 and Sec. 6 ("r = -2 ni2 ... one engine") are out of date: result.md Sec. 2 (b) has the
     cross-engine check.
   - theorem.md l. 130 says the level-9 coordinates do not change Pi. It omits the free even coordinates of levels 7-8,
     which do enter M (Verdict 3).
   - NOTES 22:33 says "14 primes"; the log says 24 + 1.
5. The float path (`m40_real.py`, `runs/invQ_1_6_1_real.txt`) fails for a structural reason, not only from cancellation.
   - Its 28 fixed columns include o8_0, which occurs in no odd row of the model (referee check at (1,6,1)). The
     determinant on those columns is identically zero, so the float values of D (e^-30 to e^-60) and their signs are
     noise.
   - Harmless: the lane discarded the float results, and `t18_real_scan.py` uses other columns.

## STATUS changes (`rounds/R8/STATUS.md`)

- Row (AX)(ii-a), column "mod p / numerical", append: "; independent engine (M40, pointwise stage 10 at every chart-B
  point): chart nr2 = 0, ni2 != 0 is non-empty at stage 9 on 6 lines (a curve E_q, degree 336 on g0 = 6) and empty at
  stage 10 there, two primes".
- Row (AX)(i), column "Missing", append: "; M40's stage-9 test (R_A) decides (i) on 20 slices but fails at (1, 3, 39)
  mod 53 (one small prime): not an all-parameter route".
- Open questions, Q2: replace "structural reason for (AX)(i) unknown" and "(M32: mechanism (TR_9), lighter test det M)"
  with: "mechanism (M40 Theorem 2, ACCEPTED): at the crossing the odd second-jet velocity is (q + 4hs, -q + (g - 4h)s),
  q = 2 nr2, and stage 10 forces it into Pi(y) = (dP, du11)(odd part of T_y N_9). This gives (i) and the nr2-half of
  (ii-a) wherever the invariant stage-9 jets are transversally rigid. The stage-9 statement (R) fails at exceptional
  parameters (E_q for (ii-a), two primes; one point for (i), mod 53), where stage 10 still holds (K7). Real zeros of
  det M: open". Keep "generic validity: obstruction O* (M42)".
- No new row in "Main implications": (R) is false in general.

## KNOWLEDGE entries

### K28. Re-centring along the axis: stage L+1 tests from stage-L data (replaces K28)
- Lesson: A stage-(L+1) jet re-centred along the axis gives a Zariski tangent vector of the stage-L variety (M32 Lemma
  5, M37 Prop. T). At the invariant jets of (AX) this is one test for (i) and for the nr2-half of (ii-a): the odd
  second-jet velocity (q + 4hs, -q + (g - 4h)s) must lie in Pi(y) = (dP, du11)(odd tangent space) (M40 Theorem 2).
  It decides a slice in seconds. Like any stage-L statement, it fails at exceptional parameters where stage L+1 still
  holds (K7). Use it as a pointwise filter or a support reduction, not as an all-parameter route. Only "stage L+1 =>
  test" is proved; re-centring along e_z sees 21 of the 28 stage-10 conditions.
- Scope: M40: (R) holds with every jet transversally rigid on 20 slices (two primes). (R_B) fails at stage 9 on a curve
  E_q (degree 336 on g0 = 6; two primes, two engines); (R_A) fails at (1,3,39) mod 53 (one small prime). Stage 10
  holds at every failure tested. Real zeros of det M: open.
- Evidence: proved (implications; M32, M37, M40 refereed); CLAIM mod p (rest). Source: M32, M37, M40 `theorem.md`,
  `swarm/M40/REVIEW.md`; updated 2026-11-19 by the referee of M40

### K45. In a reduced jet model a solution "point" can be a family
- Lesson: After constant-pivot elimination of the invariant stage-9 system, five even kernel coordinates of levels 7-8
  occur in no condition. Each solution "point" is therefore a 5-dimensional affine family of jets, and two of these
  coordinates enter the linearised odd matrix M. A pointwise test that sets them to 0 speaks for the family only after
  a check that the tested quantity does not depend on them. List the free coordinates, and repeat every pointwise rank
  test at random values of them.
- Scope: M40 `m40_point.full_point` (default 0), and likewise M32's det M. e7_4 and e8_6 enter the columns Pp, q11,
  o3_3. Independence of det M and Pi was checked at the orbits of 5 slices (mod 32003 and 53); it is not proved.
- Evidence: exact mod p at sample orbits. Source: `swarm/M40/REVIEW.md`; added 2026-11-19 by the referee of M40

### K46. Real invariant jets of high stage need exact or multiprecision arithmetic
- Lesson: The real invariant stage-9 jets of (AX)(i) are very badly scaled: the largest Taylor coefficient ranges from
  9e5 to 3e100 at (1,6,1). Float64 at them gives wrong ranks (27 for the exact 26) and spurious sign changes. Evaluate
  CRT-lifted rational models at 128-bit points or work at >= 50 digits. Follow an invariant quantity (the 2 x 2 Schur
  complement det S), not a determinant on columns chosen in float64: one such choice contained a column that is
  identically zero.
- Scope: M40's `m40_float.py`, `m40_real.py`, `t13_real.py` (float64) against `t17`, `t18` (exact, 50 digits) at
  (1,6,1) and (1,6,3/5).
- Evidence: exact against float comparison. Source: M40 `NOTES.md` (dead ends), `REVIEW.md`; added 2026-11-19 by the
  referee of M40
- Reopen if: a weighting of the jet coordinates by level brings the real jets to size O(1).

## Open ends

- No cluster request is pending.
- Cheapest upgrade of Verdict 8: an E_T point at a second prime. Run the census of the plane h = 1 at a prime near 60
  (`m40_census.py`, about 3 core-hours, or a small array job). At each hit repeat the test at random free coordinates
  (`free_pi.py` pattern).
- A proof, or a symbolic check on a line, that det M and Pi do not depend on e7_4 and e8_6.
- The real question (lane's open end 2) is not worth a dedicated lane now. Even a full answer would not decide
  (AX)(i):
  - real zeros of det M with v in Pi would make the mechanism fail over R as it does over C;
  - no zeros along the paths followed would only be numerical support for a positivity statement on a 536-sheeted
    3-parameter family that nobody knows how to prove (K18);
  - the one exact route, E_det on a line by norm interpolation over Q (degree about 1e4), is out of reach.

  The direct routes are better placed: X37's AX11R for (ii-a), and M42's analysis at O* for generic (i). If the real
  question is done at all, make it a task of at most one day inside a lane that already has the M40 tools:
  multiprecision continuation (>= 50 digits, Q-lifted polynomials, det S) along s at (h, g) = (1, 6).
- Pitchfork / Y' (brief step 5) was not attempted. Low priority.
