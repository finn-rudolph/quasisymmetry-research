Last updated 2026-11-19 10:25 by the orchestrator (Claude Opus 5.5)

# M55: (AX0)(ii) at the simple zero, exact over Q for all h, with M53's chain of line certificates on the cluster (round 8)

You are lane M55 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md` (for the shape of requests).
Prior-art check: `swarm/M53/REVIEW.md` and `swarm/M53/result.md` (an Opus xhigh referee with full context, 19 Nov; their
open ends define this lane; the user asked for it). Read also `swarm/M53/theorem.md` (Theorem 2: the chain for
(AX0_2)(ii)), `cert_line.py`, `verify2_sing.py`, `order_probe.py`, `ax0_chain.sh`, `chain_link.sh`; M49's cluster
pipeline (`swarm/M49/cluster/ocert.py`, `README.md`: an array of one-core tasks, then CRT and an exact check); M34
(`swarm/M34/`: (AX0), Theorem A0, the exporters, `ax0_par.py`); `rounds/R8/STATUS.md` rows (AX0)(ii), Theorem A0;
`KNOWLEDGE.md` K23, K40, K57, K65.

## Question

(AX0)(ii) at the simple zero (W has a simple zero on the symmetry line at the crossing; part (ii): s = 0) holds at
stage 10 with h symbolic mod two primes (M34), and stage 9 is not enough (1554 exceptional h at 32003). Nothing is exact
over Q. M53 proved the double-zero analogue (AX0_2)(ii) exactly over Q for all h != 0 by a chain of one-parameter
certificates (each link certifies one coordinate and sets the proven ones to 0; 1295 -> 120 -> 9 -> 3 unknowns). For
the simple zero the first link (target k5v1; point lift 7132 terms) is cluster-sized: a dense inverse of a few-thousand
square system per prime, about 150-200 primes. Task: (AX0)(ii) at stage 10 exact over Q for all h != 0 (and h = 0
separately), or the measured reason it does not fit.

## What to do

1. The export over Q[h] by M34's exporter path (as M53 did for M = 2), checked against M34's original `ax0_par.py` at
   two primes for every polynomial the statement uses (equations, guards, targets) (K57). The targets' reduction to a
   few coordinates (as M53's "11 targets lie in the ideal of six coordinates").
2. Gate (cluster, one small job, 16 GB): the first link's support size and its degree D in h at one prime, and the
   column order (`order_probe.py`). Go only if D and the support give a feasible array (estimate cores, memory, time).
3. One cluster request: the first link as an array of one-core tasks (series per prime), then CRT, rational
   reconstruction and the exact flint check (on the cluster if the certificate is large; keep it there, hashes in
   git), a second column order, the Singular checker. Then the later links, locally if they collapse as for M = 2.
4. h = 0: M34 decided it locally mod p; make it exact if cheap (a point certificate, M43's restricted-support lift).

## Deliverable and stop

`swarm/M55/result.md`, `theorem.md`: (AX0)(ii) at stage 10 exact over Q for all h != 0 (and h = 0), or the measured
reason it fails. Stop rules: the gate fails (D near N/2, or the array estimate above about 2000 core-hours); the gcd of
two column orders is not a power of h after three orders; one cluster request for the first link (a second only if
the first answered and a later link also needs the cluster); stop when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 0-3; 3 GB per run; one heavy run at a time. Delete
large series files after reconstruction (the /tmp quota is shared). Singular may hang under the 3 GB ulimit at start-up:
test `swarm/sw run` first; otherwise use your own RSS-polling guard (3 GB, kill by PID). Cluster requests through
`swarm/sw ask` with a generator script and a README section (`swarm/M55/cluster/`), as M49 and M52 did; prefer few,
long tasks (256-job cap).
