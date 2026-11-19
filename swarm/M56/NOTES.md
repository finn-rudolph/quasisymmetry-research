Last updated 2026-11-19 11:15 by M56 (Claude Opus 5.5)

# M56 notes: does det S vanish on REAL invariant stage-9 jets of (AX)(i)?

Status: STOPPED 11:15 (brief: stop at the first confirmed zero). Two REAL zeros of det S CERTIFIED (interval arithmetic,
M40 model over Q): the real-rigidity route is dead. Final account: result.md. No process left running.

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
- 10:45 `m56_track.py` (tracker; exact evaluation with fmpq_mpoly, arb linear algebra at 400 bits). Start points
  polish to 1e-60..1e-80 in one Newton step: the Q-model agrees with M40's reduced system over Q at (1,6,1) (second
  derivation of the same model). D = dCI * det S checked (sign identity sS = sD sC at every point).
  I (26 columns of C) = o3_0..o7_5, o8_1, o8_2 (same as M40's); J^c = rows 26, 27.
- Tracker behaviour: Newton's quadratic basin is tiny (scaled predictor error 1e-6 converges, 5e-3 does not):
  1000+ steps per unit t with an Euler predictor. Fixes: rounding to 400 bits (20x faster), level-uniform scales,
  quadratic predictor (next).
- 10:52 RUN S1f (`m56_run.py S1f 1 6 1 0 0 -2/5 swarm/M40/runs/invQ_1_6_1.json 0 100`): first results. CANDIDATE
  REAL ZERO OF det S: the fold pair of start points 20 and 22 of (1,6,1) (q = -13.51, r = 52.9 and q = -13.80,
  r = 60.73; scale 1e8) forms one real curve with a fold at t = 0.07046 (s = 0.97182). On the sheet of start 22,
  D changes sign between t = 0.0631 and 0.0645 (s in (0.97420, 0.97476)) while dCI keeps its sign (log10|dCI| = 63.8
  throughout); kappa falls to 2e-3 next to it. Found from both ends (branch 20 through the fold, branch 22 directly).
  Next: localise t*, certify with interval arithmetic (Krawczyk on the curve over a small t-interval + signs of D at
  the two certified endpoints + dCI != 0 on the box): `m56_cert.py`.
- 10:56 `m56_cert.py 1 6 1 0 0 -2/5 swarm/M40/runs/invQ_1_6_1.json 22 0.0625 0.065` (400 bits): bracket
  t in [0.063405082901590, 0.063405082902173] (D: -6.34e64 -> +5.26e63, dCI = +6.57e63 at both); Krawczyk at the two
  endpoints OK; Krawczyk on X x T FAILED at 400 bits (cancellation: interval Jacobian too wide). At the midpoint:
  exact rank C = 26 (fmpq, rational point), kappa 1.6e-12, v = (-9.73, 15.57), kernel of S ~ (2.20e6, -5.91e6):
  sin(angle(v, Pi)) = 0.20, so v is NOT in Pi there ((R_A) holds at this jet; numerical). runs/cert_S1_k22.txt.
- 11:00 `m56_cert2.py runs/cert_1_6_1_m2o5_k22.json 2000 150` (2000 bits): Illinois refinement to a t-interval of
  width 4.8e-312; Krawczyk at t1, t2 (radius 1e-301) and on X x T (radius 1e-140): all True; endpoint boxes inside
  X; D on the box at t1: -2.8135920e-235 +- 3.1e-243, at t2: +2.8135920e-235 +- 3.1e-243; dCI on X x T:
  6.5665438e63 +- 3.8e55. CERTIFIED. s* = 0.97463796683914880... (interval of width 1.9e-312), (h, g) = (1, 6).
  Logic: unique continuous real solution curve x(t) on T; det S = D/dCI changes sign on it, so D(x(t*)) = 0 with
  C_{J,I} invertible: [C_I | c_P | c_u] is singular with C_I of full rank, so some (a, b) != 0 lies in Pi(y):
  y = x(t*) is NOT transversally rigid (this does not even need rank C = 26 identically).
  runs/cert2_S1_k22.txt, runs/cert_1_6_1_m2o5_k22_cert2.json.
- Checks: Model.validate (M16's residual and Jacobian, random points, p = 32003 and 67108859) True for the build with
  (h, g, s) symbolic (`t6_validate.py`); sign of D at 24 start points of (1,6,1) equals M40's t18 exact signs
  (M40 real_scan.jsonl; slice-wise CRT lift, independent evaluation); arb_mat.det encloses the exact fmpq_mat
  determinant (`t7_detcheck.py`; arb's radius there is pessimistic, 3e-9 relative, independent of precision).
- S1f (55 branches from (1,6,1), 100 s each): about 20 sign changes of D with dCI fixed on 11 branches (several are
  clean single crossings: starts 9, 11, 22/20, 28, 34, 36); tracker unreliable on some branches (back-and-forth
  stepping on 23, 26, 37: branch jumping or orientation flips) and slow on badly scaled ones (walltime).
- 11:03 `t8_vPi.py runs/cert_1_6_1_m2o5_k22.json` (interval, on the certified box X x T): S = [[5.9075e6, 2.1968e6],
  [6.2012e5, 2.3060e5]] (rank 1, det S encloses 0), Pi = span(2.19675e6, -5.90749e6), v = (-9.7253618, 15.5731896),
  sin(angle(v, Pi)) = 0.200846 (both rows of S): v NOT in Pi, (R_A) holds at y*. runs/t8_vPi_k22.txt.
- 11:10 result.md: verdict DEAD for the real-rigidity route (CLAIM, one engine, interval certificate).

- 11:12 second certificate (start 34, bracket 0.46 .. 0.483): CERTIFIED, s** = 0.81490899940751375041 (width
  9.8e-318); D: +1.287e-235 / -1.287e-235 on the endpoint boxes, dCI = -3.61e65 on X x T; v not in Pi
  (sin -0.9499, interval, runs/t8_vPi_k34.txt). runs/cert_S1_k34.txt, runs/cert2_S1_k34.txt.
- 11:13 S1f finished (979 s): 55 branches: 26 exit (22 reach s = 3/5, 4 return through folds), 28 walltime, 1 error
  (start 54); D flips with dCI fixed on 14 starts (12 distinct curves without 23).

## Dead ends / limits
- Krawczyk on a t-interval of width 1e-12 at 400 bits fails (interval Jacobian too wide: cancellation in the monomial
  expansion of the conditions); at 2000 bits with a t-interval of width 5e-312 and box radius 1e-140 it passes.
- Tracker: Newton's quadratic basin is small (1e-6 scaled); 100-200 steps per unit t on well-scaled branches, more
  on badly scaled ones (scale 1e20..1e100: walltime). Some branches step back and forth (23, 26, 37).

## Next steps (for a successor)
- Second engine at y* (result.md Sec. 6 item 1); E_T(R) by continuation of the zero of det S in (h, g) (item 2).
