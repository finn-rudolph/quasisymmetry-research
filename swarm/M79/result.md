Last updated 2026-11-23 12:06 by M79 (Claude Opus 5.5)

# M79 result: the fibre of E_T over h = 1 by numerical monodromy

Lane M79 (measurement), 11-23 09:44-12:20, cores 8-11, plus the cluster request ORBIT (4 x 62 cores). Question
(MISSION.md): D_h, the number of points over h = 1 of the component of E_T through M65's certified real jet, at least a
decision between D_h <= ~2000 (route 1 feasible) and D_h > 5000 (route 1 priced out). Evidence words of
`rules/COMMON.md`. Final numbers: merge of the local runs with the cluster's second interim copy (11:55), Sec. 3.6;
numbers marked (11:17) come from the first copy.

## 0. Answer in brief

1. **D_h >= 183889 (numerical).** 183952 distinct points of the fibre over h = 1 of E_T's component through M65's
   jet (M70's 11 x 11 kernel form, float64), reached from the certified jet by numerical monodromy in the h-plane
   (local runs and the cluster request ORBIT); every point verified when found (Newton at h = 1, residual <= 1e-14
   relative to the sum of |terms| of each equation, regular), and the whole union re-verified afterwards point by
   point: 183889 pass (`verify_union_final.txt`, 530 s on 4 cores; the 63 others fail only the last-update test at
   the float64 noise floor); closest pair at scaled distance 2.9e-3 (identification threshold 1e-6); closed under
   complex conjugation.
   **Route 1 is priced out**: the panel's kill line (D_T > ~5000; D_T >= D_h) is exceeded more than 30 times;
   lifting the section would cost at least 1.8e5 x 7-30 core-min = 2e4-9e4 core-h on this component alone.
2. **Estimate: D_h ~ 2.3e5-2.5e5 (heuristic; likely range 2e5-3e5).** Two independent estimators agree: the
   overlaps of independent orbits (pooled Lincoln-Petersen 2.31e5 over all pairs of 14 sets, 85951 shared points)
   and the saturation of the largest orbit (cluster seed 13, 145400 points: the share of landings on known points
   rises from 0.13 to 0.66; linear fit 2.48e5). Both are biased low if anything (Sec. 3.4). Small-sample statistics
   (single walks, probes) gave 650-1.6e5 and are not usable here (Sec. 3.3). Fable's Porteous count (1e5-1e6) has
   the right order; route 1's 126-500 does not.
3. **Tracker**: 100 times faster than the prior check (median 0.15 s per triangle loop against 27 s; 0.7 ms per
   evaluation against 1.4 ms, 2-3 evaluations per step against 6-7); reliable on every test made: reversed loops
   32/32 back at the start, half-step reruns 32/32 on the same point, no loop ever sent two points to one point,
   15 points (the start, 11 complex, 3 real) evaluated independently in M56's raw Q-model (full jet, 28 x 32 odd
   matrix): all on E_T with rank C = 26.
4. **By-product: 1130 real points** of the component over h = 1 (numerical), **434 of them in D_ell**
   (`final_realpts.txt`; three checked in the raw Q-model): seeds for the real atlas (panel route 2). E_T(R) meets
   the plane h = 1 in more than a thousand points of this component alone.
5. HomotopyContinuation.jl could not serve as second engine locally: the symbolic build of the 130727-term system
   exceeds the memory budget (2.5 GB within 10 s). The independent check is the raw Q-model evaluation.

## 1. The tracker (item 1)

