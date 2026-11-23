Last updated 2026-11-23 10:24 by M79 (Claude Opus 5.5)

# M79 result: the fibre of E_T over h = 1 by numerical monodromy

DRAFT: the numbers marked [..] are filled in at the checkpoint; NOTES.md holds the current state.

## 0. Answer in brief

[to be written at the checkpoint]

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

[runs table, union, overlaps, probes, estimate]

## 4. Not done

- Item 3 (completion and trace test): not applicable at this size ([..]); `tracetest.py` is written but was not run
  to the end (machinery test stopped for the probe).
- HomotopyContinuation.jl (Julia 1.12.1, HomotopyContinuation 2.23.0): [..]
- Other components of E_T: no complex start point is known for them (the F_p-points mod 43 and 53 give p-adic, not
  complex, points); the count is for the component through M65's jet only.

## 5. Unfinished runs and pending cluster requests

[..]

## 6. Next steps

[..]

## 7. What this says about the structure

[..]

## 8. New ideas and unexplained observations

[..]
