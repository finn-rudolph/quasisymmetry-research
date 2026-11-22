Last updated 2026-11-22 00:15 by the referee of X40 (Claude Opus 5.5)

# X40 review (round 9): the stage-9 / stage-10 obstruction off the crossing (I20, U11, U10, U9), and the stage question for Theorem 1

**What I read:** `MISSION.md`, `PRIOR_ART.md` and `prior/` (scripts and logs), `result.md` (Sec. 1-8), `NOTES.md`,
`closure_audit.md`, `closure_review.md`, `moving_analysis.md`, `actual_arc.md`, `line_affinity_audit.md`,
`fuchsian_analysis.md`; the scripts `full_jet_arc.py`, `cover_check.py`, `special_shapes.py`, `arc_image.py` (in
full), the others in the parts the claims rest on; the logs in `runs/`. Sources: `swarm/M27/theorem.md` (Sec. 1-3,
Lemma F, Theorem A, Remarks 1-3), `swarm/ORCH/referee_round3.md` (M27, M25), `swarm/M25/theorem.md` (Lemma 1, Prop. 2),
`swarm/M25/pjet.py` (`linear_solve`, `solve_stage`, `solve_core_linear`), `swarm/M25/slice.py`; `swarm/X39/REVIEW.md`
verdicts 8-15; `swarm/X38/REVIEW.md` (verdict 11, Open ends); `swarm/M60/MISSION.md` (the reading under test);
`swarm/M65/MISSION.md` (read only); `rounds/R8/RESULTS.md` Sec. 0-1; facts 80cae07b, 1ca0e753, 73f54d5f, 97c10cc1,
fc3ae9bc, cefabb8d, dc3f3ff7, f55883cb, d3987f71, eaaacfba, 7a77245e, 1da07e86, 6493f896; K6, K27, K28, K33, K45,
K57, K63, K71; `knowledge/attempts.md` (AX)(i); `rounds/R9/IDEAS.md` I20, U9-U13.

