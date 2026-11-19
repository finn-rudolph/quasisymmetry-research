Last updated 2026-11-19 02:13 by the orchestrator (Claude Opus 5.5)

# M47: the pressure statement (AX_p) for all parameters, with the methods of round 8 (round 8)

You are lane M47 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md` (rows Theorem A_p and (AX_p)), `KNOWLEDGE.md` (K7, K8, K19, K20, K39, K42, K43, K44, K45),
`PRIOR_ART.md` in this directory, lane M35 (`swarm/M35/result.md` Sec. 4, `theorem.md` Sec. 4-5, `REVIEW.md` with its
cluster addenda, `cluster/README.md` "Second batch" S2, S3), and the round-8 lanes whose methods you reuse: M41
(censuses over F_p, `swarm/M41/`), X37 (charts on the non-zero normal coordinate, `swarm/X37/`), M42/M43 and the
symbolic core with monomial pivots (`rounds/R8/cluster_out/M43_CORE10/`).

## Question

Theorem A_p (ACCEPTED as an implication): a stellarator-symmetric MHS equilibrium with C(p) != 0 and an elliptic axis
is axisymmetric if the pointwise statement (AX_p) holds at the crossing. (AX_p) has parts (i), (ii-a), (ii-b) like the
vacuum (AX), with parameters (h0, g0, p0, l0) (and s0 in (i)); it needs stage 10 for (ii-b) and stage 11 for (i),
(ii-a). Known (CLAIM mod p): (i) on 5 slices at both primes (including h^ = 0 and 16h^ + g0 = 0), (ii-a) on 3 slices
(the slice h^ = 0 timed out at 6 h), (ii-b) at stage 10 on 4 lines through one slice; at stage 9 (ii-b) fails at 16
isolated p0 on a line (K7). No result with symbolic parameters. Your task: decide (AX_p) for all parameters mod p (two
primes), off explicit guards, or find its exceptional set.

## What to do

1. First: measure. For each part, the cost of one slice and of one line with one parameter symbolic, in M35's engine
   (`qslib.engines.axis`, which does pressure) and, where possible, a second engine; whether the elimination pivots are
   monomials in the parameters (as for the vacuum, K42); whether X37's chart split (K43) applies to (ii-a) with
   pressure. Choose the formulation by these numbers (K19).
2. (ii-b) at stage 10 with symbolic parameters (M35's S2: the (p0, l0) plane, the (h0, g0) plane, the line
   16h^ + g0 = 0, then all four symbolic): lines first, eliminated to the line parameter; cluster requests through
   `qslib/cluster/gen_solve.sh` (generator `python -m qslib.engines.axis ...`) where local memory is too small.
3. (i) at stage 11 with s0 symbolic (M35's S3), then more parameters; (ii-a) at stage 11 with charts.
4. Where symbolic runs do not finish: a census over F_p for small primes (M41's method and calibration, with a
   positive control) to locate the exceptional set; then line eliminants through any hit.
5. Throughout: a decisive claim is cross-checked with a second engine on at least one slice (K40); every guard locus is
   a separate statement; lint every msolve input (K39).

## Deliverable and stop

`swarm/M47/result.md` (and `theorem.md` for proofs): (AX_p) mod p for all parameters off explicit guards, or its
exceptional set, with evidence levels; cluster outcomes recorded. Stop when (AX_p) is decided mod p (or shown to have
an exceptional set), or when your context is nearly used up.

## Practical

Model: Opus, effort max. Cores 0-3; 3 GB per run; one heavy run at a time (four lanes share 15 GB). msolve only through
`qslib.msolve` or `swarm/sw run`. Cluster requests: `rules/LANE.md` (`swarm/sw ask`); the cluster caps a user at 256
queued jobs, array tasks counted: prefer fewer, longer tasks.
