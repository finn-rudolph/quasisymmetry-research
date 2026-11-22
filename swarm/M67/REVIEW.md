Last updated 2026-11-22 14:33 by the referee of M67's census (cluster-result check of M67/CENQ; Claude Opus 5.5)

# Review of M67: the quadruple census of R9 I24 (prior-art step, p = 29-47; cluster extension M67/CENQ, p = 53-113)

M67 is no lane. Its prior-art check ran the census of R9 I24 at six primes (`PRIOR_ART.md`, `prior/`); on the user's
go the orchestrator ran the same script at 15 more primes (`cluster/README.md`, `cluster/submit_cenq.sh`;
`rounds/R10/JOBS.md`, SUB 11-22 13:42 and OUT 11-22 14:19; logs `rounds/R10/cluster_out/M67_CENQ/M67_<job>.txt`, jobs
30083361-30083375 = p 53, 59, ..., 113). This file, written 22 Nov 2026 as the cluster-result check of M67/CENQ
(`rules/REFEREE.md`), reviews both. The referee's scripts and logs are in `review/`.

Checks done: the census script read line by line; all 21 logs re-read by an independent parser
(`review/ref_census_logs.py`, output `.txt`, seconds); two slices of the cluster run rerun locally at HEAD on cores
16-19 (identical lines); Singular as a second engine at every new triple hit (and the prior step's Singular checks
re-compared with its logs); the reading against M65 REVIEW's outcome table and K54.

## Verdicts

1. **The census script computes what it says** (`prior/i24_census.py`, unchanged since 9c95b73, as are `m46lib.py`
   and `qslib/`). Point set: h0 in 1..(p-1)/2, g0, s0 in 1..p-1, the half of {h0 g0 s0 != 0} that K55's sign symmetry
   needs; the symmetry is asserted exactly on the supports of the nine rows used (parity of the odd jet variables
   s1v, s2v, ni2 plus the parameter degree is constant on each row), and the Singular mirrors agree (verdict 4).
   Specialisation: integer CORE10 coefficients mod p, products below p^2 in int64 (no overflow), checked against a
   pure-Python specialiser (`prior/check_spec_p31.txt`). A hit is an msolve -g 1 answer that is not the unit ideal:
   qslib's parser returns UNIT only for the basis "1" and NO ANSWER for an empty, truncated or malformed output, which
   is retried once and then counted as a failure (none at any prime); the zero lies over the algebraic closure of
   F_p, the parameter point is F_p-rational. The guard (h0 g0 s0) zg0 - 1 is at each point a non-zero constant times
   zg0 minus 1: it changes neither the ideal nor its vdim; h g s != 0 is kept by the point set itself. The cascade is
   sound: every system contains the pair, so a unit pair makes all of them unit; the quadruple contains both triples
   and is run wherever either triple is non-unit (more than needed). CORE10 comes through `m46lib.load_core`, which
   refuses a file whose sha256 is not 6760dd27... and rebuilds a cache that records another hash. Grade: ACCEPTED
   (as a census method). Missing: nothing for a census.

2. **The cluster ran the committed census, completely.** The logs carry no git line; the command line in each log is
   that of `submit_cenq.sh` (commit bc1ee93) verbatim, and the script, `m46lib.py` and `qslib/` are unchanged from
   9c95b73 to HEAD. Two slices rerun at HEAD reproduce the cluster's lines exactly: p = 53, h0 in 1..3 (8112 points,
   220 s on 4 cores; HIT lines (1, 20, 22), (3, 50, 4) identical, no other hit) and p = 67, h0 in 17..19
   (13 068 points, 483 s on 3 cores; 7 HIT lines identical, among them the tripA hit (18, 13, 6) and the
   tripB hits (17, 6, 45), (19, 62, 62), quadruple unit at each) (`review/ref_rerun_p53_h1-3.txt`,
   `ref_rerun_p67_h17-19.txt`). The CORE10 pin held: `load_core` raises before the first point otherwise, and every
   job ran its points and exited 0. Every log is complete: sacct COMPLETED 0:0, no restart; header with the point
   count (p-1)/2 (p-1)^2; progress lines to the end; `# done` with that count and 0 msolve failures; four SUMMARY
   lines, the LIST lines and the vdim line equal to what the HIT lines give; rc=0; no FAIL line; every status unit
   or basis (`review/ref_census_logs.txt`). Grade: ACCEPTED (the logs say what the OUT row reads).

