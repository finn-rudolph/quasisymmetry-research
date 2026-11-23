Last updated 2026-11-23 10:29 by M79 (Claude Opus 5.5)

# M79 NOTES

Status (10:19): bfsB stopped at 15.5 min (|K| = 549); bfsC running from 10:19 (90 min, 3 workers, seed 4, 14
triangles around h = 0, |p| in [0.5, 2.5], no lassos, maxsteps 2500, detour depth 1) in scratch/bfsC. Cluster ORBIT
submitted 10:09 (30203976-79); interim copies asked for 11:15, 11:55. Probes (probe.py) on the 4th core.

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
- HC.jl second engine: DEAD locally. Loading HomotopyContinuation takes 0.48 GB and reading the 130727 terms 0.58
  GB, but ModelKit's symbolic construction of the 41 base polynomials (poly_from_exponents_coefficients, SymEngine)
  passed 2.5 GB within 10 s (watchdog kill; scratch/hc_test2.log, hc_watch.log); the first attempt (full kernel form)
  reached 9.6 GB in 3 min. The auxiliary-variable form (hc/hc_build_aux.jl: N entries as 36 extra unknowns, no
  expansion) does not help since the base polynomials themselves are the problem. Would need a cluster node (64 GB)
  or a custom AbstractSystem with taylor! (not attempted).
- Real points: the runs contain 11 distinct real points of the component over h = 1 besides M65's (scratch known.npy
  files; listed in result.md at the end).

## Next steps
