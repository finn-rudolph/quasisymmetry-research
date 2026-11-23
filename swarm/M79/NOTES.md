Last updated 2026-11-23 11:53 by M79 (Claude Opus 5.5)

# M79 NOTES

Status (11:20): cluster ORBIT interim copy (orchestrator, 11:15-11:17) in scratch/cl/bfs_s11..s14: |K| = 26256,
25368, 99662, 10253 (s13 at 61.6 min; s11, s14 preempted and resumed). Saturation fits (satfit.py, satfit_1115.txt):
s13 D_h ~ 2.2e5; s11 1.1e5, s12 1.2e5, s14 1.35e5 (shorter K ranges). Merge of everything running (merge_1117.txt).
Local C until 11:48, E until 11:44. Next copy at about 11:55: final merge, result.md, stop by 12:20.

## Setup

- Cores rebuilt into swarm/M79/scratch/tmp by `swarm/M79/tools/build_cores.sh` (2 min; copy of M70's oddcore_q.py
  writes its json summary into scratch). sha256: evencore_q.pkl 95c0ce3f..., Ncore_q.pkl 414eb6a9..., oddcore_q.pkl
  f5c5ac4b..., qmodel.pkl f2ff3ec5... (scratch/build_cores.log).
- Start point: `swarm/sw run M79 swarm/M79/prior/start.py swarm/M79/scratch/tmp` -> scratch/tmp/start_ET1.npy.

## Done

- etfast.py: same system as prior/etsys.py (agreement 1e-15 relative, selftest), 0.7 ms per F, J, Fh (prior 1.4 ms):
  one real sparse product with 8 columns. Plane family G(Y; p), Y = (X, h), p = (a, b, c, d): a h + b g + c s = d.
- trk.py: Hermite predictor + Newton step control (target first update 1e-4, max 1e-3, contraction <= 0.1); 2-3
  evaluations per step. test_trk.py: real arc to h = 1.49926 gives (g, s) = (5.06898, 1.47252) (= prior and M65), 20
  steps; turning-point loop gives prior's new point (1.8121+4.4466i, 2.0142+0.5476i), residual 3.5e-17, 0.95 s; its
  reverse returns (4.6e-11); 6 random triangles: 1 moved, 4 stay, 1 fail; median 85 steps, 0.15 s.
- Failure seen: triangle edge near h = 0.61-0.09i, scaled cond 8e8 (noise floor above the 1e-6 Newton cap).

- bfs.py test (scratch/bfs_t1, 4 min, 4 workers, seed 1, 8 triangles, |p - 1| in [0.2, 3]): 247 tasks, stay 147,
  known 9, new 69 (+68 conjugates), fail 22; |K| = 138 verified points (residual <= 1e-14 relative), growing about 30
  per minute; failures took 53 % of the time (mean 19 s) and came from the two loops reaching Re h < 0 (edge 0.24 from
  h = 0): loops now avoid h = 0 by 0.3, lassos around 0 at radii 0.35, 0.7; first attempt capped at 4000 steps.
- Endpoint check: Newton updates at the float64 noise floor stay at 1e-11..1e-9 (as in prior/start.txt), so the check
  is: residual <= 1e-14 relative to the term scale, last update < 1e-8, scaled cond < 1e13.

- bfsA (seed 2, 10 triangles avoiding h = 0, 2 lassos): the start stayed under all 9 tracked loops and 3 failed
  (both lassos, and a triangle reaching 0.05+0.63i): orbit {start} with holes. Diagnosis (scratch/diag2.py): on the
  0.7-lasso the sheet runs toward s = 0 near h = 0.08+0.70i (s 0.82 -> 0.36) and fails: the chart pivots are
  h^a g^b s^c, so the kernel form degenerates at g s h = 0; bad points in the h-plane. Fix: detours (a failing edge
  is replaced by two edges through its midpoint displaced by 0.25 |b - a|, left then right, depth <= 2): any path in
  the h-plane minus the bad points keeps the endpoint in the start's monodromy orbit. The tighter retry was dropped
  (rescued 3 of 27 failures).