Files: `etfast.py` (evaluation), `trk.py` (tracker), `test_trk.py` (checks; `test_trk.txt`), `bfs.py` (orbit driver),
`probe.py`, `stats.py`, `overlap.py`, `merge.py`, `satfit.py`, `verify_all.py`, `check_moves.py`,
`crosscheck_point.py`, `realpts.py`, `final.sh`; `tracetest.py` (written, not run to the end); cores rebuilt by
`tools/build_cores.sh` (copy of M70's oddcore_q.py writing its json into scratch).

- Evaluation (`etfast.py`): the same 41 base polynomials (EC9, N_ij; 130727 integer terms < 2^53, exact in float64) as
  `prior/etsys.py`, agreement 1e-15 relative (selftest); one real sparse product with 8 columns instead of four
  complex mat-vecs: 0.71 ms per (F, J, F_h) against 1.43 ms. Plane family G(Y; p), Y = (X, h), planes
  a h + b g + c s = d; h-loops are p = (1, 0, 0, h).
- Tracker (`trk.py`): cubic Hermite predictor from the last two points and tangents; Newton corrector (at most 3
  iterations, one evaluation and one scaled 12 x 12 solve each; the last Jacobian gives the new tangent); accept when
  Newton converges to max(1e-9, 2e-15 cond) (capped at 1e-6) with first update <= 1e-3 and contraction <= 0.1; step
  factor min(2, 0.9 (1e-4 / d1)^(1/4)).
- Checks (`test_trk.txt`, run under load): real arc h = 1 -> 1.49926 gives (g, s) = (5.06898, 1.47252) (prior tracker
  the same; M65's walk 5.06900, 1.47253) in 20 steps; the turning-point loop gives the prior's new point
  (1.8121 + 4.4466i, 2.0142 + 0.5476i), residual 3.5e-17, 613 steps (0.95 s unloaded), its reverse returns (4.6e-11).
- Speed: random triangles of the prior's distribution: median 85 steps, 0.15 s per loop unloaded (prior: median
  2046 steps, 27 s). In orbit runs: mean 1.7 s per task on the cluster (seed 13), 2-3.5 s locally under load; stays
  0.4-0.6 s, moves about 2 s, failures 10-20 s.
- Bad points: the chart's pivots are integers times h^a g^b s^c (M70), so the kernel form degenerates where h g s = 0;
  a sheet followed around h = 0 at radius 0.7 runs toward s = 0 near h = 0.08 + 0.70i and the track fails
  (`scratch/diag2.py`). A failing edge is replaced by a detour (two edges through the midpoint displaced sideways by a
  quarter of the edge length; another loop of the h-plane minus the bad points, so the endpoint is still in the
  start's monodromy orbit).
- Where the branch points are (per-loop move rates, run B, 16 loops of about 40 tasks): loops reaching into
  Re h < 0 move 57-90 % of the points, loops confined to Re h > 0.4 move 5-27 %; lassos around h = 0 move 54-70 % but
  fail 30-36 %. The branch points of E_T -> h-line concentrate around h = 0 and to its left. Later loops: triangles
  with vertices around h = 0 (|p| in [0.5, 2.5]), edges >= 0.3 from 0, no edge on the real axis (`bfs.py --center0`);
  on the cluster: |p - 1| in [0.2, 3], [0.5, 6], [0.1, 1.5] with lassos (the widest, seed 13, grew fastest).
- Kill criterion of item 1 (10 s per loop, 10 % move rate): passed by a wide margin. The branch points were located
  only coarsely (move rates), not by Newton on F = 0, J_X n = 0.

## 2. Reliability

- Endpoint verification (every endpoint, `bfs.verify`): Newton at h = 1, residual <= 1e-14 relative to the sum of
  |terms| (observed 1e-17..4e-16), scaled condition < 1e13, |Y| < 1e8, last Newton update at the float64 noise floor
  (runs up to 10:40 and the cluster jobs required < 1e-8, which rejected some good points of scaled condition 1e7-1e9:
  holes, never false points; from 10:40, <= min(1e-6, max(1e-8, 2e-15 cond))). Identification at scaled distance
  1e-6; the closest distinct pair in the union is at 2.9e-3.
- Re-verification of the merged unions, point by point (`verify_all.py`): the 11:17 union (`verify_union_1117.txt`,
  1726 s): 133840 of 133886 pass, the 46 others fail only the last-update test at the noise floor (e.g. residual
  3e-17, cond 6e6, update 2e-8); largest scaled condition 8.9e12, largest move of a re-polished point 1.7e-7. The
  final union (`verify_union_final.txt`): 183889 of 183952 pass. The union files `scratch/union_1117.npy`,
  `scratch/union_final.npy` (sha256 in `union_1117.sha256`, `union_final.sha256`) are regenerable by `merge.py` from
  the run directories; the cluster sets are copies of the ORBIT jobs' outputs.
- Reversed loops and half-step reruns (`check_moves.py`; `check_moves_t1.txt`, `check_moves_C.txt`): 32 moves, all
  return to their start under the reversed loop and land on the same point at half the step tolerances; 14 stays
  reproduce.
- Injectivity: no loop sent two points to one point in any local run (`stats.py`; 0 collisions; tasks with detours
  kept apart).
- Independent evaluation (`crosscheck_point.py`; `crosscheck_t1.txt`, `crosscheck_2.txt`, points in
  `crosscheck_t1_points.txt`, `crosscheck_2_points.txt`): the full jet rebuilt from the 5 core coordinates by M70's
  back-substitution, then M56's raw Q-model in complex float64: at the start and 11 new points (3 of t1, 3 of B, 3
  of C, 2 probe points): raw even conditions 1e-15..2e-14 relative, rank C = 26 (sv27/sv26 <= 8e-8), v from q = M70's
  v, "v in Pi" residual 1e-15..5e-15 (controls: v_u x 1.001 gives 9e-13..2e-8, g + 1e-3 gives even residual
  6e-5..1e-3). Internally checked (my code), but an evaluation path independent of M70's cores.
- Failures: 4-8 % of tasks locally (B 5 %, C 6.5 %, D 7.6 %), about half of them verification rejections (above);
  on the cluster 6-11 % (s13 6.3 %), more after restarts. A failed task is a hole in an orbit, never a point.
- Edge cases (11:17 union): 22 points with |s| < 1e-4 (smallest 1.7e-6), 24 with |g| < 1e-3, 205 with
  max |X_i| > 1e6 (largest 8.9e7): near the chart boundary h g s = 0 or near a rank drop of C'; all have g s != 0 and
  are regular; about 0.2 % of the points, immaterial for the bound.
- Data integrity: the 11:55 copy of seed 13 held 746 rows with exactly zero coordinates (unwritten blocks of a file
  copied while the job rewrote it); merge.py drops such rows (Sec. 3.6).
- Scope of the bound: all points are reached from M65's jet by continuation, so they lie on its irreducible
  component unless a path jumped to another component; the reversal and half-step tests (32/32) and the injectivity
  test bound that, and a jump inside the component still lands on a true fibre point.

## 3. The measurement (item 2)

### 3.1 Design

Instead of the prior's random walk (one random loop per step), orbit closure (`bfs.py`, the pattern of
HomotopyContinuation's monodromy): a fixed set of loops, every loop applied to every known point, conjugates added
(h = 1 is real). It gives a verified lower bound growing as fast as the tracker allows, closure if the orbit is small,
and within-run statistics; independent runs (other loop sets, same start) give overlaps; fresh random loops applied
to a marked set give recapture rates (`probe.py`).

### 3.2 Runs

| run | loops | workers, time | points | tasks: stay / moved / fail |
|---|---|---|---|---|
| t1 | 8 triangles, \|p - 1\| in [0.2, 3] | 4, 4.5 min | 138 | 147 / 78 / 22 |
| A | 10 triangles avoiding h = 0, 2 lassos | 3, 0.4 min | 1 | 9 / 0 / 3 (the start moved under none) |
| B | 14 triangles avoiding h = 0, 2 lassos | 3, 15.5 min | 549 | 361 / 350 / 38 |
| C | 14 triangles around h = 0, \|p\| in [0.5, 2.5] | 3, 90 min | 6465 | 959 / 3432 / 316 |
| D | as C, seed 5 | 1, 48 min | 1118 | 525 / 658 / 97 |
| E | as C, seed 6 | 1, 34 min | 627 | 125 / 332 / 23 |
| probes B1, B2, P3, P4 | fresh triangles | 1 | 516 new | Sec. 3.3 |
| prior | random triangles (prior tracker) | | 23 | prior/mono_run1_known.json |
| cluster s11 | 14 triangles \|p - 1\| in [0.2, 3], 2 lassos | 62, 2 preemptions | 36643 (11:55) | |
| cluster s12 | as s11, other seed | 62, 63.8 min, then preempted | 27153 (11:55) | |
| cluster s13 | \|p - 1\| in [0.5, 6], 2 lassos | 62, 101 min | 145400 (11:55) | at 61.6 min: 46485 / 76608 / 8308 |
| cluster s14 | \|p - 1\| in [0.1, 1.5], 2 lassos | 62, 1 preemption | 35037 (11:55) | |

No run closed; every queue held thousands to a million tasks when it stopped.

### 3.3 Single-run statistics and probes (not usable for the size; kept as a lesson)

- Within a run, landings on known points that are not cycle closures ("cross hits"; `stats.py`) give the brief's
  estimator D_h - 1 ~ sum (k - c) / hits: t1 650 (8 hits), B 1680 (59), C 4500 at 9.5 min (10), C 5.5e4 at 65 min
  (111). The estimate grows with the run: the cross hits are mostly structural (relations among one run's loops; only
  2 of 111 are commutation squares of recorded edges), not birthday collisions.
- Recapture probes (fresh random loops on random points of a marked set M; `probe_*.txt`): B1 (M = B, 447 points, 34
  moved, 2 back in M): 7600 (exact Poisson 95 % 2.1e3 .. 6.3e4); B2 (549, 155 moved, 7 back): 1.2e4 (5.9e3 .. 3.0e4);
  P3 (887, 174 moved, 7 back): 2.2e4; P4 (1053, 178 moved, 5 back): 3.7e4. Fresh loops land near their start and M is
  a ball around the start, so these are low.
- Cross-run landings (`probe.py --other`): P3: 0 of 174 landings in the 1744 points of runs C, D: D_h > 8.2e4 (95 %);
  P4: 4 of 178 in 3603 points: D_h ~ 1.6e5 (6.3e4 .. 5.9e5). These avoid most of the locality bias.

### 3.4 The estimate

- Overlaps of independent runs (`merge.py`; `final_merge.txt`, earlier `merge_1117.txt`): pairwise Lincoln-Petersen
  estimates |A||B| / |A & B| (start removed), at 11:17 between 1.6e5 and 4.0e5 for the larger sets (s11 & s12 1.63e5,
  s11 & s13 2.24e5, s12 & s13 2.01e5, C & s13 2.50e5); pooled over all pairs: 2.08e5 at 11:17 (41033 shared points),
  **2.31e5 at 11:55** (sum |A||B| = 1.98e10, 85951 shared points; Poisson 95 % 2.29e5 .. 2.32e5, statistical only).
- Saturation of the largest orbit (`satfit.py`; `final_satfit.txt`, earlier `satfit_1115.txt`,
  `satfit_s13_kmin.txt`): in seed 13 the share f of moved landings that hit known points rises from 0.13 (K = 2k) to
  0.66 (K = 145k), close to linear in K: f = b + (1 - b) K / D_h gives b = 0.153 (structural returns) and **D_h ~
  2.48e5** (fit 2 se: 2.38e5 .. 2.59e5); with the data up to K = 99k it gave 2.19e5 (stable 2.19e5-2.35e5 under the
  cut-off), so the fitted value creeps up as the orbit grows. Seeds 11, 12, 14 (K up to 37k): 1.42e5, 1.24e5,
  1.94e5 (wider, and low for the same reason).
- Biases. Lincoln-Petersen assumes independent uniform samples. Here all orbits start at the same point and grow by
  local moves, and some sheets are easier to reach than others (unequal catchability): both make overlaps larger and
  the estimate lower; the pooled value rose from 1.4e5 (10:31, small sets) to 2.08e5 (11:17) to 2.31e5 (11:55) as the
  sets grew. The saturation fit assumes a constant structural share b; it fits 2k-145k well, but its value also rose
  with K. Intransitivity (a loop set generating a subgroup with a smaller orbit) would show as one seed saturating far
  below the others; seed 13 alone holds 145400 points and still grows.
  **Reading: D_h ~ 2.3e5-2.5e5, likely 2e5-3e5 (heuristic); D_h >= 183889 (numerical).**

### 3.5 Rates

Local runs: stay 15-60 %, moved 40-80 %, fail 4-8 % of tasks (loops around h = 0 move most); 2-3.5 s per task under
load. Cluster seed 13: stay 35 %, moved 58 %, fail 6.3 %, 1.74 s per task, about 1500 new points per minute on 62
workers at K < 1e5.

### 3.6 Final merge

`final.sh` at 11:57 (local runs final, cluster sets as copied at 11:55; logs `final_merge.txt`, `final_satfit.txt`,
`final_realpts.txt`): 746 rows of the s13 copy with an exactly zero coordinate were dropped (744 zero rows and 2
half-zero rows: blocks of known.npy not yet written when the copy was taken mid-save; a computed point never has an
exactly zero complex coordinate). Union **183952 distinct points** (from 505846 with duplicates and conjugates; sha256
of `scratch/union_final.npy` in `union_final.sha256`), closed under conjugation, closest pair 2.9e-3, smallest |g|
2.1e-4, smallest |s| 1.7e-6, largest |X_i| 9.5e7; a random sample of 2000 re-verified: 1999 pass, largest residual
4.4e-16; then every point re-verified (`verify_all.py`, `verify_union_final.txt`): 183889 pass. Pooled Lincoln-Petersen
2.31e5 (above). Real points: 1130, 434 in D_ell. (Earlier: the 11:17 union of 133886 points, re-verified one by one:
133840 pass, `verify_union_1117.txt`.)

## 4. Not done, failed, out of scope

- Item 3 (completion and trace test): does not apply at this size. `tracetest.py` (linear trace on a general pencil,
  12 x 12 plane family) is written; its machinery test was stopped to free the core for a probe: untested.
- HomotopyContinuation.jl (Julia 1.12.1, HomotopyContinuation 2.23.0): loading takes 0.48 GB and reading the terms
  0.58 GB, but ModelKit's symbolic construction of the 41 base polynomials (`poly_from_exponents_coefficients`) passed
  2.5 GB within 10 s (watchdog kill; `scratch/hc_test2.log`); the first attempt (whole kernel form) reached 9.6 GB in
  3 min (killed). The auxiliary-variable form (`hc/hc_build_aux.jl`) does not avoid it. No engine comparison exists.
- Loops through general planes (`scratch/plane_test.py`): 8 loops, 2 moved, 1 failed: not better than h-loops at
  this scale; not pursued.
- Other components of E_T: no complex start point is known; the count is for the component through M65's jet. D_T
  (general plane) >= D_h, not measured. No upper bound on D_h.

## 5. Unfinished runs and pending cluster requests

- Cluster ORBIT (`cluster/README.md`; jobs 30203976-30203979, submitted 10:09, checkout fb24c07): 4 seeds x 62
  workers x 200 min of submitting, resumable; still running at my checkpoint (s11, s14 after preemptions). Their final
  outputs: `$OUT/bfs_s<seed>/`; merge with `final.sh` after copying them to `scratch/cl/`. Nothing in this lane waits
  on them.
- Local runs C, D, E: stopped by their time limits, not closed (queues of 10^4 tasks).

## 6. Next steps

1. When ORBIT ends (about 14:30): copy the four known sets into `scratch/cl/` (not while a job rewrites them, or
   check: merge.py drops zero-filled rows), rerun `final.sh` (merge, overlaps, saturation fits; 1 min) and
   `verify_all.py` (7 min on 4 cores per 1.8e5 points). Seed 13 should approach 2e5 points; its saturation curve
   then pins D_h within perhaps 10 %. If an exact count is wanted: resume seed 13 (resumable) until its queue empties;
   at 2e5 points and 16 loops that is about 3.2e6 tasks, about 25 h on 62 cores; then the trace test (`tracetest.py`,
   2e5 paths, a few core-hours). Not needed for any decision now.
2. The real points: 434 in D_ell (`final_realpts.txt`). Certify a sample by Krawczyk on M65's 56 x 56 system 'ET'
   (`swarm/M65/s9_et_cert.py` pattern) and test stage 10 at each (M65's 13aaadad pattern): many certified points of
   E_T(R) in D_ell; with the tracker, follow their real arcs in h (route 2's atlas, uncertified first). 1-2 h local
   for a sample; the whole set is a cluster job.
3. P31 (plane h = 1 mod 2^31 - 1 by F4, all components): its vdim is at least 183889 from this component alone; P43
   died at 398 GB. I would cancel it unless an exact count mod p is wanted at any price.
4. The tracker as a tool: any square system given as integer term lists (`etfast.py` reads the term table) gets
   0.1-2 s loops; e.g. stage-10 functions along complex loops of E_T, or E_T on other pencils (h = s, M40's lines).
5. HomotopyContinuation.jl cross-check: build on a 64 GB cluster node, or a custom AbstractSystem with `taylor!`
   (half a day).

## 7. What this says about the structure (graded)

- (numerical) E_T's component through M65's real jet meets the plane h = 1 in at least 183889 points;
  (heuristic) about 2.3e5-2.5e5. E_T is a curve of degree about 2e5 or more in (h, g, s), three orders above M70's lower
  bound 126 and route 1's assumption, in line with Fable's Porteous count. A complete plane section is out of reach of
  F4 (P43, P31) and of routine continuation; E_T stays a pointwise filter, and (AX)(i) needs a formulation that does
  not enumerate E_T.
- (heuristic) The branch points of E_T -> h-line concentrate around h = 0 and in Re h < 0, where the chart
  degenerates (pivots h^a g^b s^c) and the odd staircase halves (U20): the sheets of E_T meet there.
- (heuristic) The monodromy acts locally: within one loop set, landings on known points are frequent at any size
  (structural share 13-26 %), so single-walk capture-recapture fails on this curve; only cross-run overlaps and
  saturation measure the size.
- (numerical) Real points are a small fraction (1130 of 183952, 0.6 %) but numerous: E_T(R) crosses h = 1 more than
  a thousand times on this component, 434 of the crossings in D_ell.

## 8. New ideas and unexplained observations

- Idea: orbit closure with conjugation, cross-run overlaps and the saturation curve size a fibre cheaply; on 4 x 62
  cores they found 1.8e5 points of a 2.3e5-point fibre in 100 minutes. Reusable for any square system given as integer term lists.
- Idea: E_T(R) in D_ell has hundreds of points over h = 1: route 2 (real atlas) has many seeds, but also many arcs.
- Unexplained: within-run cross hits are rarely commutation squares (2 of 111 in C): which relations among the loops
  produce them is not known.
- Unexplained: M65's start sheet stays under every loop that avoids Re h < 0 and h = 0 by 0.3 (run A), while other
  sheets move under similar loops.
- Unexplained: seeds 11 and 12 (same loop distribution) have structural return shares 0.12 and 0.26.
