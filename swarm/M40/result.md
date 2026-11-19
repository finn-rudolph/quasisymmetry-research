Last updated 2026-11-19 00:12 by M40 (Claude Fable 5.2)

# M40 result: the re-centring mechanism behind (AX)(i) and (ii-a)

**Status.** The mechanism is ONE statement for both parts and is proved as an implication (theorem.md). It does NOT
decide (AX)(i) or (ii-a) for all parameters: the reduced stage-9 statement (R) holds on every slice and line tested
with rational or generic parameters, but it is false in general (it fails at isolated parameter points found by
census, where stage 10 itself still excludes the jet). Nothing here changes a line of `rounds/R8/STATUS.md` except
the notes "mechanism" for (AX)(i) and "(ii-a): chart nr2 = 0" (Sec. 4). Evidence words: `rules/COMMON.md`. Not
refereed.

## 1. Proved (theorem.md; hand proofs, identities machine-checked)

| Statement | Where | Check |
|---|---|---|
| Lemma 1: at a second jet of symmetric type the odd second-jet coordinates move along the field line with (P', s1')(0) = (q + 4hs, -q + (g - 4h)s), q = d_x^2 u_z(0); also d_xz u_x = -q - 2hs, tau = g/2 - h, kappa' = 0. In M37's coordinates d/dl (Re z, Im z') = g (s, q - (g - 4h)s); q - (g - 4h)s = kappa''/kappa. | theorem.md Sec. 1 | `x1_velocity_check.py` (sympy, exact, general 3-jet): ALL OK |
| Theorem 2: an invariant stage-9 jet y that is the truncation of a stage-10 jet has v(y) = (q + 4hs, -q + (g - 4h)s) in Pi(y) = (dP, du11)(odd part of T_y N_9). | Sec. 2 | uses M37 Prop. T (ACCEPTED) and parity |
| Theorem 3: the reduced statement (R) = (R_A) [v(y) not in Pi(y) whenever v(y) != 0] + (R_B) [s = 0, q = 0 => d_x^2 u_y(0) = 0] implies (AX)(i) and (ii-a). Implication only. | Sec. 3 | case table Sec. 4 (K33) |
| One mechanism: (AX)(i) and the nr2-half of (ii-a) are the two components of the statement "the lift (z, z') of the axis is tangent to the symmetric type at the crossing"; they hold wherever the invariant stage-9 jets are transversally rigid (Pi = 0). The ni2-half is not of this kind. | Sec. 3 | - |

## 2. Identifications across engines (exact)

- nr2 = q/2 = -e3_3 - 2s and ni2 = -r/2 = -e3_1 (e3_i: kernel coordinates of M32's model, used here).
  (a) (1, 6, 0) mod 32003: the univariate polynomial of nr2 over the 338 non-symmetric stage-9 jets of M31's engine
  (Singular, input text from M31's writer; no qslib) equals the product of (X - q/2) over this lane's 338 jets
  (degree 338, squarefree parts equal; the control q -> -q fails). `t4_k40.py`.
  (b) (1, 6, 1) over Q: this lane's reduced system (CRT from 24 primes, check prime) has 55 real solutions (msolve);
  the sorted lists of -e3_3 - 2 and of -e3_1 agree with nr2 and ni2 of M32's 55 exact real points (M31's engine) to
  1.6e-16 and exactly. `m40_crt.py`, runs/invQ_1_6_1.json.
- Third opinion on Pi(y) (`t16_bruteforce.py`): M16's full bilinear Jacobian at F_p-rational jets, no kernel
  coordinates and no conditions: same dim Pi as the model (0 at three jets of (1,6,0); 0, 1, 0 at (62,6,0) mod 101).

## 3. Tools (all in `swarm/M40/`; run with `swarm/sw run M40 ...`)

| Script | What | Cost |
|---|---|---|
| `m40_engine.py` | invariant stage-9 (or 10) jets and the linearised odd system, first order in the odd directions, exact mod p, second jet affine in parameters; validated against M16's residual and Jacobian at random points | 7 s set-up, 0.2 s per slice |
| `m40_slice.py p h g s ...` | (R) on a slice, pointwise at every Galois orbit of invariant stage-9 jets: rank C, rank M, dim Pi, v in Pi; charts A (q != 0), B (q = 0, r != 0) at s = 0 | 2-6 s (h = 0: 30 s) |
| `m40_census.py`, `census_report.py` | the same at every F_p-point of a line or plane | - |
| `m40_ext10.py`, `t8_ext10.py p h g s` | pointwise stage 10 at every stage-9 jet of a slice: the 12 even stage-10 conditions are affine in 5 free + 7 level-9 coordinates; rank A = 7, rank [A b] = 8 means no extension | 15-30 s |
| `t7_Eq.py`, `t9_Eq_ext10.py p h g dh dg` | chart B on a line with a symbolic parameter (fraction-free elimination with unit and parameter pivots, `m40_red.reduce_ff`), the finite set E_q, stage 10 at its points | 15-40 s |
| `m40_crt.py`, `t17_exact_point.py`, `t18_real_scan.py` | the model over Q by CRT; real jets (msolve); ranks and sign of det M at real jets in exact rational arithmetic | 5-10 min per slice |

## 4. Computed evidence (CLAIM: exact mod p; primes 32003 and 65521 unless said)

**4.1 Slices.** (R) passes, with EVERY invariant stage-9 jet transversally rigid (rank M = 28 = rank C + 2) and chart B
empty, on 20 slices at both primes (`runs/slices_special.txt`): (ii-a): (2,2,0), (-3,-3,0) [g = h, 337 jets], (1,3,0),
(2,6,0) [g = 3h, 331], (0,5,0), (0,-3,0) [h = 0: no non-symmetric stage-9 jet at all], (1,-8,0), (-2,16,0)
[8h + g = 0, 338], (1,-16,0), (3,5,0); (i): (2,5,2), (-1,3,-1) [h = s, 535], (5,-4,1), (-5,4,2) [4h + 5g = 0, 535],
(1,2,-1), (3,6,2) [g = 2h, 534], (1,5,-2), (2,3,-4) [2h + s = 0, 534], (3,5,7), (1/3,7/5,2/7) [536]. Also (1,6,1) [535],
(1,-2,3/2), (1,6,0), (2,-4,0) at 32003. On h0 = 0, M41's stage-9 hits g0 = 25, 30 mod 101 are reproduced (one
non-symmetric jet each, q != 0, transversally rigid: (R) excludes them).

**4.2 The line g0 = 6, s0 = 0 (X37's baseline line; h0 = t).**
- Chart B, stage 9, t symbolic: 4 equations (<= 263 terms, degree <= 20) in 3 unknowns and t; guards
  t (t - 15/2)(t - 2)(t + 3/2). E_q = 336 values of t (irreducible eliminant of degree 336 mod 32003; 8 factors mod
  65521 with roots t = 11923, 54288): there a non-symmetric stage-9 jet has q = 0, r != 0, so **(R_B) fails at stage
  9**. Confirmed in M31's engine with Singular at the two rational roots (one jet with nr2 = 0, s1 != 0; none at
  t = 11924). At every point of E_q the stage-10 system is inconsistent; the four guard values pass as slices.
  **So chart B (nr2 = 0, ni2 != 0) is empty at stage 10 for every h0 on this line.** Same on h0 = 1 (249 values of
  g0), g = -8h (248), g = h (246), g = 3h (202), g = -16h (248), (1,2) + t (3,-5) (336), h = 0 (none);
  `runs/t7_lines.txt`, `t9_lines.txt`, `t9_lines2.txt`, `slices_guards.txt`. (X37 has since posted chart B for all
  (h0, g0) at stage 10, two primes; the line results here are an independent engine and method.)
- Chart A: census over all h0 in F_101 (`runs/census_lineg6_p101.jsonl`): (R) passes on all 101 slices; det M = 0
  occurs at h0 = 62 and 82 (one F_101-rational jet each, rank M = 27, dim Pi = 1) but q (1, -1) is not in Pi there,
  and no jet of those slices extends to stage 10 (`t8_ext10.py`). Not decided for all h0: Sec. 5.

**4.3 Where (R) fails.** Census of the plane h = 1 over F_53 (partial, Sec. 7): at (h, g, s) =
(1, 3, 39) mod 53 one F_53-rational invariant stage-9 jet has rank C = 26, rank M = 27 and v = (42, 22) IN Pi(y)
(two formulations and a brute-force third, Sec. 7), so **(R_A) fails**; the pointwise stage-10 test shows that none of the 536
jets of that slice extends: (AX)(i) holds there, the first-order test is merely silent. One small prime.

## 5. Where the mechanism can fail, and sizes (answer to the brief's steps 1, 3, 6)

Heuristic count (theorem.md Sec. 5), confirmed by the computations above in each case:

| Set | Definition | Expected | Found |
|---|---|---|---|
| E_det | parameters with a non-rigid jet (rank M < rank C + 2) | curve in the (h,g)-plane for (ii-a), surface for (i) | 2 of 101 points of the line g0 = 6 mod 101; plane censuses Sec. 7 |
| E_T | (R_A) fails: v in Pi | isolated points for (ii-a), a curve for (i) | (1, 3, 39) mod 53 |
| E_q | (R_B) fails: non-symmetric jet with q = 0 | curve in the (h, g)-plane | degree 336 in h, 249 in g; 248, 246, 202 on special lines; empty on h = 0 |

- "(ii-a) from stage-9 data" (prior-art check, item 4) is true on slices and FALSE for all parameters: (R_B) fails on
  the curve E_q. On E_q stage 10 is needed and suffices (lines above; X37 for the plane).
- "(R) for all parameters" is false for (i) as well (E_T). What remains true for all parameters is the reduction of
  the support: a counterexample to (AX)(i) at stage 10 lies over E_T, one to the nr2-half of (ii-a) over E_T.
- Symbolic sizes. With one symbolic line parameter the model has 28 even conditions (<= 501 terms) and 28 odd rows
  (17300 terms in all); chart B reduces to 4 small equations (above). For chart A no reduced statement could be
  formed: det M was not computed symbolically (a 28 x 32 matrix whose reduced determinant has degree 32-34 and
  5e4 terms already at a slice), and the determinant-free kernel form (57 polynomials, 61 variables, degree <= 4)
  makes msolve crash at 2.1 GB already at a slice (`t10_kerform.py`; M32's `--ker`: > 2 GB). The degree of E_det was
  not measured. **No cluster request**: a symbolic run of (R_A) is not available in a form that is lighter than
  stage 10, and for F_p-points M41's stage-10 census is cheaper than a census of (R) followed by stage 10 at the
  failures. A census of (R) is worth cluster time only to map E_det / E_T (structure), not to decide (AX).
- A route that IS open (proposal, not requested; building block tested): E_det on a line by interpolation. The norm
  N(t) = product over the jets over t of det M (28 fixed columns) is a rational function of the line parameter;
  `m40_norm.py` evaluates it at 3 s per slice. On the line g0 = 6 over F_101 it vanishes exactly at t = 62, 82, the
  two rank drops of the census (`runs/norm_lineg6_p101.txt`). With about 2 deg N slices at p = 65521 (the estimate
  deg N of order 1e4 gives 6e4 core-seconds: an array job), rational reconstruction gives E_det on the line as a
  polynomial; adding each irreducible factor phi(t) = 0 to the chart-A system makes the set of non-rigid jets finite,
  and the pointwise tests (v in Pi; stage 10, `m40_ext10.py`) then decide chart A on the WHOLE line, as was done here
  for chart B through E_q. Not written: the reconstruction and the chart-A system with phi appended.

## 6. The real question (brief, step 4) and the known real jets (K33)

- (1, 6, 1): all 535 invariant stage-9 jets have rank M = 28 mod 32003, hence also over Q; with rank C = 26
  (an identity at random points mod two primes, `t19_rankC.py`; at two real jets in exact rational arithmetic the
  two smallest singular values of C are 1e-51 at 50 digits, `t17_exact_point.py`) all 55 real jets of M32 are
  transversally rigid: (R_A) holds on the known real jets with strain. The symmetric jets (the only known real
  invariant stage-10 jets) have s = q = r = 0: last row of the case table.
- Exact evaluation at ALL 55 real jets of (1, 6, 1) (`t18_real_scan.py`: model over Q by CRT, 128-bit points,
  60 digits; `runs/real_scan.jsonl`): rank C = 26 at each (27th singular value below 1e-20 of the 26th). The jets are
  very badly scaled (largest Taylor coefficient from 9e5 to 3e100), so the normalised smallest singular value of M
  (between 1e-4 and 8e-34) says nothing about closeness to {det M = 0}; rigidity itself rests on the mod-p rank.
  At (1, 6, 3/5) there are 66 real jets (the degree is 536 there, 535 on h = s), rank C = 26 at each; the scan was
  stopped after these two slices.
- Whether det M vanishes on REAL invariant stage-9 jets with g s != 0 is NOT decided. The float64 route failed: at
  the solutions float64 gives rank C = 27 where the exact value is 26 (cancellation; the float engine agrees with
  the mod-p model entry by entry at small integer points), and the sign changes of the float determinant along
  paths were artefacts. The sign of D = det of M on 28 fixed columns is 25 times +, 30 times - at the 55 real jets,
  but D = det(C_I) det(S) with S the 2 x 2 Schur complement whose determinant is the meaningful one, so a sign of D
  proves nothing without following a branch. What is needed: a predictor-corrector in >= 50 digits on the Q-lifted
  polynomials, following det S and det C_I separately.
- Step 5 (pitchfork, Y'): not done. Lyapunov-Schmidt with the Z/2 symmetry predicts a branch of non-invariant
  stage-9 jets leaving the invariant jets along {det M = 0} wherever the kernel is one-dimensional (the odd system is
  square: 28 equations, 26 essential odd coordinates + dP + du11); over F_p such points exist (Sec. 4.2). Whether
  M36's real 3-fold Y' is this branch needs a real point of {det M = 0}, which was not found (previous item).

## 7. Censuses of (R) mod 53 (partial: stopped with the lane; restart commands in NOTES.md)

| Plane | Points done | Rank drops (det M = 0) | (R_A) fails | Chart B non-empty | Stage 10 at the failures |
|---|---|---|---|---|---|
| (i): h = 1, (g, s) in F_53^2, g s != 0 | 746 of 2704 (g = 1..15) | 18 | 1: (1, 3, 39) | - | no jet extends |
| (ii-a): s = 0, (h, g) in F_53^2, g != 0 | 913 of 2756 (h = 0..17) | 16, none with v in Pi | 0 | 13 points (E_q) | no jet extends at any of the 13 (`runs/census_planeIIa_p53_fail_ext10.txt`) |

Every rank drop is one F_53-rational jet with rank M = 27 (dim Pi = 1). The row h = 0 of the second plane has no
non-symmetric stage-9 jet at any g. Files: `runs/census_planeI_h1_p53.jsonl`, `runs/census_planeIIa_p53.jsonl`
(one JSON record per slice: orbits, ranks, verdict), summary by `census_report.py FILE`. The frequencies (about one
rank drop per 40-60 points, one E_q point per 60) fit curves of F_p-points in a plane, as counted in Sec. 5.
The failure at (1, 3, 39) was recomputed in two rank formulations and through M16's full Jacobian
(`t14_failpoint.py`, `t16_bruteforce.py`): dim Pi = 1, v = (42, 22) in Pi.

## 8. Open ends

1. E_T for (i): is the curve {v in Pi} real, and does stage 10 hold along it (it does at the one F_53-point found)?
2. Real zeros of det M: needs a multiprecision continuation on the Q-lifted polynomials (the pieces are in
   `t18_real_scan.py`).
3. The degree of E_det, and E_det as a finite set on a line (would turn chart A on a line into finitely many
   pointwise stage-10 tests, as was done for chart B).
4. Referee: theorem.md Theorem 2 leans on M37's Prop. T and on M32's model being a description of N_9.
