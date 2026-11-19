Last updated 2026-11-18 21:07 by the orchestrator (Claude Opus 5.5)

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

## What to do

1. First hour (local): a census of (ii-a) over all of F_p^2 for a small p (13, 17; Fable's estimate: seconds per point
   with M31's `slices.py`, about 47 s with `qslib.engines.axis`), calibrated by the stage-9 non-symmetric degree (338
   generic; KNOWLEDGE K24); and one (ii-a) line with the line parameter symbolic, eliminated to it
   (`python -m qslib.engines.axis ... --pelim 1 --plast 1`, then msolve `-e`; or M31's tools), to measure cost.
2. The guard line h0 = 0 first (AXP2h and M31's H9 failed there, yet slices decide at stage 9): all g0 in F_65521, or
   the line with g0 symbolic, as cluster jobs.
3. Lines in general position, stage 10, eliminated to the line parameter: for (ii-a) (curves of E meet a general line),
   for (i) (surfaces of E meet a general line); then the full census of (i) over F_p^3 for small p (Fable: about
   10^5-10^6 points, 10^3-10^4 core-hours). Package the census as many small, restart-safe jobs (preemption restarts a
   job from scratch; `rules/CLUSTER.md`), run through `qslib/cluster/gen_solve.sh` or a census driver of your own in
   `swarm/M41/cluster/`, requested with `swarm/sw ask`.
4. Every hit: confirm at a second prime and over F_{p^2}, then over Q or at a slice over Q; exceptional values by CRT
   and rational reconstruction; test them at stage 11. A complex E without real points is K8's case (name the positive
   form to guard); a real one is a counterexample to (AX) at that stage: post it at once.
5. Optional, if lines are too heavy: Opus approach 4 (norms of random stage-10 combinations over the stage-9 cover,
   interpolated along a line).

## Deliverable and stop

`swarm/M41/result.md`: E_10 (and E_11 if computed) mod p, with the evidence level of every statement ("no hit" in a
census is a CLAIM, never a proof); the census and line scripts; the cluster jobs and their outcomes. Stop when E_10 is
mapped (or shown empty on all lines and census primes you could afford), or when your context is nearly used up.

## Practical

Model: Opus, effort max. Cores 4-7; 3 GB per run; one heavy run at a time (four lanes share 15 GB). Cluster budget:
up to about 10^4 core-hours on `mit_preemptable` in small jobs; say in each request what it costs. msolve only through
`qslib.msolve` or `swarm/sw run`; lint every input you did not write with `qslib.msolve.write_input`.
