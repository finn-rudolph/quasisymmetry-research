Last updated 2026-11-18 21:49 by the orchestrator (Claude Opus 5.5)

# M41: locate the exceptional set of (AX)(i) and (ii-a) (round 8)

You are lane M41 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K7, K8, K18, K19, K20, K24, K39, K40), `PRIOR_ART.md` in this directory, and the
round-8 panel: `rounds/R8/panel/DOSSIER.md` and the answers `answer_opus.md` (approaches 1, 4), `answer_fable.md`
(approach 1 and facts F1-F4).

## Question

Every symbolic run of (AX)(i) and (ii-a) so far asked msolve for the unit ideal at stage 10 with the parameters
symbolic, and none finished (dossier Sec. 5; those runs are now cancelled). That answer exists only if the exceptional
set E_10 (parameters off the guards over which a non-symmetric stage-10 jet exists over the algebraic closure) is
empty. Slices cannot see E (K20), and in all four comparable cases (K7) the first deciding stage had finitely many
exceptional parameters that vanished one stage higher. Your task: find E_10 (and, if needed, E_11) mod p, or give
strong evidence that it is empty, with methods that scale on the cluster.

## What to do (revised after `PRIOR_ART.md`)

1. Census tool: build it on M31's raw exports over Q, `swarm/M31/runs/iia_L10.json` ((ii-a), (h, g) symbolic) and
   `i3_L10.json` ((i), (h, g, s) symbolic); specialise mod p, fraction-free elimination with numeric pivots
   (`qslib.engines.axis.lin_elim`), msolve per target. The checker's prototype is `swarm/M41/prior_art_checks/
   census_pt.py` (2-3 s per point for (ii-a), 13-67 s on h0 = 0, about 5 s for (i); `qslib.engines.axis` itself takes
   47 s per point). The two exports are NOT in git (12 and 4 MB, over the 2 MB limit): on the cluster each job
   regenerates them with M31's `qexp.py` (9 s for (ii-a), 30 s for (i); commands in `swarm/M31/NOTES.md` near l. 78)
   or you ask the orchestrator to copy them. The whole campaign is about 10^1-10^3 core-hours.
2. Positive control first: the known finite exceptional set of (ii-b) on the line 16 h0 + g0 = 0 at stage 9 (an
   eliminant of degree 248). The checker's census hit exactly its roots mod 32009 and 65521 and found none mod 101,
   107, 109 (at 103 it hit +-20, unconfirmed): a finite exceptional set shows up at only about half of the primes, so
   "no hit" needs MANY primes. Calibrate with it before trusting any negative.
3. Primes: several between 50 and 250, from both classes mod 4 (p <= 23 cannot calibrate: most points there have a
   stage-9 degree below 338, resp. 536). The full F_13^2 census of (ii-a) at stage 10 (no hit) is done (checker).
4. Census of (ii-a) over F_p^2 and of (i) over F_p^3 for those primes, as many small restart-safe cluster jobs
   (preemption restarts a job from scratch; `rules/CLUSTER.md`) through `qslib/cluster/gen_solve.sh` or your own
   driver in `swarm/M41/cluster/`, requested with `swarm/sw ask`. For (i) also M25's s-lines (191 s each; the line
   (3, 5, s) is already `[1]` at stage 10). Do NOT redo (ii-a) lines with the line parameter symbolic: their cost is
   known (over 3 GB within minutes locally, 6-10 h and about 200 GB per target on the cluster), and lane X37 benchmarks
   exactly those lines. The full line h0 = 0 at 65521 costs 360-730 core-hours and finds only exceptional g0 that lie
   in F_p: only if the census points there.
5. A hit: a point of a finite exceptional set is algebraic, so its reductions at two primes are unrelated points: a hit
   cannot be "confirmed at a second prime" pointwise, and CRT works on eliminant coefficients, not on points (msolve
   works over prime fields only). Confirm a hit by an eliminant on a line through it (at that prime), then find the same
   structure at other primes, reconstruct the eliminant over Q (CRT, rational reconstruction) and test its roots one
   stage higher. A complex exceptional set without real points is KNOWLEDGE K8's case (name the positive form to
   guard); a real one is a counterexample to (AX) at that stage: post it at once.
6. Optional, only if lines become necessary: Opus approach 4 (norms of random stage-10 combinations over the stage-9
   cover, interpolated along a line).

## Deliverable and stop

`swarm/M41/result.md`: E_10 (and E_11 if computed) mod p, with the evidence level of every statement ("no hit" in a
census is a CLAIM, never a proof); the census and line scripts; the cluster jobs and their outcomes. Stop when E_10 is
mapped (or shown empty on all lines and census primes you could afford), or when your context is nearly used up.

## Practical

Model: Opus, effort max. Cores 4-7; 3 GB per run; one heavy run at a time (four lanes share 15 GB). Cluster budget:
up to about 10^3 core-hours on `mit_preemptable` in small jobs; say in each request what it costs. msolve only through
`qslib.msolve` or `swarm/sw run`; lint every input you did not write with `qslib.msolve.write_input`.
