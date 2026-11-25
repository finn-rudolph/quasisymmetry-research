Last updated 2026-11-25 08:25 by the prior-art checker of M87 and M88 (Claude Opus 5.5)

# M87 (re-scoped; launch only on the user's choice): the boundary of (AX)(i) at parameter infinity on h0 = 3

**Why re-scoped.** The question agreed with the user was Route C, "is the failure set Z finite?"
(`rounds/R10/STRATEGY_i.md`). The prior-art check (`swarm/M87/PRIOR_ART.md`) finds it walled for now:
- no edge of the decided plane h0 = 3 closes at leading order;
- the full programme is two more planes, the guard plane h0 = 0, about ten ideal-level edge analyses and a final
  lifting.

This brief keeps the one edge that decides whether Route C can work at all, which is also a structural question in its
own right: infinity, where Fable's exact limit field lies on the boundary of every plane h0 = c. A second part covers
the edge g0 -> 0. The recommendation in PRIOR_ART is "do not launch M87 as agreed"; this lane is the alternative, for
the user to choose.

## The question

Can stage-11 jets of (AX)(i) with g0 s0 != 0 accumulate at the boundary at infinity of the plane h0 = 3?
- The ambient space is P^1_h x (compactified (g0, s0)-plane), which is the blow-up of the projective parameter space
  (h : k : g : s) along Fable's line h = k = 0.
- The points in question are those over h0 = 3 with (g0, s0) -> infinity.
- In M60's chart s0 = 1 (h0' = h0/s0, g0' = g0/s0, k0 = 1/s0), they are the points k0 -> 0 with h0'/k0 -> 3.

If no such accumulation happens, Route C's worst stratum (B3) is closed over h0 = 3, and only B1, B2 and B4 remain
there. If it does happen, we get a concrete family of near-failures of (i) at large (g0, s0).

## What is known (read the pointers, do not redo)

- **The plane.** h0 = 3 is decided at stage 11 mod two 31-bit primes (97c10cc1, CLAIM; X38). Generic validity holds
  (fc3ae9bc).
- **Fable's field.** chi = z, u = (r y, t x, 1) solves the system at h = k = 0. Its W = 0, so it lies outside (AX). It
  sits on the line at infinity of every plane h0 = c (`rounds/R10/panel/answer_fable.md` Sec. 5; an unrefereed hand
  check: re-check it first).
- **The first test** (`swarm/M87/prior/trop_scan_results.txt`, CLAIM mod 65521), at generator level on M60's plane
  core:
  - every sampled ray to infinity has torus zeros;
  - with bounded jets, the initial forms at infinity are x-free polynomials in the direction g0 : s0, the pivots'
    inflation;
  - on the dilation ray, the initial forms involve only nr2 and the direction.

  So M60's core is the wrong object at infinity. Use qexp's raw conditions (`swarm/M60/exp60.py`), as K78 did at
  s0 -> 0.
- **The chart.** M60's chart s0 = 1 with the dilation weights is a bijection {s0 != 0} <-> {k0 != 0}
  (`swarm/M60/result.md` Sec. 4, `swarm/M60/chart60.py`, written for the core: adapt it to the raw conditions). Mirror
  symmetry K55 is k0 -> -k0 there.
- **The template for an edge with a known limit family** is the edge s0 -> 0 along L:
  - first order: 5dcb6653 (method K77, K80; `swarm/M75/result.md`, `swarm/M76/`, `swarm/M80/`);
  - the finite exceptional set Gamma11 (a43ac028);
  - leading systems that only exclude, and escape regimes that need the ideal level (K78, edcba67e).
- **The algebra.** The algebra of a boundary point is M83/M85's thick-boundary Nakayama step (cec55bc5, 2e47fe33,
  K84): Lemma V reduces a non-integral zero to a chart boundary, and Corollary T / Proposition F exclude it given
  (T1) and (T2). K53 gives the embedded-length alternative at a single boundary point.
- **The frame** (PRIOR_ART "What is new", items 1-2, unrefereed). "No component of Z dominates h0" means "(i) holds
  over F_p(h0)", and the plane's UNIT reduces this to boundary points at the place h0 = 3, with the uniformiser h0 - 3
  in place of p. So the whole argument can be run mod p.

## What is wanted (in order)