- Independent evaluation (crosscheck_point.py; numerical, internally checked): the full jet rebuilt from the 5 core
  coordinates by M70's back-substitution, then M56's raw Q-model in complex float64 (28 even conditions, full 28 x 32
  odd matrix): at the start and at three new complex points of bfs_t1 (1, 2 = conjugate pair, 5): even residual
  1e-12 (start) / 1e-14, rank C = 26 (sv27/sv26 1e-10..3e-10), v from q = M70's v, "v in Pi" residual 1.6e-15..3.8e-15;
  controls: v_u x 1.001 gives 4e-11..5e-10, g + 1e-3 gives even residual 6e-5..3e-4. Log: crosscheck_t1.txt.
- check_moves.py on bfs_t1 (16 moves, 8 stays; log check_moves_t1.txt): reversed loops 16/16 return to the start;
  reruns at half the step tolerances 16/16 same endpoint, stays 8/8.
- HC.jl (Julia 1.12.1, HomotopyContinuation 2.23.0): hc/export_terms.py, hc/hc_build.jl (system from the same 130727
  terms; InterpretedSystem); timing test running.

- 10:14 statistics (stats.py, overlap.py; logs stats_1014.txt, overlap_1014.txt; heuristic):
  - no injectivity violation of any loop's permutation in either run (0 collisions: no sign of path jumping);
  - within a run, landings on known points other than cycle closures ("cross hits") give D_h ~ 650 (t1, 8 hits) and
    ~1180 (B, 37 hits);
  - but independent runs barely overlap: prior (23 points), t1 (138), B (383), dry run s99 (13) share only the start,
    except one conjugate pair shared by s99 with t1 and with B. Uniform sampling with zero overlap of 137 and 382
    points would mean D_h > ~1.7e4 (95 %). Reading: within-run cross hits are structural (relations among a run's own
    loops, e.g. commuting loops around disjoint branch points close squares), so the within-run estimator is far too
    low; the fibre looks large. Lower bound so far: union of the sets (merge.py).
- Lassos cost: in B 25 of 33 failures are on the two lassos; failures took 63 % of B's time. bfs.py options for
  further local runs: --nolasso --maxsteps=N --depth=D.
- HC.jl: ModelKit's symbolic build of the 130727-term system passed 9.6 GB RSS within 3 min (killed, my PID): not
  usable locally under 3 GB in this form.
- Cluster ORBIT submitted 10:09 (jobs 30203976-79, checkout fb24c07); interim copies asked for 11:15 and 11:55.

- bfsB per-loop rates (16 loops, about 40 tasks each): loops reaching into Re h < 0 (vertices -0.52-0.86i,
  -0.92-1.14i, -0.57+1.23i, -0.04-1.58i) move 57-90 % of points with 2-7 % failures; loops confined to Re h > 0.4
  move 5-27 %; lassos around 0 move 54-70 % but fail 30-36 % (15-19 s per task). Branch points concentrate around
  h = 0 and to its left (the chart degeneration h g s = 0).
- probe.py (fresh random loops, |p - 1| in [0.2, 3], on random points of M = bfsB's K at 10:16, |M| = 447; log
  probe_B1.txt): 120 loops: stay 84, fail 2, moved 34, recaptured 2 (5.9 %): D_h ~ 7600 (heuristic, biased low;
  Poisson range about 2e3..6e4 with 2 recaptures).

## Dead ends

