Last updated 2026-12-05 09:55 by the late referee of M138 (Claude Opus 5.5): addendum on HPROBESEQ; before that 2026-12-03 23:05 by the referee of M138

# M138 review: the dense Macaulay route to an exact (AX)(i) at stage 11

Scope. `BRIEF.md`, `BRIEF_NOTES.md`, `result.md` (final, 22:20), `NOTES.md`, `INBOX.md`, `cluster/README.md`,
`cluster/job.sh`, `cluster/gen.sh`, `probe.py` (against `swarm/X69/brief/probe_core.py`), `elim.py`, `gen_structure.py`,
`core60q.py` (its check section), the probe mode of `swarm/M120/lane/dixon_abcd.c`, all M138 logs in
`rounds/R15/cluster_out/M138_*` and `rounds/R16/cluster_out/M138_PLANESEQ/`, the JOBS rows in `rounds/R15/JOBS.md` and
`rounds/R16/JOBS.md`, `swarm/X69/REVIEW.md` and `swarm/X69/review/count_check.txt`, `rounds/R16/STRATEGY.md` (Sec. 0, 1.1,
4-5), the graph facts 0ff527cf, d8c90967, 7f470209, 6394de0d, 7be14893 (notes on the gap). HPROBESEQ (31528139) is
still running and goes to a late referee; this review does not cover it. CERTH will not be built (the user's decision).

## Reruns (cores 4-7, `swarm/sw run M138`, at most 4 GB; scripts and logs in `review/`)

My own code unless said otherwise. Scratch data (cores, msolve inputs) in the session scratchpad, not kept.

| step | command (in `review/`) | time, memory | result |
|---|---|---|---|
| stage-11 core, both primes | `regen.sh` (M60's `core60.py --order lin` on M88's raw `5ea8f2d2..`; X69's `restrict.py` 3:1:5:2:7:4) | 166 s / 163 s, 1.9 GB | core_all `b741830e..` and plane `9462fe7c..` at 65521, equal to the hashes pinned in `gen.sh` and printed in every plane job's log; 65519: `ca310921..`, `83e3f70b..` |
| kappa parity, gradings, block sizes | `ref_struct.py` (power series) | seconds | every homogenised generator even in kappa, at both primes, on core_all, the plane and the h0 = 0 core; exactly two Z/2 gradings; block sizes equal `runs/sizes_even.txt` and the probes' logs (below) |
| top and bottom parts | `ref_topbot.py` | seconds | see Errors 1 |
| AFFW's input, own exporter | `ref_affw.py core_plane_65521 1:3:4:-2:5:2` | 200 s (msolve 181 s), 2.89 GB | input sha256 `79efc962a1d9bf4d..`, the same as the lane's; basis identical, string for string, to the cluster json (`rounds/R15/cluster_out/M138_AFFW/`): 23 elements, degrees 37 (21), 38, 40 |
| second prime, another affine line | `ref_affw.py core_plane_65519 2:5:-3:1:7:4` | 175 s (msolve 157 s), 2.90 GB | 23 elements, degrees 37 (21), 38 (1), 40 (1): D_W' = 37 at 65519 |
| line (3, 5, 7) at 65519 | `ref_affw.py core_plane_65519 1:0:0:0:0:1` | 69 s, 1.50 GB | exactly the ten monomials x^(36-2j) k^(2j): J_line = x^18 (x^2, k^2)^9, no further generator |
| strict transforms at 65519 | `ref_strict.py core_all_65519` on x(1, 0, -6) (g0 = 0 in the plane) and x(3, 5, 7) | 55 s, 1.47 GB; 8 s | g0 = 0: elimination ideal 0 (3782 basis elements, as the lane's at 65521); (3,5,7): three forms at 31, seven monomials at 32 (as the lane's) |
| fixed part on the affine lines | `ref_wgcd.py` on both eliminations | seconds | Verdict 11 |
| exact h0 = 0 core | `regen_h0.sh` (core60 at both primes; the lane's `core60q.py --check`) | 20 s, 0.97 GB for core60q | equal to core60 at 65521 up to scalars (reproduced); at 65519 not (Verdict 7) |
| blocks under other weightings | `ref_blocks.py` | seconds | Errors 4 |

## Verdicts

1. **R1 (K_36 = 0 on the generic plane, both kappa blocks; hence D_P >= 37).** Mod 65521, the plane (h0, g0, s0) =
   (3t+u, 5t+2u, 7t+4u) of M60's stage-11 three-parameter core, Kummer weights (3, 2, 4, 3, 5), kappa-homogenised.
   **ACCEPTED (exact mod 65521, two engines), and D_P >= 37 also at 65519 (one engine).** Evidence: PLANE36 (31490094)
   and PLANE37 (31490098), cluster results checked: the plane's content hash `9462fe7c..` matches `gen.sh`; the code is
   `probe.py` at cfe1ac0, which differs from HEAD only by the later `--cols` output; the logs say `K_D dimension 0` in
   all four blocks; PLANE36's even block and PLANE37's odd block are the same matrix (135,374 x 122,414) and gave the
   same rank 45,368 on two nodes. The probe's linear algebra is M120's column-skipping elimination with the target
   columns last (`dixon_abcd.c` probe mode), so the pivots in the target columns span I_D cap span(targets). Second
   engine: msolve elimination on a generic affine line W, D_W = 37, reproduced here with an independent exporter (same
   input hash, same basis) and on a second line W' at 65519 (D_W' = 37). A plane form phi of degree 36 restricts to a
   nonzero form on W unless the linear form of W (normal (18, 13, -14), with a kappa term) divides phi; for a W chosen
   at random that fails only with probability about deg/p, and two lines at two primes agree with the probe's
   K_36 = 0.
   Consequence: every universal certificate h0^a g0^b s0^c kappa^m has degree >= 37 (restrict it to the plane: a
   product of nonzero linear forms; X69 REVIEW verdict 3), where the kappa-even block (all certificates live there,
   Verdict 4) is 903,281 columns x 731,164 rows, 2.64e12 bytes at 32 bits before triangular pivots. **The dense route
   as built is closed.** What keeps it CLAIM over Q: mod p only (a pure form over Q could vanish mod both primes).

2. **R1, second half (K_37 = 0; D_P >= 38) and R1b (K_38 = K_39 = K_40 = 0, dim K_41 = 145; D_P = 41).** **CLAIM, cluster
   results checked; one engine, one prime.** PLANESEQ: first run 31497128 (D 38, 39, then preempted) and 31528138 (D 40,
   41) in the same output directory from the same worktree at e4f1fb6; the restart skips a degree only if its log has
   `RESULT D d parity 0 .. K_D dimension 0`, and the R15 log shows those lines for 38 and 39. Row and column counts at
   38-41 equal my own counts; odd blocks are kappa times even blocks (Verdict 4), so K_D = 0 for all D <= 40. Read
   correctly: the three factors are h0/3, g0/5, s0/7 mod 65521 (3 x 43681, 5 x 39313 = 2, 7 x 28081 = 4 mod p), with
   multiplicities 5, 4, 8. Partial corroboration by another engine at two primes: Verdict 11 (the same multiplicities
   on the affine lines). Missing for ACCEPTED: a second prime or engine on the plane at D = 37-41 (cluster, up to
   268 GB). Not worth asking for: the route is closed by Verdict 1 already, and D_P = 41 only sharpens the margin.

3. **R2 (D_W = 37 on the generic affine line W, elimination ideal in degrees 37 (21), 38, 40).** **ACCEPTED (exact mod
   65521; and the same at 65519 on another line).** Reruns above. The scope remark "D_W <= D_P" needs W generic (see
   Verdict 1); it holds here.

4. **R4 (every kappa-homogenised generator of every core is even in kappa; the odd block at D is kappa times the even
   block at D - 1).** **ACCEPTED (exact, both primes; own code).** On core_all, the plane and the h0 = 0 core: no
   generator has an odd kappa power; the Z/2 gradings form a 2-dimensional space with basis {kappa} and {s1v, ni2, ni3,
   parameters} (h0 core: {s1v, s2v, ni2..ni7, t, u}). Reason (mine): kappa-evenness is equivalent to the core being
   homogeneous for the grading odd on (s1v, ni*, parameters), the sign symmetry (h, g, s) -> -(h, g, s) of 6394de0d.
   Then the odd-block rows and columns at D are kappa times those of the even block at D - 1, the same matrix. Valid
   for the Kummer and level weights only: under the other weightings of WSCAN no generator is even in kappa (Errors 4).

5. **R3 (the line g0 = 0 of the plane has elimination ideal 0; so every pure form on the plane is divisible by h0 g0 s0,
   with the brief writer's lines h0 = 0, s0 = 0).** **ACCEPTED (exact mod p; the g0 line at both primes).** The
   strict-transform ideal contains the restricted ideal, so its zero elimination ideal gives zero for the restriction;
   rerun at 65519 with my own code. Divisibility along h0 = 0 and s0 = 0 (brief writer, not rerun) is corroborated by
   Verdict 11 at both primes.

6. **R5, R5b, R5c (h0 = 0 core: line degree 30 on x(5, 7) by the dense probe and by msolve, and on x(2, -3) by msolve;
   K_30 = t^14 k^6 (t^2, k^2)^5; no answer on the affine line at 184 GB).** **CLAIM, cluster results checked** (hashes
   `624af22e..`, `23d9c529..`, inputs `b6e71b7c..`, `47e7ffec..` as pinned; the two engines agree on x(5, 7)
   monomial for monomial, msolve adds t^13 k^18 at 31; HAFFW correctly reported as unfinished). One prime. No longer
   decisive (CERTH is not built). D_H >= 30 holds only for generic lines; two lines agree.

7. **R6 (the exact h0 = 0 core with core60's twelve pivots, 70 integer polynomials, equal to core60's core mod 65521 up
   to scalars).** **ACCEPTED as stated (exact; reproduced: 19.6 s, 0.97 GB, `CHECK .. True`).** New: at 65519 it is
   not equal to core60's 65519 core: 10 of 70 polynomials (indices 40, 42, 47, 52, 53, 59, 60, 65, 66, 68) differ,
   although the pivot variables and pivot monomials are the same at both primes. My reading, not checked: core60's
   `lin_elim` chooses the pivot row by term count (`key = (type, len(c), len(f))`), and term counts differ mod p, so at
   65519 it builds another presentation of the same localised ideal. So "the exact core is core60's core" holds at
   65521. Whether `core60q.py` computes an exact core of the raw system over Q (same ideal off t u = 0): CLAIM (I read
   its check, not the whole elimination).

8. **R7 (exact sizes of the kappa-even blocks).** **ACCEPTED (exact counts).** My power series reproduce every number in
   `runs/sizes_even.txt` (universal D 30-40, plane D 34-40, h0 core D 26-36) and the probes' logs (plane D 35-41).
   Added: universal D 41: 1,732,220 columns x 1,985,844 rows (the lane extrapolated about 1.74 M).

9. **R8 (M112's presentation priced: larger at equal gap, 1.6x per degree).** CLAIM (counting with per-parity
   approximations, one exact luprobe size at D 18; not rerun). Incidental.

10. **R9 (WSCAN: line degrees 29-66 under seven weightings; no weighting fits at gap 0).** CLAIM (one prime; log read,
    numbers transcribed correctly except Errors 3). The conclusion holds with corrected sizes (Errors 4): every
    non-Kummer weighting that answered needs at least 5 TB at its own line degree. The Kummer weighting is marginal at
    gap 0, not out (Errors 2). Three weightings unmeasured.

11. **Mine: the fixed part on the affine lines.** On W (65521) and W' (65519) the degree-37 part of J_W is exactly
    (h0^5 g0^4 s0^8)|_W times all forms of degree 20 (21 = 20 + 1 independent elements), and the gcd of the whole basis
    is (h0^4 g0^3 s0^8)|_W (the elements of degrees 38 and 40 carry less of h0 and g0). Since kappa|_W is a fourth
    linear form, coprime to the three, unique factorisation in K[m, l] gives: **any pure form h0^a g0^b s0^c kappa^m
    in the plane's or the universal ideal has a >= 4, b >= 3, c >= 8** (mod each of the two primes), and with the line
    ideal x^18 (..), a + b + c >= 18. CLAIM (exact mod two primes, one engine; internally checked). It corroborates
    PLANESEQ's gcd h0^5 g0^4 s0^8 at D = 41 by another engine.

**Structure section of `result.md`.** J_line = x^18 (x^2, k^2)^9 (all of it, no generator beyond 36): ACCEPTED (exact
mod 65521 and 65519). Every generator in m^e, e = 1..7: ACCEPTED (exact; `ref_struct_log.txt`). "Top and bottom terms
pure parameter terms": Errors 1. Strict transform 36 -> 31 on (3, 5, 7): reproduced at 65519. The gap 36 -> 41: CLAIM
(it rests on Verdict 2). The rank ratios and the 6 TB rank-aware estimate: heuristic, as labelled.

**Verdict on the lane: the dense jet route to an exact (AX)(i) at stage 11 is a NO-GO, accepted.** It rests on D_P >=
37 (two engines, two primes, an independent exporter), not on D_P = 41. The rank-aware variant is out by D_P = 41
(CLAIM) and the heuristic rank ratio.

## Errors and overstatements

1. `result.md`, Structure, first bullet, and `NOTES.md` finding 4: "its top and bottom weighted-degree terms are pure
   parameter terms". `gen_structure.py` prints one example term each. Correct: in every generator the top and the
   bottom weighted-degree parts contain pure parameter terms, but also mixed ones (g0 of the core: bottom part 11
   terms, 6 pure; top part 991 terms, 41 pure; `review/ref_topbot_log.txt`). The conclusion drawn (the whole unknown
   space lies over the parameter origin) follows from e_j >= 1 alone and stands.
2. `result.md`, Verdict ("that block is already 1.58 TB at gap 0") and R9 ("No measured weighting fits even at gap
   0"); `NOTES.md` finding 1 ("X69 REVIEW's 1.37 TB is after it"). X69's 1.37 TB is (rows/2)(cols/2) x 4 B, an even
   split of both parities (`swarm/X69/review/count_check.txt`), not a number after triangular pivots. The exact
   kappa-even block at D = 36 is 558,806 x 760,872, 1.70e12 bytes before triangular pivots (about 1.4e12 after, if
   the plane's 11 % triangular share carries over): marginal on a 1.5 TB node, not clearly out. So M138's sizes
   correct X69 verdict 6 upward, and the Kummer weighting at gap 0 is "marginal", not "does not fit".
3. `result.md` R9: "(1,1,1,1,1): 29, 21.6 M x 3.16 M, 254 PB". The log says 254,264 GB: 254 TB.
4. `result.md` R9 (sizes under non-Kummer weightings): `sizes_even.py` counts kappa-even monomials, but under those
   weightings no generator is even in kappa; the matrix splits by the grading {nr2, nr3, kappa} or {s1v, ni2, ni3,
   kappa} instead. Exact blocks (`review/blocks_log.txt`): (5,3,7,5,9) at 53: 1.30 M x 0.97 M, 5.05 TB; (4,3,5,4,6) at
   49: 1.76 M x 0.99 M, 6.97 TB; (2,2,2,2,2) at 34: 2.99 M x 1.23 M, 14.8 TB; (1,1,1,1,1) at 29: 19.3 M x 2.62 M, 203 TB.
   5-15 % below the lane's numbers; the conclusion is unchanged.
5. `result.md`, Verdict: "At 41 it is about 1.74 M columns .. This is five to six times a 1.5 TB node." At D = 41 the
   block is 1,732,220 x 1,985,844, min(r, c) x c x 4 B = 1.20e13 bytes: eight times the node. Understated, in the safe
   direction.
6. `cluster/README.md` (AFFW) and `brief/elim_probe.py`: "Every pure form of the plane restricts to one of W, so D_W <=
   D_P" holds for W whose linear form does not divide every form of K_{D_P} (generic W). Here the probe gives K_36 = 0
   directly and two lines at two primes agree (Verdict 1); worth the word "generic".

## Relation to the graph

- **0ff527cf** ((AX)(i) at stage 11 on h0 g0 s0 != 0), note "Exact universal certificate (X69 ...)". The note's sizes
  and its open go/no-go are superseded. Proposed replacement of its last two sentences:

  > Dense route closed (M138, refereed, `swarm/M138/REVIEW.md` verdicts 1-4, 8, 11): on the generic plane
  > (h0, g0, s0) = (3t+u, 5t+2u, 7t+4u) of M60's stage-11 core (Kummer weights, kappa-homogenised) there is no pure form
  > of degree <= 36 (dense probe, mod 65521; and D_W = 37 on generic affine lines of the plane by msolve elimination,
  > mod 65521 and 65519, two exporters): ACCEPTED (exact mod p). The plane degree is 41 (K_38..K_40 = 0, dim K_41 =
  > 145, gcd h0^5 g0^4 s0^8; dense probe, mod 65521 only): CLAIM. Every universal certificate h0^a g0^b s0^c kappa^m
  > therefore has degree >= 37 (>= 41 at CLAIM), and a >= 4, b >= 3, c >= 8 (affine lines, two primes, CLAIM). Every
  > homogenised generator is even in kappa (the sign symmetry), so all certificates live in the kappa-even block:
  > 1.70e12 bytes at D = 36 (X69's 1.37 TB was an even split), 2.64e12 at 37, 1.20e13 at 41 (32 bits, before
  > triangular pivots). M120's dense probe and Dixon certificate need a node of at least 2.6 TB, about 12 TB at the
  > measured plane degree: no-go. No other measured weighting is smaller at its own line degree (WSCAN, CLAIM).
  > Files: `swarm/M138/result.md`, `rounds/R15/cluster_out/M138_*`, `rounds/R16/cluster_out/M138_PLANESEQ/`,
  > `swarm/M138/review/`.

- **7be14893** (notes on the gap, M120 REVIEW open question 2). New data, CLAIM: in (i) at stage 11 the gap is 5 (line
  36, generic affine line 37, plane 41). Proposed note:

  > The gap in (i) at stage 11 (M138, CLAIM mod 65521, partly two primes): lines through the origin 36, generic affine
  > line of a plane 37, the plane 41. The elimination ideal vanishes on the lines h0 = 0, g0 = 0, s0 = 0 of the plane
  > (the core has solutions over them), so every plane form carries a fixed part: h0^5 g0^4 s0^8 at 41, and on affine
  > lines the degree-37 part is exactly that fixed part times all forms of degree 20. Degrees split as fixed part plus
  > a residual: line 18 + 18 (the fixed part x^18 is the origin), affine line 17 + 20, plane 17 + 24. This fits the
  > heuristic of M120 REVIEW open question 2 (a certificate must vanish to high order on special loci, which lines
  > through the origin do not see); it does not explain the residual's growth. `swarm/M138/REVIEW.md` verdicts 2, 11.

- **d8c90967** ((AX)(i) at stage 11 on h0 = 0). Note, CLAIM: the h0 = 0 core's line degree is 30 on x(5, 7) (dense probe
  and msolve) and x(2, -3) (msolve), mod 65521; its exact core over Q with core60's twelve pivots exists
  (`swarm/M138/core60q.py`), equal to core60's core mod 65521 up to scalars, while core60 at 65519 builds another
  presentation (10 of 70 polynomials differ). D_H pending (HPROBESEQ). Verdicts 6, 7.
- **7f470209** ((N_sigma)): no change of grade. Its note that the remaining gap to exact is (i)'s characteristic-0
  lift stands, now with the dense certificate route measured out; M93's lift is the route left.
- New facts: none beyond these notes. Nothing contradicts a fact.

## Open questions

1. Why does the residual grow from 18 (lines) and 20 (affine lines) to 24 (plane)? Is the universal degree predictable
   from the fixed parts along the coordinate planes plus a residual measured on planes? (Would size any future
   certificate in minutes.)
2. What are the multiplicities (5, 4, 8), and (4, 3, 8) for the whole ideal, geometrically: lengths of the core's
   fibres over generic points of h0 = 0, g0 = 0, s0 = 0, or contact orders of solution branches?
3. Does the h0 = 0 core's pure degree D_H fit the probe (HPROBESEQ; late referee)?
4. Does core60 at 65519 differ from the exact core only by the pivot-row choice (same localised ideal)? Matters for any
   two-prime statement made "on the exact core".

## What it answers

- **The brief's question, answered: NO-GO**, by measurement, with the numbers. (P) is decided (D_P >= 37 robustly; = 41
  at CLAIM). (H) is partly measured (line degree 30) and no longer matters for the verdict.
- **The no-go does not depend on the certificate's shape.** D_P bounds every universal pure form that does not vanish
  on the plane, i.e. is not divisible by 6 h0 - 5 g0 + s0. A nonzero universal pure form of degree d is divisible by
  the linear forms of finitely many planes only, so a generic plane sees the universal ideal's least degree. Hence a
  target chosen to be nonzero only on the real region D_ell, or on the dimension <= 2 set of 30948700, also needs
  degree >= 37 (41 at CLAIM) in this presentation, unless the plane 3:1:5:2:7:4 is special for it.
- **Premise.** The brief asked the right question at the right time: measure before building a terabyte certificate,
  just after CERT21F. The widening to (H) was correct for a "go" and moot after the no-go. The lane used about 1 h 15
  of its 4 h and the cluster well (cheap one-sided tests first, cancellations as soon as answered).
- **What follows.** Nothing changes in the graph's grades. Exact (AX)(i) at stage 11, and with it exact (N_sigma)
  through Theorem 1, has no route by certificates of this kind; what remains is M93's characteristic-0 lift (its open
  boundary pieces in 0ff527cf's "missing") or a new idea. This agrees with the R16 strategy (Sec. 5, item 1).

## Tools and techniques

- **Kappa-parity halving.** For a core with the sign symmetry, the kappa-homogenised generators are even in kappa: the
  odd block is redundant and the probe halves. Check it (`review/ref_struct.py`, seconds) before any further Macaulay
  probe or certificate, including M120's (ii-a) system if it is ever probed again. It fails under weightings that
  break the symmetry's parity (Errors 4).
- **Elimination through Kummer-weighted inputs** reads line and affine-line ideals in 1-3 minutes and 1.5-3 GB, and is
  now reproduced at two primes by two exporters with identical inputs and bases. qslib/README lists elimination
  through weighted inputs as untested; this is a tested case (the orchestrator may record it).
- **Affine-line gcd (mine).** One elimination on a generic affine line gives, in minutes, the fixed part of any pure
  certificate (lower bounds for the exponents a, b, c) and the residual degree. A cheap first measurement for any new
  presentation before a plane or universal probe.
- **Strict transform on a line** (divide by x^e): a valid and 25x cheaper test that an elimination ideal is zero; as a
  degree measurement it gives only a larger ideal.
- `core60q.py` (core60 over Q): reusable for exact work on core60 cores, with Verdict 7's caveat.

## Important

- No accepted fact is shown wrong.
- 0ff527cf's note "Exact universal certificate" carries X69's per-parity sizes (1.37 TB at D = 36), which were an even
  split; the exact kappa-even block is 1.70e12 bytes. The note's open go/no-go is now measured: no-go. The graph merge
  should replace the note's last sentences (text above).
- `result.md` R9's "254 PB" is 254 TB (Errors 3).

## Next steps

- No further work on dense or universal certificates for (i) (agrees with the R16 strategy). No second prime for
  PLANESEQ: the verdict rests on Verdict 1.
- HPROBESEQ's late referee: read D_H or the stopping degree; it changes nothing for (i).
- Parked, for whoever reopens exact (i) at stage 11 (my ideas, untested): (a) blow-up chart g0 = h0 g', s0 = h0 s' of
  the three-parameter core with the generators divided by h0^e: one chart covers h0 g0 s0 != 0 entirely, and on lines
  the analogous division lowered 36 to 31; first test, the affine-line elimination of Verdict 11 in the chart (needs
  new weights, since g', s' get weight 0), a few minutes; (b) before any probe, measure the fixed part and residual on
  affine lines (Tools).

## Addendum 2026-12-05 09:55: HPROBESEQ (job 31528139) (late referee, Claude Opus 5.5, cores 8-11)

Scope: the log `rounds/R16/cluster_out/M138_HPROBESEQ/HPROBESEQ_31528139.txt` (in git), JOBS rows R15 101-104, 143,
145 and R16 20, 25, `cluster/README.md` (HPROBESEQ request), `cluster/job.sh`, `cluster/gen.sh`, `probe.py`,
`swarm/M120/lane/maccert.py` (`monomials`, `rows_of`, `pack`), the allocation in `dixon_abcd.c`. My rerun log:
`review/hprobeseq_sizes_log.txt`.

**Cluster checks.**
- *Input.* `gen.sh` pins raw `f33e0798..` and the core hash `624af22e218fd1aa`; the log prints `624af22e..1459` and
  `GEN OK h0`. I regenerated the core (core60 on X45's raw, `f33e0798..`; 20 s, 0.85 GB) and got the same hash.
- *Code.* One start (restart 0), checkout b9d416ba, the commit of the SUB row. `probe.py`, `job.sh`, `gen.sh`,
  `corehash.py`, `maccert.py`, `dixon_abcd.c` and `core60.py` are identical at b9d416b and HEAD. `probe.py` differs
  from the cfe1ac0 code behind Verdict 1 only by `--cols`, which writes pivot columns after the elimination. The first
  job 31502107 in the same directory ran 3 min and finished no degree; the log has no "done before" line, so D = 30-33
  were all computed in this job.
- *Read-out.* Each of D = 30-33 prints `RESULT .. K_D dimension 0 of N target monomials`, N = 256, 272, 289, 306, the
  kappa-even monomials t^a u^b k^c of degree D (checked); `probe.py` exits 3 without a RESULT line on any failure. Rows,
  columns, targets, triangular pivots and the dense block at D = 30 and D = 34 rerun with `probe.py --sizes` on my
  core: identical to the log (128 s and 524 s, 0.6 GB). Rows and columns at 30-34 also equal Verdict 8's counts.
  Prime 65521, 32-bit storage, exponents packed in 7 bits (at most 34 here). D = 34 was refused by the size guard
  (1,236.65 GiB > 912): not a result.

**Verdict 12 (R10, the job's result): the kappa-homogenised h0 = 0 core has no pure form in (g0, s0, kappa) of degree
<= 33, so D_H >= 34.** **CLAIM, cluster result checked** (mod 65521, one engine). The job ran only the even block at
30-33; the rest follows. `rows_of` takes every multiple of every generator, so the span at D is the degree-D part of
the homogenised ideal, and multiplication by t (kappa-even) maps K_D injectively into K_{D+1}. Hence K^even_33 = 0
gives K^even_D = 0 for all D <= 33. The odd block at D is kappa times the even block at D - 1 (Verdict 4), so
K^odd_D = 0 for D <= 34. A pure form of degree 34, if any, is kappa-even. Missing for ACCEPTED: a second prime or
engine. The affine-line elimination HAFFW found nothing at 184 GB, and D = 33 alone needs a 744 GiB block. Not worth
asking for: CERTH is not built.

**What it means.**
- Open question 3 is answered as the lane's request foresaw (README, "No form up to 33"): D_H >= 34, beyond the probe
  as built. At 34 the kappa-even block is 931,311 x 484,513 (dense 841,354 x 394,556, 1,237 GiB at 32 bits).
- Aside: the guard counts the allocation, but the peak RSS at 33 was 460 GiB (sacct 482,087,544 KiB; the JOBS row's
  "482 GB" reads KiB as kB), 62 % of the 744 GiB block, since `calloc` pages are touched only as rows fill. D = 34 might
  run on a 1.5 TB node in about 8 h (the time grew 1.3-1.4x per degree from 31 to 33). Not worth it.
- On h0 = 0 the line degree is 30 (two lines, Verdict 6) and D_H >= 34: a gap of at least 4. The three-parameter
  core's plane has a gap of 5 (36 to 41). This fits the gap note proposed for 7be14893.
- No earlier verdict changes. Verdict 6 stays CLAIM, and the NO-GO for the dense route does not depend on (H). An exact
  certificate g0^a s0^b kappa^m on h0 = 0 by this route needs degree >= 34.

**Graph.** In the proposed note for d8c90967 (Relation to the graph above), replace "D_H pending (HPROBESEQ)" with:

> D_H >= 34: the kappa-homogenised core has no pure form in (g0, s0, kappa) of degree <= 33. Evidence: a dense probe
> of the kappa-even block at D = 30-33 (job 31528139, mod 65521, one engine); lower degrees and the odd block follow by
> multiplication with t and kappa. CLAIM. D = 34 was not run (dense block 1,237 GiB). `swarm/M138/REVIEW.md`,
> verdict 12.

In the proposed note for 7be14893, add: "On the h0 = 0 core the lines through the origin have degree 30 and the
core's (g0, s0) plane has degree >= 34 (CLAIM)."

**Next steps.** None. The pivot columns `HS_cols_D30..33_p0.txt` stay in the cluster's output directory; they are
not needed while CERTH is not built.
