Last updated 2026-11-19 07:39 by the orchestrator (Claude Opus 5.5)

# M51: (AX)(i) at stage 10 for ALL parameters mod p, from the symbolic core (round 8)

You are lane M51 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PRIOR_ART.md` in this directory (it
corrected this brief; its measurements are your starting point), `rounds/R8/STATUS.md` (row (AX)(i), Q2),
`KNOWLEDGE.md` (K7, K18, K19, K39, K42, K43, K54, K55, K57, K58, K59, K60), the symbolic core
`rounds/R8/cluster_out/M43_CORE10/` (19 polynomials in s1v, s2v, nr2, nr3, ni2 over Q[h0, g0, s0]; s6v free), M50's
independent core (`swarm/M50/runs/elim_sym.core.out`, valid off h0 g0 s0 (8h0 - g0)), M41's census (`swarm/M41/`), and
M48's pipeline for (AX0)(i) (`swarm/M48/`: charts on the smallest core equation, `cluster/gen10.sh`; C10SYM chart B `[1]`
in 46 min / 15 GB on 32 cores).

## Question

Generic validity of (AX)(i) at stage 10 over Q is proved (computer-assisted): no stage-10 jet with strain s0 != 0 for
all (h0, g0, s0) outside a proper Zariski-closed Z, not explicit. M41's census found no stage-10 jet at any point with
g0 s0 != 0 of F_p^3 at the 11 primes 31-73 (CLAIM). With h0 g0 s0 != 0, "core + Rabinowitsch guard for h0 g0 s0 is
`[1]`" is exactly (AX)(i) at stage 10 for those parameters (the 18 pivots are constant x monomial in h0, g0, s0 and
triangular; s6v free; core points lift to raw stage-10 jets; the loci s0 = -2h0, g0 = 8h0, 16h0 + g0 = 0 are covered).
Task: decide it mod two primes (65521 and 65519, K60), or locate the exceptional set.

Guard loci: g0 = 0 is excluded by the hypothesis W(0) = 2g != 0; s0 = 0 is part (ii). Only h0 = 0 remains: a separate
2-parameter problem with its own core (M41 `census.py --sub h0=0`).

## What to do

1. Measured already (PRIOR_ART, mod 65521, 4 threads, <= 2 GB): line (h0, g0) = (1, -2), s0 free: `[1]` 331 s, chart B
   18 s, chart AN no answer in 600 s; a random line: chart B `[1]` 206 s, unsplit past 2 GB; plane h0 = 1 chart B: no
   answer in 600 s; full chart B past 2 GB at F4 degree 17 (profile like M48's run that finished on the cluster).
2. Gate (1 h, 3 GB) on planes, not lines: decide one plane locally (chart B and the unsplit core; AN is the bottleneck,
   use it only if a plane shows it cheaper). Then one cluster request: the full symbolic core, unsplit and chart B (or
   whatever split the plane shows best), at 65521, then 65519 for `[1]` targets (32 cores, up to 380 GB, 24 h; no
   resubmission on timeout).
3. Controls (the stage-9 core is NOT a control: it has 536 points at every generic parameter): the stage-9 core plus one
   or two stage-10 polynomials, or a planted point, or the stage-9 curve on h0 = 0; one must show that a non-unit is
   seen.
4. Second engine (K40, K57): rerun one decided line or plane with M50's core; Singular `std` on one chart-B line.
5. h0 = 0: the 2-parameter problem, locally if it fits.
6. A non-unit answer: eliminate to the parameters; stage 11 at the exceptional set needs a qexp export at L = 11 (never
   run for (i)).

## Deliverable and stop

`swarm/M51/result.md`: (AX)(i) at stage 10 mod p for all parameters with h0 g0 s0 != 0 and on h0 = 0, or the
exceptional set, with evidence levels; state that s0 = -2h0, 8h0 = g0 and 16h0 + g0 = 0 are covered. Stop when decided
mod two primes, when the one cluster request has answered, at a failed gate, or when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 8-11; 3 GB per run; one heavy run at a time. msolve
only through `qslib.msolve` or `swarm/sw run`; Singular installed. Cluster requests: `rules/LANE.md` (`swarm/sw ask`),
generator jobs through `qslib/cluster/gen_solve.sh`.
