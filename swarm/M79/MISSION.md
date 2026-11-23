Last updated 2026-11-23 09:47 by the orchestrator (Claude Opus 5.5): cluster early and HC.jl as second engine (the user); earlier by the prior-art checker of M79

# M79: the size of E_T by numerical monodromy over C (I44, U20)

You are lane M79 (Claude, Opus, maximum effort). Rules: `rules/COMMON.md`, `rules/LANE.md`.

Cores 8-11 (`swarm/.state/M79.cores`), 3 GB per process (`SW_MEM_GB` up to 6 for one run at a time). Kind:
**measurement lane**, local; a cluster request is allowed (the orchestrator runs it). **Time budget: 150 minutes, until 12:20**,
ending at a checkpoint (`rules/LANE.md` item 7): then finish the current step, start no new long run, write
`result.md` with "Next steps" and stop; the orchestrator decides what follows.

Read `PRIOR_ART.md` first: its test built the tracker you start from and measured its speed and its weak point.

## Working style

- Create `NOTES.md` at once with a status line; write results (file, evidence word) and dead ends into it as they
  come. `swarm/sw sync M79 <TAG> "<one line>"` after each notable result. A successor must be able to continue from
  `MISSION.md` and `NOTES.md` alone.
- Regenerable outputs (the core pickles, start vectors, endpoint sets, large JSONL logs) go into `swarm/M79/scratch/`
  (git-ignored); commit the generators, the commands and the sha256 of each output a result cites. Logs `.txt`,
  nothing over 2 MB.
- Rebuild M70's exact cores into `scratch/tmp` with `M70_TMP=swarm/M79/scratch/tmp` and `swarm/M70/qmodel.py 15 4`,
  `oddcore_q.py`, `evencore_q.py`, `evencore_q.py --compose` (2 min). `swarm/M70/oddcore_q.py` also rewrites
  `swarm/M70/runs/oddcore_q.json`: run a copy of it from your directory with that output path moved to scratch; never
  write into M70's directory.

## The question

How many points does a plane section of E_T have? E_T is the proved container of (AX)(i)'s failure set (dd5bb762): the
invariant stage-9 jets with g s != 0 and v in Pi, a curve on the 536-sheeted cover X9, given on h g s != 0 by M70's
square kernel form (EC9 and N [w; v] = 0: 11 equations in X = (e3_1, e3_2, e3_3, e4_2, e4_4, w0..w3, g, s) over h;
`swarm/M70/et_newton.py`, `prior/etsys.py`). The number decides whether any E_T route to (i) is feasible: route 1 of the
round-10 panel (one plane section, every point lifted along h by Newton, norms of the stage-10 rows) costs 7-30
core-min per point; the panel's kill line is D_T > ~5000.

Known: the components through (23, 26, 11) mod 43 and (1, 3, 39) mod 53 have degree >= 126 (29d8475f; mod p, CLAIM over
C); Fable's Porteous count says 1e5-1e6 (heuristic). The plane Gröbner bases are walled (K63; P43 out of memory at
398 GB; P31 preempted four times). The prior-art test (PRIOR_ART.md, "Cheapest decisive first test") showed that
float64 numerical continuation of the kernel form works from M65's certified real jet (45dd7b17), reproduces M65's
real arc, and finds new points of the fibre over h = 1 by loops in the h-plane; but most random loops return to their
start, so in 24 minutes it found too few points to size the fibre.

## What is wanted

D_h, the number of points over h = 1 of the component of E_T through M65's real jet, as a lower bound (distinct
verified points) and an estimate with an honest error statement; at the least, a decision between "D_h <= ~2000"
(route 1 feasible) and "D_h > 5000" (route 1 priced out). In order:

1. **Tracker (at most 40 min).** Start from `prior/monodromy.py`. Make it faster and the loops more often moving:
   - fewer steps (the test: median 2046 steps and 27 s per loop, mean 39 s): step control on the predictor-corrector
     distance rather than near the noise floor, a cheaper predictor (Euler or a cubic Hermite predictor with the
     tangent; RK4 costs four Jacobians), one LU per Newton step, an asynchronous pool (the test waited for the slowest
     loop of each batch);
   - loops: the moving loops of the test all passed through Re h in (0, 1) (M65's turning point h = 0.405, the chart
     degeneration at h = 0); find out where the branch points are (the scaled condition number along tracks, or
     Newton on F = 0, J_X n = 0 from near-singular track points) and choose loops that enclose a few of them each, at
     several scales; include loops around h = 0 and very large loops;
   - reliability: apply the reversed loop to a sample of endpoints (it must return the start), repeat a sample at
     half the step size, verify every endpoint (residual <= 1e-14 relative to the term scale, distinct from the known
     points at 1e-6 in the scaled norm, and that two endpoints are not the same point: compare after Newton
     polishing); record the failure rate and where failures happen.
   Kill for this part: if no change gets below about 10 s per loop or the move rate stays below 10 %, say so, plan
   the cluster request (item 4) and do the measurement with what you have.
