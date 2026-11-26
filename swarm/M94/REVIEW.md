Last updated 2026-11-26 09:58 by the referee of M94 (Claude Opus 5.5)

# M94 referee: the edge g -> 0 of E_T(R) (exploration lane)

**What I read:** `MISSION.md`, `PRIOR_ART.md`, `prior/*.txt`, `result.md`, `theorem.md`, `NOTES.md`, all scripts in
`swarm/M94/` (`sbrows.py`, `elimpivots.py`, `sbchain.py`, `classify2.py`, `jetF.py`, `ax0cert.py` line by line; the
others skimmed) and their logs; facts c6e4bc52, 6aa2ca0d, f306189d, ea4faafd, 5cedd853, 584ee5f0, 09dced9c;
`swarm/M18/theorem.md` Lemma 1; `swarm/M40/theorem.md` Sec. 0-1; `swarm/M48/REVIEW.md` verdict 8, Errors 2;
`swarm/M63/result.md` Sec. 5 and its `e5_*` identification logs; K45, K66, K71; `rounds/R11/IDEAS.md`.

**How I ran things:** cores 8-11, every run through `swarm/sw run M94` (3 GB default). My scripts and logs are in
`review/` (each log starts with its command). Runs, wall time: certificate rerun 7 s; classification of a 12-arc
sample 61 s; `jetF.py` on 75293- 11 s and on 50437+ 25 s; a second certificate 13 s; my exact scripts below 1 s each;
`ref_lead.py` 20 s; `ref_trackend.py` about 2 min. Nothing pending. Review 09:32-09:58.

**What is new (exploration rule).** New in this lane:
- the shear rows and the chain at g = 0 (verdicts 2, 4);
- the reading of g and Lq as derivatives of |B|^2 (verdict 3);
- the limit structure (Lemma L, Proposition P; verdicts 5-6);
- the identification of the two kinds of ends with "(AX0) stage-9 jet or not" (verdict 8);
- the first certified real (AX0) stage-9 jet with s != 0 (verdict 9);
- CORE10's factor g h^a s^b and the regularity of F1..F4 at the wall (verdict 10).

Taken from the prior-art check: the dichotomy itself, the bounded kernel-form point, the jet's escape and the row
orders. New from this review: kappa_6 = 30 g'(x0), the identities (3.1) and k1 in the reduced model, the exact
monomials and signs of verdict 10, the second certified jet, and the corrected counts.

## Verdicts

