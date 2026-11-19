Last updated 2026-11-18 23:41 by the orchestrator (Claude Opus 5.5)

# M43: generic validity of (AX)(i) at O*, then the generic (AX) theorem (round 8)

You are lane M43 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K7, K8, K20, K23, K40, K41, K42), `PRIOR_ART.md` in this directory, the round-8
panel (`rounds/R8/panel/`), and above all lane M42: `swarm/M42/result.md`, `theorem.md`, `REVIEW.md`, scripts.

## Question

M42 reduced "(AX)(i) holds for all (h0, g0, s0) off a proper algebraic subset" (generic validity, exact over Q) to one
condition: the closure of the stage-10 family has an empty fibre over the exact slice p0 = (1, -2, 3/2) (Lemma 1,
ACCEPTED by its referee as a conditional statement). In the coordinates (s1, s2, nr2, nr3, ni2) toric / weighted
closures fail for every p (exact B-face structure), and syzygy rounds at p0 leave one orbit O* at infinity
(O* = {s1 = -ni2, nr3 = 0, s2 = 0, nr2^2 = g0 ni2/32}; CLAIM mod p); numerically a stage-9 point escaping on the plane
h0 = s0 tends to O*. The referee's main gap: the stage-10 family was defined from polynomials computed at the slice p0
only; a symbolic stage-10 core (pivots are monomials in h0, g0, s0, KNOWLEDGE K42) very likely exists but needs more
than 3 GB. Your task: close generic validity of (i), and assemble the generic statement of (AX).

## What to do

1. The symbolic stage-10 core: extend M42's `core_sym.py` to stage 10 with (h0, g0, s0) symbolic (exact elimination with
   monomial pivots; record every pivot as a guard). Locally it exceeds 3 GB: write it as a cluster request (python job;
   say memory and time; `rules/LANE.md`), and meanwhile do the exact line computations locally (a line through p0 takes
   about 60 s at stage 10, K42).
2. Local analysis at O*: a Newton polygon / weighted blow-up at O* with the parameters to first order around p0, for the
   symbolic stage-10 core (or on lines through p0 until it is available). Goal: show that no branch of the closure of
   the stage-10 family reaches O* over p0 (then Lemma 1 gives generic validity), or find exactly which parameter loci
   carry such branches (expected: a factor h0 - s0, where the stage-9 degree drops).
3. If 1-2 succeed: state and prove "(AX)(i) off a proper algebraic subset, exact over Q", with the hypothesis (a) at p0
   made exact IN THIS MODEL (the referee: only X29's certificate in another jet model exists; the map is not written
   down; an exact Gröbner basis over Q at p0 timed out after 14 min locally: a cluster request is fine).
4. Assemble the generic (AX) statement: (i) generic (this lane), (ii-a) generic (lane X37: the chart r2 = 0 holds at
   stage 10 mod two primes for all (h0, g0 != 0), exact on h0 = 0; the chart r2 != 0 at stage 11 is the cluster job
   AX11R; lane M40 works on a mechanism), (ii-b) exact (M31). Write precisely what is exact, what is mod p, and what is
   missing for "Theorem 1 for all stellarator-symmetric vacuum fields outside a proper algebraic set of axis data".
5. Do not repeat what K41 rules out (more weight scans, mixed-volume reformulations in these coordinates).

## Deliverable and stop

`swarm/M43/theorem.md` (proofs, exact certificates checked by two independent scripts; KNOWLEDGE K40: one leg off
`qslib`), `result.md` with evidence levels. Stop when generic validity of (i) is proved or the obstruction at O* is
shown to be real (with the parameter locus where it lives), or when your context is nearly used up.

## Practical

Model: Opus, effort max. Cores 8-11; 3 GB per run; one heavy run at a time (four lanes share 15 GB). msolve only through
`qslib.msolve` or `swarm/sw run`; Singular installed. Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
