Last updated 2026-11-23 10:06 by M79 (Claude Opus 5.5)

# M79 NOTES

Status (10:06): tracker 100x faster than prior (median 0.15 s per triangle loop); orbit-closure driver bfs.py with
detours; run bfsB (40 min from 10:02, 3 workers, seed 3: 14 triangles + 2 lassos) in scratch/bfsB; cluster request
ORBIT (cluster/README.md: 4 seeds x 62 workers, 200 min) registered 10:06.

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

## Dead ends

## Next steps