**How I ran things:** a scratch copy made by `git archive HEAD` (plus M25's git-ignored `runs/stage6_real.pkl`),
cores 4-7, `ulimit -v` 3 GB (msolve under an RSS watchdog instead: it crashes under `ulimit -v`, K31). Every lane
script of result.md Sec. 8 and the prior export reproduce: logs identical up to time stamps, JSON outputs equal; times
and outputs in `review/ref_runs.txt` (total about 6 min). Second solver for the reducedness claims: msolve 0.11
(`review/msolve_watchdog.sh`, `review/special_to_ms.py`, `review/msolve_squarefree.py`).

## Verdicts

1. **Bounded full-jet closure at smooth crossing fibres** (`closure_audit.md` Sec. 2-3; `closure_review.md`). At an
   axis-type point (k0 = 1, fixed (h0, g0, s0), g0 != 0, a1 eliminated by (E0)), the ideal of the invariant stage-9
   conditions in the 43 fibre coordinates (25 line, 18 harmonic; counted in M25's engine, `review/ref_runs.txt`) and
   a0 has at most 37 local generators near a0 = 0; so if the a0 = 0 fibre is smooth of dimension 6 at q, the family is
   smooth over the a0-line at q, with formal (analytic over R or C) a0-series through q, all coordinates bounded, six
   free parameters. **ACCEPTED (proved; relative to M25's line system and M64's syzygy).** Re-derived: the stage-9
   conditions are the Taylor coefficients of T and D of total degree <= 5 with odd transverse degree (28 + 28 raw
   rows). The identity A'.grad(T/W^2) = B.grad(D/W^2) (fact d3987f71, valid for every harmonic chi, so at every line
   point with B0, W0 != 0, not only at a = 0) gives, at degree N - 1 <= 4, b d_zeta(D_N)/W0^2 = (combination of T_{<=N}
   and D_{<N} coefficients), so every D coefficient containing the B0-direction zeta lies in the ideal of the T rows and
   lower D rows; 28 T rows and 9 zeta-free D rows generate. The harmonic elimination (M25 Prop. 2 (i): pivot
   -(n+4)...(n+1) V00, V00 = -2gk(a+i)) is not even needed for the count. With 37 generators, a 6-dimensional smooth
   fibre forces Jacobian rank 37 = 43 - 6, and the implicit function theorem gives smoothness over a0; the count is what
   excludes a0-torsion (`closure_audit.md` Sec. 1 gives the right counterexample a^2 = 0). Directly confirmed at the
   rational sheet: the 56 raw rows have rank 37 at a0 = 0 in the 43 fibre columns and with the a0 column
   (`full_jet_arc.py`, rerun). The closure is that of a frozen (h, g, s) slice of pointwise jets, not of re-centred
   solutions (the lane says so, verdict 11). New (verdict 15).
2. **The hypothesis at five fibres** (`closure_audit.md` Sec. 4; `cover_check.py`, `special_shapes.py`). M25's
   crossing engine eliminates only with constant pivots by substitution (`pjet.py` `linear_solve`,
   `solve_core_linear`; `dedupe` only rescales), so the a0 = 0 fibre is A_low[g5, k6, h6, g6, k7, h7] scheme-
   theoretically, and a reduced finite A_low gives the hypothesis at every sheet and every top value. Mod 65521:
   (3,5,7) 536, (3,5,3) [h = s] 535, (4,3,-5) [5h + 4s = 0] 536, (3,-16,7) [v = 0] 536, (3,5,-6) [2h + s = 0] 534
   sheets, each reduced. **CLAIM (exact mod 65521, one exporter; reproduced; reducedness confirmed by a second solver).**
   msolve's ideal degree equals the degree of a squarefree eliminating polynomial in all five cases; factor degrees at
   (3,5,7) 1, 4, 10, 13, 81, 197, 230 as Singular and M63's census (`review/ref_runs.txt` item 2). The degrees 535 on
   h = s and 534 on 2h + s = 0 are M31's (qexp, another exporter; `swarm/M31/NOTES.md` 09:18): not new. Consequence:
   every finite crossing sheet at these five fibres is a bounded limit of stage-9 jets with a0 != 0 (CLAIM, one prime).
   Nothing at h0 = 0, s0 = 0 or nonreduced fibres (the lane says so).
3. **Explicit arcs** (`full_jet_arc.py 7`; `work/full_jet_arcs.json`). Two arcs through the rational sheet with top
   coordinates 0 and (2,3,5,7,11,13): all 56 raw stage-9 residuals vanish through a0^7, also in the untruncated
   engine. **CLAIM (exact mod 65521, one engine; reproduced, 24 s).** The untruncated evaluation checks the truncation,
   not the exporter; `arc_witness.py` checks the low 4-jet against X39's Cartesian witness equations mod a^8 (a partial
   second check).
4. **Bounded-input lemma and Smith criterion** (`moving_analysis.md` Sec. 1-2). I_bounded = P(0)(K_O / a K_O) is
   contained in I_cross intersected with I_limit (the kernel lattice is saturated); bounded solutions of
   B t + d = 0 are given by divisibility of (U d)_i by a^nu_i; the model B = (a, 0), P = diag(1, a) separates the three
   images. **ACCEPTED (proved; elementary).** New: X39's U11 compares the crossing image with the OUTPUT-saturated
   limit, which can need unbounded inputs.
