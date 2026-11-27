Last updated 2026-11-27 00:16 by the short referee of X46 (Claude Opus 5.5)

# Review of X46's prior-art check: a stratified Cramer rule for (AX_p) (R11 I102)

Scope (`rules/REFEREE.md`, last paragraph of "Referee"): a prior-art check that launched no lane, refereed on
`PRIOR_ART.md` and the files of its first test (`prior/lk10.py`, three logs, M100's `pcounts.py`). `MISSION.md` was
read as the fallback brief it is. The user decided on 26 Nov that X46 launches no lane.

Read in full: `PRIOR_ART.md`, `MISSION.md`, `prior/lk10.py`; `swarm/M96/theorem.md`, the verdicts of
`swarm/M96/REVIEW.md`; `swarm/M100/PRIOR_ART.md`, `swarm/M100/result.md` Sec. 0-2, 4-5, `swarm/M100/REVIEW.md` verdicts
1-4; `swarm/M40/theorem.md` Sec. 0-3; `swarm/M35/theorem.md` Sec. 0-1; `swarm/M19/theorem.md` Lemma 1 with its round-3
verdict (`swarm/ORCH/referee_round3.md`, M19); `swarm/X32/pressure_foundations.md`; facts 5120c321, 028c727c, 190c9e49,
6cde18ab, 75e0c575, 2755f7f2, 049269e1, bcdabf6c, f04ab334, d23b8cb5, ae63ff29. All runs went through
`swarm/sw run X46` on cores 12-15, at most two at a time.

## Verdicts

1. **Pressure adds only even unknowns; the odd block has vacuum's shape** (PRIOR_ART answer item 1, Sec. 3.1; stated
   precisely as fact 67e22ac9). **Grade: accepted in outline.** It is proved by hand from M19's Lemma 1, which was
   graded ACCEPTED; the pressure model that the shape refers to does not exist.
   - The top symbol at the crossing is M19's Lemma 1 (b)-(c) (ACCEPTED, `swarm/ORCH/referee_round3.md`, M19). The
     lemma assumes only B0 != 0 and u0 != 0. At the axis u0 = c0 B0 / F0, which is non-zero because C != 0 (A_p's
     hypothesis). With grad p(0) = 0 the term delta (g0.x)^(L-2) B0 vanishes for L >= 3, so both profile columns
     (c_(L-1), d_(L-2)) are zero columns of the top block. The rest of the kernel is {grad h : h harmonic of degree
     L, d_z^2 h = 0} (dimension 4) plus the z-free psi_L (dimension L + 1): L + 5, as in vacuum (guide Prop. counts).
     The cokernel is (L-2)^2, of which C(L-2, 2) are genuine ([Phi]_(L-4)).
   - Parity (by hand). An invariant B = grad h needs h o sigma = -h. So Im zeta^n and z Re zeta^(n-1) are even,
     Re zeta^n and z Im zeta^(n-1) odd, and psi_n is even iff its y-degree is even. That gives floor(n/2) + 3 even and
     floor((n+1)/2) + 2 odd directions, M100's split. Q = u.grad F is odd at invariant jets (u(Ix) = -I u(x), F
     invariant), so Phi has vacuum's parity and the conditions split k(k+1) / m^2 as in vacuum. The profile
     coefficients are scalars fixed by sigma.
   - The second jet (by hand). With grad B(0) = [[-P, -T + c0/2, 1], [-T - c0/2, P, 0], [1, 0, 0]] and
     psi_2 = (a x^2 + 2b xy + c y^2)/2, the formula u = (B + grad psi x B)/F gives
     grad u(0) = [[b - P, c - T + c0/2, 1], [-T - c0/2 - a, P - b, 0], [-1, 0, 0]]. These are M40's
     (P, T, u11, u12, u21) at fixed c0, with odd part (P, u11 = b - P): two odd parameters, as in vacuum.
   - A gap in X46's own derivation (Errors 3): it writes the system with u as an unknown and uses div u = 0 and
     [u, B] = 0 "which follow from the others when P != 0". At the top level of stage L, div u at degree L-2 follows
     from the current equation at degree L-1, one level up. So the stage-L system must contain Q, as M19's and pcross's
     do. With Q included, the argument is M19's, and the conclusion stands.
   - Missing for ACCEPTED: a pressure model in M40's form (normalisation at every level, genuine conditions as rows),
     and one count from it at a random point (odd kernel and row counts, rank C, rank M), whose vacuum limit reproduces
     26/28 and 33/35.

