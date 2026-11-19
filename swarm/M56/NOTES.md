Last updated 2026-11-19 11:52 by M56 (Claude Opus 5.5)

# M56 notes: does det S vanish on REAL invariant stage-9 jets of (AX)(i)?

Status: started 10:29; time box 2 h (stop by 12:30).

## Plan
1. Q-model with (h, g, s) symbolic: M40's engine (`swarm/M40/m40_engine.py`) built mod 15 primes with params
   ph, pg, ps (build 0.3 s per prime), CRT to Q: 28 even conditions in 33 even kernel coordinates (5 free: e7_4,
   e8_0, e8_2, e8_5, e8_6, set to 0 as in M40), odd matrix M (28 x 32). File: `m56_qmodel.py` -> runs/qmodel.pkl.
2. Tracker `m56_track.py`: pseudo-arclength continuation of real solution curves of the 28 even conditions in
   (28 unknowns, t), (h, g, s) = base + t dir; exact evaluation (fmpq_mpoly at rational points), linear algebra in
   arb at high precision; along each branch D = det [C_I | c_P | c_u] (28 x 28) and det C_{J,I} (26 x 26), exact at
   the rational point; det S = D / det C_{J,I}. Sign change of D without one of det C_{J,I}: zero of det S.
3. Starting points: (1,6,1) from `swarm/M40/runs/invQ_1_6_1.json` (55 real); (1,6,3/5) by msolve (own copy of
   m40_crt, runs/invQ_1_6_3o5.json).

## Facts fixed while reading
- With (h, g, s) symbolic: 28 even conditions (<= 1137 terms, degree <= 8), odd rows 34306 terms; e8_0, e8_2 occur
  nowhere; e7_4, e8_5, e8_6 occur but cancel after elimination (a 5-dim free family at each slice, K45).

## Done
- 10:37 `m56_crt.py 1 6 3/5 16` (copy of M40's m40_crt, 256-bit isolation): 66 real invariant stage-9 jets at
  (1, 6, 3/5) (agrees with M40's count), runs/invQ_1_6_3o5.json (191 s).
- 10:42 `m56_qmodel.py 15`: M40's model with (h, g, s) symbolic, CRT over 15 primes + check prime: 28 even
  conditions (14443 terms), odd matrix 521 entries (34306 terms), coefficients <= 6 digits; runs/qmodel.pkl (not in git).
- 11:00 `m56_track.py` (tracker; exact evaluation with fmpq_mpoly, arb linear algebra at 400 bits). Start points
  polish to 1e-60..1e-80 in one Newton step: the Q-model agrees with M40's reduced system over Q at (1,6,1) (second
  derivation of the same model). D = dCI * det S checked (sign identity sS = sD sC at every point).
  I (26 columns of C) = o3_0..o7_5, o8_1, o8_2 (same as M40's); J^c = rows 26, 27.
- Tracker behaviour: Newton's quadratic basin is tiny (scaled predictor error 1e-6 converges, 5e-3 does not):
  1000+ steps per unit t with an Euler predictor. Fixes: rounding to 400 bits (20x faster), level-uniform scales,
  quadratic predictor (next).
- 11:30 RUN S1f (`m56_run.py S1f 1 6 1 0 0 -2/5 swarm/M40/runs/invQ_1_6_1.json 0 100`): first results. CANDIDATE
  REAL ZERO OF det S: the fold pair of start points 20 and 22 of (1,6,1) (q = -13.51, r = 52.9 and q = -13.80,
  r = 60.73; scale 1e8) forms one real curve with a fold at t = 0.07046 (s = 0.97182). On the sheet of start 22,
  D changes sign between t = 0.0631 and 0.0645 (s in (0.97420, 0.97476)) while dCI keeps its sign (log10|dCI| = 63.8
  throughout); kappa falls to 2e-3 next to it. Found from both ends (branch 20 through the fold, branch 22 directly).
  Next: localise t*, certify with interval arithmetic (Krawczyk on the curve over a small t-interval + signs of D at
  the two certified endpoints + dCI != 0 on the box): `m56_cert.py`.
