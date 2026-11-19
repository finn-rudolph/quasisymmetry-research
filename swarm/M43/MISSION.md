Last updated 2026-11-19 00:17 by the orchestrator (Claude Opus 5.5)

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

## What to do (revised after `PRIOR_ART.md`; read it, and the checker's scripts in `prior_art_checks/`)

1. FIRST, independent of everything else and needed in every outcome: make hypothesis (a) exact in THIS model, the
   stage-10 system at p0 = (1, -2, 3/2) has no solution (an exact certificate over Q, or exact zero-dimensional
   reasoning at the rational point p0; X29's certificate is in another jet model). A cluster request is fine if it needs
   more than 3 GB.
2. Work at stage 9 first. The stage-<=9 part of the L = 10 export equals the symbolic stage-9 core (checked on the
   referee's line), and the four stage-10 unknowns have monomial pivots in the raw table (h0 g0^2 twice, g0^5 s0). So
   "the stage-9 family has no points at infinity over p0" plus the exact slice of step 1 suffices for Lemma 1. Expected,
   since the stage-9 degree is 536 at p0 and at 142 random points (CLAIM). The symbolic stage-10 core is only a fallback:
   one core, under about 2 h, 16-64 GB (ask for 64 GB / 4 h); do not wait for it.
3. ALL of infinity over p0 must be cleared for the whole family, not only O*: M42 removed the other five of the six
   components at infinity only with syzygies computed AT p0, which do not carry over to other p (the same syzygies over
   Q(h0, g0, s0) did not finish in 7 minutes; 0.6 s at p0). Redo that step for the family (or on enough lines through p0
   to conclude by a semicontinuity argument you state and prove).
4. At O*: do NOT expand to first order around p0. O* is a triple point of three components at infinity (C2, C5, C6),
   where the Jacobian has rank 2; the first-order terms vanish identically in p, and the next levels too. Expand with p
   symbolic in a frame that moves with O*(p); the decision is one or more levels deeper: some coefficient phi_k(p) must be
   non-zero at p0 and divisible by h0 - s0 (the positive control, where the stage-9 degree drops). Time-box this to two
   blow-up levels; then write precisely where it stands (KNOWLEDGE K41: weights and rounds have run out before).
5. If 1-4 succeed: state and prove "(AX)(i) off a proper algebraic subset, exact over Q", with the exceptional set
   written out as far as it is known.
6. Assembly (only after 5): generic (AX) = (i) generic (this lane) + (ii-a) (a CLAIM mod p at best: X37's chart r2 = 0
   at stage 10 for all (h0, g0 != 0), the first target r2 != 0 still open, cluster job AX11R) + (ii-b) exact (M31); the
   s0 = 0 part of the exceptional set comes from (ii). Theorem 1 itself is proved only in outline (STATUS); say so.
7. Do not repeat what K41 rules out (more weight scans, mixed-volume reformulations in these coordinates).

## Deliverable and stop

`swarm/M43/theorem.md` (proofs, exact certificates checked by two independent scripts; KNOWLEDGE K40: one leg off
`qslib`), `result.md` with evidence levels. Stop when generic validity of (i) is proved or the obstruction at O* is
shown to be real (with the parameter locus where it lives), or when your context is nearly used up.

## Practical

Model: Opus, effort max. Cores 8-11; 3 GB per run; one heavy run at a time (four lanes share 15 GB). msolve only through
`qslib.msolve` or `swarm/sw run`; Singular installed. Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