5. **Bounded against saturated image on X39's family** (`bounded_image.py 2 3 5 10`). Bounded image 5, crossing 7,
   saturated limit 7, intersection 6; Smith valuations of P on the kernel lattice 0,0,0,0,0,1,2 (cokernel O^5 + O/(a)
   + O/(a^2)). **CLAIM (exact over Q(a), one family, X39's engine; reproduced, 105 s).**
6. **U11 on an actual stage-9 arc** (`arc_witness.py`, `arc_image.py 0`; `actual_arc.md`). On the zero-top arc of
   verdict 3, levels 7-9: lower kernel 12 at a = 0, 10 generic (Schur pivots of orders 1, 3); bounded image 5, crossing
   image 7, saturated limit 7, union 8; the limit equals the zero-strain coordinate image (three z-free, three z-linear
   rows and z^2 (x^3 y - x y^3); I checked the definition in the script) although s = 7; output Smith orders 1, 2.
   **CLAIM (exact mod 65521, one sheet, one arc, X39's image engine; reproduced, 5 s).** The precision argument (lower
   bound 10 on the kernel from the M18 first-transfer formulas, upper bound from the measured pivots, so the a^7 data
   fix the limit) is **accepted in outline** (it rests on X39 `moving_audit.md` 9f / M18 Lemma 2, accepted in outline
   in X39 verdict 12). New: the image jump is not an artefact of arbitrary 4-jets; it survives on an actual stage-9 arc.
7. **Actual affine source on the line-coordinate cut** (`line_affine_export.py`, `line_affine_reduce.py`;
   `actual_arc.md` second half; `line_affinity_audit.md`). Ranks at the crossing: lower 32, pooled 42, affine 43;
   generic kernel 14 (pivots 1, 3); images 8 / 10 / 10, union 11; with the source 11 / 11 / 12; saturated source
   nonzero at a^0. **CLAIM (exact mod 65521, one engine; reproduced).** The degree bound that makes the system affine on
   directions with delta chi = O(|x|^8) (7r - 6 >= 8 for T, 7r - 7 >= 7 for D, against residual degree 6) is
   **ACCEPTED (proved; I recomputed the factor counts 9 / 15 and 11 / 18)**. At the crossing the 16 kernel directions
   (six stage-9 tops of chi-degree >= 8, ten fresh) are all high, so "this stage-9 jet has no stage-10 extension in its
   low fibre" is exact relative to the export; it agrees with the known `[1]` at (3,5,7) (M25), so it is not new. The
   identification of the raw-line limit with the full formal image is conditional on the stage-10 four-top assertion
   (the lane flags it). "F5 is not identified as a single residue" is correct and is the honest negative answer to the
   brief's prediction.
8. **All-stage nonresonance of the level-1/3 block** (`fuchsian_analysis.md` Sec. 7). Projecting X39's columns A_m,
   B_m, C_m, D_m (fact eaaacfba) on the rows x^(m+2) z, x^m y^2 z, x^m y z^2, x^m z^3 gives a block-triangular matrix
   with determinant C(m+2,2)(m+1) = (m+2)(m+1)^2/2. **ACCEPTED (exact; I re-derived the 16 entries from the CF formula
   and the determinant).** With the raw scales (h, g, s and integer falling factorials) h = s, 5h + 4s = 0,
   g - 4h + 4s = 0, 2h + s = 0 are no resonances of this block while h g s != 0. New, small: the all-stage form of M64's
   four unit level-1/3 pivots. It says nothing about the full nonlinear vector field (the lane says so).
9. **L13 count and tail** (`fuchsian_analysis.md` Sec. 7, `l13_numeric_tail.py`). Coordinates 4L - 11 minus level-1/3
   rows 4L - 22 = 11 (5 persistent low, 6 transient top): **accepted in outline** (consistent with the 25 - 14 count at
   stage 9). No compatibility row through stage 12 at one data point: **CLAIM (exact mod 65521; reproduced).** Unique
   formal completion and convergence: not proved (the lane says so).
10. **The special planes** (result.md Sec. 5, `moving_analysis.md` Sec. 4). h = s: a1 = g/2 != 0 (by (E0)), not the
    tangency locus; v = g - 4h + 4s = 2 a1 is the tangency locus; on a == 0, g = 4k(h - s), so that branch avoids
    h = s; the finite sheets at the five sampled fibres keep bounded continuation (verdict 2); M46's h = s escape is a
    degeneration at infinity, not in a0. **Correct.** New: only "the sampled finite sheets of the special planes stay in
    the bounded closure" (CLAIM). Not new: a1 = g/2, the Hessian reading of h = s (X39 verdict 14), the 5h + 4s defect
    (X39 verdicts 1, 3). U9, U10 stay unexplained.
11. **Finite against analytic (AX)(i): the scope table** (result.md Sec. 6; `fuchsian_analysis.md` Sec. 1-3).
    - finite (i) => analytic (i); converse needs an extension theorem: **ACCEPTED** (= X39 verdict 10).
    - analytic (i) replaces finite (i) in Theorem A only together with (ii-a), (ii-b) (or their analytic versions):
      **ACCEPTED** (verdict 13).
    - a closure exclusion on the TOTAL full-jet family (parameters varying) at any stage implies analytic nonexistence
      when a is not identically zero, for any finite vanishing order of a (the re-centred jets at X != 0 lie on the
      regular locus and tend to j_L(0)); a frozen-(h, g, s) exclusion does not; closure membership does not give a
      contact solution: **ACCEPTED (proved; elementary).** New in this form.
    - grad psi = u x B gives psi' = a on the line (e_perp x e_par = -e_x); a strict-extremum axis excludes a == 0 and
      forces odd finite order of a; a definite transverse Hessian forces a'(0) != 0, i.e. v != 0: **ACCEPTED (proved;
      the a == 0 exclusion is M24 Sec. 6's argument).** Relation to M65 (whose brief needs (i) only on
      D_ell = {g s != 0, g v > 0}): with Hess_perp psi = diag(-v/2, -g/2) (X39 verdict 14, ACCEPTED) a definite Hessian
      gives g v > 0, which is stronger than X40's v != 0; X40 used only the e_x-entry psi''(0) = a'(0) = v/2. X40's
      statement is the half of M65's restriction that needs no Hessian formula; whether Theorem 1 may drop (i) off
      D_ell rests on the reading of verdict 13 and on that formula (M65 checks it).
    - The a == 0 branch: `a_zero_reduction.py` restricts M25's stored L13 rows; the principal row is -8k^2 times a
      bracket that still involves s, s' (no strain-zero conclusion); the displayed (E1) agrees: **correct as an
      observation (exact, one engine; reproduced).** Nothing excluded.
    - "Imposing the contact tangent restores exactly the five stage-10 functions": **accepted in outline** as a
      restatement of M64 Sec. 6.1 / X39 `structure.md` Sec. 6 (stage-10 rows are X-derivatives of stage-9 rows); X40
      did not compute the contact tangent on its family. Not new.
