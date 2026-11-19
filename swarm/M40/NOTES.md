Last updated 2026-11-19 00:12 by M40 (Claude Fable 5.2)

# M40 notes: the re-centring mechanism behind (AX)(i) and (ii-a)

Status: STOPPED 2026-11-19 00:12 (context nearly used up). Final account: `result.md`; statements and proofs:
`theorem.md`. Everything below is the log; times before 22:27 on 18 Nov were corrected from file times.
No background process is left running. Not restartable as a lane; a successor can use the tools as they are.

Restart of the partial censuses (points already in the .jsonl files are skipped):
    SW_TIMEOUT=10000 swarm/sw run M40 swarm/M40/m40_census.py 53 planeI_h1 'h=1;g=*;s=1..52'
    SW_TIMEOUT=10000 swarm/sw run M40 swarm/M40/m40_census.py 53 planeIIa 'h=*;g=*;s=0'
    .venv/bin/python swarm/M40/census_report.py swarm/M40/runs/census_planeIIa_p53.jsonl     # then t8_ext10.py at each FAIL
Exact real scan: `swarm/sw run M40 swarm/M40/t18_real_scan.py 12 1 6 2/5 1 6 3/2 1 6 2` (10 min of set-up, then about
8 min per slice; it writes a 77 MB cache runs/real_scan_cache_12.pkl: delete it before a sync).

## Plan (order of work)

1. Own exporter `m40_export.py` (copy of M32's gx7 with (T, u12, u21) affine in one line parameter `tt`, exports
   q = d_xx u_z(0), u_y''(0), d_xz u_x(0)); reduction script `m40_red.py` (invariant system, M = [C | c_P | c_u],
   det M or minors, Singular/msolve files). Reproduce the checker's slices (1, 6, 0), (2, -4, 0).
