Last updated 2026-11-26 13:23 by the orchestrator (Claude Opus 5.5): rewritten as a short target lane on the user's go
(26 Nov); the prior-art check's no-lane recommendation and referee steps are kept below (they become the lane's
referee's first items).

# M100: the expected-dimension count for the pressure case (AX_p), even sector (target lane)

You are a **target lane** (`rules/LANE.md`). The user wants the pressure case settled eventually. Before any campaign
on (AX_p) with all five parameters, we want to know, from counts alone, at which stage each part of (AX_p) is
expected to have no solutions and with what margin. Read `swarm/M100/PRIOR_ART.md` first: it gives the vacuum count
(per-level kernel K_e, K_o; per-stage conditions C_e, C_o; 5 even and 4 odd free directions; the excess of each
sector a cubic in the stage, zero at stage 9; CLAIM, exact mod p, M40's model) and `prior/counts.py`.

## The question

(AX_p) (fact 5120c321; M35 `theorem.md` Sec. 5; M47's coordinates h^ = h0 + (p0 + l0)/2, c0 = p0 + l0) has five
parameters h0, g0, p0, l0, s0. Its parts: (i) s0 = 0; (ii-a) n2 = 0 if s0 = 0; (ii-b). Records:
- stage 11 is CLAIM on slices for (i) and (ii-a) (M35 REVIEW verdict 7 and addendum; M47), stage 10 fails or is CLAIM
  on planes and lines (the facts under 5120c321; K61, K62);
- K7: stage-L statements fail at exceptional parameters, "almost a line with pressure" at stage 9/10;
- K10: ported to pressure, the natural conclusion is axisymmetry (isodynamic guard).

**Deliverable.**
1. The even-sector counts of the pressure line system at an axis-type point, at stages 8-12: per level the number of
   new coordinates, per stage the number of conditions and the generic rank, the free directions; on the generic
   stratum and on the strata the records single out (h^ = 0, 16 h^ + g0 = 0, 32 h^ + g0 = 0, s0 = 0, c0 = 0, p0 = 0 as
   relevant). Closed formulas if they exist; otherwise the table.
2. From them: the expected dimension of the failure set of (i) and of (ii-a) over the five parameters at each stage,
   the first stage at which each is expected empty, and the margin. Say whether a finite stage is expected to settle
   (AX_p) generically, and which stage a five-parameter run would have to target.
3. A check against the records: does the count reproduce the stage-11 CLAIMs and K7's stage-9/10 failure "almost a
   line"? Where it does not, say why (a non-generic stratum, a wrong count, or a structure the count misses).
4. The odd sector: no pressure engine exists for it (M40's engine is vacuum-only). Do not build one. Estimate what it
   would take (which parts of M40's/M25's engine depend on vacuum, how many lines, which tests) and report the size.

**Stop** when items 1-4 are written in `result.md` (and `theorem.md` for anything proved), or when item 1 shows that
the pressure exporter cannot give generic ranks at stage 12 within the workstation's budget (then report how far it
got and what a cluster run would cost; ask for it if it decides item 2).

## What is known (pointers)

- Pressure exporter: `qslib.engines.axis` (`axis_system(L, par, p, vac=False, mode=...)`; `python -m
  qslib.engines.axis --L 9 --vac 0 ...`), built on M35's `pcross.crossing` (pressure and vacuum). `swarm/M35/`
  (`ax1.py` defaults (1, 6, 0, 1/2, -1/3), `pcross.py`, `plib.py`, `theorem.md` Sec. 5, `REVIEW.md`), `swarm/M47/`.
- The vacuum count and its method: `swarm/M100/PRIOR_ART.md`, `prior/counts.py`, the logs in `prior/`.
- Counts were wrong at least eight times in rounds 1-7 (K9): compute ranks on the stratum; count z-type rows minus unit
  pivots recounted on the stratum (`swarm/M64/strata.py`); labels overcount by the T-D syzygy.
- Facts: 5120c321 and its parts, 190c9e49 (Theorem A_p), bcdabf6c, 584ee5f0, d3987f71. Knowledge: K7, K9, K10, K61,
  K62, M64's count (`swarm/M64/result.md` Sec. 6) and the [pressure] entries of `knowledge/INDEX.md`.

## Standards, resources, limits

- `rules/COMMON.md`, `rules/LANE.md`. Ranks at random points are CLAIM (one engine); two primes or two random points
  per stratum for anything you state as a count. Expected dimensions are heuristic until the count is proved.
- Cores 0-3; every computation through `swarm/sw run M100 ...`; at most two heavy processes at a time (the workstation
  has 15 GB and is shared). Cluster: only if item 1 needs it (ask, `rules/LANE.md`).
- Model: Opus, effort xhigh. A short lane: hours, not days.
- Out of scope: the all-stage proof of the vacuum count (optional, nothing depends on it); M93's lifting; M97's Z_0;
  M101's face s = 0; M102's certificate denominators.

## Kept from the prior-art check (for this lane's referee)

The check recommended no lane for U38 itself (`PRIOR_ART.md` Sec. 6). Its referee steps stay valid for the vacuum
count, and the lane's referee should start with them:
1. Rerun `swarm/M100/prior/counts.py` on a second slice and prime (e.g. `swarm/sw run M100 swarm/M100/prior/counts.py
   65519 11 2 -3 5`, then g = 0 with `0 0 0 ph,ps`) and check the ranks against the printed predictions.
2. Check the formulas K_e, K_o, C_e, C_o and the cubics of `PRIOR_ART.md` Sec. 3 item 1 by hand, the parity identity
   and eps_e - eps_o = (L - 9)/2.
3. Grade Sec. 3 items 2-3. Graph and ledger: U38 to "explained as a count; not to be carried over".

## Required reading

`swarm/M100/PRIOR_ART.md` (all), `swarm/M35/theorem.md` Sec. 5, `swarm/M35/REVIEW.md` (verdict 7, addendum),
`swarm/M47/result.md`, fact 5120c321 with its parts, K7, K9, K10, K61, K62.
