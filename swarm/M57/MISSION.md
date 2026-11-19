Last updated 2026-11-19 13:29 by the orchestrator (Claude Opus 5.5)

# M57: (AX)(ii-a), exact generic validity over Q with an explicit exceptional curve, by a two-parameter certificate (round 8)

You are lane M57 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md` (shape of requests). Read also
`PRIOR_ART.md` in this directory, `swarm/M53/PRIOR_ART.md` (it measured the two-parameter certificate for X37's chart B:
size, degrees, exceptional curves), `swarm/M53/` (`cert_line.py`, `result.md` "Method", `REVIEW.md`), M49's cluster
pipeline (`swarm/M49/cluster/ocert.py`, `interp_crt.py`, `verify_exact.py`, `README.md`, `REVIEW.md`: three-parameter
interpolation, CRT, exact verification), X37 (`swarm/X37/`: the chart split, chart B, its exact certificate on h0 = 0),
`rounds/R8/STATUS.md` row (AX)(ii-a), `KNOWLEDGE.md` K23, K40, K56, K57, K65.

## Question

(AX)(ii-a) at stage 10: the second target (chart B: nr2 = 0 forces ni2 = 0) holds for all (h0, g0) mod two primes
(X37), and exactly over Q only on the lines h0 = 0 (X37) and g0 = 6 (M53). M53's prior-art check measured that a
fixed-support certificate D(h0, g0) = sum C_i F_i over Q[h0, g0] exists in size (about 1.8e6 rational coefficients,
30-60 cluster core-hours) but its D always contains non-guard curves of degree about 220, so it cannot give ALL
parameters. It does give GENERIC validity with an EXPLICIT exceptional set: chart B holds exactly wherever D(h0, g0) != 0.
A second certificate in another column order cuts the exceptions to the finite set {D_1 = D_2 = 0} (up to about 7e4
points by M53's estimate). Task: build and verify that.

## What to do

1. Measure: fix the support (one Singular lift mod p at a random point) and the pivot columns (one RREF at a random
   point); measure the bidegree of the certificate (degrees on two random lines, M53/M49 method) and the cost per
   evaluation point; choose two column orders whose D's share no factor on test lines (mod p).
2. One cluster request (M49's OCERT pattern): modular values at enough points of the (h0, g0)-plane per prime, dense
   bivariate interpolation, CRT, rational reconstruction; exact verification of D(h0, g0) = sum C_i F_i in Q[h0, g0, x]
   by python-flint, and a second, independently written checker (Singular); a negative control. Certificates stay on
   the cluster; content hashes in git.
3. The exceptional set: factor D_1 over Q; gcd / resultant with D_2: the finite set {D_1 = D_2 = 0} (count, Galois
   orbits, real points), and which of its points lie on the guard lines.
4. If IIA10 (M52's cluster job) gives the first target mod p for all (h0, g0): the same pipeline for the first target
   (as a second request, only after the first certificate has verified).

## Deliverable and stop

`swarm/M57/result.md`, `theorem.md`: chart B of (ii-a) at stage 10 exact over Q for all (h0, g0) off the explicit curve
D_1 = 0 (and off a finite set with two certificates), or the measured reason it fails. Stop rules: the measured size
exceeds about 5e6 coefficients or 300 core-hours; reconstruction does not stabilise with 2x the estimated primes; one
cluster request per certificate; stop when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 8-11; 3 GB per run; one heavy run at a time. Delete large
local files after use (the /tmp quota is shared). Singular may hang under the 3 GB ulimit at start-up (M53): test first.
Cluster requests through `swarm/sw ask` with a driver and a README section in `swarm/M57/cluster/`.
