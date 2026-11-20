Last updated 2026-11-20 08:55 by the referee of RESULTS.md (Claude Opus 5.5)

# Review of `rounds/R8/RESULTS.md` (draft of commit 1db877c)

Read: RESULTS.md, STATUS.md, LANES.md, rules, PROBLEM_STATEMENT; REVIEWs of M35, M40, M41, M44-M51, M53-M57, M59,
M60, X37; theorem.md of M34, M53, M59 and M32/M37 Sec. 3-4; M52 result.md, NOTES.md, chart logic; referee_round3
(M24-M28, M31, M32, M34, M36, M37, X15, X18, X25, X26 and the M34 addenda); R8 and R1-R7 JOBS; every log in
`rounds/R8/cluster_out/` that RESULTS cites. Two helper forks of this referee read Sec. 2.2-2.5, 4, 5 against their
sources; I spot-checked their findings (M32/M37 grades, I11, round-7 (i) jobs, M51 leads) before adopting them.
One local run (cores 16-19, < 1 GB, 66 s, scratch copy): M27's `ax9_post.py --L 10 --p 65521 --g0 '*-8'` (AXP2b's
generator, unchanged in git since 16 Nov 15:47, before AXP2b was submitted).

## Verdict

RESULTS.md is fit to be the round's record after the corrections below. Its architecture is right and I found no
wrong theorem-level claim: (ii-b) and the second target of (ii-a) are exact for all g0 != 0 as stated; Theorem A0^(2)
has no open finite input (M53 Theorem 2 gives (ii) at s = 0 for all h != 0 with g_1 = 0, g_2 != 0; M59 Theorem 2 gives
(i) for all h s != 0; their only guards are h and s; together they are exactly (AX0_2) at stage 10 restricted to
h != 0, which is all Theorem A0^(2) assumes); the coverage of the first target is complete as a design (charts B,
L' = 0, and AN, L' != 0, cover nr2 != 0 on h0 g0 (8 h0 + g0) != 0; dropping c17 is sound for a `[1]` because a6v
occurs only in c17; AXP2b's only guard is h0; CEN3 covers h0 = 0 with g0 != 0). What needs fixing: one false sentence
(the census line says "no stage-10 jet" for (ii-a)); the second prime of the first target differs by piece, so "mod
two primes for all (h0, g0)" is not literally true; the generic-validity and trust-base sentences claim more than the
M49/M50 reviews give; two dead ends are misdescribed; Sec. 2.2-2.4 carry several grades looser than the sources;
Sec. 3 omits the reduction codes under the exact results and the scope of Theorem 1.

## Corrections to RESULTS.md (most important first)

1. **l. 91-92 (error).** For (ii-a), stage-10 jets exist (the symmetric ones); the census tests nr2, ni2 in the radical
   (`swarm/M41/REVIEW.md` verdicts 1-3). Replace "no stage-10 jet at any F_p-point with g0 != 0 of F_p^2 for the 25
   primes 37-157, nor on the lines" with: "nr2 = ni2 = 0 on every stage-10 jet over every F_p-point with g0 != 0 of
   F_p^2 for the 25 primes 37-157, and over every point of the lines".
2. **l. 94-98, 103-104, 107-108 (overstatement: primes; missing).** The pieces have different second primes: plane
   65521/65519 (M52), h0 = 0 65521/32003 (CEN3), 8 h0 + g0 = 0 65521/32009 (AXP2b). l. 94: after "(AXP2b, round-7
   job;" insert "M27's engine, not qexp; its only guard is h0 (input regenerated at 65521 by the referee of RESULTS),
   so it covers the whole line with g0 != 0;". l. 97: after "(`qslib.engines.axis`)" insert "(both engines append the
   same stage-9 eliminant; its completeness is unchecked, `swarm/M41/REVIEW.md` Open ends)". l. 103-104: replace "Both
   `[1]` would give ... from AXP2b)." with "Both `[1]` would give the first target for all (h0, g0) with g0 != 0 mod
   65521, and at a second prime piecewise (65519 off h0 (8 h0 + g0), 32003 on h0 = 0, 32009 on 8 h0 + g0 = 0)." l. 107:
   "a referee of M52 and of CEN3" -> "a referee of M52, CEN3 and AXP2b".
