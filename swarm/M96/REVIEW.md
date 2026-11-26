Last updated 2026-11-26 10:50 by the referee of M96 (Claude Opus 5.5)

# Review of M96: the anatomy of stage 10 of (AX)(i) (exploration lane)

Read: `MISSION.md`, `PRIOR_ART.md`, `result.md`, `theorem.md`, `NOTES.md`, the scripts `q1_fibre_exact.py`,
`q2_exact.py`, `m96lib.py`, `e2_cramer.py`, `tally.py` and the logs in `runs/`; the facts d23b8cb5, f306189d, 176699ef,
584ee5f0, bcdabf6c, ae63ff29, dd5bb762, 09dced9c, c6e4bc52; `swarm/M40/theorem.md` Sec. 0-3, `swarm/M63/result.md`
Sec. 2-5, `swarm/M63/review/ref_engine.py`; K45, K71. Every run went through `swarm/sw run M96` on cores 0-3, at most
two at a time (peak 0.9 GB each). My scripts and logs: `review/`.

## Verdicts

1. **Lemma 1** (`theorem.md` Sec. 1): (T1) the six level-8 odd columns of M live on the rows 500, 320, 140 and fill
   them (constant block, determinant -5760 on o8_1..o8_3); (T2) the column o7_0 is 960 s (e_311 - e_131) modulo those
   rows; (T3) M is affine in the 13 even coordinates of levels 7, 8, dM/de8_k = 0 except k = 6 (rows 500, 320, 140,
   columns Pp, q11), and D = sum d7_k dM/de7_k lives on the rows 500, 320, 140, 311, 131 (columns o3_3, Pp, q11) with
   rows 311 + 131 = 0; (F) d7 is the level-7 part of the free direction. **ACCEPTED (exact; two engines).**
   - `q2_exact.py` and `q1_fibre_exact.py` rerun: identical output (0.5 s each; Q-model sha256 9176e3015d386a79).
     I read `q2_exact.py`: each test is the statement it prints, none is vacuous.
   - **Second engine** (`review/ref_lemma1.py`, `review/ref_lemma1.txt`, 0.4 s): the system written from its
     definitions over Q (python-flint, built on the M63 referee's engine; no code of M40, M56, m63lib, m96lib), with
     h, g, s and the 3-jet symbolic and a background that carries P, u11 and the odd level-3 kernel to first order.
     - (T1): the six odd level-8 kernel elements s(x^7y), s(x^5y^3), s(x^3y^5), s(xy^7), g(Re zeta^8), kk(Im zeta^7)
       have stage-9 columns on x^5, x^3y^2, xy^4 only: (84, 0, 0), (12, 120, 0), (0, 120, 60), (0, 0, 420), 0 and
       336 (h+s)(1, -10, 5). These are M40's columns exactly after M40's scalings (o8_k = -(1/a) s(x^a y^b),
       o8_0 = g(Re zeta^8), o8_5 = kk(Im zeta^7)).
     - (T2): g(Re zeta^7), completed through level 8, has zero stage-8 column and z-type part -6720 s (x^3yz - xy^3z),
       nothing at z^>=2: -7 times M40's 960 s (e_311 - e_131).
     - (T3): of the seven even level-8 elements only kk(Re zeta^7) has an odd derivative, -/+ 336 Re zeta^5 in P,
       u11 (z-free). Along X7 = (2h+s) g(Im zeta^7) - s s(Re zeta^7), completed through level 8: stage-8 rows zero;
       on the z-type rows only the columns P, u11, only on 311 and 131, opposite; row 311 = (13440 s, 13440 h): the
       ratio s : h of M40's (-13440 s, -13440 h), and the factor -1 is the ratio of the two normalisations of the
       free level-7 direction (X7 = -d7 if M40's e7_0 is -g(Im zeta^7); not checked separately); the odd level-3 kernel
       enters z-free rows only (M40's o3_3).
     - Conventions: another particular solution at level 8 changes these columns by T_9 of level-8 kernel elements,
       which are z-free (H1), and a column change of basis keeps "columns in Z" because the level-3 columns of D are
       z-free. So the coordinate-free content of (T1)-(T3) is checked, and the numbers agree with M40's basis.
     - Five negative controls are rejected (a wrong X0 ratio, three faked D's, a level-7 element with T_8 != 0).
   - By hand: (T1) and dM/de8 are H1 (M63, part of d23b8cb5's ACCEPTED verdict) at n = 8 for the odd parity; (T2) is
     M63's second-generation formula g(f) -> 8 s f_xxy z (H4; 584ee5f0) for f = Re zeta^7. (F) is 176699ef/584ee5f0's
     content (ACCEPTED); I did not re-derive it beyond the rerun.

2. **Lemma 2** (`theorem.md` Sec. 2): for s != 0, Z lies in the column space of C; a move in the free family changes
   every column of M by a vector of Z; hence C has the same column space and left kernel K(y) on the whole family,
   every kappa in K(y) is orthogonal to Z, and kappa^T M is constant on the family. **ACCEPTED (proved; it rests on
   Lemma 1's exact identities, so its level is exact).** Read line by line: (i) from (T1), (T2) and s != 0; (ii) from
   (T3), (F) and (FAM) (176699ef: the level-7 part of a free direction is a multiple of d7; M is jointly affine in
   levels 7, 8, so no cross terms); (iii) by (i) at both points. This is the reason for K45's constancy of Pi, rank M
   and E_T on h g s != 0, which 176699ef proved by elimination; and it proves the prior-art observation that the
   solution operator annihilates the five fibre columns. **New.**

3. **Theorem 1** (`theorem.md` Sec. 3): at an invariant stage-9 jet with h g s != 0, every kappa in K(y) satisfies
   (kappa.c_P)(q + 4hs) + (kappa.c_u)(-q + (g - 4h)s) = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 +
   2 kappa_311 F4 and kappa_302 = 3 kappa_122 - 8 (h+2s) kappa_311; F5 does not occur. **ACCEPTED (proved;
   computer-assisted through Lemma 1, so exact as a level).**
   - Footing: (RC) = d23b8cb5 (b) with (xi_P, xi_u11) = v(y) from M40 Lemma 1 (M40 REVIEW verdict 1, ACCEPTED); (LK) =
     f306189d (exact, ACCEPTED; needs h g s != 0); (FAM) = 176699ef, 584ee5f0; Lemma 1 (verdict 1).
   - Every step checked: kappa^T R is supported on the nine z-type rows; it kills the seven level-9 columns because M
     has no level 9, and the five fibre columns because kappa^T M is constant (Lemma 2); (LK) puts it in span(l1..l5);
     the coefficient of [x^3y^2z] is kappa_320 = 0, so m5 = 0, and the other coefficients give the multipliers and the
     relation for kappa_302 (I redid the comparison, including [xy^4z] and [x^5z]). No rank assumption, no inverse.
   - Why F5 is absent: kappa_320 = 0 because the level-8 odd columns fill the z-free rows (T1), the odd analogue of
     d23b8cb5 (a). Correct and **new**; the prior-art check had only observed nu_5 = 0 at points.
   - Domain: characteristic 0; mod p the constants of the proof (960, 5760, 2240, 2688, 1680, 336, and 2-5 from R) are
     units for p >= 11, and M56's Q-model has denominators with primes 2, 3, 5 only (checked).

4. **Corollary 2** (S v = L F; the strata rank S = 2, rank S = 1, S v = 0). **ACCEPTED (proved, level exact as for
   Theorem 1), given rank C = 26.**
   rank C <= 26 is proved (bcdabf6c); "= 26" is observed at every orbit tested (lane and referee). On H, mu = a^T L is
   non-zero where rank L = 2 (observed); sigma = (row of S).v equals M40's (R_A) function det[pi(n), v] times a
   non-zero factor, since a non-zero row of S has kernel Pi.

5. **Corollary 3**: for h g s != 0 the common zeros of F1..F4 on the stage-9 cover lie in E_T. **ACCEPTED (proved,
   level exact as for Theorem 1), no rank assumption** (S v = 0 for all of K(y) is v_P c_P + v_u c_u in col C). It
   strengthens M40 Theorem 2 at h g s != 0 (four of the five functions force v in Pi). As a reading of M67's census
   (09dced9c, CLAIM), which is on CORE10's rows core[5], core[6], core[8], core[9], it needs c6e4bc52 (the span equals
   that of F1..F4; CLAIM at three slices). With that: off E_T the quadruple cannot vanish, by an identity; the
   census's emptiness on E_T is the count (two conditions on a curve), not explained. **New.**

6. **Corollary 4**: where rank L = 2 at the jets of E_T over (h, g, s), (i) at stage 10 over (h, g, s) is equivalent
   to "at no jet of E_T do the two coordinates of F in ker L and F5 vanish together". **ACCEPTED (proved, level exact)
   as an equivalence**; rank L = 2 holds at the three exact E_T jets known (observed). The statement itself is (i),
   open.

7. **Tests at points** (`result.md` Sec. 2): the identity, kappa on Z and kappa_302, and the same K, S, rank M at a
   random family point, at all 4288 jets of 8 slices (7 primes, the two E_T slices included) and at the orbits of
   degree <= 2 of 190 line-scan slices mod 11, 13 (381 jets; 19 orbits on H, one in E_T). **CLAIM (exact mod p, M40's
   engine), now consistent with the proof.**
   - `e2_cramer.py 43 600 23 26 11` rerun: identical to `runs/e2_full_p43_23_26_11.txt` (38 s, 0.87 GB).
   - My own code (`review/ref_identity.py`, `review/ref_identity.txt`; m63lib for M and Phi_6, my own l1..l4 from
     f306189d, flint linear algebra, no m96lib): 23 distinct rational orbits of 14 slices at p = 11, 13, 17, 43, 53,
     65519, 65521 (p = 17 and (5, 8, -3) mod 65519 not used by the lane). At each: rank C = 26; (RC) itself (M x =
     R b solved: (x_P, x_u11) = v at rigid orbits, (x_P, x_u11) - v in Pi on H); kappa^T M equal at two random family
     points; (CR) for both basis vectors; kappa^T R A = 0 on all 12 columns; kappa_302. All hold, including the three
     exact E_T jets ((23, 26, 11) mod 43, (1, 3, 39) mod 53, (6, 3, 1) mod 11) and seven H jets off E_T ((2, 2, 3),
     (4, 1, 1), (5, 3, 6), (7, 10, 2) mod 11; (1, 1, 1), (4, 7, 10), (8, 3, 6) mod 13), where mu.F = 0 and
     sigma = (row of L).F != 0.
   - The identity at points is one engine (M40's) for the stage-10 side; the proof does not rest on it.

8. **The H layer off E_T at 17 rational points of H** (p = 11, 13): **CLAIM**, and a consequence of verdict 4. Seven
   re-checked (verdict 7). These are the first exact points of H off E_T. **New (data).**

9. **A third exact E_T jet, (6, 3, 1) mod 11**: rank M = 27, v in Pi, L F = 0, F = (-3, -4, 3, 0, 1), so F4 = 0 there.
   **CLAIM (exact mod 11, reproduced by my code).** p = 11 is small (the slice has 532 points); this is an F_11-point
   of E_T's reduction, not shown to lift. It is the first E_T jet where one F_i vanishes. **New (data).**

10. **"E_T has no third layer; the residue looks generic"** (`result.md` Sec. 4). **Heuristic, accepted as such.** The
    two candidate sources act at stages 11, 12 (hand derivation, not computed); the 4 x 4 / 5 x 5 reading of (RC) is
    not a theorem (dimensions at one slice mod 13: CLAIM); the data are three exact points, M81's certified real points
    (all 32 sign patterns) and M65's arc. Nothing contradicts it; nothing proves it. It agrees with the prior-art
    check's prediction.

11. **The odd half of U12** (`result.md` Sec. 5, last paragraph): the four idle odd directions are three level-8 ones
    killed by T_9 and one harmonic level-7 direction, the odd twin (2h+s) g(Re zeta^7) + s s(Im zeta^7) of X0; with the
    even 5 = 5 this is "one coincidence": the non-symmetric stage-9 jets form a family of dimension 3. **Heuristic.**
    Supporting check (`review/ref_lemma1.txt`, exact): the odd twin has zero stage-8 column and z-free stage-9 column,
    so after level-8 compensation it enters no odd condition; that it is bcdabf6c's kernel vector x in M40's basis I
    did not match. "Why dimension 3" is not explained (lane's words).

12. **The explanation for a physicist** (`result.md` Sec. 5): graded correctly paragraph by paragraph, apart from
    Errors 3. The dictionary (h, g = 2(tau + h), sigma' = +-2 A s, g s = +-(tau + h) sigma'/A) is 2126543d; the count
    is M64 (heuristic); the layers are verdicts 3-6; layer 3 is verdict 10.

13. **N1, the identity on g = 0** (`result.md` Sec. 7): **not checked; a prediction (heuristic).** The proof would need
    (LK) at g = 0 (A loses SB's column -336 g x^5 z, so [x^5 z] joins the left kernel; harmless, since kappa_500 = 0)
    and Lemma 2 for the free family at g = 0 (M40's model has g-pivots there; the family may change, K45). See "For the
    orchestrator" below.

14. **N3, N4** (certificate denominators; the s = 0 analogue): ideas, not checked. N4's formula is consistent with
    (T3): at s = 0 the q11 entry -13440 h of D survives on rows 311/131 while the 960 s of (T2) vanishes, so Z leaves
    col C and kappa.c_u moves with the family (heuristic).

15. **"About one rational H orbit per p slices, one component over F_p"** (`result.md` Sec. 2): **heuristic**; the
    counts at p = 11, 13 are lower bounds (Errors 5).

**New or not, against M40, M63, M65, M66, S1.**
- New: the identity (CR) with its explicit multipliers and the relation for kappa_302 (verdict 3); F5's absence and
  its reason (verdict 3); Lemma 2, the reason for K45 for Pi (verdict 2); Corollaries 3, 4 (the quadruple off E_T;
  (i) at stage 10 as three functions on E_T); M65's "1" of "1 + 4" as the identity mu.F = 0 on H and the (R_A)
  function as a combination of F1..F4; exact points of H off E_T and a third E_T point.
- Not new: the mechanism (M40 Theorems 2-3 and "One mechanism"; d23b8cb5; M63 Sec. 5 already read v in Pi as "the
  2-dimensional quotient (dP, du11) of the obstruction class of xi(y)" at rank 28, assuming fibre independence); the
  pitchfork picture (M66, numerical) and the count (M64); the physical dictionary (S1). The E_T verdict (generic,
  margin 2) restates M65/M73/M81's data and the prior-art prediction with an argument.

## Errors and overstatements

1. `result.md` Sec. 0, "Consequences": "(i) at stage 10 is 'three functions on the curve E_T have no common zero'"
   drops the hypothesis rank L = 2 at E_T's jets (present in Sec. 3 item 2 and `theorem.md` Corollary 4). Correct: "where
   rank L = 2 on E_T, (i) at stage 10 is equivalent to ...".
2. `result.md` Sec. 0, first bullet: "it holds ... on 190 slices of line scans": at the orbits of degree <= 2 of 190
   slices (381 jets), not at every jet of them (Sec. 2 says so).
3. `result.md` Sec. 5, "Layer 1": "the symmetric jet has no odd neighbour inside order 9 at all". At a rigid jet the
   four idle odd directions are odd tangent vectors. Correct: "no odd tangent vector that moves (P, u11)" (Pi = 0).
4. `result.md` Sec. 6 item 3: "a candidate reason for K45's remark that Pi depends on the family there (M92)". K45
   says that whether Pi depends on the free coordinates at s = 0 is open (rank C, rank M unchanged at five slices).
   Correct: "a candidate mechanism by which Pi could depend on the family at s = 0 (open, K45)".
5. Not the lane's error, a caution for its Sec. 9 item 3 (an exhaustive scan mod 11, 13 that "gives every rational
   E_T point"): at p = 11 the slices have 528-532 points instead of 536, and in one of my nine solves of (2, 2, 3) mod 11
   (`review/ref_identity.txt`, block 2, two processes in parallel) the rational H orbit was missing, while the eight
   others returned it. Cause not found. Candidates: a non-separating linear form at a small prime gives a multiple root,
   which `m40_point.solve_points` returns without coordinates and the callers skip; and `m63lib.Slice`'s clean-up
   deletes every file in the shared `swarm/M63/work/` whose name starts with `sl_<pid>`, so also the input of another
   process whose pid has this one's as a prefix (a latent bug; matching `sl_<pid>.` would fix it). Such a scan gives
   lower bounds unless it checks the point count per slice and reruns short slices.

## Graph changes

New facts (`swarm/sw facts check` passes):
- 75e0c575 "Odd system at invariant stage-9 jets: level-8 block, free family through Z (M96)" (lemma, Q2 invariant
  jets): Lemma 1 with Lemma 2's conclusion; exact, ACCEPTED (verdicts 1-2); depends on 176699ef, 584ee5f0, M40's engine
  (the Q-model), sympy; checked by python-flint (`review/ref_lemma1.py`).
- 6cde18ab "Stratified Cramer rule at invariant stage-9 jets (M96)" (lemma, Q2 invariant jets): Theorem 1 with
  Corollary 2; exact (a proof on Lemma 1's identities), ACCEPTED (verdicts 3-4); a CLAIM entry for the tests at points
  (verdict 7); depends on 75e0c575, d23b8cb5, f306189d, ae63ff29, 176699ef.
- 2755f7f2 "Common zeros of F1..F4 on the stage-9 cover lie in E_T (M96)" (lemma, Q2 E_T): Corollary 3; exact (as
  6cde18ab), ACCEPTED (verdict 5); Corollary 4 in its notes (verdict 6).

Notes added (no status or evidence change): 09dced9c (off E_T it follows from 2755f7f2, via c6e4bc52 for CORE10's
rows; so it is equivalent to "no common zero on E_T"); 176699ef (the reason: 75e0c575); dd5bb762 (four functions
suffice: 2755f7f2).

## Knowledge changes

- K71 rewritten: a sixth item, the re-centring identity on the left kernel of C (M96), what it decides (the quadruple
  off E_T, F5's role, (i) at stage 10 as three functions on E_T) and where it stops (no third layer on E_T,
  heuristic); "Reopen if" extended; index line rewritten.
- K45 rewritten in Scope: the reason for the constancy of Pi on the family (75e0c575), and why it fails at s = 0 (Z
  leaves col C; heuristic); index line rewritten.
- `attempts.md`, (AX)(i): one line for M96.
- `review_log.md`: rows for K71, K45, attempts.

## Ideas and unexplained observations

Changes in `rounds/R11/IDEAS.md`:
- U2: partly explained (off E_T by the identity, proved; on E_T no mechanism, heuristic); not to be carried over as a
  ledger question; reopen condition stated.
- U5: explained as far as a census can be (off E_T by Corollary 3; on E_T by count, heuristic), and overtaken at stage
  11 by M88's UNIT (CLAIM); not to be carried over.
- U37: a candidate explanation from N1 and the closedness of v in Pi (below), with its test; still unexplained.
- New: I85 (N1, the identity on g = 0), I86 (N3, certificate denominators and det S), I87 (N4, the s = 0 analogue, in
  the (ii-a) section), I88 (N2, the pitchfork at stage 12: set aside, not to be carried over); U38 (stage 9 is square in
  both sectors: one coincidence? why is the non-symmetric family 3-dimensional?).
- Not entered: "why the multipliers are the plain entries kappa_104 .. kappa_311" (it follows from the form of l1..l4,
  M63's Sec. 5 reading); the exhaustive E_T scan mod 11, 13 (stated under U2's reopen condition, with Errors 5).

## For the orchestrator: g = 0, and the running checks M97 (I82) and M99 (U36)

- **N1, if it holds** (verdict 13): at an (AX0) stage-9 jet with h s != 0 and g = 0, v = (q + 4hs)(1, -1), so
  F1 = .. = F4 = 0 forces (q + 4hs) S (1, -1)^T = 0: q + 4hs = 0 or (1, -1) in Pi(y). I82's Z_0 would then lie in
  {q + 4hs = 0} cup {(1, -1) in Pi}. M97 can test this at the points where it evaluates F1..F4 (q + 4hs and Pi there).
- **A weaker statement needs no N1**: where M40's model and rank C = 26 persist to a limit jet on g = 0 (class-1 ends,
  bounded jet), the limit of E_T jets has (q + 4hs)(c_P - c_u) in col C, because "v in Pi" is closed where rank C is
  constant and v = (q + 4hs)(1, -1) at g = 0. So at the ends of E_T(R) at g -> 0 either q + 4hs -> 0 or (1, -1) lies
  in Pi of the limit. U37 found q + 4hs = 0.0117 and 0.0076 at the two certified (AX0) jets: if these are such limits
  and q + 4hs != 0 there, then (1, -1) is in Pi there; a test is Pi at the certified jets (heuristic lead; the model's
  g-pivots may break the hypothesis).
- **M99 (U36, F5's pole at g = 0)**: F5 is absent from the identity; M96 says nothing about F5 or its pole.

## Open ends

- The polynomial form of the multipliers (a basis of K(y) by maximal minors of C) and the certificate
  g s det S in I_9 + (F1..F4) off H (`result.md` Sec. 9 item 5; I86).
- N1 on g = 0 (I85), with the test above.
- A theorem for the 4 x 4 / 5 x 5 reading of (RC) on H and E_T (`result.md` Sec. 4); it would make "four conditions
  on H, split 1 + 2 + 1" exact.
- No cluster request is pending.

## Usage

10:09-10:50 (about 42 min). Runs: `q2_exact.py`, `q1_fibre_exact.py` (0.5 s each), `review/ref_lemma1.py` (0.4 s, four
versions), `e2_cramer.py` on one slice (38 s, 0.87 GB), `review/ref_identity.py` on 15 slices in eight commands (30-140 s
each, at most two at a time), three short slice-solver probes at p = 11 (about 4 min in all). No cluster job, no commit.
