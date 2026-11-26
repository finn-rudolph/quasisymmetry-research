Last updated 2026-11-26 09:08 by the referee of M95's prior-art check (Claude Opus 5.5)

# M95 short referee: the prior-art check of I27 (closure at singular crossing fibres), no lane

**What I read:** `PRIOR_ART.md` (all), `MISSION.md` (skimmed: the brief the user did not launch), `prior/` (all
scripts, `runs.txt`, `c0_scan_p53.txt`); `swarm/M25/pjet.py` (the engine: `chi`, `fields`, the solver), `slice.py`
(`setup`, (E0)); facts d3987f71, e6dbe69f, 841e645a, e3024e53, 0daabb1d; `swarm/X40/REVIEW.md` (verdicts 1-2, 9, 11,
13, Errors 3); `swarm/M64/result.md` Sec. 0 and 4 (the syzygy in M31's frame: B(0) = e_y, W(0) = 2 g0);
`swarm/M68/PRIOR_ART.md` T1-T3; `swarm/M70/REVIEW.md` verdict 5 and its h = 0 scripts; K71, K72;
`knowledge/attempts.md` ((AX)(i)); `rounds/R11/IDEAS.md` I27, U2.

**How I ran things:** cores 12-15, every run through `swarm/sw run M95` (3 GB), msolve 0.11.0. Log with commands,
times and outputs: `review/ref_runs.txt`; my script: `review/ref_check.py` (A-D, L below; 79 s).
- `prior/run_all.sh` rerun (2 min): identical to `prior/runs.txt` up to times and peaks.
- A second Jacobian code (one dual variable per column, no truncated arithmetic) at every jet of the table, with the
  free tops at 0 and at random values; the rank of Lemma K's 37 generators alone (r37).
- The syzygy of d3987f71 checked on M25's own series at six random jets with a0 != 0 (A).
- Regular jets (a0 != 0): fibre dimension and ranks (C). The stratum nr2 = 0 xor ni2 = 0 on s0 = 0 (D).
- Second engine for the C0 hits: M40's model on h = 0 through M70's chart (`h0_census.py`).

## Verdicts

1. **Lemma K** (Sec. 3). Statement: q a stage-9 crossing jet (k0 = 1, g0 != 0) of M25's line system, Sigma the
   stage-9 family in the 47 coordinates (parameters moving), C = Sigma cap {a0 = 0}. If dim_q C <= 9, q lies in the
   closure of the jets with a0 != 0; frozen analogue with dim <= 6; real addendum. **ACCEPTED (proved; relative to
   M25's line system and M64's syzygy).** Line by line:
   - *Key step (37 local generators).* d3987f71 is a field identity for every harmonic chi,
     A'.grad(T/W^2) = B.grad(D/W^2). Its degree-(N-1) part contains the degree-N coefficients only as
     W0^-2 (A'0.grad T_N - B0.grad D_N). Every other term is a coefficient of T or D of lower degree times a
     polynomial in the jet coordinates and 1/W0. So, wherever W0 and |B0| are units, the B0-derivative of D_N lies in
     the ideal of T_(<=N) and D_(<N). By induction on N <= 5, all 56 raw rows lie in the ideal of the 28 T rows and
     the 9 coefficients of D on the plane orthogonal to B0.
   - *The units.* In M25's engine B0 = grad Re w and W0 = 2 k0 g0 = 2 g0 at every jet, whatever a0, h0, s0 (`chi`:
     c_1(0) = 1; checked at six random jets, `ref_runs.txt` Sec. 2 A). So g0 != 0 is the only condition: the
     generation holds over the polynomial ring in the 47 coordinates with g0 inverted, hence in the local ring at q.
   - *The identity off the crossing, checked.* At the six random jets (all 47 coordinates random, a0 != 0, mod 65521)
     the identity holds on M25's series through degree 4: L' = -R'/2 on all 19 coefficients, none zero.
   - *Consistency.* r37 equals the rank of all 56 rows at every jet tested (verdict 3).
   - *Krull.* Every minimal prime of a 37-generated ideal in the 47-dimensional regular local ring has height <= 37,
     so every component through q has dimension >= 10 (frozen, A^44: >= 7). If dim_q C <= 9, no component lies in
     a0 = 0, and a0 != 0 is dense in each component through q. Over C, a dense Zariski-open subset of an irreducible
     variety is dense in the classical topology. Correct.
   - *Real addendum.* Correct once the lemma's hypothesis is added; the check's wording leaves it out (Errors 3). With
     dim_q C <= 9 and rank 37 at a real q, the 37 real generators have independent differentials. So Sigma(R) is a
     real-analytic 10-manifold near q. a0 cannot vanish on it identically: it would then vanish on the smooth complex
     germ, and C would have dimension 10. With r_par = 37 as well, a0 is a submersion, and there are real-analytic
     arcs in a0.
   - *Against K72's warning* (a^2 = 0: one generator, one coordinate, special fibre a point): the hypothesis there
     would be dim <= -1. It fails, as it must.
   - *What is new against e6dbe69f.* The parameters move. The hypothesis is a dimension, not smoothness or
     reducedness. The conclusion is closure only, without a0-analytic continuation.
2. **The dimension count and the scope** (Sec. 3, Scope). dim_q C <= dim_q(fibre) + 3, and the frozen crossing fibre
   is A_low x A^6 (constant pivots, X40 verdict 2). So a jet isolated in its low fibre has dim_q C <= 9. **ACCEPTED**
   (standard inequality; I checked the bookkeeping: C lives in A^46, and the fibre over (h0, g0, a1) is the frozen
   fibre, a1 affine in s0 at a0 = 0 by (E0)). Scope as it stands:
   - every crossing jet isolated in its frozen fibre up to the six tops: the generic fibres, every point of B and D
     where the fibre has been computed zero-dimensional, and the (ii-a) jets at the tested (h0, g0);
   - the C0 jets, by the measured r_par = 37 (CLAIM, three jets mod 53);
   - not L.
   "All of B and D ... by upper semicontinuity" is not shown (Errors 1).
3. **The rank table** (Sec. 2). **CLAIM** (exact mod p, one prime per point, M25's engine; Jacobians by two codes).
   - *Reproduced.* `run_all.sh` gives identical lines.
   - *Second Jacobian code* (`ref_check.py` B, L): all 13 jets of the table agree on (r_fib, r_fa, r_par, r_tot),
     with the free tops at 0 and at random values. So does the L jet (33, 33, 34, 34). r37 = r_tot everywhere.
   - *Regular jets (C).* At (3, 5, 7), a0 = 11 and 4321, the regular fibre has dimension exactly 6: two random
     coordinate values give 1131-1900 reduced points, three give UNIT, and four coordinates are free. That is the
     Krull minimum. The rank is 37 at two regular jets, so the count holds off the crossing.
   - *Counts in second engines.* The C0 hits (0, 46, 1), (0, 49, 1), (0, 25, 2) mod 53 have exactly one jet each in
     M40's model on h = 0, as in M25's engine; the controls (0, 46, 2), (0, 5, 6), (0, 5, 7) have none in either
     (`ref_runs.txt` Sec. 3, new). Non-reducedness at the B points: M68 (CORE10). The 338 and 332 on s0 = 0: M52,
     M61's referee. E_T's point reduced: M68 T3.
   - *Missing for more.* A second prime per point; ranks in a second exporter (qexp with the parameters symbolic, or
     M40's model).
4. **Readings at B and on s0 = 0** (Sec. 2).
   - *B is a fold:* the frozen family is smooth of dimension 7 with a0 critical; the total family is smooth of
     dimension 10 with a0 a submersion; the crossing slice is smooth of dimension 9 with projection rank 2.
     **ACCEPTED as deductions from the ranks** (each column set's Krull bound matches 'columns - 37'); **CLAIM as
     statements** (two points mod p). "Frozen arcs like a0 = c x^2": correct for a double point.
   - *(ii-a) jets:* the crossing slice is étale over (h0, g0, s0), and one sheet continues across s0 = 0.
     **CLAIM.** The check says "at 4 jets". In fact it holds at all 338 jets over (3, 5) mod 65521: the fibre is
     reduced (338 distinct of degree 338), and given the product structure that means r_fib = 37 at each jet, hence
     r_par = 37 (the rank is at most 37).
   - *s0 = 0 at (3, 5), new (D):* no crossing jet has exactly one of nr2, ni2 zero (both guarded systems are UNIT).
     The fibre is the 338 (ii-a) jets and L, nothing else. **CLAIM** (one point, one prime).
   - *L:* excess (frozen dimension 10, total 12 assuming L exists over all (h0, g0) on s0 = 0), ranks 33/33/34/34
     reproduced. Lemma K is silent there. L is irrelevant to (AX): its jets satisfy nr2 = ni2 = 0, and closure can
     only remove jets. **Correct.** "A smooth 13-dimensional family with L as its a0 = 0 slice" is **heuristic** (the
     check says so).
5. **h0 = 0** (Sec. 2).
   - *No crossing jet at generic (0, g0, s0):* UNIT at four points, two primes. So the closure of X meets h0 = 0
     only over C0. **CLAIM.**
   - *C0:* eight hits on eight lines mod 53. **CLAIM**; three hits confirmed in M40's model (verdict 3).
   - *At the three C0 jets:* the frozen family is smooth of dimension 7 and equals the crossing fibre (44 - 37 =
     43 - 36, with a reduced low point and seven free tops). So they are not limits of frozen regular jets, but they
     are limits in the total family (r_par = r_tot = 37). **CLAIM** (three jets mod 53); the deduction is exact.
   - *One more free top at h = 0:* M40's model has it too (six free against five off h = 0, fact 841e645a; M25's
     engine: seven against six).
   - *Blow-up picture, 1/h0 growth, link to U28:* **heuristic** (labelled so).
   - "Frozen and total closure differ on h0 = 0": **accepted (CLAIM at three jets)**. "... and at folds":
     **rejected** (Errors 2).
6. **Stage >= 10** (Sec. 4).
   - *Lemma K is silent there:* the crossing locus has dimension >= 6, the total components >= 5. **Correct.** I
     recounted 52 generators (40 T + 12 D) in 57 coordinates.
   - *"Regular family about 5-dimensional":* **heuristic.**
   - *"Vacuous for (AX) until a point of Z":* **accepted in outline.** Closure only removes jets, so it matters only
     where every computed stage admits a non-symmetric jet. Consistent with M70's census: at the three C0 jets
     M40's stage-10 test gives v not in Pi.
7. **U2 and contact** (Sec. 5). At E_T's point mod 53 the fibre is reduced in two engines and the ranks are 37, so
   closure does not exclude that jet and stage 10 does. **Accepted in outline as a reading** (CLAIM at that point).
   "The repair is contact" restates M64 (stage 10 is the X-derivative of the level-5 rows). The section is
   **heuristic** as labelled. It does not explain why stage 10 is empty, and says so.
8. **"Versatility"** (Sec. 3, last bullet). **Not accepted** (Errors 5).
9. **Recommendation and process.** "Do not launch I27 as posed" is right, and the user decided so. The test fits the
   brief, the unfinished `c0_search.py` is reported as unfinished, and every number in the table traces to a log
   line. **Correct.**

**What is new**:
- Lemma K;
- frozen and total closure separate at C0;
- the escape of the whole cover at h0 -> 0 (M70 had only the h = 0 side);
- the (ii-a) jets as étale limits of sheets (jet side of K88);
- from this review: the s0 = 0 fibre at (3, 5) is the 338 jets and L; the C0 hits in a second engine.

**Not new:** the degrees at B and on s0 = 0 (M68, M52, M61), C0 as a curve (M70), e6dbe69f.

## Errors and overstatements

1. `PRIOR_ART.md` "Answer in brief" ("all of B and the escape cone D are covered over C") and Sec. 3 Scope ("all of B
   and of the escape cone D with h0 g0 s0 != 0 (finite vdim, by upper semicontinuity of fibre dimension)").
   Semicontinuity makes the positive-dimensional locus closed; it does not make it empty on B or D. Correct: Lemma K
   covers every crossing jet isolated in its frozen fibre up to the tops. That includes every point of B and D at
   which the fibre was computed zero-dimensional (all census points so far), not B and D as wholes.
2. Sec. 3 "What it adds" ("frozen closure differs from total closure (folds; h0 = 0)"), and the companion-fact title
   proposed in Sec. 8. At a fold the frozen crossing fibre has dimension 6, so the frozen form of Lemma K applies and
   the jet is a frozen limit too (continuations in a0^(1/2), one sign of a0 over R). Correct: frozen and total
   closure differ on h0 = 0 (the C0 jets); at folds they agree, and only smoothness over the a0-line differs (frozen
   r_fib = 36, total r_par = 37).
3. Sec. 3, "Over R": "if r_tot = 37 at a real q, ... a0 is not identically zero on it". This needs Lemma K's
   hypothesis dim_q C <= 9 (or r_par = 37). With r_tot = 37 alone, Sigma could lie in a0 = 0 near q (then r_par =
   36). "At every non-symmetric jet tested both hold" refers to F_p-points, not real ones.
4. Sec. 2, "the syzygy, which holds over Q[h0, g0, s0, 1/g0] at every line point with B0, W0 != 0". d3987f71's ring
   is that of qexp's crossing exports. Off the crossing, the relation's coefficients are polynomials in the 47
   coordinates and 1/W0, and in M25's coordinates W0 = 2 g0 and B0 = grad Re w (verdict 1). Wording only: the
   conclusion stands.
5. Sec. 3, "Versatility": "the same count works ... (the (AX0), (AX_p) and general (AXG) line systems)". At (AX0) W
   vanishes at the crossing, so the syzygy's coefficients (powers of 1/W) are not regular at q and the key step
   fails. For (AX_p) (other equations) and (AXG) (no symmetry: other counts) nothing is checked. At most a heuristic
   for (AXG).
6. Sec. 2, "(CLAIM at 4 jets)" for the 338 limits understates (verdict 4), and Sec. 3's "(hand argument,
   unrefereed)" is now refereed. Minor.

## Graph changes

`swarm/sw facts check`: 0 errors, 1 warning (the warning predates this review: 0e3b3ff8 assumes the refuted accd84a5).
- New side result [[36dd3176|Stage-9 closure is automatic where the crossing locus has its expected dimension (M95
  Lemma K)]] (group Q2 invariant jets, tags AX, vacuum).
  - Status: proved; evidence proved | ACCEPTED (verdict 1), stage 9.
  - depends_on d3987f71, 0daabb1d; checked_by e3024e53.
  - Notes: the measured hypothesis (CLAIM, verdicts 3-5), frozen against total closure with Errors 2's correction,
    silence at stage >= 10 (verdict 6).
  - It is the companion of e6dbe69f, not a restatement: e6dbe69f needs a smooth fibre and gives a0-analytic frozen
    continuations, so it is not superseded.
- [[e6dbe69f|Bounded stage-9 continuation at smooth crossing fibres (X40)]]: first note rewritten. Its "not checked
  at s0 = 0, h0 = 0 or nonreduced fibres" now points to 36dd3176.
- `layout.toml`: 36dd3176 placed after e6dbe69f.

## Knowledge changes

- K72 (`methods.md`, index line) rewritten: Lesson, Scope, Evidence, and a new "Reopen if".
  - Lesson: with a uniform generator bound, the expected dimension of the special locus suffices; take the total
    family, not a frozen slice.
  - Scope: stage 9, g0 != 0; quasi-finite and C0 jets; silent at L, at stage >= 10 and at g0 = 0 / (AX0).
- K71 (`mathematics.md`): Scope's "Not examined ... closure at singular fibres (I27)" and its "Reopen if" item
  rewritten to stage 9 done (K72), stage >= 10 open. The index line is unchanged (it does not mention I27).
- `attempts.md`, (AX)(i): an M95 line, after M87's.
- `review_log.md`: section "Short referee of M95's prior-art check (26 Nov)".

## Ideas and unexplained observations

- I27 (`rounds/R11/IDEAS.md`): rewritten to its verdict, partly. Answered at stage 9 (no closure condition where
  the crossing locus has its expected dimension); stage >= 10 is silent and vacuous for (AX) until a point of Z. Not
  to be carried over. The "reopen if" and the pointers are in the entry.
- U2: one line added. Closure does not explain it: stage 10 repairs stage 9 by contact, not closure (M95, verdict 7).
- Not entered as ideas (leads, recorded here): the 1/h0 growth of (k5, h5) near C0 as a source of U28's 1/|h| (for
  M94, which runs); (i) on h0 = 0 as a question on the closure of X over C0 (for M88's T2 and I39). Both heuristic.

## Open ends

- No cluster request. Smallest next steps, none needed for (AX):
  - the ranks at a second prime, or in qexp with (h0, g0, s0) symbolic, at one B point and one C0 point (minutes);
  - whether L is the a0 = 0 slice of a 13-dimensional family (a few arcs through an L jet in M25's engine).
- `ref_check.py` B reads `prior/work/*.json`, which `prior/run_all.sh` writes. `prior/work/` is not git-ignored; I
  removed the copy my rerun made.
