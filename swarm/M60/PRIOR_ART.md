Last updated 2026-11-19 18:20 by the prior-art checker of M60 (Claude Opus 5.5)

# M60 prior-art check: a structural reduction of (AX)(i) at all parameters

Measured on cores 16-19 (at most 4 threads), `ulimit -v` 3 GB, msolve 0.11 `-g 2 -l 44 -m 300`, 65521 (65519 once).
Stage-L systems: M31's `qexp.py` raw conditions + `qslib` `lin_elim` mod p with pivots in the line or plane parameters
(own core, not CORE10; all pivots were monomials); norms from CORE10 (`m46lib`). Inputs by `qslib.msolve.write_input`.
Scripts in the checker's scratchpad, not in the repository.

## Closest earlier attempts
- **Lead 1, (R_A).** M40 (`result.md` Sec. 4-5, 7; `REVIEW.md` items 7-8): (R_A) fails once, at (1, 3, 39) mod 53 (one
  small prime, no second). Partial census of the plane h = 1 mod 53: 1 failure and 18 rank drops in 746 of 2704 points.
  A surface would give about 15 failures there, so E_T looks like the curve M40's count predicts. No equation of E_T
  or E_det was ever computed: det M (28 x 28) has degree 32-34 and 5e4 terms already at a slice, its kernel form
  crashed msolve at 2.1 GB at a slice, and M40 found no symbolic (R_A) lighter than stage 10. M32/M37: the image of
  det M = 0 has an estimated degree ~536 x 34 on an s-line. M56 (K66): det S has real zeros. M40's referee: a
  pointwise filter or support reduction, not an all-parameter route (K28).
- **Lead 2, the 536-cover.** M50/M51: stage 10 has rank 5 modulo I_9; three exact identities. Stage-9 core + core[5]
  on the s-line (1, -2, t) has 6024 points (M51 `REVIEW.md` item 1, K64): the norm of core[5] has t-degree about 6000
  in the CHEAPEST direction. `m40_norm.py` (norm of det M, 3 s per slice) never got a degree; M41's line eliminants do
  not fit 3 GB; M51's referee: "degrees in the thousands". Astra's finite-algebra test at a fibre is what M40's
  `t8_ext10.py` and M41's census already do pointwise.
- **Lead 3, Astra idea 4:** never tried. Background: M18 Lemma 1, M21 Cor. E, K27. CORE10 already holds the 12
  invariant stage-10 conditions after linear elimination; K63's re-representations did not move the plane wall.
- **Not in the brief: stage 11 (K7, "plan stage L+1").** Never run for (i) (M51 `PRIOR_ART.md` item 7). M47's I11s/I11c
  were (AX_p) with 15 unknowns.

## What is new
Equations of E_T (lead 1) and Astra idea 4 (lead 3) are untried. Lead 2 adds nothing to Opus idea 4 and M51's lead.
Stage 11 for (i) is new (measured here).
Note that dim E_T <= 2 is automatic ((R_A) holds at generic points), and "(R_A) off E_T" holds by definition of E_T,
so for (R3) everything rests on making E_T explicit and checking stage 10 on it.

## Expected failure mode
- Lead 1 at "explicit": E_T meets a plane in the zeros of two degree-~34 determinantal conditions on the 536-sheeted
  cover over that plane. That is a two-parameter elimination larger than the stage-10 plane, which already hits the
  wall.
- Lead 2 at size: interpolating a norm on a plane needs at least 6000 x (h-degree) nodes, each a 536-point solve
  (~3 s): about 10^7 nodes, 10^4 core-hours, against K67's 10^6 coefficients. The generic-line degree did not fit
  (below).
- Lead 3 at the F4 wall: it re-writes the same five functions modulo I_9 (K63). Heuristic support: even 27 extra
  stage-11 equations on the same five unknowns leave h0 = 3 at the degree-14 wall (below).

## Cheapest decisive first test (measured; unsplit systems, guard = the parameter pivots)
- h-line (t, -7, 2), where M51's unsplit CORE10 died at F4 degree 16:
  - stage 10 (21 polys in 5 unknowns): no answer, 3 GB cap at 817 s, F4 degree 15;
  - stage 11 (48 polys, the same 5 unknowns): **`[1]`** in 257 s, 1.34 GB at 65521, and in 249 s at 65519; F4 degree
    16, top matrix 86k x 91k. A planted point is found (vdim 1).
- Random line (3+5t, -7+2t, 2+11t), stage 11: no answer, 3 GB cap at 437 s, F4 degree 16, 682 pairs left (`-m 100`,
  4 threads: the same at 558 s). Stage 10 unsplit died at 2 GB there (M51's checker).
- Plane h0 = 3, stage 11 (50 polys in 5 unknowns, guards g0, s0, 10.5 MB): no answer, 3 GB cap at 807 s, F4 degree
  14 with 13940 pairs left and rising: the degree-14 wall of stage-10 chart B (M51) again.
- Lead 2, stage-9 core + core[5] on the random line: no answer, 3 GB cap at 295 s, F4 degree 17, so the norm's
  t-degree on a generic line cannot be measured locally this way.
CORE10 has no weighted grading (confirms M51's checker). Reading: stage 11 decides the Q != 0 part on an h-line for
the first time (CLAIM: two primes, one writer; K7's L+1 law), but no formulation tested opens a plane or even a generic
line in 3 GB, so (R2) is not reached. Theorem 1 should accept stage 11: M27 Theorem A uses only that the field's jet
satisfies the conditions of nominal stage <= 10, and its 11-jet satisfies those of stage <= 11 (STATUS already counts
(ii-a) "at nominal stage <= 11").

## Recommendation
**Launch only with these changes; otherwise wait for Fable or Astra.** Frankly: as written the brief has no concrete
mechanism for (R1) or (R3). Lead 1 is the route M40's referee set aside, lead 2 the one M51's referee set aside, and
their walls are measured above; an Opus lane would most likely re-derive that negative. The one concrete, testable
item is stage 11, and it has already met the plane wall once.
1. Make stage 11 the first lead. Tests on the plane h0 = 3: the chart split at stage 11 (the Q = 0 / Q != 0 analogue
   of the stage-11 core), the M51 referee's LP monomial rescaling, `-m 100`, and stage 12 on the h-line and the plane.
   Gate: one plane decided in 3 GB (K63's reopen rule). Then one cluster request: stage 11, all parameters.
   Controls: K64 (stage 9 + one stage-10 polynomial with the same options) and a planted point.
2. State the target as (AX)(i) at nominal stage <= 11, and have the orchestrator confirm that Theorem 1 takes it.
3. Lead 1: drop the census-for-dimension test, since a curve is already indicated. Keep the lead only if the lane finds
   a formulation of v in Pi lighter than stage 10 on a line. Lead 2: drop it (D about 6000 in the cheapest direction
   alone). Lead 3: optional, 40 min, judged by the F4 degree on h0 = 3.
4. If item 1 fails, write the negative with scope (stage, chart, coordinates, 3 GB). It feeds the 22 Nov lane.