2. K40 leg: eliminant of nr2 over the 338 non-symmetric stage-9 points in M31's `slices.py` against q/2 in gx7.
3. Line g0 = 6, s0 = 0, h0 = tt: (a) sat(inv + q, Lsym); (b) E_det on the line.
4. `theorem.md`: unified statement (velocity of (Re z, Im z') at the crossing is g (s, q - (g - 4h) s)); reduced
   statement (R) as an implication; case table (K33).
5. Slices at two primes incl. special planes; sizes with symbolic parameters.
6. Real question: det M at the 55 real points of (1, 6, 1), real paths.
7. Pitchfork picture (time-boxed 2 h).

## Facts fixed while reading (for theorem.md)

- Re-centring vector at an invariant jet over (h, g, s): odd, second-jet part (dP, du11) = (q + 4hs, -q + (g - 4h)s),
  q = d_xx u_z(0) (Astra; checker confirmed mod 32003). Derivation: d_x (S B)_x = 0 at 0 gives d_xz u_x = -q - 2hs;
  d/dl (n.S n) = d_z S_xx + 2 tau s2, tau = g/2 - h.
- In M37's coordinates (Re z, Im z') = (P + s1, 2 y s1), y = -g/2: velocity along the axis at the crossing is
  g (s, q - (g - 4h) s): zero iff s = 0 and q = 0 (g != 0). So (i) and the nr2 half of (ii-a) are the two components.
- The ni2 half of (ii-a) is a stage-9 statement (R1): s = 0, q = 0 => u_y''(0) = 0.
- Dimension count (heuristic): det M = 0 on V_9^ns is one condition (curve in the (h, g)-plane for (ii-a), surface for
  (i)); the prescribed-velocity test (Prop. T: v in pi(ker M)) is two conditions (points for (ii-a), a curve for (i)).

## Done

- 21:48 `m40_engine.py`: model of the invariant stage-9 jets and of the linearised odd system (first order in the odd
  directions, exact mod p, second jet affine in named parameters). Validated at random points against M16's residual
  and Jacobian (`Model.validate`). 0.2 s per slice after 7 s of set-up. q = -2 e3_3 - 4s, u_y'' = 2 e3_1,
  d_xz u_x = 2 e3_3 + 2s (so d_xz u_x + q = -2hs at h = 1: Astra's identity).
- 21:54 `m40_point.py`, `m40_slice.py`: pointwise test of (R): msolve parametrisation of the invariant points, then at
  every Galois orbit (generic point in F_p[theta]/phi) rank C, rank M, dim pi(ker M), and whether the prescribed
  velocity v = (q + 4hs, -q + (g - 4h)s) lies in pi(ker M). 1.5-2 s per slice. CLAIM mod 32003: (1,6,1) 535 points,
  (1,-2,3/2) 536, (1,6,0) and (2,-4,0): chart A (q != 0) 338 points, chart B (q = 0, u_y'' != 0) empty; rank M = 28
  = rank C + 2 at every point (transversally rigid); PASS. Reproduces M32 and the checker without any determinant.
- 21:55 K40 leg (`t4_k40.py`): at (1, 6, 0) mod 32003 the univariate polynomial of nr2 over the 338 non-symmetric
  stage-9 points of M31's engine (Singular, text from M31's writer) equals the product of (X - q/2) over this
  engine's 338 points (squarefree parts equal, degree 338; control with q -> -q fails). So nr2 = q/2. exact mod p.
- 22:02 `x1_velocity_check.py` (sympy, exact, general 3-jet with second jet of symmetric type): P'(0) = q + 4hs,
  s1'(0) = -q + (g - 4h)s, d_xz u_x = -q - 2hs, tau = g/2 - h, kappa' = 0, |B|' = 0. ALL OK.
- 21:58 Census on the line g0 = 6, s0 = 0 over all h0 in F_101 (`m40_census.py`, `census_report.py`, 141 s):
  338 points on 90 slices (337 at h0 = 6 [g = h] and 6 other values, 331 at h0 = 2 [g = 3h], 332, 335 once; none at
  h0 = 0); chart B empty everywhere; RANK DROPS at h0 = 62 and h0 = 82: one F_101-rational jet each with rank C = 26,
  rank M = 27 (dim pi(ker M) = 1), and v NOT in pi(ker M). So det M = 0 does occur on non-symmetric invariant jets
  (E_det is not empty on the line), and there the prescribed-velocity test still excludes the extension. No slice
  fails (R). CLAIM (one small prime).
- 22:13 `m40_red.reduce_ff`: fraction-free elimination on a chart (unit and parameter pivots, guards recorded and
  divided out).
- 22:15 E_q on the line g0 = 6 (`t7_Eq.py`, runs/t7_0_6_1_0_p32003.json; CLAIM mod 32003): chart B (s = 0, q = 0,
  e3_2 != 0; there u_y'' = -(16h + g) e3_2 / 3) with h0 = tt symbolic reduces to 4 equations in (e3_2, e4_3, e4_4, tt),
  guards tt (tt - 15/2)(tt - 2)(tt + 3/2); the solution set is 336 points (tt, jet) in ONE Galois orbit; the
  polynomial of tt is irreducible of degree 336. So (R_B) FAILS at stage 9 at 336 values of h0 on this line (none in
  F_32003, none in F_101), and E_q is a curve in the (h, g)-plane.
- 22:17 `m40_ext10.py`, `t8_ext10.py`: pointwise stage-10 test at a stage-9 point (the 12 even stage-10 conditions
  are affine in 5 free + 7 level-9 coordinates; rank A = 7, rank [A|b] = 8 = no extension). (1,6,1): none of 535
  points extends; (1,6,0): none of 338. `t9_Eq_ext10.py`: at the generic point of the 336-point orbit of E_q the jet
  does NOT extend to stage 10 (rank 7 against 8). So chart B is empty at stage 10 on the whole line g0 = 6 off the
  four guard values: the K7 pattern (stage 9 fails at isolated parameters, stage 10 holds). CLAIM mod 32003.
- 22:21 `theorem.md` written (Lemma 1, Theorem 2, (R), Theorem 3, case table, heuristic count).
- 22:23 Background (single thread each): census of (R) on the plane s = 0, all (h, g) in F_53^2
  (runs/census_planeIIa_p53.*) and on the plane h = 1, all (g, s) in F_53^2 (runs/census_planeI_h1_p53.*). Restart
  with the same command lines (points already in the .jsonl are skipped); report with `census_report.py FILE`.

- 22:36 Special planes at two primes (`runs/slices_special.txt`, 20 slices x {32003, 65521}, all PASS (R), every point
  transversally rigid, chart B empty): (ii-a) g = h (337 points), g = 3h (331), h = 0 (NO non-symmetric stage-9 jet:
  charts A and B empty), 8h + g = 0 (338), 16h + g = 0 (338), (3,5,0); (i) h = s (535), 4h + 5g = 0 (535), g = 2h
  (534), 2h + s = 0 (534), (3,5,7), (1/3,7/5,2/7) (536). h = 0 slices take 25-30 s, the others 2-6 s.
- 22:33 `t8_ext10.py 101 62 6 0 82 6 0`: at the two rank-drop slices of the F_101 line census no stage-9 point extends
  to stage 10 (rank 7 against 8 at every orbit).
- 22:33 `m40_crt.py 1 6 1`: reduced invariant system over Q at (1,6,1) by CRT from 14 primes (largest coefficient 15
  digits, check prime ok; runs/invQ_1_6_1.json); msolve over Q: 55 real solutions. Sorted lists of nr2 = -e3_3 - 2s
  and ni2 = -e3_1 agree with M32's 55 exact real points (`swarm/M32/runs/q2_L9.ms.real`, M31's engine) to 1.6e-16
  and exactly: second cross-engine check, now also for r = -2 ni2. The real points are badly scaled: max |coordinate|
  from 4e1 to 2e39 (33 of 55 below 1e5).
