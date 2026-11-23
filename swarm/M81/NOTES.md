Last updated 2026-11-23 15:47 by M81 (Claude Opus 5.5)

# M81 notes

Status: item 1 running (all 1130 real points of M79's union, D_ell first; 3 workers, ~1 s a point); arc tracker
written and in test.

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
