Last updated 2026-11-19 11:31 by the referee of M56 (Claude Opus 5.5)

# M56 review (round 8): real zeros of det S on invariant stage-9 jets of (AX)(i)

What I read:
- In full: MISSION.md, result.md, NOTES.md. Scripts: `m56_qmodel.py`, `m56_track.py` (QModel, dets, Newton),
  `m56_cert.py`, `m56_cert2.py`, `t8_vPi.py`, `t6_validate.py`, `t7_detcheck.py`. Outputs: `runs/cert*_S1_k22.txt`,
  `runs/cert*_S1_k34.txt`, `runs/t8_vPi_k*.txt`, `runs/track_S1f.txt`.
- M40: result.md Sec. 4-6, theorem.md (Sec. 0, Theorem 2, Cor. 2.1, Theorem 3, Sec. 4-5), REVIEW.md;
  `m40_engine.py` (build, validate), `m40_slice.py` (conventions for v and Pi), `t16_bruteforce.py`, and M40's
  referee's `full_tangent.py`.
- The panel ideas (`answer_opus.md` Sec. 3, `answer_fable.md` Sec. 5); KNOWLEDGE K8, K21, K28, K33, K40, K45, K46, K57;
  STATUS Q2.

How I checked (scratch copy `.../scratchpad/ref_M56/repo`; cores 8-11; `ulimit -v` 3 GB; all processes finished):
- Reruns.
  - `m56_qmodel.py 15`: 133 s. The pickle equals the lane's in every field.
  - Start 22: `m56_cert.py` (43 s), then `m56_cert2.py ... 2000 150` (12 s), then `t8_vPi.py` (2 s).
  - Start 34: the same, 88 + 12 + 2 s.
  - Every bracket, D, dCI, s*, s** and sin(angle) is as reported, to the printed digits.
- Second engine (my scripts `mine/x0lift.py`, `mine/ref_jet2.py`):
  - `x0lift.py` lifts M40's parametrisation X0 to Q (CRT, check prime; 90 s). X0 gives every unknown of levels <= 8
    as a polynomial in the kernel coordinates.
  - `ref_jet2.py` takes points of the model's curve and writes the full jets into M36's `JetSys`
    (`qslib.engines.jetsys`: written from the definition, independent of M16, M21 and M40; 714 unknowns, 765
    equations). There it solves level 9 and recomputes the odd tangent space and Pi from JetSys's own Jacobian, in
    arb at 2000 bits. It takes 3.4 min for 7 points.
- `mine/cols8.py`: structure of the odd matrix. `mine/free_test.py`: K45 at y*.

## Verdicts