1. **The frame, written for a referee** (one or two pages).
   - Route C as specialisation over the DVR F_p[h0] localised at h0 - 3.
   - The boundary strata B1-B5 of `swarm/M87/PRIOR_ART.md`, and for each the lemma that would close it.
   - Check that cec55bc5 and 2e47fe33 apply as stated in equal characteristic, or say what changes.
   - Say exactly which statement "B3 closed over h0 = 3" is, so that a later lane can use it.
2. **The limit system at infinity, in raw coordinates.**
   - Take qexp's stage <= 11 conditions in the chart s0 = 1 at k0 = h0' = 0.
   - Find its solution set over the line of g0' (dimension, components, mod two primes).
   - Is it Fable's family alone (identify it in qexp's coordinates), or more?
3. **Rigidity at infinity.**
   - Linearise the raw conditions along that solution set in the directions off the boundary, on the slice
     h0' = 3 k0.
   - Is the linearisation injective (no first-order deformation into k0 != 0), for every g0' off an explicit
     exceptional set, as 5dcb6653 is along L?
   - Then classify the escape regimes as K78 does: which are excluded, and which need the ideal level.
   - If instead a family of stage-11 jets with k0 != 0 converges to the boundary, construct it (several points mod p,
     then one exact point), and test stage 12 at a point of it.
4. **Only on the orchestrator's go after item 3: B2, the edge g0 -> 0 on h0 = 3.**
   - The first test excluded 111 of 120 sampled rays. Analyse the surviving cones at the ideal level.
   - Relate them to U28 (the rows on E_T(R) scale like g^2/|h|) and I56.

## Stop criterion

Items 1-3 answered at first order for every g0' (exact, or CLAIM mod two primes), with the exceptional set and the
open escape regimes named. Or: item 3's obstruction found and described (a converging family, or the regime that no
method here decides). Then write `result.md`.

## What we learn

- **If it works.** B3 over h0 = 3 is closed at first order, and the hardest edge of Route C has a K78-type picture.
  Route C's remaining cost is B1 (K78's a2..a5 regimes), B2, B4, the transverse planes (M88) and B5. The user can then
  decide on Route C with its price known.
- **If it fails.** There is a family of near-failures of (i) at large (g0, s0) and bounded h0: the first concrete
  region outside the sampled real points where (i) could fail, and the end of Route C in its plane form.

## Kind, model, cores, limits

- **Kind:** an exploration lane with deliverables and a stop criterion. A global question briefed as a search ends
  undecided (K34); this one has items 1-3 as its deliverable.
- **Model:** Fable (structural: algebra, then computation), effort xhigh. Codex Astra would also fit.
- **Cores:** set by the orchestrator. Local runs follow `rules/COMMON.md` (3 GB by default; `SW_MEM_GB` for more).
- **Cluster:** requests through `rules/LANE.md` if the raw system at infinity does not fit locally. The brief does not
  ration them.

## Standards

- `rules/COMMON.md` and `rules/LANE.md`.
- Everything mod p is a CLAIM. Two primes is the minimum for a decisive claim, and any such claim is cross-checked
  before it changes a fact.
- msolve inputs are written with `qslib.msolve.write_input` and linted.
- State whether each statement is about the raw conditions, M60's core or a chart, and on which guard locus it holds.
- Fable's field enters as a hand check: verify it in qexp's coordinates before you build on it.
- A torus zero of a leading system is non-exclusion, never a branch (K78).

## Required reading

- `swarm/M87/PRIOR_ART.md` (all of it) and `swarm/M87/prior/`.
- `rounds/R10/STRATEGY_i.md` Sec. 0-5 and 9.
- `rounds/R10/panel/answer_fable.md` Sec. 5-6.
- K78, K84, K53, K77, K80, K70, K63, K18.
- Facts 97c10cc1, fc3ae9bc, 5dcb6653, a43ac028, edcba67e, cec55bc5, 2e47fe33, 30948700 (`swarm/sw facts show <id>`).
- `swarm/M60/result.md` Sec. 4 and `swarm/M60/chart60.py`.
- `swarm/M75/result.md` Sec. 2.
- `swarm/M83/theorem.md` Sec. 2-3 and 6-9.
- `swarm/M86/MISSION.md` item 2 (Lemma R with lengths, for the final lifting only).