1. **Fact 1** (`theorem.md` Sec. 1): every one of the 28 even conditions is affine in the coordinates of levels
   >= 6. **ACCEPTED (exact, relative to M56's Q-model).** The assertion in `sbchain.py` (`build`) and the one in my
   `review/ref_sbchain.py` (`column`, all 19 coordinates of levels >= 6, all 28 rows) both pass. The degree reason
   given (a + b + c = L + 1 <= 10) is right.

2. **Fact 2, the shear rows** (`theorem.md` Sec. 1; `sbrows.txt`, `elimpivots.txt`). For n = 4, 5, 6, E_n = e5_1,
   e6_2, e7_1 enters no condition of stage < n + 3, and at stage n + 3 only the rows x^(n-2) y and x^(n-2) z, with
   n(n-1)(-4 e3_3 + 2hg - 2h^2) and n(n-1) g; e5_1, e6_2, e7_1 are the only coordinates whose pivot in M70's
   back-substitution contains g (g, g^2, g^3). **ACCEPTED (exact, relative to M56's Q-model).** I checked
   `sbrows.txt` term by term (-48/-80/-120 e3_3 = 12/20/30 times -4 e3_3; 12g, 20g, 30g), and re-read the e6_2 and
   e7_1 columns with my own reader (`review/ref_sbchain.txt` (a)). This is new. M63's SB column one stage up
   (584ee5f0: -336 g x^5 z for s(x^8)) is the same column for psi = x^(n+1), with the factor -(n+1).

3. **The hand derivation of Fact 2** (`theorem.md` Sec. 1) and its reading g = d_y d_z |B|^2(0) + 2h,
   Lq = d_y^2 |B|^2(0) / 2. **Accepted in outline (a reading, as the lane says).**
   - I re-derived the four variations and the compensation dw. div dw = 0, -d_z dw cancels the degree-n part of
     d[u, B], and dw_z = -h x^(n+1) cancels that of d(u.B). The variation is exactly linear in u, and stays in
     Z_(n+2): its residuals are of level n + 3.
   - The two constants hold as identities in the 3-jet: F_yz(0) + 2h = g, F_yy(0) = -4 e3_3 + 2hg - 2h^2, and
     q = -2 e3_3 - 4hs. I checked them from the Taylor jet of M40's map X0 at four random rational points
     (`review/ref_lq.txt`: residuals <= 1.5e-59, numerical). So Lq = F_yy(0)/2 holds, and M63's Lq gets a meaning.
     The reading is new.
   - Missing for "proved": that M40's coordinate E_n is the x^n coefficient of u_y, with a completion whose level-(n+2)
     kernel part does not reach the rows x^(n-2) y, z. The exact reading shows that it holds; the derivation alone
     does not.

4. **Fact 3, the kernel at g = 0** (`theorem.md` Sec. 1). The lane grades it "exact at 15 random rational points,
   so CLAIM as an identity". **Now ACCEPTED as an identity (exact, relative to M56's Q-model), in a sharper form**
   (`review/ref_sbchain.txt`, `ref_kappa6.txt`, `ref_kg.txt`):
   - At g = 0 the e7_1 column is (-120 e3_3 - 60 h^2) on row (9,(4,1,0)) and zero elsewhere. The e8_3 column is
     the constant -20 on that row and zero elsewhere, at every g. So k0 = e7_1 - (6 e3_3 + 3h^2) e8_3 lies in
     ker A(g = 0) for all (y_lo, h, s), i.e. k0 = e7_1 + 3 Lq e8_3.
   - In the **reduced** model (free coordinates 0, the model of Proposition P) sympy solves A_0 k1 = kappa_6 e_(9,(4,0,1))
     with k1 = e6_2 - (5/2)(2 e3_3 + h^2) e7_2 + c e8_3 + (5/2)(2 e3_3 + h^2)^2 e8_4 and
     kappa_6 = -120 (3 e3_0 - e3_2 + 2(h - s) e3_3 + h^2 (h - s)). It then checks the identity over Q(y_lo, h, s).
     `sbchain.py` computed k1 with the free coordinate e7_4 (`sbchain.txt`), and ranks only on 19 columns (Errors 4).
   - Ranks of the reduced 14-column matrix at six random rational points: 13 at g = 0, 14 at g != 0. With the
     identity this gives the generic ranks exactly.
   - theorem.md (3.1) holds as an identity: kappa_6 A(g) k(g) vanishes to order g^2 on every row, with
     k(g) = k0 - (30 g/kappa_6) k1 + 3hg e8_3. So the lane's "(a level-8 vector)" is 3h e8_3.
   - **kappa_6 = 30 g'(x0)** (my finding; the lane's open U-d, "kappa_6 against g'(x0)"). Ratio 30 to 1e-33 at five
     random rational jets, with g'(x0) = d_x W(0)/2 from the Taylor jet of X0 (`review/ref_kappa6_g1.txt`;
     numerical, CLAIM as an identity). Hand reason (heuristic): the shear x^5 e_y is seen through g(x) = g1 x, and
     Delta(g1 x^6 z) = 30 g1 x^4 z, the same row as e7_1's 30 g. So Proposition P's kappa_6 != 0 is M34's
     simple-zero condition g_1 != 0. The chain is the Taylor expansion of g(x) a(x) on the line, as the lane's
     collision picture (Sec. 1.4) says.