3. **l. 111-120 (overstatement).** M49's referee: "ACCEPTED, given (c)"; M50's referee: (c) holds exactly for each
   engine's own system, their identity is CLAIM, and "given (c)" may be dropped on the second-engine standard. Replace
   "**Generic validity: proved, computer-assisted**:" with "**Generic validity: proved, computer-assisted, relative to
   qexp and CORE10**:"; replace from "(c) is computed by CORE10" to "(whose referee also offered the wording "proved
   given (c)")." with: "(c) is an exact property of CORE10 (qexp + M43's elimination, one code). M50's independently
   written exporter e50 with its own Singular elimination has the same structure exactly for its own system
   (ACCEPTED); the two raw systems agree at 9 and the two cores at 12 sample points mod 4 primes (CLAIM). So the proof
   is exact relative to CORE10, and that CORE10 is what an independent code produces is CLAIM. M49's referee graded
   the chain "ACCEPTED, given (c)"; M50's referee allowed dropping "given (c)" (`swarm/M49/REVIEW.md` verdict 4,
   `swarm/M50/REVIEW.md` verdicts 3, 5)." Same in table row 8: "proved, computer-assisted, relative to CORE10".
4. **l. 38-42 (overstatement).** Not every exact result is a flint+Singular-checked identity, and the reduction codes
   are part of the trust base. Replace from "Every "exact" result" to "adapted-variable engine)." with: "Every "exact"
   result is computer-assisted. Most are polynomial identities over Q (certificates D = sum C_i F_i) checked by two
   independently written programs (python-flint and Singular, or the lane's checker and the referee's); the others are
   a dual-basis certificate (M49's OCERT, two verifiers), exact local intersection bounds with one resultant computed
   mod p (Lemma C of M57, M59) and interval certificates (M56). Every exact (AX) result is relative to M31's exporter
   qexp of the M25 line system (Fact E accepted in outline) and to the reduction after it: M31's and M54's reductions
   (certified as SLPs), X37's chart B (M57; read by X37's referee), CORE10 (generic validity of (i)). Every exact (AX0)
   result is relative to X29's exporter with M34's driver. For both exporters a second, independently written one
   agrees only at sample points mod p (M50's e50; M35's adapted-variable engine)."
5. **Sec. 3, l. 241-255 (missing).** After l. 241 add: "Even complete, this covers only vacuum, stellarator-symmetric
   fields with an elliptic axis and, for the Boozer form, iota(0) != N/M and a Boozer symmetry vector extending C^2 to
   the axis (M26 Remark 14, Cor. 60, Remark 61)." Rows: 2 -> "| 2 | qexp (Fact E) and the reductions after it (X37's
   chart B under 4; CORE10 under 8) | in outline; e50 agrees with qexp, and CORE10 with e50's core, at sample points
   mod p | exact comparison (OCERT's verifier on e50's core) |"; 5 -> "chart B `[1]` at 65521, 65519; AN pending at
   both; M52 unrefereed"; 6 -> "`[1]` at 65521, 32003, two engines sharing one stage-9 eliminant; unrefereed (CEN3) |
   referee (root check of the eliminant at a census prime with hits); K65"; 7 -> "`[1]` at 65521, 32009 (AXP2b, round 7,
   M27's engine, guard h0 only); unrefereed | referee; K65 in qexp". Below the table: "Rows 5-7 together: the first
   target mod 65521 for all g0 != 0; the second prime differs by piece."
6. **l. 282-283 (error).** The full (h0, g0, s0)-symbolic (i) ran on the cluster in round 7 (M25 AX, M27 AXP1; AXh0 on
   h0 = 0): no answer in 22-24 h (R1-R7 JOBS; STATUS l. 42). Replace "[msolve 0.11, 3 GB; the cluster not tried for (i);
   the cost is the second parameter, not the order]" with "[msolve 0.11, 3 GB locally; CORE10 and the weighted order
   not tried on the cluster; round 7's unsplit symbolic runs (M25 AX, M27 AXP1) and AXh0 gave no answer in 22-24 h; the
   cost is the second parameter, not the order]".
