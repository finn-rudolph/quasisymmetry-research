Last updated 2026-11-19 13:29 by the orchestrator (Claude Opus 5.5)

# M58: (AX0_M)(ii) for zeros of W of order M = 3, 4, 5, exact over Q by M53's chain of line certificates (round 8)

You are lane M58 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md`. Read also `PRIOR_ART.md` in
this directory, M34 (`swarm/M34/result.md`, `theorem.md`: Theorem A0, (AX0_M), its exporters and slices), M53
(`swarm/M53/theorem.md` Theorem 2: the chain for (AX0_2)(ii); `cert_line.py`, `verify2_sing.py`, `order_probe.py`,
`ax0_chain.sh`, `REVIEW.md`), M55 (`swarm/M55/`: the same for the simple zero, first link on the cluster),
`rounds/R8/STATUS.md` rows Theorem A0, (AX0_M), `KNOWLEDGE.md` K40, K57, K64, K65.

## Question

Theorem A0 (proved in outline, M34; restated at stage 10 by M48's referee) covers crossings where W has a zero of order
M <= 5 on the symmetry line, with h(x0) != 0, given (AX0_M). Status: M = 1: (ii) mod p for all h, exact over Q pending
(M55); M = 2: (ii) exact over Q for all h != 0 (M53); M = 3, 4, 5: slices only (M34). Task: for M = 3, 4, 5, part (ii)
(s = 0), decide it for all values of its parameters, mod p first, then exactly over Q with M53's chain of one-parameter
certificates, if its parameters reduce to one (as for M = 1, 2: h).

## What to do

1. Establish exactly what (AX0_M)(ii) is for M = 3, 4, 5 (M34's statement and exporter): its parameters, its stage,
   its guards, its targets. If it has more than one parameter, say so and stop at the mod-p level (or take a line).
2. Mod p with the parameter symbolic, two primes (stage 10, or the stage M34 needs), with a positive control at the stage
   below (K64).
3. Exact over Q: the export over Q[h] along M34's exporter path, checked against M34's original script at two primes for
   every polynomial used (K57); the chain of line certificates (two column orders per link, gcd a power of the guard),
   flint + Singular checkers, negative controls; a rerun script with content hashes. Cluster only if a link is too large
   locally (one request per order, M55's L1CERT pattern).
4. Start with M = 3; do M = 4, 5 only if M = 3 closes within about half of your time.

## Deliverable and stop

`swarm/M58/result.md`, `theorem.md`: (AX0_M)(ii) for M = 3 (4, 5) mod p and exactly over Q for all values of its
parameter off explicit points, or the measured reason it does not fit. Stop rules: as K65 (degrees near N/2; gcd of two
orders not a guard power after three orders); one cluster request per link; stop when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 12-15 (M52 may still run there: check
`swarm/.state/` and the process list; if busy, use 4-7); 3 GB per run; one heavy run at a time. Delete large series
files after reconstruction. Singular may hang under the 3 GB ulimit at start-up: test first.