- 22:30 `m40_float.py` (float engine, same kernel coordinates, linear algebra lifted from p = 67108859; agrees with the
  mod-p model on low-stage conditions, on the odd matrix and with finite differences), `m40_real.py`, `t13_real.py`.

- 22:55 FIRST FAILURE OF (R_A) (census plane h = 1, p = 53, running): at (h, g, s) = (1, 3, 39) mod 53 one
  F_53-rational invariant stage-9 jet has rank C = 26, rank M = 27 and the prescribed velocity v = (42, 22) IN Pi(y)
  (also by rank [C | c_P vP + c_u vu] = 26, `t14_failpoint.py`); the pointwise stage-10 test (`t8_ext10.py 53 1 3 39`)
  shows that none of the 536 points extends. So (R) is strictly stronger than (AX)(i) and fails at isolated points of
  a parameter plane, as the count of theorem.md Sec. 5 predicts; (AX)(i) holds there. CLAIM (one small prime).
  Other rank drops on that plane so far, all with v not in Pi: (1,2,16), (1,2,28), (1,3,22), (1,4,13), (1,5,24).
- 22:50 M41's stage-9 hits on h0 = 0 mod 101 (g0 = 25, 30) reproduced: one non-symmetric stage-9 jet each (q != 0),
  transversally rigid; none at g0 = 26.

- 23:05 E_q on two lines at two primes (`runs/t7_lines.txt`, `runs/t9_lines.txt`): line g0 = 6: 336 points at 32003
  (one orbit) and at 65521 (8 orbits; h0 = 11923, 54288 rational); line h0 = 1: 249 points at both primes (g0 = 2159,
  26067 rational at 32003; 21913, 38205 at 65521). At every orbit: all stage <= 9 conditions hold (unreduced), q = 0,
  u_y'' != 0, and the stage-10 linear system is inconsistent (rank 7 against 8). Guard values of both lines
  (h0 = 0, 2, 15/2, -3/2 at g0 = 6; g0 = 12, 4/5, 3, -4 at h0 = 1): slices pass, chart B empty
  (`runs/slices_guards.txt`). So chart B (nr2 = 0, ni2 != 0) is EMPTY AT STAGE 10 for all h0 on g0 = 6 and all
  g0 != 0 on h0 = 1 (CLAIM, two primes).
- 23:10 K40 leg for E_q (`t15_Eq_k40.py`): at (h0, g0) = (11923, 6) and (54288, 6) mod 65521 M31's engine + Singular has
  exactly one stage-9 jet with nr2 = 0, s1 != 0 and 337 with nr2 != 0; at (11924, 6): none and 338. The slice pipeline
  gives the same (A 337 + B 1; A 338 + B 0).
- 23:20 More lines for chart B (`runs/t9_lines2.txt`, two primes): E_q has 248 points on g = -8h, 246 on g = h, 202 on
  g = 3h, 248 on g = -16h, 336 on (1,2) + t (3,-5), NONE on h = 0 (g symbolic); no orbit extends to stage 10.
- 23:15 `t16_bruteforce.py`: third opinion on dim Pi at F_p-rational jets, through M16's full bilinear Jacobian (no
  kernel coordinates, no conditions): (1,6,0) mod 32003: dim Pi = 0 at the 3 rational jets; (62,6,0) mod 101: dim Pi =
  0, 1, 0: the census hit is reproduced.
- 23:20 `t17_exact_point.py`: at two real jets of (1,6,1) in exact rational arithmetic (rows lifted to Q, 128-bit
  points, 50-digit SVD): rank C = 26 (two singular values 1e-51), rank M = 28: transversally rigid, as mod p.
- 23:25 Running in the background: `t18_real_scan.py 30 1 6 1 ...` (exact scan of the real jets along s at (1,6):
  number of real jets, ranks, sign of D on 28 fixed columns; runs/real_scan.txt, real_scan.jsonl).

