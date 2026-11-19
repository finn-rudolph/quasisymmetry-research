Last updated 2026-11-19 02:49 by the orchestrator (Claude Opus 5.5)

# M47: the pressure statement (AX_p): (ii-b) and the chart-B target of (ii-a) for all parameters (round 8)

You are lane M47 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md` (rows Theorem A_p and (AX_p)), `KNOWLEDGE.md` (K7, K8, K10, K18, K19, K38, K39, K40, K42, K43,
K45), `PRIOR_ART.md` in this directory (it re-scoped this brief; its measurements are your starting point), lane M35
(`swarm/M35/result.md` Sec. 4, `theorem.md` Sec. 4-5, `REVIEW.md` with its addenda, `cluster/README.md` "Second batch"
S2, S3), and X37's charts (`swarm/X37/result.md`, `REVIEW.md`).

## Question

Theorem A_p (ACCEPTED as an implication): a stellarator-symmetric MHS equilibrium with C(p) != 0 and an elliptic axis
is axisymmetric if the pointwise statement (AX_p) holds at the crossing. (AX_p) has parts (i), (ii-a), (ii-b) with
parameters (h0, g0, p0, l0) (and s0 in (i)); h^ = h0 + (p0 + l0)/2. Known (M35; CLAIM mod p): (i) at stage 11 on 5
slices; (ii-a) at stage 11 on 3 slices (target nr2 on h^ = 0: no answer in 5.6 h); (ii-b) at stage 10 on four
one-parameter lines through (1, 6, 1/2, -1/3) (65521) and at the p0-line's guard points; at stage 9 (ii-b) fails at 16
isolated p0 on a line (K7).

(AX_p) contains the vacuum (AX): at p0 = l0 = 0 with zero profile tails the conditions are the vacuum ones (checked by
the prior-art check). So (i) and the first target of (ii-a) for all parameters wait for the vacuum results (X37's AX11R
on the cluster, M46's (b10)); they are not this lane's goal.

Your goal, mod two primes, off explicit guards (g0, h^, 16 h^ + g0, 32 h^ + g0; each guard locus a separate statement):
- (ii-b) at stage 10 for all four parameters;
- the second target of (ii-a) (nr2 = 0 forces ni2 = 0) at stage 10 for all four parameters, by X37's chart B (the
  stage-5 identity (16 h^ + g0)(s1 + ni2) = -g0 ni2 holds with pressure; chart B gave `[1]` in 0.1 s on two slices,
  h^ = 0 included);
- (i) and the first target of (ii-a) on lines and special slices only (h^ = 0 by chart A at stage 11, after AX11R),
  stated relative to vacuum (AX).

## What to do

1. The cluster test T1 is running (job 29621565, `rounds/R8/JOBS.md`): target nr3 of M35's AXPiib10_pl ((p0, l0) plane
   over (h0, g0) = (1, 6), stage 10), 32 cores, 40 min cap. `[1]`: planes are feasible (ni3 follows in seconds with
   nr3 appended); next the (h0, g0) plane, then three symbols with h^ as a parameter, then four. No answer: if the F4
   degree still grows (K18), (ii-b) for four parameters needs another formulation (e.g. h^ as a coordinate, the line
   degree 22 eliminant, or a split of nr3 by charts); report lines and planes.
2. Chart B for (ii-a) with symbolic parameters: one, two, then four (the generator is the wall: request the four-parameter
   stage-10 export with s0 = 0 on the cluster, 1 core, cap 4 h / 64 GB; it serves both (ii-b) and chart B).
3. (i) and chart A of (ii-a): the s0-line of (i) at stage 11 (M35's S3) and h^ = 0 by chart A only after AX11R reports;
   AXPi6 (s0 on 16 h^ + g0 + 8 s0 = 0) as a slice.
4. Second engine (K40): none generates (AX_p) independently; use `swarm/M35/review_checks/cart8.py` (K38) for the
   conditions at low stage, Singular from flint text for the solver, and M31's engine on p0 = l0 = 0 with zero tails.
5. A census over F_p (M41's) does not carry over (a stage-11 point costs 20-40 min); at most one- or two-parameter
   families from a symbolic export, with M35's degree-16 stage-9 p0-line of (ii-b) as the positive control.

Stop rules: no job with more than two symbols before a plane is `[1]`; a generator over 4 h or 64 GB ends that
formulation; a symbolic non-unit: eliminant, one stage up once (K7), then reality (K8); no four- or five-parameter
stage-11 job. Every stage-11 run is a cluster run: plan batches early, few long tasks (256-job cap).

## Deliverable and stop

`swarm/M47/result.md` (and `theorem.md` for proofs): (ii-b) and chart B of (ii-a) mod p for all parameters off explicit
guards, or their exceptional sets; (i) and chart A on lines and slices; evidence levels; cluster outcomes recorded. Stop
when the two four-parameter statements are decided mod p, a stop rule ends them, or your context is nearly used up.

## Practical

Model: Opus, effort max. Cores 0-3; 3 GB per run; one heavy run at a time (four lanes share 15 GB). msolve only through
`qslib.msolve` or `swarm/sw run`. Cluster requests: `rules/LANE.md` (`swarm/sw ask`); generator jobs through
`qslib/cluster/gen_solve.sh` (`-g "python -m qslib.engines.axis ..."`).