1. **Non-rigid real jets (result 1).** Statement: there is a real invariant stage-9 jet y* over (h, g, s) = (1, 6, s*),
   s* = 0.97463796683914879341... (in an interval of width 1.9e-312), with det S(y*) = 0 and det C_{J,I}(y*) != 0.
   Hence Pi(y*) != 0: y* is not transversally rigid. The five free even coordinates are 0 at y*. The same holds at
   s** = 0.81490899940751375041... (start 34). **ACCEPTED** (computer-assisted). Evidence: interval certificate on
   M40's model over Q, rerun; my second engine (JetSys), numerical at 2000 bits.
   - **The certified object is the right one.**
     - F is the 28 even conditions of stages 4-9 of M40's model in the 28 non-free even kernel coordinates, with
       (h, g, s) symbolic, lifted to Q. The coefficients have at most 6 digits against a 118-digit modulus, and a
       check prime is used.
     - `Model.validate` (against M16's residual and Jacobian) passes for this symbolic build (`t6`, rerun: 3 seeds
       at 32003 and 67108859, 25 s).
     - A real zero of F is a real invariant stage-9 jet: the odd coordinates and P, u11 are 0 by construction.
   - **Krawczyk code (`m56_cert.krawczyk`).**
     - Parametric form: K = m - Y F(m, T) + (I - Y J(X, T))(X - m). Inclusion is tested with arb's certain
       comparisons, against a ball that contains the nominal box.
     - So K ⊂ int X gives, for each t in T, a unique zero x(t) in X with J nonsingular; x(t) is continuous.
     - The endpoint images K1, K2 lie in XT, so they enclose x(t1) and x(t2).
   - **Logic.**
     - D and dCI are formed with the rows ordered J then J^c, so D = dCI · det S exactly (Schur).
     - D(x(t)) is continuous, D(x(t1)) < 0 < D(x(t2)) (balls), and dCI != 0 on X x T. So D(x(t*)) = 0 with
       C_{J,I} invertible, hence det S(x(t*)) = 0.
     - Then [C_I | c_P | c_u] has a kernel vector, and its (a, b) part is not 0 because C_I has full column rank.
       So Pi != 0.
     - This step does not use rank C <= 26.
     - g s != 0 (g = 6), and the parameters and the jet are real.
   - **Second engine (k22 and k34).**
     - *Jets.* The transported jets satisfy all 765 JetSys equations: residuals below 1e-308 at levels <= 8, and the
       49 dependent level-9 rows are consistent after the affine solve (rank 176 of 225).
     - *Invariance.* The odd coefficients are 0, and J[even row, odd column] = 0, which checks my parity
       transcription.
     - *Pivots.* rank A = 332 (odd rows x odd unknowns of levels 3..9) and rank [A | J dP | J du11] = 334, exact mod p.
     - *Signs.* Model and JetSys agree at 7 points of the curve (tmid -+ 1e-12, -+ 1e-30, t1, tmid, t2). For k22,
       sign det S is (-,-,-,-,+,+,+) in both, so it flips between tmid and t2, 2.4e-312 apart.
     - *Same zero.* D_full / D_model = -8.4707e128 at all 7 points. This includes tmid, which is about 1e-415 from the
       model's zero: |D| there is 1e-403 of its value at tmid -+ 1e-12. So the zero of det S_full is the model's zero.
     - *Pi.* Over all 48 further odd rows at tmid, the Schur complement has rank 1: 46 rows vanish and 2 are
       parallel. So Pi(y*) is 1-dimensional in the full system as well.
     - *k34.* The same checks pass. The sign pattern is (-,-,-,+,+,+,+) in both (flip between t1 and tmid), the ratio
       is -1.10675e129 at all 7 points, and the Schur complement has rank 1.
   - **K45 at y*.** Re-solved with random non-zero values of the five free coordinates. The other coordinates shift
     by up to 4e4. Yet D and dCI at t1, tmid, t2 and q do not change, to 5 digits, at the three values tested. So
     the zero of det S at s* is the same for these members of the free family. This agrees with the M40 referee's
     mod-p finding (K45).
   - **What is numerical only.** "Sheet through start 22, between it and a fold at s = 0.97182" (and the same for
     start 34) comes from the tracker and from m56_cert's continuation. It is not part of the certificate.
2. **v(y\*) not in Pi(y\*), v(y\*\*) not in Pi(y\*\*) (result 2).** **ACCEPTED in outline.** It is exact on the
   model, given one computed identity.
   - **What t8 shows.**
     - S is enclosed over X x T, which contains y*.
     - k = (S01, -S00) with S01 != 0, so it spans ker S(y*).
     - det[v, k] excludes 0, so v(y*) is not in ker S(y*).
   - **Conventions.** v = (q + 4hs, -q + (g - 4h)s), q = 2 u2_200, and the columns Pp, q11 are those of
     `m40_slice.py`. M40's referee checked them against M16's full Jacobian (v in Pi at (1,3,39) mod 53). JetSys
     gives the same values independently: sin(angle(v, Pi)) = 0.200846 at y* and -0.949903 at y** (6 digits shown),
     with the same Pi directions.
   - **Gap.** ker S(y*) = Pi(y*) needs rank C(y*) = 26, i.e. the four odd columns outside I lie in the span of C_I.
     This is M40's computed identity rank C <= 26 (t19, random points mod two primes; here also one random rational
     point in `choose_IJ`). It is not proved.
     - Structure (`mine/cols8.py`): o8_0 is a zero column. o8_1..o8_5 are supported on rows 19, 20, 23, and o8_1,
       o8_2, o8_4 are constants. So rank C <= 26 iff the 25 x 24 block (rows other than 19, 20, 23; levels 3-7) has
       rank <= 23. One explicit kernel vector would prove it.
     - JetSys sees the same at y*: the 11 non-pivot odd columns lie in the span of the 332 pivot columns (residual
       below 1e-308), numerically.
   - **Consequence.** By M40 Theorem 2 / Corollary 2.1 (a), neither jet is the truncation of a stage-10 jet. This
     holds for these two jets only. The other jets over (1, 6, s*) are not tested, so "(R_A) holds there" is too
     broad (Errors 2).
