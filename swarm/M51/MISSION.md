Last updated 2026-11-19 06:45 by the orchestrator (Claude Opus 5.5)

# M51: (AX)(i) at stage 10 for ALL parameters mod p, from the symbolic core (round 8)

You are lane M51 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PRIOR_ART.md` in this directory,
`rounds/R8/STATUS.md` (row (AX)(i), Q2), `KNOWLEDGE.md` (K7, K18, K19, K39, K42, K43, K54, K55, K58), the symbolic
core `rounds/R8/cluster_out/M43_CORE10/` (19 polynomials in s1v, s2v, nr2, nr3, ni2 over Q[h0, g0, s0]; s6v free),
M50's independent core (`swarm/M50/`), M41's census (`swarm/M41/result.md`, `REVIEW.md`), and M48's pipeline for
(AX0)(i) (`swarm/M48/`: charts on the smallest core equation, `cluster/gen10.sh`, C10SYM chart B `[1]` in 46 min).

## Question

Generic validity of (AX)(i) at stage 10 over Q is proved (computer-assisted): no stage-10 jet with strain s0 != 0 for
all (h0, g0, s0) outside a proper Zariski-closed Z, not explicit. M41's census found no F_p-point of E_10(i) over all
of F_p^3 at 11 primes (CLAIM). If E_10(i) is empty off h0 g0 s0 = 0, then the core (with a Rabinowitsch guard for the
pivot monomials) is inconsistent: the system core + guard is `[1]`
in F_p[unknowns, h0, g0, s0, z]. Task: decide that mod two primes, or locate the exceptional set.

## What to do

1. Write the core (CORE10's 19 polynomials, or M50's) as msolve inputs with all three parameters as ring variables and
   the guard h0 g0 s0 inverted (lint every input, K39); measure locally on lines (one parameter symbolic) and on the
   smallest equation's charts (M48/X37 style). Stage 10 only; the stage-9 core is known to fail at exceptional points.
2. If lines are `[1]` in minutes: one cluster request for the full symbolic core in charts, 65521 then a second prime
   (gen_solve.sh; 32 cores, up to 380 GB, 24 h).
3. Guard loci h0 = 0, g0 = 0 (hypothesis W != 0 may exclude it: check), s0 = 0 (part (ii), not (i)), and the pivot
   factors, each as a separate statement.
4. A non-unit answer: eliminate to the parameters, test stage 11 at the exceptional set (K7).

## Deliverable and stop

`swarm/M51/result.md`: (AX)(i) at stage 10 mod p for all parameters off explicit guards, or its exceptional set, with
evidence levels. Stop when decided mod two primes, when the one cluster job has answered (no resubmission on timeout),
or when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 8-11; 3 GB per run; one heavy run at a time. msolve
only through `qslib.msolve` or `swarm/sw run`. Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
