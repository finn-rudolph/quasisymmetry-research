Last updated 2026-11-23 10:57 by M79 (Claude Opus 5.5)

# M79 result: the fibre of E_T over h = 1 by numerical monodromy

DRAFT: the numbers marked [..] are filled in at the checkpoint; NOTES.md holds the current state.

## 0. Answer in brief

1. **D_h > 5000: route 1 is priced out.** [N] distinct points of the fibre over h = 1 of E_T's component through
   M65's real jet, every one verified (float64 Newton, residual <= 1e-14 relative to the sum of |terms| of each of the
   11 equations, regular, pairwise scaled distance >= [..]): **D_h >= [N] (numerical)**, reached from M65's certified
   jet by numerical monodromy in the h-plane (M70's 11 x 11 kernel form). Since D_T >= D_h, the panel's kill line
   (D_T > ~5000) is crossed; route 1 would cost at least [N] x 7-30 core-min = [..] core-h on this component alone.
2. **Estimate: D_h ~ 1e5 (heuristic).** Independent runs (other loop sets, same start) almost never meet: pooled
   Lincoln-Petersen over all pairs [..] (exact Poisson 95 % [..]), under a uniform-sampling model that is biased
   low here. Single-walk statistics are not usable: within one loop set, landings on known points are structural
   (estimates 650-4500 that grow with the run), and fresh loops applied to a marked set land near their start
   (recapture estimate 1.2e4, 95 % 5.9e3 .. 3.0e4, biased low). [P3]. Consistent with Fable's Porteous count
   (1e5-1e6), not with the 126-500 route 1 assumed.
3. **Tracker**: 100 times faster than the prior check (median 0.15 s per triangle loop against 27 s), reliable on
   every test made (reversed loops 32/32 back at the start, half-step reruns 32/32 on the same point, no loop sends
   two points to one, independent evaluation of 12 points in M56's raw Q-model: all on E_T with rank C = 26).
4. **Real points**: [13] real points of this component over h = 1, [4] in D_ell (M65's and three new), numerical.
5. HomotopyContinuation.jl could not serve as second engine: building the 130727-term system symbolically exceeds
   the local memory (2.5 GB in 10 s). Cluster request ORBIT (4 x 62 workers) [state].

## 1. The tracker (item 1)

Files: `etfast.py` (evaluation), `trk.py` (tracker), `test_trk.py` (checks), `bfs.py` (orbit driver), `probe.py`,
`stats.py`, `overlap.py`, `merge.py`, `check_moves.py`, `crosscheck_point.py`, `tracetest.py` (not used for a count).

- Evaluation (`etfast.py`): the same 41 base polynomials (EC9, N_ij; 130727 integer terms < 2^53, exact in float64)
  as `prior/etsys.py`, agreement 1e-15 relative (selftest); one real sparse product with 8 columns instead of four
  complex mat-vecs: 0.71 ms per (F, J, F_h) against 1.43 ms. Plane family G(Y; p), Y = (X, h), p = (a, b, c, d) for
  the planes a h + b g + c s = d (h-loops are p = (1, 0, 0, h)).
- Tracker (`trk.py`): cubic Hermite predictor from the last two points and tangents; Newton corrector (at most 3
  iterations, one evaluation and one scaled 12 x 12 solve each; the last Jacobian also gives the new tangent); accept
  when Newton converges to max(1e-9, 2e-15 cond) (capped at 1e-6) with first update <= 1e-3 and contraction <= 0.1;
  step factor min(2, 0.9 (1e-4 / d1)^(1/4)). Two to three evaluations per step against six to seven (RK4 + Newton).
- Checks (`test_trk.py`, log `test_trk.txt`): the real arc h = 1 -> 1.49926 gives (g, s) = (5.06898, 1.47252) (the
  prior tracker; M65's walk 5.06900, 1.47253) in 20 steps; the turning-point loop gives the prior's new point
  (1.8121 + 4.4466i, 2.0142 + 0.5476i), residual 3.5e-17, in 0.95 s (prior: 2046 steps median), and its reverse
  returns (4.6e-11).
- Speed: random triangles of the prior's distribution: median 85 steps, 0.15 s per loop (prior: median 2046 steps,
  27 s). In the orbit runs (3 workers, loops through the branch region): mean 2-4 s per task including failures;
  stays 0.4-0.6 s, moves about 2 s, failures 10-20 s.
- Bad points: the chart's pivots are integers times h^a g^b s^c (M70), so the kernel form degenerates where h g s = 0.
  A sheet followed around h = 0 at radius 0.7 runs toward s = 0 near h = 0.08 + 0.70i and the track fails there
  (`scratch/diag2.py`); failing edges are replaced by detours (two edges through the midpoint displaced by 0.25 of the
  edge length, either side; depth <= 2, later 1). A detoured loop is another loop of the h-plane minus the bad
  points, so its endpoint is still in the start's monodromy orbit.
- Where the branch points are (per-loop move rates of run B, 16 loops, about 40 tasks each, `stats_1014.txt` and
  NOTES): loops reaching into Re h < 0 move 57-90 % of the points they are applied to, loops confined to Re h > 0.4
  move 5-27 %; lassos around h = 0 move 54-70 % but fail 30-36 %. The branch points of E_T -> h-line concentrate
  around h = 0 and to its left. Later loops: triangles 1 -> p1 -> p2 -> 1 with |p| in [0.5, 2.5] around 0, edges
  at least 0.3 from h = 0, no edge on the real axis (`bfs.py --center0`).

Kill criterion of item 1 (10 s per loop, 10 % move rate): passed by a wide margin.

## 2. Reliability

- Endpoint verification (every endpoint): Newton at h = 1 to an update < 1e-8 (scaled; the float64 noise floor is
  1e-11..1e-9), residual <= 1e-14 relative to the sum of |terms| of each equation (observed 1e-17..3e-16), scaled
  condition < 1e13, |Y| < 1e8; identified with a known point at scaled distance < 1e-6 (distinct points observed at
  >= [..]).
- Reversed loops and half-step reruns (`check_moves.py`; `check_moves_t1.txt`, [..]): [..]
- Injectivity: no loop sends two points to one point ([..] tasks, `stats.py`): no sign of path jumping.
- Independent evaluation (`crosscheck_point.py`; `crosscheck_t1.txt`, `crosscheck_t1_points.txt`, [..]): the full
  jet rebuilt from the 5 core coordinates by M70's back-substitution, then M56's raw Q-model in complex float64 (28
  even conditions, full 28 x 32 odd matrix M = [C | c_P | c_u]); at the start and new complex points: even residual
  1e-14, rank C = 26, v (from q) = M70's v, "v in Pi" residual 1e-15 (controls: v_u x 1.001 gives 4e-11..5e-10;
  g + 1e-3 gives even residual 1e-4).
- Failure rate: [..] % of tasks (mostly loops through the branch region and around h = 0); a failed task is a hole
  in the orbit, never a point.

## 3. The measurement (item 2)

Design. Instead of the prior's random walk (one random loop per step), orbit closure (`bfs.py`, HomotopyContinuation's
monodromy pattern): a fixed set of loops, every loop applied to every known point, conjugates added (h = 1 is real).
It gives (a) a verified lower bound that grows as fast as the tracker allows, (b) closure if the orbit is small (then
the count, then the trace test), (c) within-run statistics. Independent runs (other loop sets, same start) give
overlaps; fresh random loops applied to a marked set give recapture rates (`probe.py`).

Runs (all from M65's jet; scratch/<run>/ holds known.npy, edges.jsonl, loops.json, progress.txt; logs as named):

| run | loops | workers, time | points | tasks: stay / moved / fail | note |
|---|---|---|---|---|---|
| t1 | 8 triangles, \|p - 1\| in [0.2, 3] | 4, 4.5 min | 138 | 147 / 78 / 22 | two loops reach Re h < 0 |
| A | 10 triangles avoiding h = 0, 2 lassos | 3, 0.4 min | 1 | 9 / 0 / 3 | the start moved under none |
| B | 14 triangles avoiding h = 0, 2 lassos | 3, 15.5 min (stopped) | 549 | 361 / 350 / 38 | lassos: 25 of 33 failures |
| C | 14 triangles around h = 0, \|p\| in [0.5, 2.5] | 3, 90 min | [..] | [..] | from 10:18 |
| D | as C, seed 5 | 1, 48 min | [..] | [..] | from 10:29 |
| probes | fresh triangles | 1 | [..] new | see below | |
| prior | random triangles (prior tracker) | | 23 | | prior/mono_run1_known.json |

Lower bound. [N] distinct points of the fibre over h = 1 of E_T's component through M65's jet, every one verified
(`merge.py --verify`, log [..]): **D_h >= [N] (numerical: float64, residual <= 1e-14 relative to the term scale,
pairwise scaled distance >= [..])**. [The cluster runs: ..]

Within-run statistics (`stats.py`; stats_1014.txt, [..]). No loop ever sent two points to one point (injectivity, no
sign of path jumping). Landings on known points other than cycle closures ("cross hits") give the brief's estimator
D_h - 1 ~ sum (k - c) / hits: t1 650 (8 hits), B 1680 (59 hits), C 4500 at 9.5 min (10 hits), [..]. These grow with
the length of the run and the spread of the loops: the cross hits are mostly structural (relations among a run's own
loops), not birthday collisions, so this estimator is far too low here.

Recapture probes (`probe.py`; heuristic, biased low: the marked set is a ball around the start and fresh loops land
near their start):
- B1 (probe_B1.txt): 120 fresh loops around h = 1 on M = B at 10:16 (447 points): moved 34, recaptured 2: D_h ~ 7600
  (exact Poisson 95 %: 2.1e3 .. 6.3e4).
- B2 (probe_B2.txt): 240 fresh loops around h = 0 on M = B (549): moved 155, recaptured 7: D_h ~ 1.2e4 (5.9e3 ..
  3.0e4).
- P3 (probe_P3.txt; cross-run): 240 fresh loops around h = 0 on M = t1, B, the probes' new points and the prior's
  points (887), landings also tested against O = the points of runs C and D not in M (1744): stay 60, fail 6, moved
  174; 7 back in M (D_h ~ 2.2e4, exact Poisson 95 % 1.1e4 .. 5.5e4; same-set, biased low) and **0 in O: D_h > 8.2e4
  at 95 %** under uniform landing (O was grown by other loops from the same start, so it is not a ball around the
  probe's starts).
- P4 (probe_P4.txt; cross-run): 240 fresh loops on M = t1, B, the probes' new points (B1, B2, P3) and the prior's
  points (1053); O = runs C and D minus M (3603): stay 58, fail 4, moved 178; 5 back in M (D_h ~ 3.7e4, 95 % 1.6e4
  .. 1.2e5) and **4 in O: D_h ~ 1.6e5 (exact Poisson 95 % 6.3e4 .. 5.9e5)**.

Independent runs (`overlap.py`; overlap_1031.txt, [..]; heuristic). Beyond the shared start the runs barely meet: at
10:31 (prior 23, t1 138, B 549, C 906, probe B2 148 points) t1 & C share 2 points, B & C 4, prior & C 1, every other
pair 0. Pooled Lincoln-Petersen (sum over pairs of |A||B| = 1.0e6, 7 shared points): **D_h ~ 1.4e5 (exact Poisson
95 %: 6.9e4 .. 3.5e5)** under the model of independent uniform samples. Runs grown from the same start by local loops
overlap more than uniform samples would, so the bias is downward (D_h larger), unless loop sets explore "orthogonal"
directions (a product structure): then every run would close early, which none did. [final numbers]

Rates and times: [..]

Decision. [..]

## 4. Not done, failed, out of scope

- Item 3 (completion and trace test): does not apply; the orbit grows without closing far beyond 2000 points.
  `tracetest.py` (linear trace on a general pencil, 12 x 12 plane family) is written; its machinery test was stopped
  to free the core for the probe, so it is untested.
- HomotopyContinuation.jl (Julia 1.12.1, HomotopyContinuation 2.23.0) as second engine: failed locally on memory.
  Loading the package takes 0.48 GB and reading the 130727 terms 0.58 GB, but ModelKit's symbolic construction of
  the 41 base polynomials (`poly_from_exponents_coefficients`) passed 2.5 GB within 10 s (watchdog kill;
  `scratch/hc_test2.log`); the first attempt (whole kernel form) reached 9.6 GB in 3 min and was killed. The
  auxiliary-variable form (`hc/hc_build_aux.jl`, the 36 entries of N as unknowns, no expansion) does not avoid it,
  since the base polynomials themselves are the problem. So no engine disagreement can be reported; the independent
  check of the points is the raw Q-model evaluation (Sec. 2).
- Branch points were located only coarsely (per-loop move rates), not by Newton on F = 0, J_X n = 0.
- Other components of E_T: no complex start point is known (the F_p-points mod 43 and 53 give p-adic points). The
  count is for the component through M65's jet. D_T (a general plane) >= D_h; not measured separately.
- No upper bound on D_h.

## 5. Unfinished runs and pending cluster requests

- Cluster ORBIT (`cluster/README.md`; jobs 30203976-30203979, submitted 10:09 from checkout fb24c07): 4 seeds x 62
  workers x 200 min, resumable. [state at the checkpoint]. Merge: `merge.py` with the copied
  `scratch/cl/bfs_s<seed>` directories (and the local runs); it gives the union (lower bound) and the overlaps.
- Local run C [..] and D [..]: stopped by the budget, not closed (queues of thousands of tasks left).

## 6. Next steps

1. Merge the cluster ORBIT outputs when they are in (10 min, local): the union is the lower bound for D_h (expected
   1e4 or more if the estimates hold), the pairwise overlaps of eight runs (4 cluster + 4 local) refine the
   Lincoln-Petersen estimate. Nothing else waits on it.
2. If a number closer than "about 1e5" is wanted: a size estimate with landings closer to uniform, from loops in
   the space of planes (`etfast.PlaneSys`, `trk.py` already track the 12 x 12 plane family): random triangles of
   general planes based at h = 1 (generic monodromy, full symmetric group expected), two independent walks of a few
   thousand points each and their overlap; one cluster day. Not needed for the route-1 decision.
3. The real points (Sec. 3; 4 in D_ell, 3 of them new): certify them by Krawczyk on M65's 56 x 56 system 'ET'
   (`swarm/M65/s9_et_cert.py` pattern, minutes each) and test stage 10 at each (M65's 13aaadad pattern): new
   certified points of E_T(R) in D_ell, seeds for the real atlas (panel route 2); 1-2 h local.
4. HomotopyContinuation.jl cross-check: build the system on a cluster node (64 GB) or write a custom AbstractSystem
   with `taylor!` (half a day); its `monodromy_solve` from M65's jet should also find thousands of points and
   overlap the numpy sets.
5. P31 (plane h = 1 mod 2^31 - 1 by F4, all components): with D_h > [N] on this component alone, its vdim is at
   least that; P43 already died at 398 GB. Weigh its cluster cost against what it would add (an exact count).

## 7. What this says about the structure (graded)

- (numerical) The fibre of E_T's component through M65's real jet over h = 1 has more than [N] points; (heuristic)
  about 1e5 (Lincoln-Petersen of independent runs). E_T is a curve of very high degree, in the range of Fable's
  Porteous count (1e5-1e6), two to three orders above the 126-500 of route 1's assumption. A plane section of E_T is
  out of reach for complete enumeration (F4 or numerical); E_T stays a pointwise filter.
- (heuristic) The branch points of E_T -> h-line concentrate around h = 0 and to its left: loops through Re h < 0
  move most sheets, loops in Re h > 0.4 few. The chart degenerates where h g s = 0 (pivots h^a g^b s^c), and at h = 0
  the odd staircase halves (U20): the sheets of E_T meet there. The fibre over a real h near 1 is "far" from its
  branch points in Re h > 0.
- (heuristic) Within one loop set, landings on known points are frequent (estimates 650-4500) while independent loop
  sets almost never meet: the monodromy acts locally (a loop moves a sheet to a nearby sheet; landings depend on the
  start), so single-walk capture-recapture fails on this curve and only cross-run overlaps are informative.
- (numerical) Real points are rare: 13 of [N] (4 in D_ell).

## 8. New ideas and unexplained observations

- Idea: capture-recapture on a monodromy orbit needs independent loop families (overlaps of runs), not hits within
  one walk; a reusable tool (`bfs.py`, `stats.py`, `overlap.py`, `probe.py`) for any square system given as integer
  term lists (`etfast.py` is generic in the term table).
- Idea: the fast tracker (0.15-2 s per loop on this 130727-term system) makes numerical continuation along E_T cheap:
  e.g. following the real points in h (the real atlas of route 2 without certification), or tracking stage-10
  functions along complex loops.
- Unexplained: within-run cross hits are not commutation squares of recorded edges (1 of 59 in B); what relations
  among the loops produce them is not known.
- Unexplained: M65's start sheet stays under every loop that avoids Re h < 0 and h = 0 by 0.3 (run A, 9 loops),
  while other sheets move under the same loops.


