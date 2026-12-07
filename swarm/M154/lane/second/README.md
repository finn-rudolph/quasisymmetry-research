# M154, item 4: second derivation of the first test (w = 1, h_F = 0) from the statement's chart rows

Fork of lane M154, 7 Dec 2026. Evidence level of everything below: **exact over Q, internally checked** (a fork of
the lane, not a referee). It is a second engine from the reduced equations on, not from the source polynomials on:

- **Rows:** the statement's files `swarm/M146/attach/rows/field.txt` (`A`, `D_e`) and `rows_jet.txt`
  (`R0_Xi, R1_W12, ..., R7_H40`). Not read: `own_engine.py`, X64 `C3.txt`, X73 `res_L45.json`.
- **Engine:** `chart_engine.py`, own truncated Laurent series in T over python-flint, own parser.
- **Algebra:** Singular Gröbner bases over Q(b) and Q, python-flint gcds, exact determinants; no resultants.
- **Limits of the independence.** By the rows README, the chart rows and the first test's raw rows are two
  reductions of the same source polynomials. I had read `own_engine.py` before writing `chart_engine.py`; the
  series design (jets as ring variables) is similar, the equations and variables are not (c, d, sigma, Q_j/c on the
  chart). The first test's files are read only as comparison targets (`faces_h0.txt`, `wall_h0_polys.txt`,
  `wall_normal_h0_*.txt`, X83's `vwall_faces.txt`); every conclusion is computed from the chart layers.

## Dictionary (statement to wall prime)

beta = b = -dl/2; t = T^2; a = x + b T^2; l = -Dt/t = 2(x - c - d); z = 2(c - d) - b t; Z = T z;
sigma = dl t + 2(c - d) = Z/T - b T^2; c, d = ±Z/(4T) + (x - l/2)/2 ± b T^2/4; D T = -l T/2;
D x = h_F - x^2 + b T Z (from D a, D t); Q_0 = c, Q_{j+1} = (D - sigma) Q_j, r_j = Q_j/c; same for d, s_j with
+sigma; eta = (r_2 - s_2)/2. Equations: E1 = r_2 + s_2 - 2A; E2 = D eta - D_e; R0..R7. Each is multiplied by
c^Nc d^Nd (units times T^-1) to clear inverse powers.

## Results

| Step | What was shown | Result | Transcript |
|---|---|---|---|
| Faces, h_F = 0 | all 13 faces of `brief/faces_h0.txt` rebuilt from chart layers | 13 of 13 identical polynomials | `compare_h0.txt`, `reduce_own.txt`, `compare_H.txt` |
| Faces, h_F = 1 | the same against X83's `brief/vwall_faces.txt` | 13 of 13 identical | `compare_h1.txt` |
| Reduced system | N, J, E b, E l, E p, f from chart faces against `wall_h0_polys.txt` | all ratios 1; N = F * G0, det = -B(B-1)(B-4) | `reduce_own.txt` |
| Moving b, branch F | Gröbner basis of (F, J, den EJ) over Q(b) | (1) | `conclude_own.txt` |
| Moving b, branch G0 | Gröbner basis of (G0, den EG0, J) over Q(b), also with den EJ | (1) | `conclude_own.txt` |
| Constant b not in {0,1,4} | (N, J, 2Ep - El) at p = l/2, plus y b(b-1)(b-4) - 1, over Q | (1) | `conclude_own.txt` |
| Controls | (F, J), (G0, J) over Q(b); pairs of the constant-b generators | vdim 4, 8; 11, 18, 34 (not units) | `controls_own.txt`, `conclude_own.txt` |
| B = 1 | gcd in Q[l] of w30, w31, j (P = L/2, U(l) from w11) | 1: no survivor | `special_own.txt` |
| B = 4 | the same, with the fixed-point condition U + l | (l - 4)(3l - 4): L = 4X/3 and L = 4X | `special_own.txt` |
| Profile strata | reduced Gröbner basis of the X-coefficients of all chart faces on each survivor | equal to the first test's ideals (both inclusions), dimension 3 | `strata_own.txt` |
| First transverse order | 23 linear forms in n0..n2, v0..v3, T for each survivor and A = ±2 | rank 8 for every (omG, lGG, mGGG): the ideal of rank < 8 is (1) | `transverse_own.txt` |
| Transverse rows | 8 row types against `wall_normal_h0_*.txt`, all 8 columns | identical, 4 cases | `compare_transverse.txt` |

No disagreement with the first test was found.

**How the engine's faces sit in the chart** (f = lowest T-layer, B = Z^2; found by exact linear algebra over Q(B)):
- C3 = 8 f(E1); W11 = (8(4B+1) f(E1) - 512 f(E2))/B; W30 = 2 f(R1) = 2 f(T^2 R2).
- W31 = next layer of T^2 R2 - R1 (the lowest layers are the same polynomial).
- H30 = (4/3) f(R0) + (B/2)(C3 + W11); H32 = -(C3 + W11)/2.
- H31 = dW11/2 + (4X - 2L - 2P) C3 + (X + P/2) W11; H33 = -dW11/6 + (X/3 - L/3 - P/6) W11. So H31, H33 add
  nothing to C3, W11 and their derivatives.