12. **Precision and process.** The precision guards (the stopped a^4 image run, `runs/arc_image_0.txt`), the
    retained failure logs and the timed-out verification attempts are as reported; no result rests on them.
    **Correct.**
13. **The stage question: does Theorem 1 accept (AX) at any finite stage, or its analytic version?** (orchestrator's
    question; `swarm/M27/theorem.md` Sec. 2-3, l. 154-190; referee_round3 M27, M25; M25 `theorem.md` Lemma 1,
    Prop. 2.) **Yes to both, on M27's own proof. Theorem 1 at finite stages: ACCEPTED as an implication** (on the
    footing of Theorem A, ACCEPTED, and of M25's line system, accepted in outline: proved in outline overall, as
    Theorem 1). Source reading:
    - (AX) enters the proof of Theorem A exactly once (l. 174-176): "The 10-jet of (chi, u) at x0 in normal form is a
      real invariant stage-10 jet over an axis-type second jet with W != 0, and the jets of the line functions at x0
      satisfy all conditions of nominal stage <= 10; by (AX): s = s' = 0, U = U' = 0 at x0." The jet is that of the
      given real-analytic solution. Lemma F uses only (L13) on I and (H_2) at x0; M22 Prop. 2 / Cor. 3 after it and M24
      Lemmas N, K around it use no stage. Remarks 2-3 (parameter counts; the adapted form (i), (ii-a), (ii-b); "(i) and
      (ii-a) need nominal stage 10") describe the evidence, not the logic. The round-3 verdict accepts Theorem A "as an
      implication" from (AX) at stage 10: the stage belongs to the input as stated, not to the proof.
    - For the analytic solution, T = 0 and D = 0 hold identically near the segment (M25 Lemma 1 (a), Prop. 2), so all
      their Taylor coefficients vanish at x0: its L-jet satisfies the conditions of nominal stage <= L for EVERY L, in
      the same normal form (dilation to k0 = 1). The sentence above holds with 10 replaced by any L (L >= 6 so that
      s', U, U' are defined).
    - The proof applies (i), then (ii-a), then (ii-b) to the jets of ONE solution at ONE parameter point, and uses no
      uniformity in the stage: each part may be taken at its own finite stage, chosen per real parameter point. So the
      hypothesis can be weakened to "(AX) at finite stages" (each part, at each real (h0, g0, s0), at some finite
      nominal stage). (AX) implies it, and so does any stage-L version (stage-L' jets truncate to stage-L jets,
      L' >= L); results at different stages on different regions combine (as X38 did on h0 = 3: g0 = 6, -12 at stage
      10, the rest at stage 11). Stage 11 serves exactly as stage 10 does.
    - The analytic version (AX)^an (every real-analytic stellarator-symmetric solution germ at an axis-type point with
      B, F', W != 0 has s = s' = U = U' = 0 there) suffices as well, trivially, and is implied by (AX) at finite stages;
      the converse would need an extension theorem (X39 verdict 10). Analytic (i) alone does not suffice (verdict 11).
    - What must match: the finite statement must be about the same jets, real (complex is stronger) invariant jets of
      M25's line system at that nominal stage, as exported by qexp (M31 Fact E) or an equivalent exporter; a reduced
      core counts only where its pivots are nonzero (97c10cc1: monomial pivots in h g s, X38 REVIEW verdict 10; nonzero
      on h0 = 3, g0 s0 != 0). Nothing else in M27's proof changes.
    - The same reading lets Theorem 1 ask (AX) only at parameter points that occur at crossings satisfying its
      hypotheses (M65's D_ell; verdict 11). Not recorded in the graph here: it needs M65's check.
    Recorded as [[c288533e|Theorem 1]] (which supersedes the stage-10 fact 80cae07b) with hypothesis
    [[71997388|(AX) at finite stages]] and its part [[f785685f|(AX)(i) at finite stages]]; 97c10cc1 is now a part of
    f785685f, so stage-11 results count.
14. **(AX)(i).** X40 decides no part of (i), finite or analytic, and says so in every summary. **Correct.**
15. **What is new** (exploration lane). New: the closure lemma and its consequence that ordinary closure excludes no
    sheet at a smooth crossing fibre (the prior test's a0-adic "Fuchsian division" is a chart artefact of the
    seven-coordinate projection; verdicts 1-2); the bounded-input / saturated-output distinction with Smith torsion
    (4-5); the persistence of U11 on an actual stage-9 arc (6); the actual affine source in the line cut, nonzero in the
    common quotient (7); the all-stage level-1/3 determinant (8); the closure-with-any-vanishing-order and
    frozen-slice rows of the scope table (11). Not new: the degrees 535, 534 (M31), stage 10 as the contact derivative
    of level 5 (M64, X39), finite => formal (X39 verdict 10), a1 = g/2 on h = s, the Hessian reading of h = s (X39).

## Errors and overstatements

1. `PRIOR_ART.md` ("What this says"; also `MISSION.md` "What the first test measured"): "its degeneration onto the
   crossing is a Fuchsian division". True only for the projection to M25's seven regular phase coordinates; in the
   full jet coordinates the stage-9 family is smooth over a0 at every sheet of the sampled fibres (verdicts 1-2): the
   orders 0, 2, 1, 3, 3 come from solving h2, k3 on the regular chart and g5, k6 at the crossing. X40 says so
   (result.md Sec. 1); recorded here because the brief states the opposite.
2. `MISSION.md` / `PRIOR_ART.md` item 4: "the analytic version suffices for Theorem 1". Only in place of finite (i),
   with (ii-a), (ii-b) kept (X40 `fuchsian_analysis.md` Sec. 1 corrects it; verdict 11).
3. `closure_audit.md` Sec. 2 counts 18 + 19 generators after a harmonic elimination; harmless, but the syzygy alone
   gives 28 T + 9 D = 37 generators in the 43 coordinates, without the harmonic pivots (verdict 1).
4. `a_zero_reduction.py` reads `swarm/M25/runs/stage6_real.pkl`, which is git-ignored (`swarm/.gitignore`): the run
   is reproducible only from the working tree or by regenerating it with `swarm/M25/t13_stage6.py` (I copied it;
   sha256 d49b230d as printed). Minor.
5. result.md Sec. 3 "the a^7 data determine the limit": relative to the first-transfer formulas (verdict 6), not
   unconditional. result.md Sec. 1 "bounded full stage-9 closure" means the closure of a frozen (h, g, s) slice
   (stated in Sec. 2 and 6, not in Sec. 1).

## Graph changes

`swarm/sw facts check`: see the last line of this section.
- New implication [[c288533e|Theorem 1]] (group Theorem 1): proved as an implication from 71997388; evidence
  proved | accepted in outline (verdict 13; referee_round3 M27, M25); depends on 7a77245e; `supersedes` 80cae07b (the
  orchestrator's decision of 22 Nov: one home for Theorem 1, the stage-10 case is L = 10).
- New finite statement [[71997388|(AX) at finite stages]] (group (AX)): partial; entry exact | ACCEPTED covering
  (ii-b) and the second target of (ii-a) at stage 10 (verdict 13; depends on cefabb8d, dc3f3ff7); missing: (i)
  (f785685f), the first target of (ii-a) at some finite stage.
- New finite statement [[f785685f|(AX)(i) at finite stages]] (group (AX)(i)), part of 71997388: partial; entry exact |
  ACCEPTED covering the complement of Z (verdict 13; depends on fc3ae9bc); part 97c10cc1.
- [[97c10cc1|(AX)(i) at stage 11 on the plane h0 = 3 (X38)]]: `part_of` f785685f; its note rewritten (it now serves
  Theorem 1 through c288533e).
- [[73f54d5f|(AX)(i)]]: first note rewritten (stage-11 and other finite-stage results go to f785685f).
- [[80cae07b|Theorem 1 at stage 10]]: retitled (was "Theorem 1"), status superseded (by c288533e), note rewritten;
  its evidence kept. Repointed to c288533e where Theorem 1 as such is meant: the `depends_on` of Theorems A0
  [881d8f5d], A0^(2) [da8faea6], A0^(M) [f24e9594] (M27's footing), the note of Q2 [8fed9423], the references in
  97c10cc1, 71997388, 73f54d5f, K6 and `attempts.md`. The (AX) facts keep their stage-10 statements.
- New side result [[e6dbe69f|Bounded stage-9 continuation at smooth crossing fibres (X40)]] (group Q2): proved,
  ACCEPTED (verdict 1); depends on d3987f71, 7a77245e; note: the five fibres (verdict 2, CLAIM).
- `layout.toml`: the new ids placed (Theorem 1: c288533e before 80cae07b; (AX), (AX)(i), Q2); the (AX)(i) heading
  says "stage 10 unless the title says otherwise".
- Check: `swarm/sw facts check` passes (0 errors, 0 warnings).

## Knowledge changes

- K72 new (`methods.md`, index line): closure of a degenerating family by a local generator count and a smooth
  special fibre, not by saturation; limits of images through the bounded input lattice and Smith torsion, not output
  saturation (verdicts 1-2, 4-6).
- K71 rewritten (`mathematics.md`; Lesson, Scope, Evidence, Reopen if, index line): transport on the actual stage-9
  cover examined by X40 (closure excludes nothing at smooth sheets; the jump persists on an actual arc; the contact
  derivative is again the five functions).
- K6 rewritten (`mathematics.md`; Lesson, Scope, Evidence, index line): Theorem 1 needs (AX) only at some finite stage
  per part and parameter point, or its analytic version (verdict 13).
- `attempts.md`: (AX)(i) statement paragraph rewritten (finite stages serve, f785685f); X40 line appended; "Leads"
  rewritten (I20 tried; I26, I27).
- `review_log.md`: section "Review of X40 (22 Nov)".

## Ideas and unexplained observations (added to `rounds/R9/IDEAS.md`)

- I20: state set to "tried by X40: did not work as a route to (i), partly as explanation" with pointers.
- I26 (new): the prescribed contact derivative on the smooth stage-9 family with the affine source kept through the
  two fibre cuts (X40 result.md Sec. 7 item 4), to locate F5.
- I27 (new): ordinary full-jet closure at singular crossing fibres (s0 = 0, h0 = 0, nonreduced fibres), where it can
  add necessary conditions (X40 item 5).
- U11 rewritten: persists on an actual stage-9 arc; the saturated limit hides Smith torsion (orders 1, 2 on both
  samples); the relation of the orders to the regular chart's a, a^2 pivots is unexplained.
- U9, U10: observations extended (no level-1/3 resonance; sampled finite sheets stay in the bounded closure); still
  unexplained.

## Open ends

- No cluster request. Smallest next steps: (a) I26 at the rational sheet (finite-series blocks of minutes with
  `arc_linear.py`); (b) the verdict-2 check at a second prime and at points of s0 = 0 or h0 = 0, where the lemma's
  hypothesis may fail; (c) a second image engine for verdict 6 (the M63 referee's `ref_engine.py` covers only a = 0).
- For the orchestrator: (1) done on the orchestrator's decision (22 Nov): c288533e supersedes 80cae07b; (2) whether
  to restrict (AX) at finite stages further to the parameters of elliptic crossings waits for M65's referee
  (verdicts 11, 13).
