Last updated 2026-11-26 14:15 by M100 (Claude Opus 5.5)

# M100 notes (target lane: expected-dimension count of (AX_p))

**Status.** LANE STOPPED 14:15: items 1-4 answered in `result.md` (read it first). No run going, no cluster request.
Strata reruns (part E) done and in result.md Sec. 2.3; refined (ii-b) at two primes; row subsets (`subsets.py`).

## Done (all CLAIM-level measurements: exact mod p at random points, one engine; expected dimensions heuristic)

- `pcounts.py`: qslib's pcross run unchanged over a dual-number base: the Jacobian of the stage-L conditions at a random
  point. Stage 12 in about 18 s. Checks against the exact polynomial engine: all five parameters symbolic at stages 7
  and 8 (every entry equal); numeric slice, unknown columns, at stage 10 for (i) (65521) and s0 = 0 (32003): OK
  (`runs/check_slice_L10_*.txt`).
- `run_counts.sh` A-E, logs in `runs/`, tables by `summarize.py`. Failure-locus dimension = d + r_c - R (d = stratum
  dimension) when R > r_c, all of it when R = r_c.
- Vacuum line system = M40's even sector: R - r_c = 5, 17, 29, 50, 71 at stages 10-14 = -eps_e of PRIOR_ART (13, 14 out
  of sample). Vacuum records reproduced: (i) 535 pts per slice at 9, holds at 10 (margin 2); (i) on h0 = 0 a curve at
  9; (ii-a) 338 pts per slice at 9 (M52), on h0 = 0 finitely many g0 at 9; chart B a curve at 9 (E_q); (ii-b) see below.
- Pressure, (i): eps_p(L) = eps_v(L) + L - 5 (measured 4, 0, -11, -22, -42, -62 at 9-14; 13, 14 predicted before the
  run). Failure locus 5 + eps_p: all at <= 10, empty at 11 (margin 6), 12 (17). s0 = 0: eps_v + L - 6 (margin 8 at 11).
  Chart B: eps_v + L - 7; (ii-b): eps_v + L - 8 (plain). Profile directions (c0, p0) add full rank 2 at 11+.
- hh = 0 (correct runs): one rank drop at stages 10-12 in every part (one more fibre direction), margins still >= 8.
  c0 = 0, p0 = 0 (correct runs): no change.
- (ii-b), refined: the stage-5 row is -(16 hh + g0) s1 / 8 exactly on s0 = n2 = 0, so s1 = 0 is forced off
  16 hh + g0 = 0; with s1 = 0 the terms carrying a5, p2, l2 vanish (`iib9_structure.py`, `runs/iib9_structure.txt`: base
  ideal of a stage-9 slice = (s1, nr3, ni3); after s1 = 0, 8 rows in 7 unknowns). Count with s1 = 0 imposed
  (`--zero=s1`): pressure stage 9 overdetermined by 1 (failure = a hypersurface: matches M35's 16 p0 on a line and the
  18 clean slices), stage 10 margin 1 (matches G4's s1 for all four parameters); vacuum stage 9 margin 1 (matches M31's
  exact stage-9 result off 16 h0 + g0 = 0). The plain count (s1 free) was wrong for (ii-b) with pressure.
- Chart B at stage 10: count says a surface meeting every (c0, p0)-plane in finitely many points; M47 found 7 planes
  clean: the count is pessimistic there (cause not found).
- Levels <= 8 only (`--maxlevel=8`): (i) expected empty from "stage 12 without E10" (margin 3), (ii-a) margin 5 there.

## Dead ends / bugs

- 14:0x: `point_on` drew a new random coefficient per coordinate, so strata given by MIXED forms (16hh+g0, 32hh+g0,
  8hh+g0, l0 = 0, 16hh+g0+8s0) were sampled OFF the stratum (only the parameter directions were restricted); fixed
  (assert added), those logs moved to `runs/old_offstratum/` and rerun. Single-coordinate strata (hh0, s0, c0, p0) and
  the vacuum's c0 = p0 = 0 were right.