- H4v = the polarization sum over j of [s^v](1+s)^j(1-s)^(4-j) T^(2j) R_{3+j}: lowest layer for v even, next layer
  for v odd. The five lowest layers have rank 3 over Q(B): R3 and R7 agree, R4 and R6 agree.

**Details worth knowing**
- At B = 4 the faces w30 and w31 vanish identically once U(l) is taken from w11. The survivors come from
  j = (l - 4)(3l - 4)(27 l^2 - 144 l + 104)/72 and the fixed-point condition U + l = -(l - 4)(3l - 4)/6.
- On G0 the derivative EJ is not needed: (G0, den EG0, J) is already (1) over Q(b).
- Transverse step: the seven non-T columns are free of the profiles and have rank 7; the 7x7 minor of the chosen
  rows is 1425 X^6/131072 (L = 4X/3) and 4815 X^6/131072 (L = 4X). Of the 64 X-coefficients of the 8x8 minors,
  16 are nonzero constants.
- The first test's resultant degrees (30 on F, 530 on G0) were not recomputed; the Gröbner route replaces them.

## Added task: the sub-wall node 0 < w < 1 at h_F = 0 (`subwall_chart.py`, `subwall_chart.txt`)

From the chart equations E1, R0 and Hs = sum_j T^(2j) R_{3+j} only. Exact over Q; X, P and the free profiles
symbolic.

- **Support.** For E1 (times c d), R0, each of R3..R7 and Hs: T-layer 0 has even Z-degree and no beta; T-layer 1
  has only terms of odd Z-degree, so at least 1. Reason: every chart equation is invariant under
  (T, Z_k) -> (-T, -Z_k). A difference from the engine's rows: in R0, R3, R4, R6, R7 layer 1 also has terms without
  beta (Z-degree 1, 3, 5). They cancel in Hs, whose supports equal the engine's H40 counts.
- **Stratum.** The X-coefficients of the spin-free parts at l = 2x generate the parent's ideal (both inclusions):
  omF = 4, hFF = hFFF = hFFFF = 0, lFF = -4, lFG = -2 omG, mFFF = 8, mFFG = 6 omG, mFGG = -4 lGG.
- **First order** in (n0, n1, B) at l = 2x + n0, Dl = -2x^2 + n1, DP = xP - P^2:

  | Form | n0 | n1 | B |
  |---|---|---|---|
  | 8 E1 (= C3) | 3X/2 | 1/2 | -P(2P + 3X)/2 |
  | (4/3) R0 (= H30 at this order) | 55X/3 | 19/3 | -(38P^2 + 49PX - X^2)/3 |
  | Hs (= H40) | 785X/12 | 93/4 | -(558P^2 + 629PX - 18X^2)/12 |

  These are the parent's three forms. H30 - (4/3) R0 = (B/2)(C3 + W11) is of second order at this base.
- **Combination.** Hs - (26/3) R0 + (860/3) E1 = -(2/3) X^2 B, with no n0, n1, P. That is
  H40 - 13 H30/2 + 215 C3/6. The determinant of (8 E1, (4/3) R0, Hs) on (n0, n1, B) is -2X^3/9.
  Each single row gives the same: R_{3+j} + c_j (-13 R0 + 430 E1) = -c_j X^2 B, c_j = 1/24, 1/6, 1/4, 1/6, 1/24.
- **Not rederived here:** the forcing of the base (l = 2x, the trace DP = xP - P^2) and the first-order form of
  W31. The chart's C3, W11, W30, W31 faces are the same polynomials as the engine's, so these agree by construction.

## Replay (from the repository root, in this order; each under 1 min)

~~~sh
R="SW_CORES=4-5 SW_MEM_GB=1 swarm/sw run M154"; S=swarm/M154/lane/second
$R $S/layers_chart.py 0 > $S/layers_chart.txt          # writes chartlayers_h0.txt
$R $S/layers_chart.py 1 > $S/layers_chart_h1.txt       # writes chartlayers_h1.txt
$R $S/compare_h1.py 0 > $S/compare_h0.txt
$R $S/compare_h1.py 1 > $S/compare_h1.txt
$R $S/compare_H.py > $S/compare_H.txt
$R $S/reduce_own.py > $S/reduce_own.txt                # writes own_polys.txt
$R $S/conclude_own.py > $S/conclude_own.txt
$R $S/controls_own.py > $S/controls_own.txt
$R $S/special_own.py > $S/special_own.txt
$R $S/strata_own.py > $S/strata_own.txt
$R $S/transverse_own.py > $S/transverse_own.txt        # writes transverse_{a,b}_{2,-2}.txt
$R $S/compare_transverse.py > $S/compare_transverse.txt
$R $S/subwall_chart.py > $S/subwall_chart.txt
~~~

`faces_chart.py` (optional) lists the raw lowest layers in x, l_k, Z_k (`chartfaces_raw_h0.txt`). The `sing_*.txt`
files are the Singular transcripts of the runs above.
