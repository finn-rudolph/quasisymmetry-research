Last updated 2026-11-21 12:05 by the referee of M63 (Claude Opus 5.5)

# M63 REVIEW: why stage 10 is five functions on the stage-9 variety (ledger U1)

Referee: fresh Opus agent, `rules/REFEREE.md` ("Referee (when a lane has ended)"); M63 is an exploration lane, so its
claims are refereed and its new observations named. Read in full: `MISSION.md`, `PRIOR_ART.md`, `result.md`,
`NOTES.md` (H0-H4, items 1-13), `m63lib.py`, `e3_freeblock.py`, `e4_functions.py`, `e5_core10_match.py`,
`e6_census.py`, `e7_indep.py`, `e8_indep3.py`, `e9_theta.py`, `e10_m52_match.py`; skimmed `e1`, `e2`,
`prior/*.py`. Context: M18 `theorem.md` (Lemma 1, Remarks 1-2, Lemma 2), M40 `theorem.md` (all), facts ae63ff29,
0e3b3ff8, accd84a5, 73a41666, 73f54d5f, 388e24d8, K27, K28, K42, K45, K57, K7, K20, M51 REVIEW v4-5,
`rounds/R9/IDEAS.md` (U1-U3, U6, I1, I2, I5), `rounds/R10/IDEAS.md` I7.