5. **Lemma L and its Corollary** (`theorem.md` Sec. 2). **ACCEPTED (proved).**
   - Lemma L is elementary and correct. Limits of the left kernels exist along a subsequence, by compactness of the
     Grassmannian.
   - Corollary: the hypotheses are stated (rank 14 along the curve, y_lo convergent). The 15 conditions say
     F_0(y_lo*) is in the range of A_0, i.e. y_lo* is the low part of a real zero at g = 0.
   - That this zero is an "(AX0) stage-9 jet" rests on M34's identification of (AX0)'s normal form with (AX)'s at
     g = 0 (the brief). The certified jets below have g'(x0) != 0, so they are simple zeros.

6. **Proposition P** (`theorem.md` Sec. 3: the pole order is <= 2, with leading coefficients). **Accepted in
   outline (proved under its hypotheses (N), rank A_0 = 13 and kappa_6 != 0).** With verdict 4 it no longer
   depends on Fact 3 being sampled. The singular-value argument is right:
   - sigma_1..sigma_13 are bounded below near A_0;
   - sigma_14 is of exact order g^2, by (N) and (3.1);
   - |v_14 - k(g)/|k(g)|| = O(g^2), because |A k| <= C g^2 and sigma_13 >= c;
   - the 15th condition follows as in Lemma L.
   Restated with these precisions as fact 0d44ccda (Graph changes). What is missing:
   - (b), (c) state limits ("e7_1 ~ C/g^2", "~ c'/g"). The argument gives exact orders (two-sided bounds). The limits
     need sigma/g^2 and the singular vectors to converge; the arcs show they do (verdict 7).
   - "Of order at most 1 exactly when the limit is an (AX0) stage-9 jet" (result.md Sec. 0 item 3, Sec. 1.2) is more
     than P proves (Errors 3).
   - (N) is an assumption. It is consistent with every resolved arc: sigma_13/sigma_1 in 2e-5..2e-2,
     `classify2_70.txt`.

7. **What escapes** (result.md Sec. 1.1, claim 1; `jetorders_7.txt`, `classify2_70.txt`). Only the shear
   coordinates and their compensations escape; chi and levels 3-5 converge. **ACCEPTED as numerical (float64),
   and now explained quantitatively.**
   - With k0, k1 from verdict 4, Proposition P predicts four ratios on class 2:
     - g e6_2 / (g^2 e7_1) -> -30/kappa_6;
     - e7_2/e6_2 -> -(5/2)(2 e3_3 + h^2);
     - e8_4/e6_2 -> (5/2)(2 e3_3 + h^2)^2;
     - e8_3/e7_1 -> -(6 e3_3 + 3h^2), on both classes.
   - On four class-2 arcs (75293-, 63876-, 38791+, 24712+) all four match to 3-4 digits at |g| = 1e-4..1e-5
     (`review/ref_lead.txt`). On two class-1 arcs (29225+, 52560-) e8_3/e7_1 matches k0 to 4 digits, and the k1
     ratios do not apply (e6_2 bounded), as P says. So the class-2 escape is (C/g^2) k0 - (30C/kappa_6)(1/g) k1 to
     leading order.
   - Error: the class-1 row of Sec. 1.1 lists 61748+ with slope -1; its measured slopes are -0.07 / +0.10
     (Errors 1).

8. **The classification of the 70 half-arcs** (result.md Sec. 2, claim 3; `classify2.py`). **CLAIM (numerical);
   the counts need correcting (Errors 2).**
   - Rerun on a sample of 12 half-arcs (all classes, the doubtful ones included): output identical to
     `classify2_70.txt` (`review/ref_classify2_sample12.txt`; deterministic tracker, so this is reproduction only).
   - Cross-check with two observables the prior-art check measured with its own script (`prior/gedge_classify_cl.txt`).
     They agree with the defect classes on every resolved half-arc:
     - the escape exponent of |y|: 1.51-2.63 on all 28 class-2 half-arcs, 0.34-1.18 or unresolved on class 1;
     - core[17]'s slope: -0.50..0.19 on class 2, 0.70-2.65 on class 1 where resolved.
   - Counts. `classify2_70.txt` labels 28 class 2, not 27: 60558- (e5_1 slope -0.25) is dropped from the table, whose
     rows sum to 69. Of the 23 labelled class 1, 45067- and 42487- are re-tracked only to |g| = 1.8e-3, where the
     tracker stops (stepfail at 8025 and 7604 of 12000 allowed steps, `review/ref_trackend.txt`). Their slopes come
     from 0.02 decades of g, so they are unresolved.
   - Clean count: 21 class 1, 28 class 2, 1 class 3, 20 unresolved.
   - These are half-arcs, not ends: 22774+/27235+, 50437+/53478+ (the two sides of one crossing), 51746-/58680- and
     74029-/75847+ share their end. Distinct ends: 19 of class 1, 26 of class 2.
   - New: the dichotomy itself was seen by the prior-art check. Its identification (class 1 = the low jet tends to an
     (AX0) stage-9 jet) is the lane's.