7. **l. 181-182, 291-292 (error).** I11s/I11c are an s0-line and a c0-line of (AX_p)(i) at (13/12, 6, 1/6, 1/2), not
   runs with h^ symbolic; G4's chart B reached F4 degree 20 (logs `cluster_out/M47_G4/`). l. 181-182 -> "No answer: with
   h^ symbolic, chart nr3 of (ii-b) (G4: F4 degree 16, 38-49 GB, 7200 s) and the second target (G4: degree 20, 31-57 GB,
   7200 s; PB's (h^, g0)-plane: degree 16, 71 GB, 10000 s); here the h^ direction is the wall (K61). (i) at stage 11 on
   the s0-line and the c0-line (s0 = 3/2) through (13/12, 6, 1/6, 1/2) (I11s, I11c: 103 / 36 GB, 20000 s)." l. 291-292
   -> "(AX_p) with h^ symbolic: chart nr3 of (ii-b) and chart B of (ii-a) (G4, PB) [no answer at 7200-10000 s, 31-71 GB];
   (AX_p)(i) at stage 11 on two lines (I11s, I11c) [20000 s, 36-103 GB]."
8. **l. 53-57 (overstatement; missing).** M48 decided a three-parameter chart mod p and M47 G4 four-parameter pieces.
   Replace from "The structural picture" to "(K63, K70)." with: "Structural picture: one-parameter statements lift to
   Q in minutes to hours (K65; M55's link 1 needed the cluster), two-parameter ones in 3.5-6 core-hours (K67); for
   (AX)(i) no plane is decided even mod p (K63, K70); three- and four-parameter statements are decided mod p only where
   the core has monomial pivots (M48 chart Q = 0; M47 G4, job log); none is lifted to Q. Still at slice level: (AX0_M)
   for M = 3..5, the statements of Theorem B, (AXG_10), (A*_10). (AX0) as M34 states it at stage 9 is false (M48)."
9. **l. 178-180 (overstatement).** Chart ni3 is `[1]` trivially (a constant in its input); on 32 h^ + g0 = 0 and
   16 h^ + g0 = 0 chart nr3 is `[1]` only off three untested quadratic guards in (h^, c0) (G4/G4G logs). After "the
   chart ni3 `[1]`" insert "(trivially: a constant in its input)"; replace "(chart nr3 with non-structural guards)" by
   "(chart nr3 off three untested non-structural guards)"; after "charts nr3, ni3 `[1]`" insert "(nr3 off three such
   guards)".
10. **l. 196-198 (understatement).** Replace from "(AXG'_L) is false" to "float evidence only;" with: "(AXG'_L) is false
    for 3 <= L <= 9, also for elliptic second jets (M36, ACCEPTED); (A*_9) is false: every real invariant stage-9 jet
    with s0 != 0 has A = 0 (referee_round3 M37) and such jets exist (M32's 55, CLAIM; Krawczyk-certified in M56,
    ACCEPTED). (AXG_10), (A*_10): open; their invariant part is (AX)(i), the rest has float evidence only;".
11. **l. 203-206 (overstatement).** Replace l. 203-205 up to "L = 9, 10, 11." with: "Rigidity near regular symmetric
    points: X15 (vacuum), X18 (MHS) Theorem 1 ACCEPTED (formal germs in outline); X25 global corollary and Solov'ev
    c = 2 ACCEPTED, all c > 0 in outline; X26 global theorem for analytic tokamak-like seeds outside E113 = 0 ACCEPTED,
    genericity of such seeds in outline (referee_round3). A solution whose stage-L jet (L >= 6; with pressure L >= 9)
    at a point is close to a symmetric jet where (R_L) holds is symmetric near that point; (R_L) certified exactly at
    three vacuum and four MHS seeds for L = 9, 10, 11 and at four tokamak seeds for L = 9."
12. **l. 308-309 (overstatement).** M51's referee called the rank-5 structure "a counting heuristic, not a route"
    (`swarm/M51/REVIEW.md` Open ends). Replace "M51's identities (stage 10 = five functions on the 536-point stage-9
    cover)" with "a stage-9 criterion with an explicit, small failure set (M51's referee; M40's (R_A) failed this once,
    mod 53)".
