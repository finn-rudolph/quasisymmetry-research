Last updated 2026-11-23 10:42 by the orchestrator (Claude Opus 5.5)

# M80: locate and decide the finite set F of M76's Theorem B (I49)

You are lane M80 (Claude Opus, maximum effort). Rules: `rules/COMMON.md`, `rules/LANE.md`.

Cores 4-7 (`swarm/.state/M80.cores`), 3 GB per process; `SW_MEM_GB` up to 6 for one run at a time. Kind: **target
lane** (computation). **Time budget: 150 minutes, until 13:15** (`rules/LANE.md` item 7): at the budget or on a
checkpoint request, finish the current step, start no new long run, write `result.md` with "Next steps" and stop.
No prior-art check was run (the user's decision, 11-23): M76's referee searched the ground just before this brief
(`swarm/M76/REVIEW.md`); read it first.

## The question

Fact 5dcb6653 (the v_s0 = 0 half of J11 along the symmetric jets is injective, for every (h0, g0) with g0 != 0 and
every finite background; on h0 = 0 modulo the tail) is now exact everywhere except at a finite set F of points of X41's
chart (r, z) = (g0/h0, 1/h0^2): the five guard lines are exact (eae5508f) and the chart is exact off F (b10530d6,
M76's Theorem B, `swarm/M76/theorem.md` Sec. 5). F is explicit as the common zero set of the multipliers of eight
pivot orders, but not located. **Locate F exactly and decide each of its points**: at every point of F, is the
restriction of J11 to the normal columns other than s0 injective at every finite background (Prop. 1 of
`swarm/M75/theorem.md`, the row-space criterion, or the one-parameter K77 method on a line through the point)?

What we learn. If every point passes: 5dcb6653 is proved (exact, relative to qexp and X41's chart reduction), and with
Gamma11's finiteness (a43ac028) the first-order local statement holds: off Gamma11, J11 is injective at every finite
symmetric jet. If some point fails: an explicit (h0, g0) where non-symmetric stage-11 jets have a first-order direction
along the symmetric family, with its reality and whether it lies in g0 (g0 - 4h0) > 0: the first such point found.

## Known (pointers, not to redo)

- M76 `result.md`, `theorem.md` Sec. 5 (Theorem B, Lemmas), `NOTES.md`; `REVIEW.md` verdicts on (b), Errors 1 and 3,
  Open ends 1-2, U25 in `rounds/R10/IDEAS.md`.
- The eight orders' common factors are r - 3, 7r + z - 24 and M75's conic 18r^2 - 30r - z + 16, all decided exactly;
  the referee's three orders (another pivot rule, `swarm/M76/review/indep_chart.py`) share only r = 3, -4, 4/5, all
  decided; only r = 3 survives all eleven orders (U25). The lines r = 1, 4, 5, 40, -6, 4/5, 20/3, -4 are decided
  exactly; a decided line does not exclude points of F on it (Errors 1: mod p, 17 of U1's points lie on r = 1), but
  every point of a decided line passes.
- Mod 65521, F's candidate r-polynomial fell from degree 5234 (four orders) to 46 (eight orders); about 30 F_p-points
  per U_m, Prop. 1 holding at every one found (CLAIM, one prime).
- Tools: `chart2_elim.py` (one order, 2-3 min), `fmeasure.py` (mod-p measurement of F), `uelim.py`, `rootcheck.py`,
  `m76lib.py` (`load_chart_line[_alg]`), `sing_quot_chart.py`; the referee's `review/chart_common_gcd.py`,
  `indep_chart.py`. The one-parameter method is "seconds" only for rational r0; for algebraic r0 the lane's own run
  stopped after 10 min (Errors 3).
- Cluster: M76/CHARTELIM (jobs 30201959, 30201960; `swarm/M76/cluster/README.md`) runs the r-only elimination
  (K_z = 6, K_A2 = 3); feasibility unmeasured. If it answers while you run, the orchestrator copies the JSON to
  `rounds/R10/cluster_out/M76_CHARTELIM/` and tells you; it is a cross-check, not a dependency.

## A map (follow a better route if you see one, and say why in `NOTES.md`)

1. More orders of `chart2_elim.py` (other seeds, the referee's pivot rule), and the exact GCD / resultant of the
   multiplier factor sets across orders, only for the factor pairs that `fmeasure.py` shows to carry F mod p. Aim: F
   as an explicit finite set of algebraic points (or empty off the decided lines).
2. Each point of F: if r0 is rational, the line r = r0 by `uelim.py` / `rootcheck.py`; otherwise the point itself
   (Prop. 1 at (r0, z0) over the number field, Singular or flint), or a line through it with rational slope in another
   chart coordinate. Points on already decided lines pass.
3. A second check for the decisive step (another order, another engine) before you call 5dcb6653 proved.

## Standards

Evidence words of `rules/COMMON.md`. Exact statements need every pivot a guard (K19, K58) and a hand-checkable
reduction; a mod-p point is a CLAIM about that point; two primes are the minimum for a mod-p statement. K77, K78 in
full. Tool pitfalls: `knowledge/INDEX.md` (msolve via `qslib.msolve`; `OMP_NUM_THREADS` under `ulimit -v`; kill only
your own processes, by PID).

## Limits

Write only inside `swarm/M80/` (import M76's scripts by path, copy to change them). Regenerable outputs into
`swarm/M80/scratch/`; logs `.txt`, nothing over 2 MB. One heavy process at a time. Cluster requests through
`swarm/sw ask` (`rules/LANE.md`). Not in this lane: Gamma11's non-constructed points (I47), stage 12, re-deriving
M76's graded results.

## Required reading

This file; `swarm/M76/REVIEW.md` (all), `result.md`, `theorem.md` Sec. 1-5, `NOTES.md`; `swarm/M75/theorem.md` (Prop.
1); facts 5dcb6653, b10530d6, eae5508f, a43ac028 (`swarm/sw facts show <id>`); K77, K78; `rounds/R10/IDEAS.md` I49,
U25.
