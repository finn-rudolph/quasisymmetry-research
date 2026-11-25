Last updated 2026-11-25 08:25 by the prior-art checker of M87 and M88 (Claude Opus 5.5)

# M87 prior art: Route C for (AX)(i), is the failure set Z finite?

The question is in `rounds/R11/LANES.md` ("Planned lanes", M87) and in `rounds/R10/STRATEGY_i.md` (Route C). M87 and
M88 got one combined check, and M88's half is in `swarm/M88/PRIOR_ART.md`. Evidence words follow `rules/COMMON.md`.
Nothing in this file has been refereed. Where a statement is my own argument, it says so. The first test's script and
record are in `swarm/M87/prior/`.

## Closest earlier attempts

- **X38 (round 9).** It decided the plane h0 = 3 at stage 11, mod 2147483647 and 2147483629, by line certificates and
  a residual conic (97c10cc1, CLAIM, about 100 core-h). This is the only decided plane and Route C's one input. The
  fact lists as missing: a second exporter, Q, other planes.
- **M69 (round 10, prior-art check).** X38's route over F_p(h0) is walled: the certificate degree is about 1600 in h0
  (`swarm/M69/PRIOR_ART.md`). Route C's first step is exactly this walled object, (i) on the generic plane (see "What
  is new", item 1). Route C reaches it by specialisation instead of by computation.
- **M60 (round 8).** It built a stage-11 core with 52 rows in 5 unknowns (s1v, nr2, nr3, ni2, ni3). Its pivots are
  parameter monomials, so its guards are h0 g0 s0 only. With a weighted F4 (K70) it decided lines in seconds. No plane
  fit in 3 GB. It also introduced the chart s0 = 1 (h0' = h0/s0, g0' = g0/s0, k0 = 1/s0, unknowns scaled by the
  dilation weights): in that chart, parameter infinity is the coordinate plane k0 = 0 (`swarm/M60/result.md` Sec. 4).
- **M42-M50 (round 8).** Generic validity: Z lies in a proper closed set (fc3ae9bc). Infinity was cleared over one
  point p0 by an embedded length (K53). Weighted, toric and syzygy closures of the boundary failed (K41, removed). This
  is the precedent for closing a boundary stratum, at one point.
- **X41, M75, M76, M78, M80 (round 10).** The edge s0 -> 0 along the symmetric jets L:
  - first order is closed for every (h0, g0) (5dcb6653), and Gamma11 is finite (a43ac028);
  - generator-level leading systems decide nothing there (K78);
  - the escape regimes in which one of a2..a5 is lowest are open.

  That is five lanes on one edge, and the edge is still open.