13. **l. 288 (overstatement).** "(AX)(i) on h0 = 0 on a curve (M41)" -> "(AX)(i) on h0 = 0, apparently on a curve
    (census rate about 1/p at 7 of 11 primes; M41 REVIEW Open ends)".
14. **l. 159-160 (wording).** Replace "a computer-assisted, in-outline proof relative to X29's exporter. It is the only
    such case" with "a computer-assisted, in-outline proof (M25's line system in outline) relative to X29's exporter
    with M34's driver. It is the only case of the stellarator-symmetric reduction with no open finite input".
15. **l. 49 (wording).** "every result below is over C, hence stronger." -> "every exact result below is over C, hence
    stronger; mod-p results are over the algebraic closure of F_p."
16. **l. 28-30 (wording).** "(used at stage 10, see 2.1)" -> "((AX0), (AX0_2) at stage 10; (AX0_M) at stage 3M + 4)".
17. **l. 93 (wording).** "21 further slices." -> "21 further points (M27: 13 pairs and 8 guard points, mod p;
    referee_round3 M27)."
18. **l. 138-139 (understatement).** "(S0) exact on 20 slices" -> "exact over Q: (S) on one second jet for all values of
    its parameter, (S0) on 20 slices, (R*) on 40 second jets".
19. **l. 169-171 (wording).** "**Implication**: ACCEPTED" -> "**Implication: proved in outline**: ACCEPTED"; "refereed at
    the start of round 8" -> "refereed 18 Nov".
20. **l. 175-176 (missing).** Append: "One prime (65521): chart B on the lines h^ = t g0 and (ii-b) on the (h^, g0)-plane
    at (c0, p0) = (1/6, 1/2) off h^ g0 (16 h^ + g0) and two pivot curves (M47 R6, R7). The (ii-a) slice h^ = 0 at stage
    11 timed out at 6 h."
21. **l. 207-208 (missing).** After "force axisymmetry" insert "(analytic, C != 0, compact embedded tori, |B| not
    constant along field lines; spheres and K2 also need dense field lines on a dense set of tori)".
22. **l. 218-220 (wording).** "Sign symmetry of all (AX) exports" -> "Sign symmetry of M31's (AX) exports ((ii-a), (i),
    (ii-b))"; after "missed with small probability" insert "; orbits that Galois rarely fixes and conjugate families of
    components not excluded".
23. **l. 225 (wording).** -> "About 12 crossings in all on s in [3/5, 1]: numerical (uncertified tracker that jumps
    sheets near folds; counts soft)."
