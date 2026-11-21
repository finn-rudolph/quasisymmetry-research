Last updated 2026-11-20 21:50 by the referee of M52 (Claude Opus 5.5)

# M41 review (round 8): census of the exceptional set of (AX)(i) and (ii-a) over F_p

Read in full: MISSION.md, PRIOR_ART.md, result.md, NOTES.md, `census.py`, `mkexport.py`, `summarize.py`,
`sign_symmetry.py`, `ctrl_stats.py`, `ctrl_lines.py`, `line_elim.py`, `axis_line_test.py`, `confirm.py`,
`cluster/census_job.sh`, `cluster/README.md`; `qslib.engines.axis.lin_elim`; the summaries CEN1, CEN2, CEN4 (finished
after the lane stopped), CEN5 and the JOBS rows M41/*; M31 NOTES (the exporter), X37 and M40 REVIEW, STATUS, K7, K8,
K20, K24, K40, K42, K45.
Reruns on a scratch copy (`qslib`, `swarm/M41`, `swarm/M31/qexp.py` in `.../scratchpad/ref_M41/repo`), cores 4-7,
every process under 1.5 GB, all finished (one stage-9 probe stopped by PID after 4 points):
- `mkexport.py iia | iib | i`: byte-identical to the lane's sha256 (15 s, 2 s, 44 s).
- `sign_symmetry.py`: same output (3.7 s). My own check by evaluation: see verdict 6.
- `census.py` at 10 points of the local censuses: (ii-a) mod 53 at (5,17), (20,33) (route core), (1,37) (raw, on
  16 h0 + g0 = 0), (1,5) (raw, on the prime-dependent guard g0 = 5 h0), (0,7) (sub0); (i) mod 31 at (2,5,7), (2,5,2)
  (h0 = s0), (2,5,27) (2 h0 + s0 = 0), (1,6,1) (core), (0,3,4) (sub0). Same routes and answers (all unit) as the lane's
  files; 40 s per run.
- Sensitivity of the core route (never exercised by a hit of (ii-a) or (i)): `census.py --L 9` mod 101 through the
  core of the same exports: (ii-a) (5,17), (20,33): NOT, vdim 338 for nr2 and ni2; (1,6): 337; (i) (2,5,7): NOT,
  vdim 536; (1,6,1): 535. These are M31's degrees; the raw route agrees. So the core route can say NOT.
- Independent route (my `indep.py`): `qslib.engines.axis` (M35's generator, not M31's exporter), my own Singular
  writer from the term dictionaries, Singular `std` with Rabinowitsch (no `qslib.msolve`). Stage 10: (ii-a) mod 53
  (5,17) core, (1,37) raw, (1,5) raw, (0,7) sub0: nr2 and ni2 unit at all four (100-280 s each); (i) mod 31 (2,5,7)
  core: unit; (0,3,4) sub0: unit (46 s in Singular). Discriminating (do h0, g0, s0 mean the same in both engines?):
  (ii-b) stage 9 mod 113 at the control hit (27,20): NOT, vdim 1; at (27,21): unit (as the lane's `confirm.py`);
  (i) stage 9 mod 31 at (2,5,27) (on 2 h0 + s0 = 0): NOT, vdim 533, the census's degree there (535 at other points
  mod 31); (ii-a) stage 9 mod 53 at (1,5) (on the prime-dependent guard): NOT, vdim 337, as the census.
- Coverage (my script over the JSON lines): see verdict 1. `ctrl_stats.py`: 56 of 143 primes, mean 0.98, as stated.
- Control eliminant at a prime with hits: `line_elim.py --part iib --p 113 --L 9 --line h0=t,g0=-16*t` (568 s,
  1.1 GB): msolve finished, then the script CRASHED while extracting the F_p-roots (error 1 below). Parsed from the
  msolve output by hand: degree 248, even, factors 1, 1, 2, 2, 10, 10, 222, roots t = 27, 86 = exactly the census hits
  at 113 (line and plane).

## Verdicts

1. **What a census point tests** (`census.py`, `lin_elim`). At P = (h0, g0[, s0]) in F_p^2 (F_p^3) with g0 != 0
   (s0 != 0): M31's raw conditions of stage <= L, reduced mod p and specialised at P, linearly eliminated, then nr2
   and ni2 tested for radical membership (Rabinowitsch, msolve `-g 1`), resp. the unit test for (i). That is exactly
   "P lies in E_L of the system reduced mod p", over the algebraic closure of F_p in the jet variables. **Correct.**
   - The export's own pivots are g0 times constants with primes 2, 3, 5, 7 only (M31 NOTES 07:58; prior art item 7):
     valid on the hypothesis g0 != 0 for p >= 11. Reduction mod p can only lose generators (a condition that becomes
     zero), which errs toward NOT, never toward a false unit. A fixed algebraic point of E_10 is seen at every prime
     where it is F_p-rational, except finitely many where its jet is not p-integral or nr2 becomes 0 mod p.
   - Core route: `lin_elim` with parameter pivots pivots only on a variable of degree 1 whose coefficient is a
     parameter polynomial, records every irreducible factor of it as a guard and divides only by guards. Off the guards
     every pivot is a non-zero constant at P, so the specialised core has the same variety (graph of the eliminated
     variables); targets and parameters are protected. Points on a guard go to the sub-core on h0 = 0 (`sub0`) or to
     the raw conditions. Skipped: only g0 = 0 (and s0 = 0 for (i)), the hypotheses of (AX). The guard loci that
     symbolic runs could not finish ((i): h0 = 0, s0 = -2 h0; (ii-a): h0 = 0, 16 h0 + g0 = 0) are covered pointwise.
   - Coverage: in every local file the set of points is exactly the expected set (F_p^2 with g0 != 0 at 37-59;
     F_31^3 with g0 s0 != 0), no duplicates; raw-route points are exactly the guard lines (16 h0 + g0 = 0 and at some
     primes one more line, e.g. g0 = 5 h0 at 53). All 26 + 3 + 128 + 15 cluster rows (CEN1, CEN5, CEN2, CEN4) have
     unique-point counts p(p-1), p(p-1)^2 resp. p-1. Point totals 254 294 ((ii-a)) and 1 896 328 ((i)) check.
2. **(ii-a), stage 10, every point of F_p^2 (g0 != 0) at the 25 primes 37-157: nr2 and ni2 in the radical**
   (result.md Sec. 4). **CLAIM, checked** (method read, coverage complete, 5 points reproduced, independent engine
   agrees at 4 points covering all three routes). A census without hit is never more than CLAIM.
3. **(ii-a), stage 10, every point of the lines h0 = 0, 16 h0 + g0 = 0, g0 = h0, g0 = 3 h0 at the 32 primes 211-397**
   (CEN2). **CLAIM, checked** (summary rows complete; same code).
4. **(i), stage 10, every point of F_p^3 (g0 s0 != 0) at the 11 primes 31-73: unit ideal.** **CLAIM, checked** (as 2;
   independent engine at a core and a sub0 point). M40's (R)-failure point (1,3,39) mod 53 is unit here, consistent.
5. **Positive controls.** **Accepted as calibration** (each point mod p).
   - (ii-b), stage 9, line g0 = -16 h0, 143 primes: 140 hits at 56 primes, always +-h0 pairs, all through the core
     route of the (ii-b) export and confirmed by the raw route (files reread). The rate has a sharper reading than
     "about half": for a sign-symmetric orbit with the generic Galois group C2 wr S_124 (248 roots) the number of fixed
     +- pairs is Poisson(1/2), so a prime shows points with probability 1 - e^(-1/2) = 0.393, mean 1; measured 0.39 and
     0.98. Hits = F_p-roots of the eliminant was checked at 101, 107, 109 (none), 32009, 65521 (checker) and 113 (me,
     above); elsewhere only the statistics.
   - (ii-b) over all of F_113^2: exactly (27,20), (86,93), both core route; the independent engine agrees (NOT, vdim 1;
     neighbour unit).
   - In-system (the strongest control): (ii-a) at stage 9 on h0 = 0 has finitely many exceptional g0: 4 mod 101
     (+-25, +-30), and CEN4 26 hits at 8 of the 15 primes 211-283 (+- pairs, vdim 1, nr2 and ni2 both NOT, sub0
     confirmed by raw); at stage 10 the same line has no hit at 101 (CEN1) nor at 211-283 (CEN2). The census sees a
     K7-type finite set inside (ii-a) at about half of the primes, and the K7 pattern holds there at 16 primes.
   - Not exercised by any hit: the stage-10 cores of (ii-a) and (i) (no stage-10 hit is known anywhere). The stage-9
     runs above show the same code on the same exports returns NOT with the right degrees.
6. **Sign symmetry** (`sign_symmetry.py`): every condition of M31's exports (ii-a), (i), (ii-b) maps to +-itself under
   (h0, g0, s0) -> -(h0, g0, s0), a_n, s_j, ni_n -> -a_n, -s_j, -ni_n, nr_n fixed. **ACCEPTED (exact).** Rerun, and
   checked independently by evaluating every condition at a random point and at its image mod 2^61 - 1: 34 even + 21
   odd ((ii-a)), 34 + 21 ((i)), 21 + 16 ((ii-b)), no exception. Consequences (E_L = -E_L; eliminants on h0 = 0 even in
   g0) follow at once. Scope: a property of M31's exporter (the axis engine was not checked; it need not be).
7. **Reading** (result.md Sec. 1, last bullet): "E_10 has no curve or surface component; one orbit like the control is
   missed with probability ~3e-6 ((ii-a)), 0.4 % ((i))". **Heuristic; accepted only with the corrections below.**
   The per-prime model is right for a generic orbit (item 5) and the lane names the cases it does not cover.
8. **DEAD** (result.md Sec. 5): line eliminants in M31's variables exceed 3 GB locally (stage-9 h0 = 0 line in three
   forms, (i) s-line). Consistent with the prior art; scope local 3 GB. Recorded, nothing to grade.

## Errors and overstatements

1. **Bug that threatens CEN3** (`line_elim.py` l. 162 (RUR branch) and l. 194 (`-e` branch), `even_line.py` l. 128):
   `int(-q[0] * pow(int(q[1]), -1, p) % p)` raises TypeError in python-flint 0.9 (nmod % int) as soon as the
   eliminant has a linear factor, i.e. an F_p-root. It never fired in the lane (the 107 eliminant has no root) and
   fired in my 113 run. CEN3 step 1 at 65521 or 32003 will crash after hours of msolve whenever e(g0) has an F_p-root
   (CEN4 rate: about half of the primes), before writing `h0e9_*.json`; steps 2 and 3 then fail on the missing
   `--append` file. Fix: `int(-q[0] / q[1])` (or `(-int(q[0]) * pow(int(q[1]), -1, p)) % p`) in the three places.
   The running jobs hold the old code. The msolve output survives as `line_iia_<P>_L9_h0_0_g0_t_<T>.ms.out` in the
   job's `--work` directory ($TMPDIR) only if that directory is kept. The RUR parsing itself is right (msolve toy
   probes: `P[1][5][1][0][1]` is the eliminating polynomial; the "t separates" test catches reordered variables).
2. result.md Sec. 1, last bullet ("E_10 has no component of positive dimension (a curve ... would give about p
   F_p-points per prime)"): true only for a component defined over Q (geometrically irreducible). A component whose
   Galois orbit has k > 1 conjugates has F_p-points (about p of them) only at primes whose Frobenius fixes one of them:
   probability >= 1/k per prime, about 0.6 for a generic group. And Lang-Weil gives no guarantee at p <= 157 for curves
   of degree above about 4. Correct statement: "E_10 has no positive-dimensional component defined over Q (heuristic);
   conjugate families of components are excluded only in the same probabilistic sense as finite orbits."
3. Same bullet: the miss probabilities are P(no hit at all k primes | one orbit, generic Galois group, Frobenius at
   different primes independent); they are not probabilities that E_10 is empty. Under the worst transitive action on
   n points (regular), detection is 1/n per prime and the census says almost nothing. The numbers must travel with that
   condition (the lane states the exception in the next sentence; keep both together wherever the number is quoted).
4. result.md Sec. 1 and Sec. 3 ("hit exactly the F_p-roots of the known degree-248 eliminant, at 39 % of all 143
   primes"): the root comparison exists at 6 primes (verdict 5); at the other 137 only the hit statistics.
5. result.md Sec. 6 ("CEN4 ... at the 16 primes 211-283"), JOBS rows M41/CEN4 (REQ, SUB, OUT) and the coordinator's
   summary "hits at 9 of 16 primes": 211-283 contains 15 primes; CEN4 has hits at 8 of 15 (26 points). With the local
   101: 9 of 16.
6. result.md Sec. 1 ("(0, 25) ... Singular agrees"): Singular ran on the census's own raw system, i.e. a second solver
   on the same M31 export; the generator-independent leg (axis engine) did not finish there. Minor.

## STATUS changes

In `rounds/R8/STATUS.md`, Finite statements:
- (AX)(ii-a), column mod p, append: "census (M41, stage 10): nr2, ni2 in the radical at every F_p-point with g0 != 0
  of F_p^2 at the 25 primes 37-157, and of the lines h0 = 0, 16 h0 + g0 = 0, g0 = h0, g0 = 3 h0 at the 32 primes
  211-397: E_10 has no F_p-point there; on h0 = 0 stage 9 fails at finitely many g0 (hits at 9 of 16 primes), all
  unit at stage 10 (K7)". Column Missing: "on h0 = 0 over the closure: M41 CEN3 (running)" (keep AXP2h).
- (AX)(i), column mod p, append: "census (M41, stage 10): unit at every F_p-point with g0 s0 != 0 of F_p^3 at the 11
  primes 31-73 (guard loci h0 = 0, s0 = -2 h0 included)".
- Open questions, Q2, append: "Exceptional sets E_10 of (i), (ii-a): no F_p-point at any tested prime (M41, CLAIM).
  Heuristic reading: no component defined over Q; one generic Galois orbit would be missed with probability ~4e-6
  ((ii-a)) resp. ~0.4 % ((i)); orbits with a rarely-fixing Galois action are not excluded."

## KNOWLEDGE entries

### K53. F_p census with a calibrated positive control: where a pointwise statement fails
- Lesson: To locate the exceptional parameters of a finite statement, test every F_p-point of the parameter space at
  many primes (stored symbolic export, mod-p pre-elimination with parameter pivots as guards, guard loci through the
  raw conditions: 0.2-1.3 s per point). A generic sign-symmetric Galois orbit shows F_p-points at 1 - e^(-1/2) = 39 %
  of primes (an S_n orbit at 63 %), so a negative needs 15-25 primes; components defined over Q give ~p^dim points.
- Scope: (AX)(ii-a) over F_p^2 at 25 primes and (i) over F_p^3 at 11 primes, stage 10 (2.2 M points, about 10^3
  core-h, no hit); controls (ii-b) stage 9 (56 of 143 primes) and (ii-a) stage 9 on h0 = 0 (9 of 16). Blind to orbits
  whose Galois group rarely fixes a point (regular action: 1/n per prime); a hit cannot be lifted pointwise (CRT works
  on a line eliminant). A census is evidence, never a proof.
- Evidence: CLAIM mod p (census), heuristic (reading). Source: M41 `result.md`, `census.py`, `REVIEW.md`; added
  2026-11-19 by the referee of M41

### K7 (scope addition)
- Add to Scope: "(AX)(ii-a) on h0 = 0: finite exceptional set at stage 9 (census hits at 9 of 16 primes, +- pairs, one
  jet each), none at stage 10 at the 57 primes tested; (AX)(i) on h0 = 0: stage 9 fails on what looks like a curve
  (about 1/p of sampled points, 7 primes), stage 10 holds at every F_p-point of 11 primes (M41, referee of M41)."

### K54. (AX) systems are odd-even symmetric in the parameters
- Lesson: M31's (AX) conditions are invariant up to sign under (h0, g0, s0) -> -(h0, g0, s0) with a_n, s_j, ni_n
  odd and nr_n even. Every exceptional set is symmetric (hits come in +- pairs), a census needs half the points, and
  an eliminant on a line through the origin is even (chart u = t^2 halves its degree).
- Scope: M31's exports (ii-a), (i), (ii-b) at stages 9-10; the u-chart did not make the h0 = 0 eliminant fit in 3 GB.
- Evidence: exact (supports; referee's evaluation check). Source: M41 `sign_symmetry.py`, `even_line.py`; added
  2026-11-19 by the referee of M41

## Open ends

- **CEN3** (running; (ii-a) on h0 = 0 over the closure at 65521, 32003). First, now: fix error 1 in the cluster
  checkout. A job that ends without `h0e9_<T>_p<P>.json` most likely crashed on it: re-parse its msolve output if the
  `--work` directory still exists (`qslib.msolve` + `nmod_poly.factor`, as in my 113 check), else rerun step 1 with the
  fix; then run steps 2 and 3 by hand. Step 1 is the stage-9 eliminant e(g0) of
  the nr2 != 0 part. Read: it must be even (verdict 6) and its degree should fit CEN4's mean of 1.7 F_p-points per
  prime (about two Galois orbits). Step 2 (stage 10 with e appended, `--unit 1`) unit at both primes, and step 3 (axis
  engine with the same e) unit: E_10(ii-a) does not meet h0 = 0 over the closure, CLAIM at two primes. This rests on
  E_10 being contained in E_9 (true: a stage-10 jet truncates to a stage-9 jet), on t separating in the RUR, and on e
  being complete. Steps 2 and 3 share e, so e is a common mode. Cheapest check of e: run step 1 also at one CEN4 prime
  with hits (229: six hits) and compare its F_p-roots with the census hits. Not unit: the surviving g0 form a factor
  of e; test them at stage 11 and for reality (K8). If step 1 is still running at 12 h, use the u = g0^2 chart
  (`cluster/README.md`).
- **CEN4** (finished): read as in verdict 5 and K7. It is the in-system positive control for the sub0 route at 15
  more primes: the stage-9 exceptional set on h0 = 0 is seen at 8 of 15 primes and vanishes at stage 10 (CEN2).
- Side finding, not in result.md: stage 9 of (i) is NOT unit everywhere on h0 = 0 (M31 NOTES and the lane: "already
  [1] at stage 9", from slices). The stage-9 samples of CEN1, CEN5 and the local F_31^3 run show vdim-1 points on h0 = 0
  at 7 of 11 primes: 10 of about 660 sampled h0 = 0 points, about 1/p. That is the rate of one curve defined over Q in
  the (g0, s0)-plane, not of a finite set (expected about 0.3 hits). Example (0,21,1) mod 31 (NOT, vdim 1, sub0 and raw);
  it is not the line g0 = 21 s0 (the next three points on it are unit; referee). Every F_p-point is unit at stage 10
  (census). So K7 again, with a curve (K20: slices miss it). Cheap next step if wanted: a stage-9 census of (i) on
  h0 = 0 at one prime near 50 (about 2500 points at 20 s, 14 core-h), to fit the curve.
- **Follow-up lane: not recommended** for (AX)(i), (ii-a). More census primes only sharpen a heuristic that is already
  strong for (ii-a), and a census cannot become a proof. What is missing are symbolic statements: X37 AX11R ((ii-a)
  plane, stage 11), M42/M43's (b9) for (i), CEN3 for h0 = 0. Optional, cheap: (i) over F_p^3 at 4-6 more primes
  79-101 using the sign symmetry to halve the points (about 200-400 core-h), which would bring the (i) miss probability
  near 1e-3. Better use of the tool: make the census the standard first test for the finite statements that have no
  symbolic answer yet ((AX0)(i) at stage 10, M48; (AX_p)(ii-b) at stage 10), with a control of the same kind.

## Addendum 2026-11-20 (the referee of M52): CEN3

Cluster-result check of CEN3 ((ii-a) first target on h0 = 0, stage 10, 65521 and 32003), done with the joint referee
of the first target: verdict 12 of `swarm/M52/REVIEW.md` (previous line of this file: "Last updated 2026-11-19 04:14 by
the referee of M41").
- Reading of the four logs in `rounds/R8/cluster_out/M41_CEN3/` correct. Step 1 (chart u = g0^2): eliminant of degree
  1316 = the RUR degree, squarefree, at both primes. Step 2 (stage 10, e appended): unit. Step 3 (`qslib.engines.axis`,
  e(g0^2) of degree 2632 appended): unit.
- Root check at 65521 (the open end above, done at the cluster prime instead of a census prime). I refactored the
  logged coefficients: the only root is u = 13728, i.e. g0 = +-26364. `census.py` at 65521 finds both values as stage-9
  hits (vdim 1, routes sub0 and raw), finds g0 = 1 and 12345 unit, and finds (0, 26364) unit at stage 10. So the
  eliminant's roots are genuine.
- Not done: its completeness (every census hit a root). This needs step 1 at a census prime with hits (229, 251), out
  of local reach; job specification in M52 REVIEW, Open ends 2.
- Grade: CLAIM (two primes); the stage-10 step is checked by two engines, the eliminant's completeness is not.
- Facts changed (by the referee of M52; list in M52 REVIEW, Graph changes): dc3541db (grade CLAIM, completeness
  owed) and b99154b5 (finiteness over the closure). Attempts ledger: the M41 line of (ii-a) rewritten.