9. **A certified real (AX0) stage-9 jet** (claim 4; `ax0cert.py`, `ax0cert_52560m.txt`). **ACCEPTED (exact,
   computer-assisted, relative to M56's Q-model).**
   - Rerun identical in 7 s (`review/ref_ax0cert_52560m_rerun.txt`).
   - I read the Krawczyk test. It uses an interval Jacobian on the whole box, an exact h (a float64, hence dyadic),
     g = 0, rational coefficients converted by arb, and a strict containment test. It passes at 200 bits too
     (margin 6.8e-7).
   - On the box, in interval arithmetic: g'(x0) in [0.20732346058400465 +/- 3e-26] and kappa_6 in
     [6.2197038175 +/- 9e-26] (`review/ref_ax0box.txt`). So the certified jet has a simple zero of g (M34's
     g_1 != 0), enclosed, not only at the midpoint. g'(x0) comes from the Taylor jet of X0.
   - JetSys(9) from the definition vanishes to 1e-173 at the midpoint: a second engine, numerical.
   - A second real point: I certified the end of 50437+ the same way (`review/ref_ax0cert_50437p.txt`):
     h = 1.2451754969696474, s in [-0.74810640162962126426 +/- 2e-41], PASS (margin 1.6e-37), g'(x0) = 0.978
     (numerical).
   - This is the first real (AX0) stage-9 jet with s != 0. It turns 6aa2ca0d's "(AX0)(i) fails at stage 9" from a
     census CLAIM into an exact statement at two real points (graph change G1). The "curve" part stays a census.

10. **CORE10's rows are g x monomial x jet functionals** (claim 5; result.md Sec. 3.2, `fitmono.py`,
    `jetF_fit.txt`). The lane has a numerical fit; I added an **independent route: CLAIM (exact mod p at three
    parameter points, two engines)**, and found the signs and the admixtures.
    - M63's identification logs (`swarm/M63/runs/e5_3_5_7_p65521.txt`, `e5_2_m3_5_p65519.txt`,
      `swarm/M63/review/e5_fresh_p65497.txt`) express F1..F4 in core[5, 6, 8, 9] on the whole 536-point fibre. They
      do so at (3, 5, 7) mod 65521, (2, -3, 5) mod 65519 and (61513, 34525, 11447) mod 65497, with Singular normal
      forms of CORE10 against M40's engine.
    - Inverting and fitting one monomial per coefficient with a rational constant common to the three points, by CRT
      (`review/ref_c10mono.txt`), gives:
      - core[8] = -30720 g h^4 s^3 F1;
      - core[5] = -24576 g h^5 s^4 F2;
      - core[9] = -12288 g h^5 s^4 (F3 - 10 F1);
      - core[6] = -49152 g h^6 s^5 (F4 - 2 F2) + c(h, g, s) F3, with c not a single monomial.
    - The lane's integer guesses 30720 and 24576 are right up to sign. Its fitted exponents for core[9] and core[6]
      (h^5.03 s^3.88, h^7.03 s^4.95) are distorted by the F1, F2 admixtures.
    - Not checked: core[17] (it carries F5 + const Omega F3, c6e4bc52), and the power of g in core[6]'s F3
      coefficient.
    - "In the jet model F1..F4 stay finite and non-zero; F5 has a simple pole on classes 2, 3": **numerical (arb
      midpoints, 300 bits)**. The 75293- run reproduces to the last digit (`review/ref_jetF_75293m_rerun.txt`). On
      class 2 these orders are what the prior check's CORE10 rows show (rows O(g), core[17] O(1)) through the exact
      relation above: two observables, two scripts.
    - New, and it refines c6e4bc52 ("constant multiples": the constants are -30720 g h^4 s^3 and -24576 g h^5 s^4).
      It explains U28's edge order: the factor g.

