Last updated 2026-11-23 16:00 by M81 (Claude Opus 5.5)

# M81 notes

Status (16:00): item 1 DONE: stage 10 excludes all 1127 certified real points (434 in D_ell), all five rows with
certified signs at every point (`points_summary.txt`, `points_table.txt`; commands and hashes `RUNS.txt`). Item 2
running: arcs from the 434 D_ell points (4 workers, MAXSTEPS 2000, stop at the D_ell boundary; scratch/arcs_dell.log).
Cluster request ARCS written (`cluster/README.md`), not yet registered.

## Item 1 result
- E_T certificate rerun: 1127 of 1130 PASS, the same set as the referee's (cert_real.jsonl), same D_ell signs.
- At 400 bits: 1123 points with all five row signs certified; 4 points near g = s = 0 (52754, 52979, 53453, 53478)
  redone at 1000 bits / box 2^-300: all five certified. 53478 at 400 bits: the best elimination candidate was the
  wrong sheet (two candidates at 2e-16 residual); fixed: candidates tried in order until Newton keeps nr2, ni2.
- Match nr2 - q/2, ni2 + r/2: <= 1.8e-106 relative everywhere (both legs at 400 bits), balls overlap.
- N = max_i |row_i|/f_abs_i: D_ell median 1e-9.2, min 1e-16.8; outside median 1e-8.5. The smallest N all at small
  |g| (|g| < 0.04; g = 0 is the D_ell boundary and part of the guard g s = 0). All 32 sign patterns occur in D_ell.

## Pipeline (item 1): `points.py` (log: scratch/points_run.log; output scratch/points.jsonl)
- E_T: the referee's certificate rerun per point (swarm/M79/review/ref_et56.py; check_point's steps; 400 bits, box
  2^-120 relative); from the box: g, s, q/2 = -e3_3 - 2hs, -r/2 = -e3_1 (Q-model: u2_200 = -e3_3 - 2 ph ps,
  u1_200 = e3_1; q = 2 u2_200, r = 2 u1_200, checked in swarm/M56/runs/qmodel.pkl).
- CORE10 (`c10.py`): start by elimination: core[0], core[2], core[3] are linear in s2v (degrees s1v <= 3-4, nr3 <= 2);
  with nr2, ni2 fixed: two 2x2 determinants eliminate s2v, the resultant in nr3 gives a univariate polynomial in s1v
  (degree 16-34); every real root completed; the candidate with all five core rows at round-off (1e-17 relative,
  next candidate 1e-7 .. 1e-5) is the start. Newton at 400 bits; parametric Krawczyk (arb) with P = the E_T (g, s)
  balls (radius 2^-120 relative: 2^-110 X boxes fail, 2^-80 .. 2^-95 pass; the core rows cancel by 1e-8 .. 1e-11
  relative to their term scale); rows on X x P.
- Check at M65's point (scratch/test_c10.py): same CORE10 point to 25 digits, rows log10 rel -7.45, -8.64, -9.44,
  -10.92, -10.92, signs + + - + + (13aaadad: -7.5, -8.6, -9.4, -10.9, -10.9; + + - + +).
- Match nr2 - q/2, ni2 + r/2: 1e-113 .. 1e-115 relative (both at 400 bits).

## Float64 rows (for the arcs): `c10f.py` (CoreF: per term; CoreG: grouped by x-monomial, 6 ms a point)
- At 40 certified points (scratch/test_f64.py): float64 log10 |f|/f_abs agrees with the 400-bit values to 0.01,
  signs agree, down to 1e-14.2 relative (index 8769).

## Arcs (item 2): `arcs.py`
- M70's kernel form (M79's etfast) in (X, h); local parameterisation (plane g, s or h = const by the largest scaled
  tangent component), so h-turning points are passed and recorded; M79's Tracker.newton as corrector.
- CORE10 point continued by Gauss-Newton with nr2, ni2 pinned to the E_T values (fallback: elimination start).
- Stops: D_ell boundary, g/s/h sign change, |Y| > 1e8 or |h| > 1e3, step < 1e-12, MAXSTEPS, closed loop.
- Dedupe: a start point reached by an earlier arc (h = 1 crossing matched to 1e-6) is skipped (covered_by).
- First test (400 steps, 2 points): ~27 ms a step with per-term rows; min log10 N about -6.1 .. -6.4.