3. **The OUT row's totals are right**, with one correction: 5 032 228 points of the half (10 064 456 of F_p^3), 0
   msolve failures; quadruple tested at 11 points, 0 hits; pairs 17-68 per prime (619); tripA (8, 5, 6) 1 hit at each
   of 67, 71, 103, 107, 113; tripB (8, 5, 9) 4 at 67, 1 at 71 and 97; 15 210 s of elapsed time x 32 cores = 135.2
   core-h. Peak memory is 0.64-1.62 GB (batch MaxRSS; 1.62 GB at p = 113), not "about 1 GB". The prior step's table
   (`PRIOR_ART.md`, Result) is reproduced exactly from its logs (165 516 points, pairs 104, tripA 2, tripB 4, quadruple
   6 tests, 0 hits, 0 failures). Over the 21 primes: 5 197 744 points of the half (10 395 488 of F_p^3), pairs 723,
   tripA 7, tripB 10, quadruple 17 tests, 0 hits. Grade: ACCEPTED (counts).

4. **Second engine.** Singular `vdim(std(.))` through the prior step's `prior/sing_check.py` (own reader of the raw
   CORE10 JSON, whose sha256 it prints; own specialiser and writer; no qslib, msolve or numpy; fault-injected in
   `prior/sing_fault.txt`) at all 11 new triple hits, one other pair hit and one census non-hit at each of the six
   primes with a triple hit, each point with its sign mirror: 23 points, all agree with the cluster's stage9, pair,
   tripA, tripB and quadruple answers, and every mirror gives the same vdims (5.5 min on one core;
   `review/ref_sing_check_cenq.txt`, compared by `review/ref_cmp_sing.py`, `ref_cmp_sing.txt`). The prior step's 28
   Singular points agree with its logs too (re-compared the same way). So every quadruple answer of the census
   (all 17) is confirmed by a second engine. Grade: ACCEPTED (cross-check).

5. **Main result.** No common zero of core[0..4], core[5], core[6], core[8], core[9] at any F_p-point with
   h0 g0 s0 != 0 at the 21 primes 29-113: CLAIM (census). Reading (M65 REVIEW, last section): no curve of quadruple
   zeros (it would lie in the pair set, whose about p/2 points per prime are all non-quadruple) and no recurring
   point. One generic sign-symmetric Galois orbit of quadruple zeros would be missed at all 21 primes with probability
   about 0.61^21 = 3e-5 (K54's 39 % per prime), or (2/3)^21 = 2e-4 at the rate measured on the triples (verdict 6);
   heuristic. Blind spots: parameter points that are not F_p-rational; orbits whose Galois group rarely fixes a point;
   h0 g0 s0 = 0 (of which (i) needs h0 = 0, its open guard locus; g0 = 0 and s0 = 0 are outside (i)); 29 and 41 are
   bad primes of the cover (535 sheets). Evidence that (i) holds without the jet-dependent F5, never a proof; a proof
   is the K63 elimination, not more primes. Graph: fact 09dced9c.

6. **The controls behave as the count predicts.** Pairs: 723 hits, every one with pair vdim 1 (one simple jet); per
   prime about p/2 in the half (53-113: 619 against the sum of p/2, 632.5; per prime 0.58-1.20 times p/2), as for a
   curve with on average one absolutely irreducible component defined over F_p. Triples: 0-5 hits per prime in the
   half, no growth with p (6 at 29-47, 11 at 53-113, where a curve would give 26-57 per prime), each of vdim 1:
   isolated points. Both triples are seen at 7 of the 21 primes (33 %), with 0.33 and 0.48 hits per prime, near the
   39 % and 0.5 of one generic sign-symmetric orbit (K54); tripA has a certified real zero (fact d3459ac5), so this
   is the census's detection rate measured on a finite set known to be non-empty. CLAIM (the counts are exact
   readings of the logs; the reading is heuristic).

7. **Consequence for (i).** At every point of the census the stage-10 rows of CORE10 have no common zero: (i) at
   stage 10 at every F_p-point with h0 g0 s0 != 0 at the 21 primes 29-113, relative to CORE10: CLAIM (census). The
   nine rows are a subset of CORE10's 19, and CORE10's pivots are monomials in (h0, g0, s0), invertible off
   h0 g0 s0 = 0. M41's census of (i) (primes 31-73, g0 s0 != 0, h0 = 0 included) went through qexp's exports and its
   own engines; this one goes through CORE10 and extends the primes to 113. Graph: a CLAIM entry on 73f54d5f.