11. **Near-failures at the edge** (claim 6; result.md Sec. 4). **Heuristic, accepted as heuristic.**
    - The reduction to Z_0 = {(AX0) stage-9 jets with s != 0 and F1 = ... = F4 = 0} uses the observed dichotomy and
      the observed pole of F5 as if they held for every sequence of stage-10 jets. It is a plausible programme, not
      an argument.
    - Sample: 17 class-1 half-arcs (16 distinct ends) plus the two certified jets. At each, some F_i (i <= 4) is far
      from 0.
    - Correction (Errors 5): at 50437+/53478+ F4 has not converged at the |g| used. It is 1.07, 0.72, 1.17 at
      |g| = 1.2e-4, 3.2e-5, 9.9e-6, against 1.617 at the (AX0) jet there (`review/ref_jetF_50437p.txt`). The
      conclusion stands, since F1..F3 at that end are 0.319, -2.14, -1034.
    - Z_0 is 09dced9c's question (no common zero of F1..F4 on the cover, census CLAIM at 21 primes) carried to the
      wall g = 0 in the jet normalisation (IDEAS I82).

12. **Near-axis reading** (claim 7; result.md Sec. 1.6). **Algebra exact; reading heuristic, accepted.**
    - etabar^4 = g/v and nu^2 = g v/4 follow from 5cedd853's dictionary (nu etabar^2 = -g/2, nu/etabar^2 = -v/2).
    - The correction of the orchestrator's guess is right where it matters. The pole lives in the jet's normal form,
      where Hess psi stays bounded and no etabar appears. It sits only in the shear coordinates, with
      g = -2 nu etabar^2 in front of each unknown (Fact 2, exact).
    - For fields with regular Boozer coordinates g v = 4 mu^2 (5cedd853), so they cannot sit on the wall at v != 0.
      The limit objects are jets, not fields.
    - Whether a near-axis family with etabar -> 0 shows the same chain was not tested.

