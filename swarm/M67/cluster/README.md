Last updated 2026-11-22 13:40 by the orchestrator (Claude Opus 5.5)

# M67 cluster requests (no lane; the census of R9 I24 extended on the user's go, 22 Nov)

## CENQ

The quadruple census of `swarm/M67/PRIOR_ART.md` (R9 I24; R10 U5) at 15 more primes, 53-113, to the K54 standard
(21 primes with the six of the prior-art check): `swarm/M67/prior/i24_census.py p 32 WORKDIR` per prime, exhaustive over
F_p^3 with h0 g0 s0 != 0 (half by the sign symmetry K55, checked exactly in the script). Pairs core[5], core[8] are the
positive control (about p hits per prime); triples (8, 5, 6), (8, 5, 9); the quadruple core[5, 6, 8, 9] = span F1..F4.
Estimate about 150 core-h (0.11 s per point; about 5 million points). Submitted by `submit_cenq.sh` from the root of the
cluster checkout: a prep job builds m46lib's CORE10 cache once (the census jobs would race on it), then one job per
prime (32 workers, msolve single-threaded), then a sentinel.

What an answer means: no quadruple hit at any prime = more evidence of the same kind for emptiness of the four
constant-coefficient functionals on the stage-9 cover (CLAIM, never a proof; U5). A quadruple hit = a candidate
point where (i) without F5 fails: check it with the full CORE10 and stage 10 at that point.