- probe B2 (probe_B2.txt; 240 fresh loops around h = 0, |p| in [0.5, 2.5], on M = bfsB's final K, |M| = 549):
  stay 75, fail 10, moved 155, recaptured 7 (4.5 %): D_h ~ 1.2e4 (Poisson 95 % for 7: 5.9e3 .. 3.0e4; heuristic,
  biased low). 148 new verified points in scratch/probe_B2.npy (for the union).
- bfsC at 9.5 min: |K| = 679 (about 70 per minute), within-run cross-hit estimate 4500 (10 hits); overlap C & B = 5
  (with the start): Lincoln-Petersen about 4.5e4.
- check_moves on a 10:28 snapshot of bfsC (check_moves_C.txt): reversed 16/16, half step 16/16, stays 6/6.
- crosscheck_point.py on 8 random points (3 of B, 3 of C, 2 of probe_B2; crosscheck_2.txt, points in
  crosscheck_2_points.txt): raw even residual <= 1.9e-14, rank C = 26 at all 8, "v in Pi" residual <= 5.4e-15
  (controls v_u x 1.001: 9e-13 .. 1.8e-8; g + 1e-3: even residual 6e-5 .. 1e-3).
- overlaps at 10:31 (overlap_1031.txt; sets: prior 23, t1 138, B 549, C 906, probe_B2 148): beyond the shared start,
  t1&C 2, B&C 4, prior&C 1, all other pairs 0. Pooled Lincoln-Petersen (sum of |A||B| over pairs about 9.7e5, 7
  shared points): D_h ~ 1.4e5 (Poisson 95 % for 7: 6.7e4 .. 3.5e5; heuristic: uniform-sampling model; runs from the
  same start overlap more than uniform samples, so this is low if anything).
- Verification criterion: the last Newton update of a verified point sits at about 1e-15 x cond (scaled cond up to
  1e9 seen): the old "update < 1e-8" rejected good points (residual 5e-17..3e-16): 41 of 2198 stored points on
  re-verification, and in the runs B 17, C 32, D 8 of the "fail" tasks were such rejections (holes, never false
  points). bfs.verify now uses update <= min(1e-6, max(1e-8, 2e-15 cond)) (merges and probes from 10:37; running C
  and D keep the stricter old check). merge.py --conj adds conjugates. Union at 10:34 (merge dry run): 2198
  distinct points, smallest pairwise scaled distance 0.098; 14 real.
- Plane-family loops (scratch/plane_test.py; H1 -> P1 -> P2 -> H1, P = H1 + 0.5 complex Gaussian): 8 loops from the
  start: 2 moved (one endpoint failed verification), 1 failed, 5 stayed, 1-11 s each: no better than h-loops at
  this scale; not pursued.
- Real points (realpts.py): 13 distinct real points of the component over h = 1 among 1876 points at 10:33; 4 in
  D_ell = {g (g - 4h + 4s) > 0}: M65's and (g, s) = (-0.19167, 0.01713), (-0.05445, -0.52509), (1.40426, 0.69295).
- probe P3 (probe_P3.txt; 10:38-10:55; 240 fresh loops around h = 0, seed 23; M = t1, B, probes B1, B2, prior: 887
  points; O = C and D at 10:38 minus M: 1744 points): stay 60, fail 6, moved 174: 7 back in M (D_h ~ 2.2e4, exact
  Poisson 95 % 1.1e4 .. 5.5e4; same-set, biased low), 0 in O: cross-run D_h > 8.2e4 at 95 % (uniform landing model).
- probe P4 (probe_P4.txt; 10:56-11:10; seed 24; M = t1, B, probes B1, B2, P3, prior: 1053; O = C, D at 10:56 minus
  M: 3603): stay 58, fail 4, moved 178: 5 back in M (D_h ~ 3.7e4, 95 % 1.6e4 .. 1.2e5), 4 in O: cross-run D_h ~ 1.6e5
  (exact Poisson 95 % 6.3e4 .. 5.9e5).
- Run E from 11:10 (34 min, 1 worker, seed 6, as C) for the final pooled overlaps.
- Cluster ORBIT interim (11:15): s13 (|p - 1| in [0.5, 6]) grows about 1500 points per minute on 62 workers, 1.74 s
  per task; the share of moved landings that hit known points rises 0.13 -> 0.52 as K goes 2k -> 99k. satfit.py fits
  f = b + c K (b: structural returns; the rest uniform): s13 b = 0.128, D_h = (1 - b)/c ~ 2.19e5 (2 se: 2.09e5 ..
  2.31e5; model error larger); s11 1.06e5, s12 1.23e5, s14 1.35e5 (K up to 26k only).
- MERGE 11:17 (merge_1117.txt; local t1, B, C, D, E, probes, prior + cluster s11-s14 interim): union 133886
  distinct points (from 337754 with duplicates and conjugates), closed under conjugation, 802 real; random sample of
  1500 re-verified: all pass, largest residual 2.0e-16; smallest pairwise scaled distance 2.87e-3; smallest |g|
  3.1e-4, |s| 1.7e-6 (22 points with |s| < 1e-4, 24 with |g| < 1e-3, 205 with max |X| > 1e6). D_h >= 133886
  (numerical). Pooled Lincoln-Petersen over all pairs: sum |A||B| = 8.55e9, 41033 shared: D_h ~ 2.08e5 (Poisson
  95 % 2.06e5 .. 2.10e5; bias downward: locality, unequal catchability); pairwise 1.6e5 .. 4.0e5.
- Real points of the 11:17 union (realpts_1117.txt): 802 real, 331 in D_ell. crosscheck_point.py on 3 random real
  D_ell points (crosscheck_real.txt, crosscheck_real_points.txt): even residual 1.2e-15, 1.1e-14, 1.4e-12; rank C =
  26; "v in Pi" 1.4e-14, 8.6e-16, 1.5e-15 (controls 1.9e-9, 1.3e-10, 4.3e-12).
- satfit on s13 with K cut-offs 2k..60k (satfit_s13_kmin.txt): D_h 2.19e5 .. 2.35e5: stable.
- verify_all.py on the whole 11:17 union (verify_union_1117.txt, 1726 s): 133840 of 133886 pass; 46 fail only the
  last-update test at the noise floor. D_h >= 133840 (numerical, every counted point re-verified).
- Local runs ended: C 6465 points (11:48), D 1118, E 627; none closed.
- HC.jl second engine: DEAD locally. Loading HomotopyContinuation takes 0.48 GB and reading the 130727 terms 0.58
  GB, but ModelKit's symbolic construction of the 41 base polynomials (poly_from_exponents_coefficients, SymEngine)
  passed 2.5 GB within 10 s (watchdog kill; scratch/hc_test2.log, hc_watch.log); the first attempt (full kernel form)
  reached 9.6 GB in 3 min. The auxiliary-variable form (hc/hc_build_aux.jl: N entries as 36 extra unknowns, no
  expansion) does not help since the base polynomials themselves are the problem. Would need a cluster node (64 GB)
  or a custom AbstractSystem with taylor! (not attempted).
- Real points: the runs contain 11 distinct real points of the component over h = 1 besides M65's (scratch known.npy
  files; listed in result.md at the end).

## Next steps

- 11:17 (bfsD ends): cross-run probe P3: `swarm/sw run M79 swarm/M79/probe.py swarm/M79/scratch/tmp M.npy 240 1 23
  swarm/M79/scratch/probe_P3.npy 0.5 2.5 0 --other O.npy` with M = union of t1, B, probes, prior and O = C and D
  (write both with merge.py --out). Landings in O estimate D_h with little locality bias.
- 11:48 (bfsC ends): `swarm/M79/final.sh` (merge --verify --conj of everything incl. scratch/cl/ copies, overlaps,
  stats, real points; logs final_*.txt). Then result.md (draft in place, [..] to fill), sync, stop.
- If the cluster copies arrive (scratch/cl/bfs_s<seed>/): final.sh picks them up.