24. **l. 234-235 (wording).** "injective on generic tori for 2 <= k <= 9 (numerical; corollary accepted in outline)" ->
    "kernel 0 at s = 1/4 for 2 <= k <= 9 (numerical: k = 2, 3 reproduced, 4-9 float64), hence no mode-k element of V(B)
    on any shell (referee's corollary, accepted in outline)".
25. **l. 213-214, 226-227 (wording).** "q = 2 nr2" -> "q (= 2 nr2, identification checked on slices)"; after "+ ...
    (M46 Prop. 5" insert ", generic (h0, g0)".
26. **l. 266-270 (wording).** "About 1-6 core-hours per plane" -> "About 3.5-6 core-hours per plane (M57, M59)"; after
    "where DRL failed" insert "(CLAIM, two primes)".
27. **l. 298-299 (missing).** Insert after "(K44);": "msolve 0.11 silently misread a hand-written parenthesised guard (a
    wrong `[1]` caught by the linter; K39, K40); below 2^15 msolve drops to `-l 2` and its log is block-buffered (K60);
    rational reconstruction over all entries ran out of memory three times (L1CERT; per-entry reconstruction, K65);".
28. **l. 303-305, 316-319 (missing).** l. 305: "(and for CEN3, G4, G4G, C10SYM at 65519" -> "(and for CEN3, AXP2b, G4,
    G4G, C10SYM at 65519". l. 316: after "h(x0) = 0" insert ", W = 0 on the line near x0"; after "pressure at W = 0
    crossings" insert "and C(p_axis) = 0"; in the last parenthesis add "class (c) away from the certified seeds".

## STATUS changes (`rounds/R8/STATUS.md`)

- l. 7: "unless said otherwise" -> "(65519 for M48, M51, M52, M60) unless said otherwise".
- l. 22: replace the row with `| Theorem G (general vacuum) | (AXG'_L) for some L; normalised C^2 witness; closed axis
  on which W is not identically 0 -> the axis is a round circle and Hess_perp psi is indefinite where W != 0; no closed
  elliptic axis | implication ACCEPTED (referee_round3 M32); (AXG'_L) false for L <= 9 (M36), open for L >= 10 | M32
  theorem.md Sec. 3 |`.
- l. 23: replace the row with `| Theorem G* (closed axes) | (A*_L) for some L -> conclusion of Theorem G for closed
  axes; (A*_L) follows from (AXG_L), not from (AXG'_L), and contains (AX)(i) at stage L | implication ACCEPTED
  (referee_round3 M37); (A*_9) false; (A*_10) open | M37 theorem.md Sec. 4; referee_round3 M37 |` (M37 result.md
  l. 22 is the overstatement the referee marked "Wrong").
- l. 24, Status cell: "proved (refereed)" -> "ACCEPTED: X15, X18 Theorem 1; X25 global corollary, Solov'ev c = 2; X26
  for seeds outside E113 = 0. In outline: formal germs (X15), all Solov'ev c > 0 (X25), genericity of the seeds (X26)
  (referee_round3)"; Hypotheses cell: "Solov'ev family" -> "Solov'ev c = 2 (all c > 0 in outline)".
- l. 41, mod p column: "79 exact rational slices at stage 10 (M31)" -> "79 rational slices at stage 10 (M31; mod 65521
  and characteristic 0; CLAIM, referee_round3 M31)"; "line 8 h0 + g0 = 0 (AXP2b, stage 10)" -> "line 8 h0 + g0 = 0
  (AXP2b, stage 10, 65521 and 32009, M27's engine, guard h0 only; unrefereed)"; after "`rounds/R8/cluster_out/M41_CEN3/`"
  insert "; the two engines share the eliminant; unrefereed". Missing column: "plane chart AN at 65521 (29648037)
  running" -> "plane chart AN at 65521 (29648037) and 65519 (29771257) running; the pieces' second primes differ
  (plane 65519, h0 = 0 32003, 8 h0 + g0 = 0 32009)"; "over Q open (exact only on M31's slices)" -> "over Q open".
- l. 42, Missing column: "PROVED (computer-assisted;" -> "PROVED (computer-assisted, relative to qexp and CORE10;".
- l. 47, Missing column: "(F4 degree 16, 31-57 GB)" -> "(F4 degree 16 for nr3, 38-49 GB; 20 for chart B, 31-57 GB)";
  "the chart ni3 [1]" -> "the chart ni3 [1] (trivially: a constant in its input)"; "(non-structural quadratic guards in
  (h^, c0) for chart nr3)" -> "(chart nr3 off three untested non-structural quadratic guards in (h^, c0))"; after
  "`rounds/R8/cluster_out/M47_G4/`)" insert "(job-log readings; M47's REVIEW has no addendum)".
- l. 62 (Q4): "for all four parameters only (ii-b) s1 = 0 in chart ni3, mod two primes (M47 G4)" -> "for all four
  parameters only s1 = 0 off g0 (16 h^ + g0) and the trivial chart ni3, two primes (M47 G4, job log, unrefereed)".

## Unrefereed inputs

- **M52 IIA10.** Read both logs: 65521 (job 29648036) and 65519 (29682733). Chart B on the plane is UNIT (19448 s and
  29060 s, 84 GB). Chart AN on h0 = 1 is UNIT (629 s and 796 s). The inputs have 23 rows plus the inverse of
  h0 g0 nr2 (8 h0 + g0) [L']; c17 is dropped; a4v and a5v are eliminated by unit pivots; the core sha256 is f45b0a4a...
  in both jobs. Read the chart logic (`result.md` Sec. 1-2, NOTES): the coverage holds, and so does the reduction mod
  p (`core_check`). The reading in RESULTS is correct. Still needed: a referee of M52 (core.py over Q, chart.py, regenerated
  cluster inputs against the logged sha256 2de6f2d2 / 2a7cb100 (B) and fbc9658e / 0fd2ba0d (AN), coverage), after the
  AN jobs answer.
- **M41 CEN3.** Read the four logs. Eliminant degree 1316 in u at both primes (factor degrees sum to 1316; one F_p-root
  at 65521, none at 32003). Stage 10 with it appended: UNIT (64 s, 108 s). Axis engine with the degree-2632
  g0-polynomial: UNIT (47 min, 34 min). The reading is correct. The eliminant is a common mode of both engines.
  Needed: the M41 referee's check (step 1 at a CEN4 prime with hits, e.g. 229, roots against the census hits), and a
  referee reading as an addendum to `swarm/M41/REVIEW.md`.
- **AXP2b (round 7).** Only R1-R7 JOBS rows exist (outputs not in git). Regenerated its input at 65521: 55 conditions
  reduce to 29, unknowns nr2, nr3, ni2, `GUARDS: ['h0']`, targets `nr2*tt - 1` etc. So the `[1]`s cover all of
  8 h0 + g0 = 0 with g0 != 0. Needed: a referee (regenerate at 32009 as well; an independent leg, e.g. pcross at points
  or X37's chart on the line), and the outputs in git if they still exist on the cluster.
- **M48 C10SYM chart B at 65519.** Read the log: 19 polynomials (18 rows + guard h s g1, the same Q), UNIT in 2720 s,
  14.9 GB. The reading is correct. Needed: compare the regenerated 65519 input with the logged sha256 5250f2ec (cheap,
  as the M48 referee did at 65521).
- **M47 G4, G4G.** The helper read all logs. CHECK OK at both primes; the readings are as in corrections 7 and 9.
  Needed: a referee of the interpolated export and of the guard sub-loci (the three quadratic guards).
- **M55 link 1.** `cluster_out/M55_REFCHECK/refcheck.out` meets every line the referee pre-specified (`REVIEW.md` Open
  ends):
  - export sha dec0ae00;
  - content shas 47e87056 and 97e0d85e;
  - entry counts 2819 / 1384110 / 16 and 3510 / 1894453 / 16;
  - 4 + 4 ZERO residuals, all controls FAILED;
  - gcd t^13 exact.

  The checker at 724aac4 and at HEAD both have sha256 e0ec4cba. The orchestrator's addendum is an accurate reading;
  no further review is needed.

## Open ends

1. One referee for the first-target coverage when chart AN answers: M52, CEN3 (with its root check) and AXP2b
   together.
2. A uniform second prime, if wanted: CEN3 and AXP2b at 65519 (one-parameter cluster jobs); otherwise keep the
   piecewise wording.
3. An exact identity of CORE10 with e50's core (OCERT's verifier on e50's core). This removes the CLAIM in generic
   validity.
4. Restate (AX0) and Theorem A0 at stage 10 in `swarm/M34/theorem.md`.
5. Apply the STATUS changes above, then regenerate RESULTS from the corrected STATUS.