**Reruns.** A `git archive` copy of HEAD 899776e (M63's files unchanged since f308f0b) in the session scratch
directory, cores 12-15, `ulimit -v` 3 GB (peak RSS 0.9 GB). Commands: `review/rerun.sh`; timings and outcomes:
`review/referee_log.txt`. Every lane log I reran is reproduced (identical after removing timings): e3 at both primes
(40 s each), e7 (21 s), e4 + e5 at (3, 5, 7) mod 65521 (87 s + 12 s), e9 (65 s), M52's chart AN rebuilt
byte-identical + e4 + e10 at (1, 6, 0) mod 65521 (5 s + 82 s + 10 s). e8's log is reproduced by seed 7 (Errors 1).

**Independent work.**
- Hand re-derivation of H0, H1, H2, H3 and H4 (verdicts 1, 2, 4).
- My own exact engine, `review/ref_engine.py` (python-flint over Q, about 480 lines, no code of M16/M21/M40/M63):
  invariant background through level 4 with (h, g, s), the four level-3 and five level-4 kernel coordinates
  symbolic; level-by-level responses from the symbol; the stage-10 columns of G, SH, SB, K, X0 from
  Delta(u.grad|B|^2). 2 s. It checks every identity of `result.md` Sec. 4-5, including the third-generation column
  X0 and Omega in intrinsic form, with four negative controls. `review/ref_stages.py` does stages 9, 10, 11 (5 s).
- Fresh fibres and primes with the lane's code: (i) at (61513, 34525, 11447) mod 65497 (e4 + e5); (ii-a) at (1, 7)
  mod 65519 (chart AN rebuilt, e4, `review/e10_fresh.py`).
- Census hits re-checked by a second method (vdim of std(I_9 + core[i]) in Singular; `review/ref_census_pts.py`).

**What is new** against the prior-art check (which measured the monomial split at two slices) and M40 Sec. 5 /
K28 (which said re-centring sees the z-type conditions):
- the proofs: A_9 is z-free for all parameters, and the invariant stage-10 problem is exactly M(y) xi(y) = 0 (the
  z-free rows never obstruct);
- the triangular z-exponent structure with explicit harmonic leading terms, the invisible combination
  (2h+s) G - s SH, hence rank 4 and cokernel 5 at every jet with h g s != 0;
- the five explicit functionals, the jet-dependent coefficient Omega/(2240 h s) as the only non-constant one, and
  the explanation of the constant left kernel at s = 0;
- the same pattern at stages 9 and 11 (count 12 at stage 11);
- jet meanings of CORE10's rows (core[8], core[5]) and of M52's non-unit N17;
- the census showing that no single stage-10 function of CORE10 is a unit on V9.

## Verdicts

1. **Symbol kernel and first-generation transfer** (`result.md` Sec. 2; NOTES H0, H1). At an axis-type point
   (B0 = u0 = e_z) K_n = {s(psi), g(f), kk(k)} (dimension n + 5), and T_(n+1)(s psi) = 2 d_y Delta_2 psi,
   T(g f) = 0, T(kk k) = 8 (u11 - P) k_xx + 8 (h + s) k_xy. So A_9 is zero on the nine z-type rows and maps onto the
   three z-free rows, for every (h, g, s); ker T_(n+1) on the even K_n has dimension 4. **ACCEPTED (proved; exact).**
   - H0: each element solves the symbol equations by inspection (I checked Delta chi, div u, d_z grad chi - d_z u,
     u_z + d_z chi). The dimension count rests on X12's symbol lemma. The parities are right.
   - H1: re-derived from M18 Remark 2 with H = [[-P, h, 1], [h, P, 0], [1, 0, 0]], including the kk term.
   - The rank count holds at every level: the stream image is all odd-in-y P_(n-3)(x, y), of dimension
     floor(n/2) - 1.
   - Exact checks: e7 (rerun) and `review/ref_engine.py` at n = 9 (background through level 4).
2. **Invariant stage 10 is the re-centring condition** (`result.md` Sec. 3; NOTES H2). For the nine invariant monomials
   with c >= 1, c [Phi_6(y)]_(a,b,c) = [D Phi_5(y)[xi(y)]]_(a,b,c-1) with xi = (d_z + rho) y. The rows of stages
   <= 8 vanish on xi, and level 9 enters xi only through d_z(kernel), which T_9 kills. Hence the levels <= 8 of y extend
   to an invariant stage-10 jet iff M(y) xi(y) = 0. **ACCEPTED (proved).**
   - I completed the proof line by line:
     - translation covariance gives d_z Psi(y) = D Psi(y)[d_z y] for every polynomial pair;
     - rotation covariance adds rho^ Psi_5(y), which is 0 on Z_9;
     - on a stage-9 jet Psi_k = Phi_k for k <= 6 (higher levels enter only through 2 d_z^2 Delta chi = 0);
     - d_z kk(k) = g(k) + s(conjugate of k), killed by T_9;
     - "if": choose even level-9 coordinates for the z-free rows (verdict 1), then M18 Lemma 1, then average the
       level-10 problem, which is linear with equivariant data;
     - "only if": two stage-9 jets with the same levels <= 8 differ at level 9 by a kernel element.
   - The engine check `e9_theta.py` (rerun identical): x_P, x_u11 = v(y) at 5 of the 7 orbits of (3, 5, 7) mod 65521,
     two fibre points each, rank M = 28. It tests the 2-jet projection only. **CLAIM.**
   - Relation to earlier work: M40 Sec. 5 had the "only if" reading (heuristic); the "if" direction (the z-free rows
     never obstruct) is new.
3. **v in Pi carries a 2-dimensional quotient of the obstruction** (`result.md` Sec. 5).
   - Where rank M = 28, Theta_y : (z-type rows) -> k^2 is well defined, kills im A_free and sends [b] to v(y)
     (verdict 2). **accepted in outline.**
   - That Theta_y has rank 2 on the stage-9 rows is not shown (it needs the (dP, du11)-image of the odd tangent space
     of the stage-8 scheme to be all of k^2).
   - "The other 3 dimensions are ..." is heuristic, as the lane says.
4. **Second-generation columns** (`result.md` Sec. 4 table, rows G, SH, SB, K; F8 = (2h+s) G - s SH zero; NOTES H3,
   H4, item 8). G: 2688 s Re zeta^5 z; SH: 2688 (2h+s) Re zeta^5 z; SB: -336 g x^5 z; F8: 0 on all z-type rows; K:
   1680 h Im zeta^4 z^2 + ((-1344 q + alpha) Re zeta^5 - 2688 h(h+2s) x^5 + 13440 h(h+2s) x y^4) z; nothing above.
   **ACCEPTED (exact; three engines).**
   - Engines: e7 (exact over Q, 3-jet symbolic; rerun), e3 (M40's engine symbolic at two primes; rerun), my engine
     (3-jet and 4-jet symbolic).
   - H3 (z-free directions reach only c = 1) re-derived: the D^2 term vanishes because T on the stream and g types
     does not depend on (P, u11), and eps_n lies in K_n by covariance.
   - H4 (g-term 8 s f_xxy + 8 u11 f_xxx) re-derived: R0, R1, the dot equation, div_2 R0 = 0, T = -2 Delta_2 R0x.
   - Item 8 (stream term) read in outline; its result is in the exact checks for both stream directions
     (Re zeta^n, x^n), which span the even ker of d_y Delta_2.
5. **Third-generation column X0 and Omega** (`result.md` Sec. 4 row X0, Sec. 5).
   - The claims: [x^3 z^3] = 2240 h s, [x y^2 z^3] = -6720 h s, nothing at z^4 and z^5, [x^3yz^2] + [xy^3z^2] =
     26880 h s (h+2s), l5o(X0) = Omega with the intrinsic formula, and nothing on the z-type rows depends on the
     4-jet.
   - The lane's evidence: CLAIM (M40's engine symbolic at two primes) plus exact at 5 rational points (not 6;
     Errors 1). I reran e8 at seed 7 (6 points, the logged 5 identical) and at seed 1 (5 new points): all pass.
   - `review/ref_engine.py` proves all of these as identities over Q, with (h, g, s), the 3-jet and the 4-jet
     symbolic. Its four negative controls are rejected: the wrong ratio (2h+s) : -2s in F7, Omega + hs,
     2240 hs + qhs, and the level-8 element s(x^6 y^2), which is not in ker T_9.
   - **ACCEPTED (exact; two independent symbolic engines: M40's at two primes, the referee's over Q).** The
     constant 8/3 h s f_xxxy has no hand proof.
6. **Rank 7, cokernel 5 and the five functionals at EVERY invariant stage-9 jet with h g s != 0; the s = 0 case; the
   kernel of A** (`result.md` Sec. 0, 4, 5). **ACCEPTED (exact).** This is proved as an identity in the jet, not
   sampled:
   - A_9 maps onto the z-free rows (verdict 1), so rank A = 3 + rank of the free block on the z-type rows.
   - That block has rank <= 4 because the F8 column vanishes identically.
   - It has rank >= 4 by the block-triangular 4 x 4 minor on the rows [x^3 z^3], [x^3 y z^2], [x^5 z], [x y^4 z] and
     the columns X0, K, G, SB, which equals (2240 h s)(6720 h)(336 . 13440 g s). Its prime factors are <= 7, so the
     same holds mod every census prime.
   - Two points the lane left implicit, which I checked:
     - The five directions span the fibre at every such jet. The fibre is the set of invariant stage-9 jets with the
       same levels <= 6. Stages <= 10 are affine in levels >= 6 (degree count: three levels summing to 12 with one
       >= 6), so the fibre is an affine space. Its direction space consists of level-7 parts in ker T_8 whose z-type
       stage-9 rows vanish, plus ker T_9 at level 8. The first is a line, spanned by F7, because the stage-9 structure
       of verdict 7 has rank 3 there; also at s = 0, h g != 0, where it is g(Im zeta^7). So the fibre has dimension 5,
       spanned by G, SH, SB, K, X0. M40's five free coordinates move only levels 7-8 (e1, NOTES item 2), so they span
       the same space.
     - l1, ..., l4 and l5 = l5o - Omega/(2240 h s)[x^3 z^3] annihilate all five columns identically (my engine).
   - At s = 0, h g != 0:
     - X0 + q K has only z^1 entries (checked: at s = 0 X0's [x^3 y z^2] is -6720 h q, -q times K's);
     - the rank is 7 iff Omega_0 = -6720 h (2 [x^2]u_y + 3 [xy]u_x - 20 h q) != 0, else 6;
     - the five coordinate functionals of `result.md` Sec. 5 annihilate the system at every s = 0 jet, which makes
       Sec. 7 (a) exact;
     - the rank statement needs h g != 0 (K's pivot, SH's 2h, SB's g).
   - Where the rank changes: s = 0 (only on Omega_0 = 0), h = 0 (rank <= 3), g = 0. The plane 2h + s = 0 is not
     exceptional, since G's column survives there.
   - The kernel of A: ker T_10 on the even level 9 (4 directions) plus F8 with a level-9 stream compensation.
     **ACCEPTED.**
7. **Stages 9 and 11** (`result.md` Sec. 9 item 3; NOTES items 12-13).
   - The lane's claim (M40's engine, one prime): for L = 9, 10, 11 the leading terms are g(f) -> 8 s f_xxy z,
     s(psi) -> (-8(2h+s) psi_xyy - g d_x Delta_2 psi) z, kk(k) -> -8 h k_xxy z^2 + ..., X0 -> (8/3) h s f_xxxy z^3 +
     ..., the combination (2h+s) G - s SH vanishes, and nothing reaches z^4.
   - `review/ref_stages.py` proves these identities over Q at L = 9, 10, 11 (3-jet and 4-jet symbolic), together with
     the four stage-9 functionals of NOTES item 12. So rank 4 for h g s != 0 and the counts 5 (stage 9) and 12
     (stage 11; 16 z-type rows, and T_10 maps onto the 4 z-free rows) follow.
   - **ACCEPTED (exact) for the identities and the counts.** "The new functions of stage L are axis derivatives of
     essential conditions of earlier stages" is heuristic, as labelled.
8. **The five functions on V9 in M40's engine** (`result.md` Sec. 5, `e4_functions.py`). **CLAIM.**
   - At every orbit the F_i do not depend on the free or level-9 coordinates (they cannot: verdict 6), and
     "all F_i = 0" agrees with M40's rank test rank [A|b] = rank A.
   - Where: (3, 5, 7) mod 65521 (rerun), (2, -3, 5) mod 65519 (lane), and fresh (61513, 34525, 11447) mod 65497
     (4 orbits, rank A = 7 everywhere) for (i); (1, 6, 0) mod 65521 (rerun) and fresh (1, 7, 0) mod 65519 for s = 0.
     No F_i vanishes at any of these points.
9. **CORE10 identification** (`result.md` Sec. 6, `e5_core10_match.py`). **CLAIM.**
   - The 536 jets of the two engines agree through nr2 = q/2, ni2 = -r/2 (equal minimal polynomials of nr2 + 7 ni2,
     degree 536).
   - F1 = const core[8], F2 = const core[5]; F3 and F4 lie in span(core[5], core[6], core[8], core[9]).
   - F5 is not in span CORE10, but F5 + c Omega F3 is, for a constant c. This is another valid fifth functional,
     since l5 + c Omega/(2240 h s) l3 is still in the left kernel. The span of CORE10 and F1..F5 together has
     dimension 6.
   - Evidence: (3, 5, 7) mod 65521 (rerun identical), (2, -3, 5) mod 65519 (lane), and the fresh fibre mod 65497
     (F1 = -9724 core[8], F2 = 2619 core[5], the same pattern).
   - This also supports the identification ni2 = -r/2, which M40 had from one engine only.
   - The summary "core[17] = the fifth" overstates (Errors 2).
10. **M52 identification** (`result.md` Sec. 6, `e10_m52_match.py`). **CLAIM.**
    - On the 338 stage-9 points of chart AN at s0 = 0, M52's rows are not constant combinations of the five constant
      functionals (rank 10), and c15 lies in span{nr2^k F_j, |k| <= 1}.
    - nr2 N17 is a constant multiple of Omega_0, with N17 the non-unit a6v-coefficient of the dropped row c17.
    - Evidence: (1, 6) mod 65521 (rerun identical; chart file byte-identical) and fresh (1, 7) mod 65519. There
      `review/e10_fresh.py` takes N17 = (g0 + 4) s1v + 16 nr2 - 2 g0 - 94 (M52 `result.md` Sec. 2, h0 = 1, ratio)
      instead of e10's hard-coded g0 = 6 numbers.
    - Both fibres lie on h0 = 1, because the N17 formula used is the h0 = 1 one.
11. **The decision question stops** (`result.md` Sec. 7, `e6_census.py`).
    - The census: at random F_p-points with reduced fibres of degree 536, each of core[8], core[5], core[9], core[6],
      core[17] has a zero on V9 at some points (mod 43: 3, 3, 1, 2, 1 of 70; mod 47: 2, 1, 1, 1, 0 of 47), never all
      five. **CLAIM.**
    - Re-checked by another method: vdim std(I_9 + core[8]) = 1 at (24, 11, 20) mod 43, core[17] and core[5] = 1 at
      (38, 12, 7), and the control core[5] at (24, 11, 20) = 0.
    - So F1 and F2 (= core[8], core[5] up to constants) are not units on the cover. The statement for "each F_i" is
      too broad (Errors 3).
    - The conclusion, that (i) is still the emptiness of the common zeros of five functions on the 3-dimensional
      cover (the K63 wall), is a sound reading (heuristic). I agree that the structure gives no decision route.
12. **Readings.** **heuristic.**
    - "one essential z-free condition per stage 5..9, differentiated 5..1 times along the axis" (Sec. 5, 9);
    - "the count is forced by harmonicity" (Sec. 9 item 2; Errors 4);
    - the U3 candidate (Sec. 6: pivots as leading coefficients of harmonic terms);
    - "the compact form is along d_z, not d_x on the symmetry line" (Sec. 5, on I1);
    - the meaning of F8 (Sec. 4).
    - Not checked (descriptive): which M40 free coordinate corresponds to which direction (e1).

## Errors and overstatements

1. `result.md` Sec. 4 (evidence for X0) and `NOTES.md` item 7: "exact at 6 random rational points". The committed
   `runs/e8_indep3.txt` has 5 points. It is reproduced by `e8_indep3.py 6 7` (points 0-4 identical); the seed (7) is
   not recorded in the file or in NOTES. Correct: 5 points, seed 7. Superseded by verdict 5 (exact identities).
2. `result.md` Sec. 0 ("core[17] = the fifth", "the same five functions appear") and Sec. 9 item 4 ("CORE10's five
   functions are these axis derivatives"). span CORE10 is not span(F1..F5): together they have rank 6. CORE10 holds
   F5 + c Omega F3, another fifth functional. Correct: "span CORE10 = span(F1, ..., F4) + one version of the fifth
   functional", as Sec. 6 says. The k-span of the stage-10 functions on V9 depends on the generating set; the
   invariant object is the 5-dimensional obstruction space at each jet.
3. `result.md` Sec. 7: "So the norm of each F_i over the fibre is not a parameter monomial". Only core[8] (= F1) and
   core[5] (= F2) are, up to constants, functionals of the list; core[9], core[6], core[17] are other combinations.
   Correct: "no CORE10 function among core[8], core[5], core[9], core[6], core[17] is a unit on V9; in particular F1,
   F2 are not (mod 43, 47)".
4. `result.md` Sec. 9 item 2 is labelled "(exact)". The identities behind it are exact (verdicts 4-6); "the count is
   forced by harmonicity" and "at most one dimension is absorbed per generation" are explanations (heuristic).
5. `result.md` Sec. 5: "v in Pi carries the 2-dimensional quotient (dP, du11) of the obstruction class" says more
   than is shown. The factorisation through the cokernel is shown; that the quotient is 2-dimensional is not
   (verdict 3).
6. Evidence words that are now too weak (not errors): `result.md` Sec. 4 "'= 4' has the evidence level of the X0
   pivot (CLAIM ...)" and Sec. 9 item 3 "(CLAIM ... one prime)". Both are exact after verdicts 5 and 7.
7. Minor: the committed `runs/e9_theta_3_5_7_p65521.txt` contains an `[sw]` reminder line; `e10_m52_match.py`
   hard-codes N17 for (1, 6) only.

## Graph changes

New facts (all in group Q2, placed after ae63ff29 in `layout.toml`):
- **d23b8cb5 "Invariant stage 10 is the re-centring condition (M63)"** (lemma, proved): verdicts 1-2 (proved,
  ACCEPTED); the e9 check as a CLAIM entry with `covers`.
- **584ee5f0 "Fibre directions are triangular in the z-exponent, stages 9-11 (M63)"** (lemma, proved): verdicts 4, 5,
  7 (exact, ACCEPTED); depends on python-flint; checked by M40's engine (e3).
- **f306189d "Stage-10 obstruction at invariant crossing jets: five functionals (M63)"** (lemma, proved): verdict 6
  (exact, ACCEPTED), depends on d23b8cb5 and 584ee5f0. Verdict 8 is a CLAIM entry with `covers`.
- **c6e4bc52 "CORE10's and M52's stage-10 rows as jet functionals (M63)"** (side result, open): verdicts 9-10 (CLAIM),
  depends on CORE10, M52's split core, M40's engine.

Changed facts:
- **388e24d8 "M40's engine"**: a CLAIM entry (verdict 9): its invariant stage-9 points equal CORE10's through
  nr2 = q/2, ni2 = -r/2 at three fibres and primes, and M52's chart AN's through nr2 at two.
- **ae63ff29 "Re-centring mechanism (M40 Theorem 2)"**: a body line pointing to d23b8cb5 (the full re-centring vector
  is equivalent to stage 10 at invariant jets).
- **73f54d5f "(AX)(i)"**: a note pointing to f306189d (stage 10 is five explicit functions on the cover; no decision
  route).
- **f55883cb "(AX)(ii-a) first target"**: a note on the five constant functionals at s0 = 0 and on N17.

No status of an existing fact changes. `swarm/sw facts check`: passes (see the end of this review).

## Knowledge changes

- **K28** (`methods.md`) rewritten: Lesson and Scope now say that at invariant crossing jets the full re-centring
  vector is equivalent to stage 10. The nine z-type conditions are M(y) xi(y); the three z-free ones are always
  solvable. v in Pi uses only the second-jet part, which is why it can fail where stage 10 holds. Index line updated.
- **K45** (`methods.md`) Scope: the five free coordinates are, at every jet with h g s != 0 or s = 0, h g != 0, the
  four level-8 directions of ker T_9 and one level-7 direction (exact, 584ee5f0).
- **K71** (new, `mathematics.md`, stellarator-symmetric reduction): "The invariant stage-10 obstruction is explicit,
  but naming it does not decide (AX)(i)". It records that M63's structure gives meaning, a small necessary subsystem
  for (ii-a) and predicted counts, not a decision route, and points to the 2-second exact engine for column questions.
  Index line added; "next free" is now K72.
- **attempts.md**: an M63 line under (AX)(i) and one under the (ii-a) first target; in "Not tried / Leads" U1 is
  marked as explained.
- **review_log.md**: section "Review of M63 (21 Nov)".

## Ideas and unexplained observations (added to `rounds/R9/IDEAS.md`; I7's state in `rounds/R10/IDEAS.md`)

- U1: **explained** by M63 (count and functionals; verdicts 1-7). Still not explained: which of CORE10's 14 rows are
  redundant, and the affine factors Lq, Lq' of the exact identities (export level).
- R10 I7: tested by M63 (count explained; no structural route to (i)).
- U3: the candidate added as observation and state. On the jet side the pivots are 2688 s, -336 g, 1680 h, 2240 h s,
  leading coefficients of harmonic leading terms, and at s = 0 they become h q and Omega_0, with nr2 N17 = const
  Omega_0. The test is I19.
- I1, I2, I5: states updated (M63's bearing on each).
- New ideas:
  - I15: axis-derivative tower (M63 I-a);
  - I16: the predicted count at general (non-invariant) jets, 14 at stage 10, with the 2-second engine as the tool
    (M63 I-b);
  - I17: (ii-a) necessary subsystem V9 plus five constant functionals, F4 cost on M52's lines (M63 I-c);
  - I18: the bigrading as Kummer weights (M63 I-d);
  - I19: U3 test against CORE10's 18 pivots (M63 I-e).
- New ledger entries:
  - U7: the factors 2(h+2s), 12(h+2s), the constant 8/3 and the meaning of F8 (2h + s = 0 is a degree-drop plane);
  - U8: about a third of random F_43-points have a degenerate stage-9 fibre, more than the four drop planes give.

## Open ends

- No cluster request.
- Smallest next steps:
  - I16 (general jets; `review/ref_engine.py` extends by dropping the parity restriction);
  - I19 (U3 against CORE10's pivots);
  - I17 (one M52 line);
  - a hand proof of the third-generation pivot (8/3) h s;
  - Theta_y onto k^2 (verdict 3).
- For the orchestrator: the referee files are in `swarm/M63/review/` (scripts and `.txt` logs, cited as evidence by
  the new facts), as M62's referee did. The chart files `an_1_6.ms`, `an_1_7.ms` and the JSONs in `work/` are rebuilt
  by `review/rerun.sh` and are not in git. The M52 core JSON it reads has the hash recorded in `swarm/M52/NOTES.md`.

`swarm/sw facts check` after all changes: "130 facts (1 goal, 17 implication, 57 finite statement, 7 lemma, 14 side
result, 10 open question, 24 tool); 0 errors, 0 warnings".