13. **Side questions.**
    - Bulk trend (result.md Sec. 5 item 5): heuristic. One power of g, and the monomials h^4..h^6 s^3..s^5, are now
      exact mod p (verdict 10). U28's cross-sectional |h| and |s| exponents therefore mix these with the jet's size,
      and "g^2/|h|" is not a law.
    - The edge s -> 0: not done (the lane says so).
    - `ax0_odd.txt` (the odd data at the (AX0) jets depend on c' = lim g e7_1): numerical, not rerun; CLAIM.
    - The ideal-level statement "F1..F4 in (I : g^inf) + (g)" (Sec. 3.3): not run; the lane's argument uses the
      numerical regularity of F_j on E_T arcs. Heuristic.

## Errors and overstatements

1. `result.md` Sec. 1.1 (table, class-1 row) and `NOTES.md` Done item 1: "class pole 1 (61748+, 29225+, 52560-):
   only e7_1 ~ 1/g and e8_3 ~ 1/g", with "all the rest bounded (slopes within 0.05)". For 61748+, `jetorders_7.txt`
   has e7_1 -0.07, e8_3 +0.10, and slopes up to +0.29 elsewhere; `classify2_70.txt` has e7_1 -0.24. So it is not
   asymptotic in the window. Correct: 61748+ is class 1 by the defect (delta ~ |g| over 2.2 decades) only.
2. `result.md` Sec. 0 item 3, Sec. 2 table, `NOTES.md` item 8, and the bulletin (09:30): "23 class 1, 27 class 2".
   Correct: 21 class 1 (45067- and 42487- stop at |g| = 1.8e-3 and are unresolved), 28 class 2 (60558- was dropped;
   the table's rows add to 69), 1 class 3, 20 unresolved. These are half-arcs; distinct ends: 19 and 26 (verdict 8).
3. `result.md` Sec. 0 item 3 ("the limit is an (AX0) stage-9 jet (pole 1), or it is not (pole 2)") and Sec. 1.2
   ("of order at most 1 exactly when the limit is an (AX0) stage-9 jet (Proposition P)"). Proposition P proves two
   implications: delta(0) != 0 gives exact order 2, and delta = O(g) gives order <= 1 and an (AX0) limit. An (AX0)
   limit approached with delta -> 0 more slowly than g (an order strictly between 1 and 2) is not excluded. On the
   resolved arcs delta ~ |g| (slope 0.99-1.04). The leading constants C, c' are limits P does not prove (verdict 6).
4. `theorem.md` Fact 3: "rank A = 14 at g = 7/3 and rank A = 13 at g = 0" is said of the 28 x 14 reduced matrix, but
   `sbchain.py` computes only the 19-column rank. Its k1 uses the free coordinate e7_4, which the reduced model sets
   to 0. Both statements hold in the reduced model (verdict 4), so nothing that depends on them changes. "kappa_6 not
   identified with g'(x0)" (Sec. 4 and `result.md` Sec. 6) is now answered: kappa_6 = 30 g'(x0) (verdict 4).
5. `result.md` Sec. 4: "at |g| = 2e-5 .. 2e-4, where F1..F4 equal their limits to about 1e-3". This is false for F4
   at 50437+ and 53478+ (one crossing): F4 = 0.72-1.17 on the arc, 1.617 at the (AX0) jet (verdict 11). The
   conclusion stands.
6. `result.md` Sec. 3.3 cites M96's identity (bulletin 09:09) to dismiss M65 Sec. 4.4's combination. That identity is
   an unrefereed CLAIM of a running lane, so the dismissal is provisional.
7. Minor: `NOTES.md` cites `scratch/look_inv.py`, which is not in git (`scratch/` is ignored); `sbrows.py` reads the
   same rows. NOTES item 2's "73/6-type multiple" of e8_3 is 3 Lq = -(6 e3_3 + 3h^2).

## Graph changes

`swarm/sw facts check` passes (0 errors; its one warning, 0e3b3ff8 assuming a refuted fact, predates this review).

- **G1. 6aa2ca0d** "(AX0)(i) fails at stage 9 (exceptional curve)":
  - new evidence: exact | ACCEPTED (verdict 9), covering "stage 9 is not enough over R at two real points (h, s) with
    s != 0 and g_1 != 0";
  - status open -> partial. The curve part stays CLAIM (census).
- **G2. New fact 68342c39** "Shear chain of M40's stage-9 model at g = 0 (M94)" (Q2 invariant jets, lemma, proved):
  - covers Facts 1-3 in the sharp form of verdict 4;
  - evidence: exact | ACCEPTED (verdicts 1, 2, 4);
  - note: kappa_6 = 30 g'(x0) (CLAIM) and the Lq reading.
- **G3. New fact 0d44ccda** "Escape of the stage-9 jet at the wall g = 0 (M94 Lemma L, Proposition P)" (Q2 E_T,
  lemma, proved):
  - statement: Lemma L's Corollary and Proposition P with their hypotheses, restated with the explicit
    v = k0 - (30g/kappa_6) k1 + 3hg e8_3 + O(g^2) and orders as bounds;
  - evidence: proved | accepted in outline (verdicts 5-6).
- **G4. New fact 9c93afb9** "CORE10's rows carry the factor g h^a s^b (M94)" (Q2 invariant jets, side result, open):
  - evidence: CLAIM (verdict 10; mod p at three points), plus numerical (the lane's fit, verdict 10);
  - depends on c6e4bc52.
- **G5. New fact b5b9aa4b** "E_T(R) at the wall g = 0: two kinds of ends (M94)" (Q2 E_T, side result, open):
  - evidence: numerical | CLAIM (verdicts 7, 8, 10);
  - the corrected counts.
- **c6e4bc52**: one note line points to 9c93afb9 (no evidence or status change).
- `layout.toml`: the new facts are placed in their groups.

## Knowledge changes

- **K91 (new, `mathematics.md`)** [AX][real][num]: "The wall g0 -> 0 of E_T(R): CORE10's rows carry g h^a s^b; the
  stage-9 jet escapes along the shear chain; the ends are (AX0) stage-9 jets or 14-of-15 points". Index line added.
- **K66** (`mathematics.md`), Scope: one clause. The rows' smallness near g ~ 0 is CORE10's factor, not a near-zero
  (K91). The index line is unchanged.
- `knowledge/INDEX.md` header: "next free K90" corrected to K92 (K90 existed already).
- `attempts.md`, (AX)(i): a line for M94 (the edge g -> 0 of Route B, where it stopped, scope, pointers).
- `review_log.md`: a section with one row per entry touched.

## Ideas and unexplained observations (`rounds/R11/IDEAS.md`)

- **I56** (tried by M94 for the edge g -> 0): partly worked.
  - The edge is explained: the factor g of CORE10's rows (G4), and the jet's escape along the shear chain (G2, G3).
    The rescaled system is F1..F4 regular and F5 polar on class 2.
  - Not done: the uniform bound away from the edges, the edges s, h, v -> 0 and infinity, completeness.
  - Carried over, narrowed: normalise the rows by g h^a s^b (or use F_j), and close the g -> 0 edge through I82.
- **U28**: explained. The edge order 1 is CORE10's factor g, exact mod p at three points. In the jet normalisation no
  row vanishes at g -> 0. The cross-sectional |h|, |s| exponents mix the monomials h^4..h^6 s^3..s^5 with the jet's
  size, and the bulk "g^2" is a population statistic that no decision needs. **Not to be carried over.**
- New ideas:
  - **I82**: Z_0, i.e. F1..F4 on (AX0)'s stage-9 jets, as the finite statement that closes the edge g -> 0 for
    bounded low jets; first test: M48's stage-9 exceptional points at p = 101-113 with F1..F4 evaluated.
  - **I83**: chain coordinates (g e6_2, g^2 e7_1, g e5_1) as a chart at the g0-edge, for M93's boundary list and
    I76's B2.
  - **I84**: the chain method at the edge s -> 0 (the harmonic direction G, pivot 2688 s; a chart with e7_0) and
    the E_A ends of M92.
- New unexplained regularities:
  - **U35**: l2 (class 2), l3, l4 blind to the shear chain at stage 10.
  - **U36**: F5's simple pole, also on class 3, and its residue vanishing exactly on (AX0)'s jets.
  - **U37**: v(y) -> 0 linearly on some class-2 ends, and q + 4hs about 1e-2 at both certified (AX0) jets.
- I76 (not tried by M94) gets a one-line pointer: B2's jet-side leading orders are G3.
- Not entered: the lane's I-b (normalise CORE10's rows) is folded into I56's state; I-e (the Lq reading) is
  explained (verdict 3); U-d is answered (kappa_6 = 30 g'(x0), verdict 4); the constants 30720, 24576 are known
  exactly now (verdict 10), and their origin (CORE10's monomial pivots, cf78fbd6) is a curiosity, not a ledger
  entry.

## Open ends

- No cluster request, nothing pending.
- Smallest next steps:
  1. I82's census: M48's stage-9 exceptional points with F1..F4. An hour or two locally; M40's engine has no division
     by g.
  2. kappa_6 = 30 g'(x0) symbolically (minutes, sympy on the X0 map's 3-jet), which would make it exact.
  3. The class-1 ends certified in bulk: `ax0cert.py` takes 10 s an end. Then follow the real (AX0) stage-9 curve
     between them (Newton in h), with F1..F4 along it. This is the real part of Z_0.
  4. Proposition P's (N) on the arcs in arb, and the converse of P(c) (an (AX0) limit with delta ~ g^a, 1 < a < 2?).
  5. The power of g in core[6]'s F3 coefficient and core[17]'s structure, from M63's e5 runs with F5 and Omega F3.
