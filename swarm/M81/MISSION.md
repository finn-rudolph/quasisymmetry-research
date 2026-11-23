Last updated 2026-11-23 15:32 by the orchestrator (Claude Opus 5.5)

# M81: stage 10 at the certified real points of E_T, and along their real arcs (I56)

You are lane M81 (Claude Opus, maximum effort). Rules: `rules/COMMON.md` (note Setup, last item: wait in the
foreground, never end your turn while runs are going), `rules/LANE.md`.

Cores 8-11 (`swarm/.state/M81.cores`), 3 GB per process; `SW_MEM_GB` up to 6 for one run at a time. Kind:
**measurement lane**. **Time budget: 150 minutes, until 18:05** (`rules/LANE.md` item 7). No prior-art check (the
user's go, 11-23): M79's referee reviewed the ground just before (`swarm/M79/REVIEW.md`); M73's prior-art check
(`swarm/M73/PRIOR_ART.md`, `MISSION.md`) built the pointwise stage-10 test for mod-p points of E_T, and M65 the real
one (fact 13aaadad).

## The question

E_T (fact dd5bb762) is the proved container of (AX)(i)'s failure set: every invariant stage-10 jet with g s != 0
truncates to an E_T jet. E_T is far too large for a complete plane section (902f1626: more than 10^4 points over
h = 1, exact; D_h >= 183889 numerically), so it can only serve pointwise. M79 found, and its referee certified, 1127
real points of E_T over h = 1, 434 of them in D_ell (fact b86eef18). **At each of them, does stage 10 exclude the
jet** (one of CORE10's five informative rows non-zero, M65's pattern for 13aaadad), **and along the real arcs of
E_T(R) through them in h, how close does stage 10 come to failing?**

What we learn. All points excluded with certified signs: a large exact sample of E_T(R) ∩ D_ell where stage 10 decides
(i), and the first picture of the five functionals on E_T(R): which rows carry the exclusion, how small the vector
of the five rows gets relative to its scale, whether some row changes sign (its zero set on E_T(R) is then a real
point set where the other rows must take over). A point or an arc point where all five rows vanish (to working
precision) is a candidate failure of (i) in D_ell, the most important possible outcome: certify it or refute it.

## Known (pointers)

- The certified points: `swarm/M79/review/ref_cert_real.txt` (log) and `ref_cert_many.py` (the certificate);
  M79's real points `swarm/M79/final_realpts.txt`, the union `swarm/M79/scratch/union_final.npy` (regenerable by
  `swarm/M79/final.sh`); M79's tracker `swarm/M79/trk.py`, `etfast.py` (float64, the kernel form of M70) and the
  referee's high-precision evaluator `swarm/M79/review/ref_et56.py` (M65's 56 x 56 system on M56's Q-model).
- The stage-10 test at a real E_T jet: M65 `s11_transport.py` (fact 13aaadad: CORE10's stage-9 point with
  nr2 = q/2, ni2 = -r/2, then rows core[8], core[5], core[9], core[6], core[17]); M73 `prior/t1_points.py` and M63's
  functionals F1..F5 (fact f306189d) for the same test written as five functionals.
- Facts: dd5bb762, 902f1626, edc3b52d, b86eef18, 13aaadad, f306189d, 45dd7b17; K66 (no real mechanism in D_ell: det S
  changes sign, E_T(R) not empty), K71, K79.

## What is wanted, in order

1. Stage 10 at all 434 certified points in D_ell, then the other 693: per point the five rows (normalised by a scale
   you define and state), which are non-zero, signs; certify the non-vanishing of at least one row per point by
   interval arithmetic (arb, from the referee's certified boxes) so that "stage 10 excludes" is exact per point.
2. Along the real arcs of E_T(R) through these points (M79's tracker with h real; both directions; until a turning
   point, g s = 0, the boundary of D_ell, or |X| large): the five rows as functions of the arc, their sign changes
   and the minimum of the normalised vector. Report where it is smallest and why (near g s = 0? near v = 0? near a
   turning point?).
3. Anything where all five rows come close to zero together: refine at high precision, decide.

## Standards

Evidence words of `rules/COMMON.md`. Per-point exclusions with certified signs are exact (relative to M40's engine,
M56's Q-model and CORE10, as 13aaadad); arc minima are numerical; a sample of points is never "all of E_T(R)".
Keep "on E_T(R) ∩ D_ell" and "for (i)" apart: the arcs between sampled points and E_T's other real components remain.

## Limits

Write only inside `swarm/M81/`; regenerable outputs in `swarm/M81/scratch/`; logs `.txt`, nothing over 2 MB. One heavy
local process at a time. A cluster request through `swarm/sw ask` if the arcs need more cores (the tracker is
embarrassingly parallel). Not in this lane: new plane sections, Gröbner campaigns, re-deriving M79's results.

## Required reading

This file; `swarm/M79/REVIEW.md`, `swarm/M79/result.md` Sec. 0, 3, 6-8; `swarm/M65/result.md` Sec. 4 (the real E_T jet,
stage 10 at it); `swarm/M73/PRIOR_ART.md`; facts above; `rounds/R10/IDEAS.md` I56, U26.
