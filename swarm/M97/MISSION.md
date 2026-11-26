Last updated 2026-11-26 10:56 by the prior-art checker of M97 (Claude Opus 5.5)

# M97 brief: Z_0, F1..F4 on (AX0)'s stage-9 jets, mod p (target lane)

You are a target lane (`rules/LANE.md`): you have a named deliverable and a stop criterion (below). Read
`swarm/M97/PRIOR_ART.md` and the scripts in `swarm/M97/prior/` first: they build the objects you need and record what
has been run.

## The question

M94 explained the wall g -> 0 of the container curve E_T(R) of (AX)(i) (68342c39, 0d44ccda, b5b9aa4b, 9c93afb9, K91).
Its heuristic reduction (`swarm/M94/result.md` Sec. 4; REVIEW verdict 11; R11 I82): a near-failure of (i) that
concentrates at the wall with bounded low jet ends at an (AX0) stage-9 jet where M63's F1 = F2 = F3 = F4 = 0. Decide

  **Z_0: F1..F4 have no common zero on (AX0)'s stage-9 jets with s != 0 and kappa_6 != 0,**

i.e. on the zeros of M40's stage-9 model at g = 0 (M34's (AX0) normal form; kappa_6 = 30 g'(x0), so kappa_6 != 0 is
M34's simple zero g_1 != 0). mod 65521 and 65519, for all (h, s) with h s != 0, and separately on h = 0.

## What is known (pointers)

- From the prior-art check (`PRIOR_ART.md`, first test; CLAIM or exact mod p, unrefereed):
  - In M40's engine at g = 0, with (h, s) symbolic, F1..F4 do not depend on the free coordinates (e7_1, i.e. the
    chain direction k0, included) or on the level-9 coordinates. So F_i is a function on (AX0)'s stage-9 jets.
  - The core (`prior/z0lib.py`): on h s kappa_6 != 0, 6 equations in e3_1, e3_2, e3_3, e4_2, e4_4 (and h, s), with
    F1..F4 of degree 19-28 carried along. e5_1 and e6_2 are eliminated with pivots (monomial) x kappa_6; on
    kappa_6 = 0 the fibres at g = 0 are positive-dimensional.
  - The curve has about 2311 jets over a generic h-line mod 101; M48's 14 stage-9 census points mod 101 (model J)
    are exactly the F_p-points found in M40's model at those (h, s); F1..F4 agree with M94's definition-based jetF to
    1e-9 at the certified real (AX0) jet (52560-).
  - Census mod 101 over h-lines (see PRIOR_ART.md, item 5): no common zero of F1..F4; single zeros at the expected
    rate.
  - Two-parameter msolve runs exceed 3 GB within 85 s locally. Inputs (sha256) for Z0, F1F2, V, L at 65521 and 65519
    are listed in `prior/z0_ideal_inputs.txt`; `prior/z0_ideal.py --write-only` regenerates them.
- Implication (PRIOR_ART.md, What is new): Z_0 empty mod p implies (AX0)(i) at stage 10 mod p on h s g_1 != 0 in M40's
  model, the chart M48/C10SYM did not decide (ea4faafd; 84000 s, 46 GB, no answer).