- 23:30 `t19_rankC.py`: rank C = 26 at RANDOM points of the coordinate space (two primes; float64 at points of size 1:
  two singular values 1e-14): four odd kernel directions never enter, so Pi(y) = 0 <=> rank M(y) = 28, and full rank
  mod p gives full rank over Q. Hence all 535 jets of (1,6,1), in particular M32's 55 real ones, are transversally
  rigid.
- 23:32 Stage 10 at the six chart-B failures of the (ii-a) plane census mod 53 ((1,15), (2,9), (2,52), (3,27), (4,30),
  (6,38)): no jet extends (`runs/census_planeIIa_p53_fail_ext10.txt`).
- 23:38 `m40_norm.py`: N(t) = product over the jets of det M (28 fixed columns); on the line g0 = 6 over F_101 it
  vanishes exactly at t = 62, 82 (`runs/norm_lineg6_p101.txt`): building block for E_det by interpolation (proposal
  in result.md Sec. 5).
- 23:42 `t16_bruteforce.py 53 1 3 39`: the failure of (R_A) confirmed through M16's full Jacobian: dim Pi = 1,
  v = (42, 22), rank [J_oo | vP J dP + vu J du11] = rank J_oo.
- 23:40 Running: `t18_real_scan.py 12 1 6 1 1 6 3/5 1 6 2/5 1 6 3/2 1 6 2` (exact; runs/real_scan.txt; the cache
  runs/real_scan_cache_12.pkl is large and must not be committed: delete it when done).

- 00:05 (19 Nov) Exact real scan (`runs/real_scan.txt`, `real_scan.jsonl`): (1,6,1): 55 real jets, rank C = 26 at each
  (27th singular value < 1e-20 of the 26th), largest Taylor coefficient 9e5 .. 3e100, sign of D on 28 fixed columns
  25 +, 30 -; (1,6,3/5): 66 real jets (degree 536 there), 34 +, 32 -. The printed "rank C = 26 at 52 / 63" uses an
  absolute threshold and undercounts; the per-point records are in the .jsonl. Stopped after two slices.
- 00:10 Final census state mod 53: plane h = 1: 746 of 2704 points, 18 rank drops, (R_A) fails once ((1,3,39));
  plane s = 0: 913 of 2756 points, 16 rank drops (none with v in Pi), chart B non-empty at 13 points; stage 10 holds
  at all 14 failures (`t8_ext10.py`, `runs/census_planeIIa_p53_fail_ext10.txt`).

## Dead ends

- Chart B on the line with constant pivots only: 14 equations in 14 unknowns + tt; msolve 1.9 GB after 250 s, killed.
- FLOAT64 IS NOT ENOUGH for the odd matrix at real jets (`m40_float.py`, `m40_real.py`, `t13_real.py`): the real jets of
  (1,6,1) are badly scaled (level-8 coefficients 1e8 at the SMALLEST real jet, up to 1e39 in e4_2 at the largest),
  and float64 returns rank C = 27 (sigma_27 = 2.5e-4, stable under perturbation) where exact arithmetic gives 26;
  the "sign changes of D" along float paths were artefacts (runs/*_FLOAT64_UNRELIABLE.txt). The float engine agrees
  with the mod-p model entry by entry at small integer points (`t11c.py`), so it is the evaluation at the solutions
  that fails (cancellation). Use exact rationals or >= 50 digits (t17, t18). Not tried: a multiprecision
  predictor-corrector on the Q-lifted polynomials.
- Kernel form of (R_A) at the slice (1,6,0) (`t10_kerform.py`: invariant equations unreduced + C w + c_P - c_u = 0 +
  zz q = 1; 57 polynomials, 61 variables, degree <= 4): msolve SIGSEGV after 53 s at 2.1 GB. With M32's `--ker` (> 2 GB)
  this closes determinant-free Groebner forms of (R_A); the pointwise form (m40_slice.py) is the usable one. So a
  whole-line decision of chart A needs symbolic stage 10 or E_det as a finite set, neither available locally.

## Next steps (for a successor; the lane has stopped)

1. Real zeros of det M: multiprecision predictor-corrector on the Q-lifted polynomials (pieces in `t18_real_scan.py`);
   follow det S (2 x 2 Schur complement) and det C_I separately, not det on fixed columns.
2. E_det on a line by interpolation of `m40_norm.py` (proposal in result.md Sec. 5), then chart A on the whole line by
   pointwise tests, as done for chart B.
3. E_T: more failures of (R_A) (census at a second prime), and whether stage 10 holds along it.
4. Pitchfork / Y' (brief step 5): untouched.