2. **Bounds on the odd cokernel** (Sec. 3.1, consequences): coker C9^p <= 2 (= 2 if bcdabf6c carries over) and
   7 <= coker C10^p <= 11.
   - The lower bound 7 (44 rows, 37 columns): **accepted in outline**, by verdict 1.
   - The upper bounds: **CLAIM.** They rest on lower semicontinuity from the vacuum member of the family and on the
     vacuum generic ranks: 26 (bcdabf6c: <= proved, = measured) and 33 (049269e1, CLAIM mod p, one engine).
   - Vacuum is a specialisation of the family in M35's (psi, P, l) form with Q included, where P = l = 0 gives the
     system E (M35 Sec. 0). In M19's p-form it is not (there u0 = 0 at C = 0). The bound is meaningful for a model built
     in the first form.

3. **Measured counts** (Sec. 3.2: `prior/lk10.py`; M100's `pcounts.py` at 65519). **CLAIM: exact mod p at random
   points of the coordinate space, one engine (pcross over dual numbers), now at three primes.**
   - Reruns, from scratch copies:
     - `lk10.py 65519 7 10 11` (36 s): identical to `prior/lk10_65519.txt`.
     - `pcounts.py 65519 11 gen 7` (21 s) and the same with `--vac` (16 s): identical to the two logs, up to build
       times.
   - New: `lk10.py` at 32003 seed 3 and at 65521 seed 11, stages 9-11 (`review/lk10_32003_s3.txt`,
     `review/lk10_65521_s11.txt`; about 40 s each).
     - Every number of the Sec. 3.2 table recurs: stage-10 obstruction 5 / 4 / 0 (vacuum / tails fixed / tails free),
       stage-11 obstruction 12 / 12 / 11, fibre 1 / 1 / 5 at stage 9 and 1 / 1 / 2 at stage 10.
     - Stage 9 has no obstruction in either setting. The stage-8 fibre is 6, or 10 with the tails.
   - Code read. The "fibre" is the null space of the lower rows, at fixed parameters, on the lower non-tail unknowns
     (tails fixed) or on all lower unknowns (tails free). The "obstruction space" is the corank of the stage-L rows on
     the new unknowns plus these fibre directions. Both are taken at a random point of the coordinate space, as in
     M100's counts.
   - The readings are heuristic: p3, l3 absorb one obstruction, and the other combination is M100's constant idle
     direction.

4. **The container count and "walled for its payoff"** (answer item 2, Sec. 3.3, Sec. 7). **Heuristic, accepted as
   such, under two conditions that X46 states once and then drops (Errors 1, 2). Condition (b) is now settled by
   verdict 12, and condition (a) remains open.**
   - **What the mechanism needs.** M96's identity (CR) needs neither squareness nor a rank assumption. A container
     comes from the codimension of E_L = {v in Pi_L}. That codimension is k = dim coker C_L (the k x 2 system
     S_L v = 0) where rank S_L = 2 generically and v != 0. A container localises (it is non-empty and its image is
     proper) only if f < k < f + d. Here f is the fibre of the even cover over the d parameters.
     - In vacuum at stage 9: f = 0, k = 2, d = 3, and the container is a curve.
     - "A finite even cover and a square odd system at the same stage" describes this vacuum case. The real criterion
       is weaker: at a finite cover, k = 3 or 4 would also do. That is the brief's "cokernel 2-4" worry.
   - **Stage by stage with pressure, part (i) (d = 5):**
     - stages <= 8: k = 0 (in vacuum rank C equals the number of rows, and pressure ranks are not lower);
     - stage 9: f = 4 (the tails p1, l1, p2, l2; verdict 3) and k <= 2, so no;
     - stage 10: f = 0 (excess 0, plus two idle directions) and k >= 7 > 5 by shape, so no;
     - stage 11: the cover itself is expected empty (M100).

     For the (ii-a) first target (d = 4): at stage 9, f = 4 > k; at stage 10 the cover has dimension 3 < 7. So the
     conclusion also follows under the real criterion.
   - **Condition (a): generic Pi10^p = 0, that is rank S10 = 2.**
     - It follows if rank C10^p = 33 (vacuum's four odd idle directions persist): then rank M10^p >= 35 by
       semicontinuity, and rank M10^p <= rank C10^p + 2.
     - If pressure activates idle directions, rank C10^p >= 34 and Pi10^p could be a line. E_10 would then have
       codimension 1: a hypersurface container over the parameters, a reduced form of I102's payoff.
     - Generic position makes Pi10^p = 0 the expectation: a 44 x 39 block has full column rank unless structure
       prevents it. But nothing measured or proved excludes the other case.
   - **Condition (b): v^p != 0 where g0 s0 != 0. Settled by my computation (verdict 12).** E_10 contains
     {v^p = 0}. PRIOR_ART Sec. 5 named the risk of a zero locus with s0 != 0, and the count ignored it. The pressure
     Lemma 1 has vacuum's form, with v_P + v_u = g0 s0. Here g0 = W(0)/2, which is the (AX_p) parameter by M35's
     definition g := W/(2 k b^6); its sign in pcross is not checked. So v^p != 0 on all of (i)'s scope.
   - **Still unwritten: Theorem 2_p** (stage L + 1 => v^p in Pi^p_L). M40's proof transfers line by line: Prop. T
     holds for (S) with Q (Euclidean invariance; psi is constant along the field line, so the profile coefficients do
     not move), the normalisations act on even data only, and Lemma 1_p is verdict 12. That is my reading; no proof is
     written out, so there is nothing to grade.
   - **Support X46 does not cite.** Even in vacuum the container did not make (i) cheaper (K63: E_T does not help;
     K71: use the structure for meaning, not as a route). E_10 lives on the five-parameter cover, so describing it is a
     five-parameter elimination of its own.
   - **Level of the wall.** I102 is walled for its payoff at the heuristic level. Its inputs are a hand argument
     accepted in outline (verdict 1), CLAIM counts (verdict 3), CLAIM vacuum ranks and the exact Lemma 1_p
     (verdict 12). Condition (a) is the one remaining gap, and it is not expected to fail.

5. **A stratum of fixed tails** (the brief's question; X46 Sec. 4 item 2 notes only that the tails are free on every
   stratum). My own count, **heuristic**:
   - With p1, l1, p2, l2 fixed, stage 9 has f = 0 and k = 2 (if bcdabf6c carries over). That is a container of
     dimension 3 over the five parameters for each fixed profile 2-jet, and a rule with profile corrections could
     localise there.
   - It does not help A_p, which quantifies over all profiles. The union over the four tails is dominant: with the
     tails free they absorb every stage-10 obstruction (verdict 3).
   - For one fixed profile 2-jet, stage 10 still fails on a curve (four obstructions against five parameters), so
     stage 11 is needed there too.
   - Profile correction terms change the identity's coefficients, not f, k or d.

6. **"Nothing in A_p moves"** (answer item 3, Sec. 4 item 4). **Heuristic, accepted** for (i) and the (ii-a) first
   target, given verdict 4. "Chart B and (ii-b) have v = 0" was proved only in vacuum (M40 Lemma 1: v = q (1, -1) on
   s = 0). With pressure it holds by verdict 12: v^p = q_v (1, -1) on s0 = 0. Here q_v = 2 nr2, by the vacuum
   dictionary applied to M35's m_v = c u_c; that identification is not checked in pcross (Errors 5).

7. **An analogue of S v = L F at stage 9** (Sec. 4 item 1). **Heuristic, untested.** The reading "phi = kappa^T R lies
   in a 4-dimensional space at fixed tails" agrees with verdict 3 (obstruction 4) and with the vacuum proof: M does not
   involve p3, l3, so kappa^T M xi does not move along them. Nothing more was checked.

8. **The stage-11 reformulation** (Sec. 3.3): (R_A)^p_10 => (i) at stage 11; (TR)^p_10 expected with margin 5; "the
   11 stage-11 conditions would be exactly the re-centring condition". The arithmetic is right: rank <= 1 of an 11 x 2
   matrix has codimension 10, against a five-dimensional cover. The equivalence is a speculation: no identity is shown,
   and M74 found none one stage up in vacuum (049269e1). **Heuristic.**

9. **What is new** (Sec. 2).
   - New: the odd sector's shape with pressure (verdict 1) and the obstruction counts with the tails fixed
     (verdict 3).
   - The correction of M100 Sec. 5's "n + 7 per level" is right in substance but gives the wrong reason (Errors 4).

10. **The recommendation and the narrowed brief** (Sec. 7, `MISSION.md`). **Agreed: do not launch.**
    - If a lane on A_p's footing is ever wanted, item 4 of the brief (rank C10^p and rank M10^p at one random point)
      decides condition (a) of verdict 4. It should come first, not "only if 1-3 leave a count open" (`MISSION.md`
      l. 110): the proofs of items 1-3 do not touch the count.
    - Item 1 of the brief is verdict 1, in outline.

11. **Sec. 8 observations** (entered by the orchestrator as I103 and U44).
    - I103: the pointers check.
      - M47's I11s and I11c gave no answer at 20000 s (103 GB and 36 GB; `rounds/R8/JOBS.md`, 11-19 11:26).
      - K61, and `rounds/R11/STRATEGY.md` Sec. 3 (the 230-460-day transplant).
      - Still open: a pricing question.
    - U44: the numbers reproduce (verdict 3). "Both of M100's stage-11 margins follow from it" is numerology. What
      holds is this:
      - the stage-11 increment of R - r_c is 11 both for (i) and for the (ii-a) first target (M100: 11, and 12 - 1);
      - this equals vacuum's coker C10 (11, M74);
      - vacuum's own increment at a fixed stage-10 fibre is 12.

12. **The pressure Lemma 1 (my computation; MISSION item 2).** At an axis-type point of (S) with Q, in the normal form
    B(0) = u(0) = e_z, grad B(0) = [[-P, -T + c0/2, 1], [-T - c0/2, P, 0], [1, 0, 0]] (c0 = P(psi_c) + l(psi_c)),
    psi = (a x^2 + 2b xy + c y^2)/2 + O(3), with a second jet of symmetric type (P = b = 0). Along the field line
    through 0, P(l) = -n.(sym grad B) n / |B| and s1(l) = n.(sym grad u) n satisfy

        P'(0) = q_v + 4 h s,     s1'(0) = -q_v + (g0 - 4h) s,     P'(0) + s1'(0) = g0 s,

    where:
    - h = -T and s = S_xy(0) (the strain of u at 0);
    - g0 = W(0)/2, with W = B.(grad F x grad G) and G = B.grad F;
    - q_v = d_xx v_z(0), for the normalised witness v = c(psi) u with c'/c = l and c(psi_c) = 1.

    This is M40's Lemma 1 verbatim, with q replaced by q_v and g read as W(0)/2. In M35's line variables, g0 is M35's
    g at x0 (g := W/(2 k b^6), with k = K = 1 and b = 1), s is s0, and h = -T = h_line + c0/2 = hh (M47). So X46's
    guess "perhaps with h -> hh" is right. **Exact (sympy), one engine, the referee's own; internally checked.**
    - `review/lemma1p_check.py`: a general (B of degree 2, psi of degree 3), the 21 equations of level <= 3 (curl and
      div through degree 1, B.grad psi through degree 2, Q through degree 1), 8 free level-3 coordinates; all of T,
      a, c, P0, l0 symbolic.
    - Output: `review/lemma1p_pressure.txt` (50 s). The vacuum control is `--vac` (`review/lemma1p_vac.txt`, 25 s):
      it reproduces M40's Lemma 1 identically (P' = q + 4hs, s1' = -q + (g - 4h)s, W(0) = 2g). The individual
      corrections with pressure are P' - (q + 4hs) = a l0 and W(0) - 2g = 2 c0, where g is read with M40's
      dictionary g = 2(h - u12). Both are absorbed by q_v and by W.
    - Consequences:
      - v^p != 0 wherever g0 s0 != 0, which settles condition (b) of verdict 4;
      - on s0 = 0, v^p = q_v (1, -1), so chart B and (ii-b) have v^p = 0, as X46 said (verdict 6).
    - Missing for more:
      - a second engine;
      - a check in pcross that q_v = 2 nr2 and that W(0)/2 is pcross's g0 with the same sign. The zero sets do not
        depend on that sign.

## Errors and overstatements

1. `PRIOR_ART.md` l. 39-40 (answer item 2): "Its cokernel has dimension at least 7 by shape ... The container
   {S10 v = 0, v != 0} therefore has codimension at least 7". The codimension does not follow from the shape.
   - Correct: the codimension is k10 >= 7 where rank S10 = 2 at generic points of the stage-10 cover. This is expected,
     and it follows from rank C10^p = 33.
   - If rank S10 <= 1 generically, the codimension is at most 1 (verdict 4 (a)).
   - Sec. 3.3 states the condition in its definition of k_L ("rank S_L = 2"); the answer and the table drop it.
2. `PRIOR_ART.md` l. 158-161: "None of these can change the dimension count in Sec. 3.3." Overstated.
   - The pressure odd ranks can change the count through rank S10.
   - The pressure velocity could have changed it through its zero set. It does not, since v_P + v_u = g0 s0
     (verdict 12).
   - Correct: they can change the count only through Pi10^p != 0, and the generic expectation is that this does not
     happen.
3. `PRIOR_ART.md` l. 81-87: "heuristic-to-proved", and "div u = 0 and [u, B] = 0 ... follow from the others". At stage
   L these follow only one level up. The stage-L system needs Q, and with Q the argument is M19's Lemma 1 (verdict 1).
   The conclusion is unaffected.
4. `PRIOR_ART.md` l. 67-69: "n + 7 ... counts the two profiles as free functions on the symmetry line". The n + 7 is
   M19's Cartesian count at points with grad p != 0, where both profile coefficients are kernel directions at every
   level. At the axis they are zero columns of the top block for n >= 3, which is why the kernel stays n + 5.
5. `PRIOR_ART.md` l. 47 and l. 181: "Chart B and (ii-b) have v = 0" was only proved in vacuum. With pressure it holds
   by verdict 12, given q_v = 2 nr2.
6. `PRIOR_ART.md` l. 151: "vacuum has 12 against 11, one left over, like F5 at stage 10". At stage 10 vacuum has five
   obstructions against a two-dimensional odd cokernel, so three are left over, F5 among them. The analogy is loose.
7. `PRIOR_ART.md` l. 227-229 and `rounds/R11/IDEAS.md` U44: "both of M100's stage-11 margins follow from it" is
   numerology. U44 is rewritten as in verdict 11.

## Graph changes

- **New fact 67e22ac9** "Odd sector of the pressure jet system at the crossing has vacuum's shape (X46 check)" (lemma,
  group Q4, status proved). Evidence: proved | accepted in outline (verdict 1). It cites M19's Lemma 1 by file (M19
  has no fact) and depends on no fact, so no level cap applies.
- **New fact 6770bf8b** "Velocity of the odd second jet with pressure: M40's Lemma 1 in vacuum form (X46 referee)"
  (lemma, group Q4, status proved). Evidence: exact | none (verdict 12). It is my own computation, so it carries no
  grade of the four; it depends on sympy. The orchestrator may want a second engine before anything rests on it.
- **5120c321 (AX_p)**: a note.
  - The re-centring route (I102) is walled for its payoff: heuristic, verdict 4.
  - The open condition, generic Pi10^p = 0.
  - Pointers to 67e22ac9 and 6770bf8b.
- **028c727c (AX_p) expected-dimension count, even sector (M100)**: a note.
  - The obstruction counts with the tails fixed and free (CLAIM, three primes; verdict 3).
  - U44.
- `swarm/sw facts check`: 0 errors. One warning, on 0e3b3ff8 (it assumes accd84a5, which is refuted), was there
  before this review and lies outside its scope.

## Knowledge changes

- **K10** (`knowledge/mathematics.md`) rewritten: "Porting vacuum statements and mechanisms to pressure".
  - A second bullet of the Lesson: the odd sector keeps vacuum's shape, but M96's re-centring container gives (AX_p)
    no container and no fewer parameters. The criterion is f < k < f + d, which fails at stages 9 and 10 with
    pressure.
  - Scope, Evidence and Reopen if are rewritten to match. Scope names the open condition and the pressure Lemma 1
    (6770bf8b). The index line is rewritten.
  - No new entry: K10 is the entry on porting to pressure (K71 is vacuum (AX)(i), K92 the counting method).
- `knowledge/attempts.md`, (AX_p) section: one line for X46.
- `knowledge/review_log.md`: a section for this review (K10, attempts.md).

## Ideas and unexplained observations

- I102 (`rounds/R11/IDEAS.md`): state set to "did not work (walled for its payoff, heuristic)". It points to this
  review. It names the open condition and records that the pressure Lemma 1 holds in vacuum form.
- U44: rewritten (verdict 11). Its state stays "unexplained".
- I103: pointers checked (verdict 11). Its state stays "open".
- Nothing new beyond these. Verdict 5's fixed-tail container answers a restricted-profile question that no statement
  of the project asks, so it is not entered.

## Open ends

- The decisive measurement for condition (a) is rank C10^p and rank M10^p at one random point of a pressure model in
  M40's form. It needs the odd engine, which M100 Sec. 5 prices at 1000-1200 lines and 1-2 lane-days. It is not
  worth a lane unless A_p is taken up.
- Lemma 1_p is done (verdict 12), with one engine. A second engine, or pcross's nr2 and g0 at a point, would confirm
  the dictionary. Theorem 2_p remains to be written; it is a line-by-line transfer of M40's proof.
- No cluster request; nothing pending.

## Usage

Runs (`swarm/sw run X46`, cores 12-15, at most two at a time, each under 1 GB):
- `lk10.py` three times, about 40 s each;
- `pcounts.py` twice: 21 s and 16 s;
- `lemma1p_check.py` six times while it was being written, 25-50 s each; the final version once per case.

The rest was reading. Wall time about 35 min (23:44 to 00:18).