- M96's identity S v = L F (6cde18ab, ACCEPTED for g != 0): if it extends to g = 0 (its N1, open), Z_0 lies in the
  finite sets V = {q + 4hs = 0} and P = {(1, -1) in Pi} of the curve. At the 14 F_p-rational jets mod 101 neither
  holds (`prior/z0_pi.py`). Use N1 as a pointer only; do not work on M96's identity. Wherever you evaluate F1..F4,
  also record q + 4hs and whether (1, -1) is in Pi (the orchestrator's request).

## What is wanted (in this order)

1. **Z_0 at the ideal level mod 65521 and 65519** (cluster; ask the orchestrator, `rules/LANE.md`, Cluster
   requests). Jobs: the Z0 input (core + F1..F4, guards h s and kappa_6) and the F1F2 input (a pair; a `[1]` there
   already gives Z_0), msolve -g 1, 32 threads, a large-memory node, 24 h, with the checkpointed launcher if needed
   (`swarm/M84/cluster/msolve_ckpt.sbatch`, K81-K82). Also V (core + e3_3: the finite set Z_0 ∩ {q + 4hs = 0}, solve
   mode, then F1..F4 at its points), P (the points of the curve with (1, -1) in Pi, if it can be written as an ideal
   from M40's odd core, M70 e5f61417) and the control L (the curve on a random line: non-empty, finite). Positive control
   for the pipeline: F1 alone (finite, non-empty expected) or the single zeros of PRIOR_ART.md items 3 and 5.
2. **Fallbacks if 1 stalls:** h-lines over F_p(h) (Singular with h in the coefficient field, or msolve on the
   h-specialised core with a bad-h list), as M48's Open ends proposed (K58); or an h-line census at 5-15 small primes
   (`prior/z0_lines.py`, about 60 s and 2-4 GB per line; one sw run per line, as the check did) as a K54 reading.
3. **h = 0** at the wall: the core needs h != 0; rebuild with hh = 0 (constant pivots, then pivots in s), guard s and
   kappa_6; small.
4. **Soundness items (cheap, exact on M56's Q-model or in M40's engine):**
   - U35 as an identity: dF_i . k(g) = O(g^2) for i = 1..4 (the continuity step at class-1 ends; finiteness on
     class 2). M94's k0, k1 are explicit (68342c39).
   - kappa_6 at M94's class-3 end (36387-) and at the five "e5_1 not clean" ends: is the class-3 end a kappa_6 -> 0
     end? Numerical, minutes (M94's tools). Their sigma_13/sigma_1 at g = 0 is 4.5e-5 .. 1.3e-4, against >= 8e-4 on
     every class-2 and resolved class-1 half-arc (PRIOR_ART.md, Soundness): consistent with rank A_0 -> 12.
   Report them; do not build the class-2 statement (F1..F4 on S0, or with F5's residue on D2): it needs I83's chain
   chart and is a follow-up.

## What we learn

- **If Z_0 holds mod both primes:** the edge g -> 0 of (i) is closed for bounded low jets with h s kappa_6 away from 0,
  up to U35-U36 (Route B); one boundary piece of the lifting route at g0 = 0 (I67, M93); and (AX0)(i) at stage 10 mod
  p on h s g_1 != 0, in M40's model (Theorem A0's input), which M48 could not finish.
- **If a common zero exists:** a candidate near-failure point at the wall. Check it in a second engine (jetF from the
  definition, or CORE10 near g = 0), check whether it is real, and look at F5 and the further stage-10 functionals at
  g = 0 there: it would be an (AX0) stage-10 candidate as well.
- **If neither finishes:** record the sizes, the F4 degrees reached and memory; that is a K-entry for the next attempt.

## Standards and limits

- `rules/COMMON.md`, Standards: a `[1]` mod p is a CLAIM; two primes; one engine is not enough for a decisive claim:
  cross-check on slices (the census lines or M48's model J at points, `prior/z0_points.py`).
- Guards: every `[1]` holds off h s kappa_6 = 0 only; say so.
- Cores 8-11 (the check's block, unless the orchestrator says otherwise). Every computation through
  `swarm/sw run M97`; at most two heavy runs at a time (the workstation is shared; 26 Nov memory note); one sw run per
  h-line so that an OOM costs one line. The cluster is near the per-user memory limit (orchestrator, 26 Nov):
  request the two-parameter runs at once; the orchestrator schedules them (start at 128G with the checkpointed driver).
- Model: Opus, effort xhigh. No time limit.
- Out of scope: M96's identity at g = 0 (only cite N1), M93's lifting, the real-curve tracking (dropped in
  PRIOR_ART.md).

## Required reading

`swarm/M97/PRIOR_ART.md` (Required reading); facts 0d44ccda, 68342c39, b5b9aa4b, 9c93afb9, 6aa2ca0d, f306189d,
c6e4bc52, 09dced9c, ea4faafd; `swarm/M94/result.md` Sec. 1-4, `REVIEW.md`; `swarm/M48/theorem.md`, `REVIEW.md`;
`swarm/M63/e4_functions.py`; K54, K58, K81-K82, K91.
