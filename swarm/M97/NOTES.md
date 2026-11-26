Last updated 2026-11-26 11:35 by M97 (Claude Opus 5.5)

# M97 notes (target lane: Z_0 mod 65521, 65519)

Status: started 11:2x; reading done; writing the cluster requests (two-parameter runs) first, then local items.

## Done
- core_struct.py: the 6-equation core (7 variables e3_1, e3_2, e3_3, e4_2, e4_4, hh, ss; degrees 11-25, up to 19 in
  hh, 14 in ss) has NO weighted grading (exponent differences of rank 7): h = 1 cannot be fixed; the two-parameter
  problem is genuine. e4_2 occurs linearly in 5 of the 6 equations; e4_4 to degree <= 3.

## Plan
1. Cluster: Z0 and F1F2 planes at both primes (DRL, -l 44, checkpointed), controls L (exact), F1 and V in solve mode
   (F1's parametrisation is also a second route: Z_0 lies in S1 = C n {F1 = 0}; evaluate F2..F4 on it).
2. Local: weighted vs DRL on h-lines (calibration for a weighted plane request), h = 0 piece, U35 identity, kappa_6 at
   M94's class-3 end.