- **Panel of round 10 (#4, I45).**
  - Fable found an exact invariant field chi = z, u = (r y, t x, 1) at h = k = 0, with W = 0, so outside (AX). It lies
    on the line at infinity that all planes h0 = c share in the projective parameter space (h : k : g : s). Source:
    `rounds/R10/panel/answer_fable.md` Sec. 5, a hand check, unrefereed. Fable concluded that no closure argument can
    be uniform at infinity.
  - The g -> 0 end is where "the (AX0) family with its own parameter takes over" (Sec. 6 of the same file).
  - The single-weight top test at joint infinity was inconclusive (`rounds/R10/panel/SHORTLIST.md` Sec. 2).
  - `rounds/R10/STRATEGY_i.md` T1: for each of 991 weightings, CORE10's weighted top forms vanish on a set of dimension
    at least 2.
- **M68, M70.** The stage-9 cover's escape cone D consists of six rational planes plus a part of degree about 184 on
  a line. At h = 0, stage-9 jets exist only over a curve C0 of the (g, s)-plane (841e645a's reduction; that C0 is a
  curve is a count, heuristic per `swarm/M70/REVIEW.md`). ET0 gave no answer
  (344bb284, open).
- **M81, U28, I56.** On E_T(R), the stage-10 rows are small only near g = 0 (and s, h = 0), roughly like g^2/|h|.
- **M83, M85 (M86 running).** The thick-boundary Nakayama step (cec55bc5, 2e47fe33, K84). M86 is writing Lemma R with
  lengths (I66) in general form for Route C (`swarm/M86/MISSION.md` item 2).

## What is new

Route C itself was never tried. The following points are new here. They are my arguments, unrefereed, and heuristic
where marked.

1. **The mechanism, made precise.**
   - Let X be the set of stage-11 jets in M60's core over g0 s0 h0 != 0, and let Z be its image in the parameters.
   - "No component of the closure of Z dominates the h0-axis" means the same as "(i) holds on the generic plane, over
     the algebraic closure of F(h0)". That is M69's walled object.
   - Route C obtains it by specialisation at h0 = 3. In the local ring at h0 = 3, the plane's UNIT gives
     1 - (h0 - 3) r in the ideal. So a failing jet over F(h0) must be non-integral at the place h0 = 3: one of g0,
     1/g0, s0, 1/s0 or a core unknown has negative valuation there.
   - This is K84's list of strata, with the uniformiser p replaced by h0 - 3.
   - M83/M85's tools (Lemma V, Corollary T, Proposition F) are pure algebra over a DVR. F_p[h0] localised at h0 - 3 is
     such a DVR, of characteristic p. So (heuristic, for the lane to check) the whole of Route C can be done mod p,
     with no characteristic-0 basis.
   - Lifting to characteristic 0 (I67; Lemma R with lengths from M86) is then a separate last step, needed only to make
     the result exact. That step would have to lift every plane and every boundary certificate, not one line as M86
     does.
2. **The boundary of the plane h0 = 3.**
   - The right compactification is P^1_h x (compactified (g0, s0)-plane) x jets, which is the blow-up of P^3 along
     Fable's line. In P^3 itself, every plane meets Fable's line.
   - The boundary has four strata. At each, a component of Z that dominates h0 could meet the plane only on the
     boundary:
     - **(B1) s0 -> 0.** L lies over every (h0, g0). Open: K78's a2..a5 regimes.
     - **(B2) g0 -> 0.** The (AX0) regime. Near-failures on E_T(R) sit here (U28).
     - **(B3) (g0, s0) -> infinity at bounded h0.** The line at infinity of every plane h0 = c is Fable's line, which
       carries an exact solution of the limit system. The slice h/k = 3 of the exceptional divisor has to be analysed.
     - **(B4) Jets escape over interior points.** This happens over D ∩ {h0 = 3}. Solutions at infinity of the top
       forms exist (T1).
   - The transverse planes g0 = c and s0 = c have a fifth stratum, (B5) h0 = 0.
     - h0 = 0 is a guard of the core, but it lies inside the domain and inside D_ell, and (i) is open there
       (344bb284).
     - A component inside h0 = 0 that dominates g0 meets g0 = c only at h0 = 0, where the core says nothing.
     - Jets over h0 = 0 exist only over C0 (heuristic, as above). So B5 costs the finitely many points of C0 ∩ {g0 = c} and C0 ∩ {s0 = c},
       checked at stage 10 in M70's h = 0 chart, or else ET0 (I39, M88).
3. **h0 = 3 as an "excluded value" is no separate loophole.** It is the case where a dominating component meets the
   plane only in B1-B4. Once the boundary is closed, that case is excluded. Without the boundary, the plane alone
   proves nothing.
4. **What "Z finite" would be worth.**
   - Theorem 1 would hold off finitely many algebraic crossing data. Those data are unknown and cannot be located
     without a three-parameter elimination.
   - It decides no point of D_ell. It sharpens generic validity (dimension <= 2) and the container (dimension <= 1,
     CLAIM) to dimension 0.
   - Mod p it says that the failure set of the reduction is finite. That is the same statement over Q for all but
     finitely many unknown primes, by generic flatness, so it is a CLAIM.

## Expected failure mode

The edges. Route C needs all of the following:
- two more planes (M88);
- B5;
- about ten boundary analyses: B1-B4 over h0 = 3, B1, B3 and B4 over g0 = c, and B2, B3 and B4 over s0 = c;
- the lifting step.

Each boundary analysis is an ideal-level question of K78's kind. B3 is the worst case: an exact limit field lies on
the line at infinity of every plane h0 = c, and the test below finds leading-order torus zeros on every sampled ray to
infinity.

## Cheapest decisive first test (run: CLAIM mod 65521, one engine)

This is STRATEGY_i's one-hour test (I45): the generator-level leading systems of stage 11 at the boundary of the plane
h0 = 3.

**Setup.** M60's plane core (50 rows; `swarm/M60/exp60.py` and `core60.py`, 75 s). The weight grid was the integer
vectors with |w_x| <= 2 and |w_g0|, |w_s0| <= 1, 27882 vectors in all.
- A row whose w-initial form is a monomial excludes w.
- For random survivors, the full initial system was tested for zeros in the torus with msolve (Rabinowitsch
  variable). Each test took under 1 s.

**Results.** Record: `swarm/M87/prior/trop_scan_results.txt`. Each line gives the rays tested and the number with
torus zeros, that is, the rays that leading order does not exclude:

| Region | Rays tested | Rays with torus zeros |
|---|---|---|
| infinity, both g0 and s0 | 120 | 120 |
| infinity, g0 | 120 | 120 |
| infinity, s0 | 120 | 76 |
| corners infinity x 0 | 240 | 240 |
| s0 -> 0 | 120 | 80 |
| corner g0, s0 -> 0 | 120 | 58 |
| g0 -> 0 | 120 | 9 |
| jet escape over interior points | 120 | 3 |

Named rays:
- The ray with bounded jets to s0 -> 0 has torus zeros.
- The ray with bounded jets to g0 -> 0 gave no answer in 45 s.
- The dilation ray to infinity, w_x = -(2, 2, 3, 2, 3), has torus zeros. Its initial forms involve only nr2 and the
  direction g0 : s0, and the other four unknowns are free at leading order.
- With bounded jets, the initial forms at infinity are polynomials in the direction alone, with shared roots. These
  are the parameter-top parts that the pivots carry: the same inflation as the panel's top test.

**Reading.** At generator level no edge of the plane closes:
- **Infinity** is fully active, and the core is the wrong object there, because the pivots' cleared denominators
  dominate. Raw coordinates are needed, as K78 found at s0 -> 0.
- **g0 -> 0** is the most tractable edge: 111 of 120 sampled rays are excluded.
- **Jet escape** over interior points is nearly excluded, with 3 of 120 rays surviving.

Limits of the test:
- The grid samples rays and does not compute the fan. There is no gfan on the workstation.
- An exclusion holds only for rays on which val(h0 - 3) is large.
- Every torus zero is evidence of non-exclusion, never of a branch.

## Required reading

- `rounds/R10/STRATEGY_i.md` Sec. 0-5 and 9.
- `rounds/R10/panel/answer_fable.md` Sec. 5-6.
- `rounds/R10/panel/SHORTLIST.md` #4 and Sec. 2.
- K78, K84, K53, K70, K63, K67, K18.
- Facts 97c10cc1, fc3ae9bc, cec55bc5, 2e47fe33, 5dcb6653, a43ac028, edcba67e, 841e645a, 344bb284, 30948700.
- `swarm/M60/result.md` Sec. 4 (the chart s0 = 1) and `swarm/M60/chart60.py`.
- `swarm/M83/theorem.md` Sec. 2-3 and 6-9 (Lemma V, Corollary T).
- `swarm/M75/result.md` Sec. 2.
- `swarm/M69/PRIOR_ART.md`.
- `swarm/M87/prior/`.

## Recommendation

**Do not launch M87 as agreed** (a target lane on "is Z finite?"). The gate fails at leading order:
- every sampled ray to infinity is active, on the line at infinity that every plane h0 = c shares with Fable's exact
  limit field;
- the full programme is two planes, B5 and about ten ideal-level edge analyses, at about five lanes per edge so far;
- its payoff is a CLAIM that decides no point of D_ell.

I recommend recording Route C as walled at the edges in the attempts ledger.

**Alternative, the user's choice: a re-scoped exploration lane** (`swarm/M87/MISSION.md`): B3, the boundary at
infinity, in raw coordinates.
- Is Fable's field a limit of stage-11 jets with k != 0 at h/k = 3?
- It is Route C's gate and a structural question in its own right: whether (i) degenerates at large (g0, s0).
- Its second part is B2 (g0 -> 0), the edge that matters for real fields (U28).
- My lean: launch it only if the user wants Route C kept alive or wants that structural answer. It decides no point of
  D_ell either.

**Changes against the agreed question:**
- the target ("Z finite") is replaced by one edge;
- B5 (h0 = 0) is added as a stratum the agreed question missed;
- the lifting step (point 3 of the framing) moves to the very end, because Route C can be run entirely mod p.