8. **Unexplained: the triple (8, 5, 6) vanishes mostly over the escape locus D.** 5 of its 6 hits at the 19 good
   primes lie over points whose stage-9 fibre has vdim < 536 (M68's D; vdims 535, 535, 535, 535, 534 at p = 37, 67,
   71, 103, 107; 536 at 113), against 139 of 693 pair hits (20 %); binomial tail 0.002 (post hoc, small numbers). None
   lies on M31's four drop planes or on 5g0 = 12h0, 5g0 = 12s0. tripB: 4 of 10 (tail 0.12), two on 2h0 + s0 = 0.
   CLAIM (an observation in the data); R10 IDEAS U19.

## Errors and overstatements

1. `rounds/R10/JOBS.md`, OUT 11-22 14:19: "peak about 1 GB": the batch MaxRSS is 0.64-1.62 GB (verdict 3). Nothing
   else in the row is wrong.
2. Fact d3459ac5 carried the census as "CLAIM, M67's prior-art check, unrefereed" with its numbers; it now points to
   09dced9c (one home per fact).
3. Not an error, a unit to keep in mind: `PRIOR_ART.md` and `cluster/README.md` give the pair control as "about p
   hits per prime", the full count in F_p^3; the logs and the OUT row count the half (about p/2).
4. The logs' SUMMARY lines call "vdim 536 and off the four drop planes" generic: right at 53-113 (536 is the largest
   and the majority stage-9 vdim among the pair hits at every one of these primes), wrong at 29 and 41 (known;
   `PRIOR_ART.md`, `prior/summary.txt`).

## Graph changes

`swarm/sw facts check` passes (0 errors; 1 warning, the known one on 0e3b3ff8).
- New: 09dced9c "F1..F4 have no common zero on the stage-9 cover (M67)" (side result, group Q2, tags AX, census;
  status open): one CLAIM entry (verdict 5; the reading in its note) covering every F_p-point with h0 g0 s0 != 0 at
  the 21 primes, depends on CORE10 and msolve, checked by Singular; placed after d3459ac5 in `layout.toml`.
- 73f54d5f "(AX)(i)": new CLAIM entry (verdict 7), covers every point of F_p^3 with h0 g0 s0 != 0 at the 21 primes,
  through the subsystem of CORE10; status unchanged (partial).
- d3459ac5 "Real common zeros of three stage-10 rows in D_ell (M65)": body only, the census sentence replaced by a
  pointer to 09dced9c (Errors 2); statement, status and evidence unchanged.

## Knowledge changes

- K54 (`methods.md`, index line): Lesson adds the detection rate measured on finite sets known to be non-empty (7 of
  21 primes) and the cost of a 9-row point (0.1 s); Scope adds the quadruple census at 21 primes; Evidence adds this
  review.
- K66 (`mathematics.md`): the census sentence of Scope now says "F_p-points at 21 primes" with a pointer to 09dced9c
  (it said "over the closure of F_p at six primes").
- `attempts.md`, (AX)(i): the M67 line rewritten (21 primes, 5.2 M points, controls, fact pointer); "Not tried" no
  longer lists the census at 15-25 primes (done).
- `review_log.md`: section "Cluster-result check of M67/CENQ (22 Nov)", one row per entry.

## Ideas and unexplained observations

- `rounds/R10/IDEAS.md` U5: Observation now names the 21 primes and fact 09dced9c; State adds the extension and the
  triples' detection rate. Still unexplained.
- `rounds/R10/IDEAS.md` U19 (new): verdict 8.
- `rounds/R9/IDEAS.md` I24: its pointer (`PRIOR_ART.md`, `prior/summary.txt`, M65 REVIEW) is right; R9 is closed, so it
  is unchanged; the new state is in R10 U5.
- R10 I17 (smaller subsystems; the line test of core[0..4] + core[5, 6, 8, 9] against the full CORE10) is untouched:
  the census makes the subsystem a better candidate but does not test its cost.

## Open ends

None pending. Optional next steps, none needed for the census: the line test of I17 (seconds per line locally); U19's
tests.