3. **About 12 distinct crossing curves on (1, 6, s), s in [3/5, 1] (result 3).** **CLAIM (numerical).**
   - The tracker is uncertified, as the lane says.
   - Its records near the certified zero disagree with each other:
     - branch 22: fold at t = 0.0597, crossing at 0.0491, max t 0.064;
     - branch 20: fold at 0.0705, crossing at 0.0704;
     - the certified zero is at t* = 0.0634.
     So the tracker jumps sheets near folds.
   - NOTES and result.md list different sets of "clean" crossings. Further real zeros of det S on this segment are
     very likely; the counts are soft.
4. **"DEAD" (result.md verdict, Sec. 3).** **ACCEPTED, with this scope.**
   - **Dead:** (TR) over R, i.e. "every real invariant stage-9 jet with g s != 0 is transversally rigid", and with it
     any sign statement for det S (or det M) on V_9(R).
   - **Not dead:** the real stage-9 route as such. M40's Theorem 3 (a) needs only (R_A), v(y) not in Pi(y), and
     Theorem 2 is unconditional. v is not in Pi at both certified jets (Verdict 2), so the mechanism still works
     there.
   - **What is open over R:** E_T(R) = {real invariant stage-9 jets with g s != 0 and v in Pi}.
     - Given det S = 0, this is one more equation (S v = 0 has rank 1), so it is cut out by two equations on the real
       3-parameter family: expected a real curve or empty.
     - It is not a sign statement, so the probe's motivation (a positivity statement a human could prove) does not
       carry over to it.
5. **Engine count (result 4, "CLAIM: one engine").** Resolved: the second engine above. Common to both legs: M40's
   X0 (which transports the jet, but every JetSys residual checks it) and python-flint.
6. **Second-engine recipe (result.md Sec. 6, item 1).** **Right in substance, wrong engine, and the interval part does
   not work as written.**
   - *The test itself is right:* a fixed bordered minor of the full odd Jacobian changes sign while the minor of J_oo
     keeps its sign, at points of the certified curve.
   - *Engine (K40, K57).* M16's vj shares the equation writer with M40's model, which is built as Ccal x M16's
     residual. vj also has only mod-p and float64 modes. M36's JetSys is written from the definition and evaluates
     arb or Fractions directly, so it is the better leg.
   - *Missing input.* X0 over Q is needed to write the jet; the lane's Q-model does not contain it (90 s to lift).
   - *Interval part.* "Interval at the certified boxes" fails: for the 334 x 334 full matrix, the box radius (1e-301)
     times its conditioning gives arb an enclosure with midpoint 0. Point evaluation at 2000 bits works.
   - *A gap in the recipe.* The rows outside the minor must be checked too. I did this with the all-row Schur
     complement.
   - *Cost.* About 5 min per zero. Done here for both zeros.

## Errors and overstatements

1. result.md l. 24 and the `t8_vPi.py` docstring say "v(y*) is not in Pi(y*)". What is shown is "v(y*) is not in
   ker S(y*)"; equality with Pi(y*) uses rank C <= 26 (computed, not proved). Correct: "v not in ker S(y*) = Pi(y*),
   given M40's identity rank C <= 26".
2. result.md l. 14-15 and l. 61, bulletin 11:07: "(R_A) holds there". (R_A)(1, 6, s*) is a statement about all jets
   over that point. Correct: "v is not in Pi at the two certified jets".
3. result.md l. 58: "No sign statement on V_9(R) exists" is broader than shown. Correct: "det S takes both signs on
   V_9(R) at a fixed sign of det C_{J,I}, so (TR) over R is false".
4. result.md l. 25 against NOTES ("Done": the S1f item after 11:00, and 11:13): the crossing lists differ. The tracker
   records of branches 20 and 22 contradict each other and the certificate (Verdict 3). "Folds are passed" (Sec. 2)
   is not reliable.
5. result.md l. 22: the sheet attribution (start 22, fold at 0.97182) is numerical. It reads as part of the certified
   statement.
6. Any shorter form "the real-jet route is dead" is wrong. What is dead is real rigidity (Verdict 4).

## STATUS changes (`rounds/R8/STATUS.md`)

Open questions, bullet Q2: replace `Real zeros of det M: open.` by

