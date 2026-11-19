Last updated 2026-11-19 07:47 by the orchestrator (Claude Opus 5.5)

# M52: (AX)(ii-a), first target, for ALL (h0, g0) mod p, by the symbolic-core method (round 8)

You are lane M52 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PRIOR_ART.md` in this directory,
`rounds/R8/STATUS.md` (row (AX)(ii-a)), `KNOWLEDGE.md` (K7, K18, K19, K39, K42, K43, K54, K55, K57-K60), X37
(`swarm/X37/result.md`, `REVIEW.md`, `generate.py`, `cluster/run.sh`: the chart split and the stage-11 cluster job
AX11R), M41 (`swarm/M41/`: census, CEN3 on h0 = 0 in the chart u = g0^2), M43's top-down elimination with monomial pivots
(`swarm/M43/cluster/core10_sym.py`, `rounds/R8/cluster_out/M43_CORE10/`), M48's and M51's pipelines (`swarm/M48/`,
`swarm/M51/`: symbolic core, charts on the smallest core equation, cluster via `gen10.sh`-type generators).

## Question

(AX)(ii-a) (s0 = 0; targets nr2, ni2) is split by X37 into charts. Second target (nr2 = 0 forces ni2 = 0): all
(h0, g0 != 0) at stage 10 mod two primes; exact on h0 = 0. First target (no jet with nr2 != 0): known on 21 slices, the
line 8h0 + g0 = 0, the point (0, 6), on h0 = 0 over the closure mod two primes by two engines (M41 CEN3), and by M41's
census at every F_p-point of F_p^2 at 25 primes (CLAIM). For (h0, g0) symbolic the only route so far is X37's AX11R
(stage 11, chart r2 != 0, cluster, preempted twice, no answer yet). Task: decide the first target for all (h0, g0) with
h0 g0 != 0 mod two primes, by a second, independent formulation, or locate the exceptional set.

## What to do

1. Measure (K19): build the (ii-a) system at stage 10 (and 11 if the prior-art check says stage 10 cannot suffice) with
   (h0, g0) as parameters; eliminate the linear unknowns top-down; record the pivots (monomials in h0, g0? other linear
   forms such as h0 + c g0 appeared in M41's pre-elimination); the core size.
2. Lines first (h0 or g0 fixed), then the full two-parameter core, locally where it fits in 3 GB; charts on the smallest
   equation (M48 style) if needed; one cluster request for the full symbolic core (65521, then 65519 for `[1]` targets;
   no resubmission on timeout).
3. Controls: a known non-unit (e.g. the stage-9 exceptional set of (ii-a) on h0 = 0 found by CEN4, or the stage-9 curve
   E_q of M40) seen by the same pipeline.
4. Second engine (K40, K57) on one decided line: X37's generator or `qslib.engines.axis`.
5. Each guard locus (non-monomial pivots) is a separate statement.

## Deliverable and stop

`swarm/M52/result.md`: the first target of (ii-a) mod p for all (h0, g0) off explicit guards, or its exceptional set,
with evidence levels. Stop when decided mod two primes, when the one cluster request has answered, or when your context
is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 12-15; 3 GB per run; one heavy run at a time. msolve
only through `qslib.msolve` or `swarm/sw run` (logs block-buffered: judge progress by CPU time, K60). Cluster requests:
`rules/LANE.md` (`swarm/sw ask`).