2. **The measurement.** Monodromy with capture-recapture: every loop endpoint that moved is a "hit" if it is a
   known point other than its start; under uniform landing P(hit) = (k - 1)/(D_h - 1), so D_h - 1 is about
   sum (k_i - 1) / hits; zero hits with sum (k_i - 1) >= 4.6 x 5000 = 23000 says D_h > 5000 at about 99 % under
   that model. At h = 1 the system is real, so the fibre is closed under complex conjugation: add the conjugate of
   every new point to the known set (it is a fibre point for free; the test's 24 points give >= 45). Count as hits
   only "fresh" returns: not to the start's parent or child in the discovery tree, not to the start's conjugate
   (the test's only hit, 6 -> 3, and its only conjugate pair, 13 -> 16, were such edge returns). Also run two or
   more independent walks (other seeds, other loop sets) and use their overlap (Lincoln-Petersen). At the test's
   rate (0.9 moving loops per minute on four cores) 100 minutes give about 100 moves, sum (k - 1) about 5000 (10000
   with conjugates): enough to separate D_h <~ 1000 (5-20 fresh hits expected) from D_h >~ 1e4 (about 1 or none),
   not enough for the 5000 line (1-2 expected) without item 1's speed-up or item 4. State the biases (reused
   branch points make hits too frequent, so estimates are low; loops confined to one region may generate an
   intransitive subgroup, so an orbit can be smaller than the fibre) and how your loop design limits them.
   Report: the number of distinct verified points (a numerical lower bound for D_h), the estimate with its
   interval, the stay / move / fail rates, the time per loop.
3. **If the estimate is below about 2000**: complete the fibre (loops until many consecutive loops add nothing) and
   test completeness by a linear trace test on a general pencil of planes a h + b g + c s = d (the same tracker with
   h an unknown and the plane an equation: 12 x 12). That gives D_h exactly (route 1 lifts the D_h points of h = 1
   along h), D_T of this component on a general plane, and the real points of the section (seeds for the real
   atlas, panel route 2). Certify a sample of points by Krawczyk in arb (python-flint; the pattern of
   `swarm/M65/s9_et_cert.py`) before any count becomes a CLAIM.
4. **Cluster, early (the user, 11-23).** The cluster is free and the tracker is numpy only, every loop independent:
   as soon as item 1 has a faster tracker (at the latest 60 minutes into the lane), write the cluster request and
   register it (`rules/LANE.md`, "Cluster requests"); the orchestrator submits it at once. Form: a generator command
   with seeds per task (a new seed on restart: `SLURM_RESTART_COUNT`, as `swarm/M38/search.py`), the core pickles
   rebuilt on the node or copied, the output (JSONL of endpoints per task), the merge step (run locally), resources
   (for example 64-128 cores for 2 h on `mit_preemptable`; the conda env there has numpy and scipy), what each answer
   means. Keep measuring locally while it runs; merge its endpoints with yours before the final count.

Out of scope: lifting the section along h, stage-10 tests along E_T (route 1 itself), other components of E_T (no
start point over C is known for them; say so in result.md), everything listed under "What the brief gave up" in `PRIOR_ART.md`.

**HomotopyContinuation.jl as a second engine (the user, 11-23).** Julia 1.12.1 with HomotopyContinuation.jl is
installed (default environment; M31 used it in round 7) but not pinned. You may use its `monodromy_solve` (and its
trace test) on the same 11 x 11 kernel form, from M65's point, as an independent cross-check of the numpy count and
of the trace test; record the Julia and package versions in its logs. The counts you report come from the numpy
tracker; where the two engines disagree, say so. Install nothing.

## What we learn

If D_h <= ~2000 (estimate confirmed by completion and a trace test): route 1 is priced (D_h x 7-30 core-min) and can be
launched without waiting for P31; the section's real points start the real atlas. If D_h > 5000 at the stated
confidence: every E_T route that needs a complete plane section is out of reach locally and on one cluster node; E_T
stays a pointwise filter (Fable's reading), and (i) needs another formulation; P31 (which would compute all D_h points
by F4) is then unlikely to finish and can be weighed against its cluster cost. Either way U20 ("E_T is large where it
is cut by two conditions") gets a number for one component over C, and the measured degree is a datum for a Porteous
count with actual degrees.

## Standards

- Evidence words of `rules/COMMON.md`. Monodromy counts and estimates are **numerical** (say the tolerances); a
  capture-recapture estimate is **heuristic** (a statistical model; state it); a count is a lower bound for D_h only
  with every point verified as above; Krawczyk-certified points are exact (interval) points of M70's kernel form,
  relative to M40's engine through M70's cores (e5f61417, 176699ef).
- The kernel form keeps jets with rank C' < 4 as positive-dimensional w-fibres (M70 REVIEW Errors 7): a track that
  ends with w unbounded or a singular Jacobian is a failure, not a point.
- Cross-check: the fibre points against an independent evaluation (M65's 56 x 56 system 'ET' in `swarm/M65/m65_et.py`
  at one or two new points, or M70's `crosscheck.py`-type full M at a point) before the count is posted as CLAIM.
- Report failures as plainly as successes; a run stopped by the budget is unfinished, not a result.

## Required reading

`PRIOR_ART.md` (all), `prior/` (the tracker and its logs); facts dd5bb762, e5f61417, 176699ef, 29d8475f, 45dd7b17
(`swarm/sw facts show <id>`); `swarm/M70/result.md` Sec. 0, 1.2, 2 and `REVIEW.md` verdicts 6-7, Errors 7;
`swarm/M65/result.md` Sec. 4.1, 4.5; K73, K63, K54; `rounds/R10/panel/SHORTLIST.md` #3, `answer_opus.md` Sec. 1-2,
`answer_fable.md` Sec. 0; `rounds/R10/IDEAS.md` I44, U20.
