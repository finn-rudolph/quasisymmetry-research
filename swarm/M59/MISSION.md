Last updated 2026-11-19 15:48 by the orchestrator (Claude Opus 5.5)

# M59: (AX0_2)(i) exact over Q for all (h, s) with h != 0, by M57's two-parameter certificates (round 8)

You are lane M59 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md`. Read also `PRIOR_ART.md` in
this directory, M57 (`swarm/M57/theorem.md`, `result.md`, `REVIEW.md`, `biv_cert.py`, `recon_biv.py`, the checkers,
`rerun.sh`: the refereed two-parameter method, Lemma C), M53 (`swarm/M53/theorem.md` Theorem 2: (AX0_2)(ii) exact; the
export over Q[h] by X29's exporter with M34's driver; `REVIEW.md` on the export check), M34 (`swarm/M34/`: (AX0_2),
Theorem A0, `ax0_par.py`), `rounds/R8/STATUS.md` rows (AX0_2), Theorem A0, `KNOWLEDGE.md` K40, K57, K64, K65, K67.

## Question

Theorem A0 for a double zero of W on the symmetry line (M = 2; "Theorem A0^(2)") needs (AX0_2) at stage 10, parts (i)
(strain s != 0) and (ii) (s = 0), with h != 0. Part (ii) is exact over Q for every h != 0 (M53, refereed). Part (i) has
two parameters (h, s) and is known mod p only (two primes, h != 0). M57 lifted a two-parameter statement to Q with three
bivariate certificates and an exact closure lemma (K67). Task: (AX0_2)(i) at stage 10 exact over Q for all (h, s) with
h s != 0 (s = 0 is part (ii)), so that the computational hypothesis of Theorem A0^(2) is fully exact.

## What to do

1. The export over Q[h, s] along the path M53 used for (ii) (X29's exporter, M34's driver), checked against M34's
   original script at two primes for every polynomial used (K57); the guards; the reduction to a small core if one exists
   (as M53's targets -> coordinates, or monomial pivots).
2. Measure (as M57's prior-art check did): the certificate size per column order, the cost per prime, the non-guard
   curves in D, how many orders are needed for no common zero off the boundary mod p.
3. The certificates (M57's engine), exact checks (flint + Singular), negative controls; the closure lemma in M57's form
   (exact local intersection bounds at the shared boundary points, Res mod p fixing order and degree, gcd of a second
   resultant a power of the boundary variable); every stripped guard factor covered.
4. Controls: K64 (the stage-9 version must leave a non-trivial curve in D); K57 (one slice through a second engine).

## Deliverable and stop

`swarm/M59/result.md`, `theorem.md`: (AX0_2)(i) at stage 10 exact over Q for all (h, s) with h s != 0 (or off an explicit
set), with a rerun script and hashes. Stop rules: as M57 (degrees differ between primes; no stable reconstruction at 2x
the estimated primes; an identity fails with a fixed pipeline; the closure not done within the lane); a certificate above
about 5e6 coefficients or a cost above about 50 core-hours per order goes to the cluster (one request), not locally;
stop when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 8-11; 3 GB per run; one heavy run at a time. Delete large
local files after use (the /tmp quota is shared: 7.7 GB). Singular may hang under the 3 GB ulimit at start-up: test first.