`Over R, transversal rigidity fails: det S (the 2 x 2 Schur complement of M) vanishes at real invariant stage-9 jets with g s != 0, at (h, g, s) = (1, 6, 0.9746379668391488...) and (1, 6, 0.8149089994075137...) (M56: Krawczyk certificates on M40's model over Q, rerun by the referee; second engine M36 JetSys, numerical at 2000 bits), so no sign statement for det S gives (i) over R. At both jets v is not in Pi (given rank C = 26, computed), so M40 Theorem 2 still excludes them at stage 10. Open over R: (R_A), i.e. whether a real jet with v in Pi exists (E_T(R), two equations on the real 3-parameter family; not a sign statement, no proof route known).`

Table "Finite statements", row (AX)(i), column "Missing": after `... fails at (1, 3, 39) mod 53 (one small prime): not
an all-parameter route` append `; over R transversal rigidity is false (M56: certified real zeros of det S on (h, g) =
(1, 6))`.

## KNOWLEDGE entries

New entry (number to be assigned by the orchestrator):

    ### K66. (AX)(i) over R: real transversal rigidity fails; only (R_A) is left, and it is not a sign statement
    - Lesson: det S (2 x 2 Schur complement of M40's odd matrix) takes both signs on real invariant stage-9 jets with
      g s != 0, so no sign statement for det S on V_9(R) can give (i). M40's Theorem 2 needs only v not in Pi (R_A).
      Its failure set E_T(R) is cut out by two equations: proving it empty is a real-algebraic-curve problem with no
      known method (K18). Do not brief another rigidity or positivity probe for (i). E_T(R) can be searched by
      continuing det S = 0 in (h, g) and following sigma = det[v, k], but even its emptiness would not be provable.
    - Scope: (h, g) = (1, 6), s in [3/5, 1]: two certified zeros (s = 0.97464, 0.81491), about 12 numerical crossings
      on 55 branches; v not in Pi at both (sin 0.20, 0.95). E_T(R) not searched. Supersedes "Real zeros of det M: open"
      in K28.
    - Evidence: exact (interval arithmetic on M40's model over Q, rerun) + second engine (JetSys, 2000 bits). Source:
      `swarm/M56/result.md`, `REVIEW.md`; added 2026-11-19 by the referee of M56

Update to K46, to be appended:

    - Update (M56 referee, 19 Nov): what worked at real jets.
      - Tracking: exact evaluation of the Q-lifted model at dyadic points, arb at 400 bits.
      - Certificate: Krawczyk on X x T with T of width 1e-312 at 2000 bits, endpoint boxes inside X, the denominator
        bounded on X x T. At 400 bits the X x T version fails (cancellation in the monomial expansion).
      - Second engine: transport the jet by the model's parametrisation (lifted to Q) into M36's JetSys, check all
        residuals, recompute the determinant there (3.4 min for 7 points).
      - Choose pivots modulo p at the exact image of a rational point. Rounded arb midpoints broke the rank
        identities (rank 335 for 332), and arb_mat.det then returned only a bound with midpoint 0.
      - The interval version at 1e-301 boxes fails for the 334 x 334 full matrix, so use point evaluation there.
      - A pseudo-arclength tracker jumped sheets near folds: only certificates count.

## Open ends

- **Is the weaker real statement worth a structural lane? No.**
  - The statement would be (R_A) over R: E_T(R) contains no jet with g s != 0.
  - A structural lane would need an identity that makes sigma = det[v, k] definite on the real non-rigid surface
    H_R. No candidate exists, and the two certified values (sin 0.20 and 0.95, with orientation-dependent signs)
    suggest none.
  - By the dimension count E_T(R) is a real curve or empty. Unlike the cases of K8, no definite form suggests that it
    is empty.
  - If E_T(R) is non-empty, (i) over R needs stage 10 exactly over E_T(R). Its equation is out of reach (degree of det M
    on a line about 1e4, M40 Sec. 5), so this is no cheaper than the direct routes: CORE10 for all parameters (K63),
    and generic validity plus the exceptional set Z (M46).
  - If wanted at all, run a probe of at most 2 h inside a lane that has M56's tools: continue the zero (y*, s*) in
    g at h = 1 (det S = 0 as a 29th equation, s unknown) and follow sigma with a continuous orientation of k. A sign
    change, certified by Krawczyk, closes the stage-9 route over R for good. Low priority.
- A proof of rank C <= 26 (one kernel vector of the 25 x 24 block, Verdict 2) would make the two "v not in Pi" checks
  exact. Small; only needed if those two jets are ever used.
- Pitchfork / Y' (M40 Sec. 6, step 5): y* is a real starting point where Pi is 1-dimensional. This bears on (AXG) /
  Q5, not on (AX). Low priority.
- No cluster request is pending.
