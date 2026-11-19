Last updated 2026-11-19 01:18 by M45 (Claude Fable 5.2)

# M45 NOTES: the one-torus test (M28's G7) at the linear level

**STATUS (19 Nov 01:18):** GATE DONE (CLAIM: 30 digits, two engines for the kernel; float64 for scans and second order).
1. The linearised one-torus system (S1) at ANY axisymmetric torus is a regular linear ODE system of dimension 5 along
   the poloidal circuit (symbolic, general psi and F; `calc.py general`). M28's singular points P_t = 0 are artefacts.
2. Solov'ev c = 2: det(M_k(s) - 1) = i e^{5 pi i k q} rho_k(s), rho_k real. Generic torus: kernel 0 for k >= 2,
   = the two Killing fields for k = 1 (rho_1 = 0 identically, 4e-29). EXCEPTIONAL tori (sign changes of rho_k):
   k = 2: s = 0.04697407367002554067166718339 and 0.741722069405; k = 3: 0.014217100444, 0.402421233131,
   0.743847619187; k = 4: 0.233581408072, ~0.412, ~0.762; k = 5: five; k = 6: four found. One-dimensional non-Killing
   kernel there, verified at 30 digits for the first one (`verify.py`).
3. SECOND-order neighbourhood (10 equations for 9 functions): the first-order kernel element does NOT extend at any
   of the 5 exceptional tori tested (obstruction 7-50 % of the largest term; calibrated: 1e-12 for Killing fields).
Remaining: robustness (c = 1, 4), kernel description, result.md.

## 0. Formulation used (derived here; one-line proofs)

Normal form of M28 Sec. 0: X(psi, theta, t), X_theta = u, X_t = B, (E1)-(E4). For a perturbation dX = v(X) (v a vector
field near the torus T) the metric of the frame changes by d g_ab = 2 S_v(X_a, X_b), S_v = sym Dv, and
d det = det * div v. For a Fourier mode k != 0 in theta the profiles b, c, W, c', p' do not vary, so

- linearised (E1)-(E4) on a region:   Y := S_v B = 0 (3 equations), div v = 0   (this is V(B), M20 Lemma 6);
- one torus and its FIRST-order neighbourhood, i.e. {(E1), (E2), (E3), (E4), d_psi(E1), d_psi(E2)} on T
  (= M28's {(E1), (E2), (C2)} after eliminating X_psi):
      Y = 0 on T,  div v = 0 on T,  d_n(Y.B) = 0 on T,  d_n(Y.u) = 0 on T        (S1)
  (d_n any derivative transversal to T; the tangential part of d_n Y). Six equations for the six functions
  v|_T, d_n v|_T on T^2. The missing ones (d_n(Y.grad psi) = 0, d_n div v = 0) need second normal derivatives.

At an axisymmetric torus (u = K = d_phi) write v = e^{i k phi}(v_R, v_phi, v_z)(R, z): the unknowns are six functions
on the closed poloidal curve Gamma = T cap {phi = 0}, PERIODIC along Gamma (no secular terms: v is geometric).
Along Gamma: d/dt = B_pol.grad (field-line time), G := grad psi . grad (normal derivative). (S1) becomes a linear
DAE M1(t) y' + M0(t) y = 0 for y = (f, g) = (v_j, G v_j)|_Gamma, j = R, phi, z, of differential order 5, with singular
points of the reduced third-order equation where P_t = (|B|^2)_t / 2 = 0 (M28's (C1): beta P_t = ...).

Killing fields: k = 0: e_z -> (0, 0, 1), K -> (0, R, 0); k = 1: e_x + i e_y -> (1, i, 0),
(e_x + i e_y) x x -> (i z, -z, -i R); |k| >= 2: none. So "kernel inside Killing" means kernel = 0 for |k| >= 2.

Solov'ev (X25): psi_S = (R^2 - 1)^2 + c R^2 z^2, B = (psi_z / R, 1/R, -psi_R / R), c = 2. In (x, zeta) = (R^2, R z) the
flux surfaces are the ellipses (x - 1)^2 + c zeta^2 = s, 0 < s < 1: x = 1 + sqrt(s) cos tau, zeta = sqrt(s/c) sin tau,
and d tau / dt = -4 sqrt(c) R. All coefficients are explicit analytic functions of tau: Fourier collocation in tau.
Safety factor q(s) = (1 / (8 pi sqrt c)) int_0^{2 pi} (1 + sqrt(s) cos tau)^(-3/2) d tau; q(0) = 1/(4 sqrt c).

## 1. Plan

1. `onetorus.py`: symbolic (S1) -> collocation matrix; checks: Killing fields annihilated; operator vs direct
   evaluation on a polynomial test field; h = G^2 v and f_tt must drop out.
2. Kernel (singular values vs N) for k = 0, 1 (calibration), then |k| = 2, 3; several s; high precision.
3. Second engine (Lagrangian, M28's (C2)) before any decisive claim.

## 2. Log

- 00:42 `onetorus.py check`: Killing fields annihilate the six symbolic equations (k = 0, +-1); f_tt and G^2 v drop out
  (1e-29); collocation operator = direct evaluation on a polynomial test field (2e-8 at N = 41).
- 00:43 `onetorus.py sv` (6N x 6N DAE collocation, s = 1/4): k = 0: 3 singular values at round-off; k = 1: 2;
  k = 2, 3: none. But two singular values drift like 1/N for every k: NOT weak solutions; the DAE has index 2
  (y1' = y2, y1 = r has approximate null vectors of frequency n with ratio 1/n). Use the regular form instead.
- 00:46 **Regular form** (`regular.py`): state w = (f_R, f_P, f_Z, pi, gamma), pi = grad psi . f' / 2, gamma = g_P;
  E1, E2 -> f'; E3, E4 -> g; E5 - 2 d/dt E3 -> pi'; E6 -> gamma'. NO division by P_t: M28's singular points
  P_t = 0 of (C1)/(C2) are artefacts of eliminating beta. (S1) in mode k is a regular linear ODE system w' = A_k(t) w
  of dimension 5 on the circle Gamma; kernel <=> eigenvalue 1 of the monodromy M_k(s). Symbolic checks
  (`regular.py checksym`): E1, E2 free of g; E3 = (grad psi . f' + B . g)/2 + ...; E5 = B . g' + ...; E6 = R g_P'/2 + ....
  Collocation of w' = A w, s = 1/4, N = 31, 51, 71 (all singular values converged to 4 digits):
      k = 0: three zeros, next 0.119;  k = 1: two zeros (the Killing fields), next 0.0624;
      k = 2: smallest 0.0288;  k = 3: smallest 0.0378.
  Monodromy (DOP853, rtol 1e-12): k = 2: eigenvalues 8.67-45.2i, .847+.532i, -.838+.545i, -.063+.998i, .004-.021i,
  det(M - 1) = -59.4 + 38.3i; k = 3: det(M - 1) = 648 - 48i. Spectrum symmetric under lambda -> 1/conj(lambda).
- 00:52 `scan.py`: det M_k(s) = exp(10 pi i k q(s)) (to 1e-12), and rho_k(s) := Im(det(M_k - 1) exp(-5 pi i k q)) has
  vanishing real partner (1e-12): det(M_k - 1) = i exp(5 pi i k q) rho_k(s), rho_k REAL (reason: the rotation by pi
  about the x-axis maps B to -B; with complex conjugation it gives an antilinear symmetry, conj(M) = Sigma M^-1 Sigma).
  So kernels occur in codimension one: at sign changes of rho_k. Scan s in [0.01, 0.80], step 0.005
  (`runs/scan2_k2.txt`, `runs/scan2_k3.txt`): k = 2: sign changes at s = 0.046974073670 (k q = 0.36988) and
  0.741722069405 (k q = 1.28780) (brentq; smallest singular values of M - 1: 7e-14, then 0.31 resp. 1e-14, 0.016);
  k = 3: sign changes in (0.010, 0.015), (0.400, 0.405), (0.740, 0.745).
- 00:58-01:05 scans k = 4, 5 (`runs/scan2_k4.txt`, `scan2_k5.txt`; step 0.005, close pairs of roots can be missed):
  k = 4: sign changes in (0.230, 0.235), (0.410, 0.415), (0.760, 0.765); k = 5: (0.070, 0.075), (0.155, 0.160),
  (0.705, 0.710), (0.775, 0.780), (0.795, 0.800). Picture: M_k has a hyperbolic pair (|lambda| = 46 at k = 2, 209 at
  k = 3, s = 1/4) and three unimodular multipliers; each crossing of 1 by a unimodular multiplier is an exceptional
  torus; their number grows with k (phases wind like k q(s)), so the union over k is presumably dense in s
  (small-divisor structure; heuristic).
- 01:06 `hp.py` (piecewise Chebyshev collocation of the fundamental matrix, mpmath coefficients + flint solves,
  200 bits). Calibration k = 1, s = 1/4: two singular values of M - 1 at 6e-33 and 7e-47 (the Killing fields).
  Root k = 2: s* = 0.0469740736700255406716671833929 (secant; discretisation m = 24, Nc = 24, error about 1e-29),
  singular values of M - 1: 92.9, 2.58, 0.607, 0.305, 3.8e-31. Kernel vector in `runs/root_k2_c2_s0.04697.json`.
- 01:06 `calc.py check`: second derivation of the six reduced equations by an operator calculus on forms
  sum c T^a G^b v_j ([G, T] = wT T + wG G): identical (symbolically) to the jet-form coefficients of `regular.py`.
- 01:10 `verify.py` at s* (k = 2), NF = 161 Fourier nodes, 240 bits: periodicity 1.4e-28; engine 1 (jet-form
  equations, Fourier derivatives) residuals of E1..E6 <= 5e-27 of the largest term; engine 3 (Cartesian components,
  field extended off the torus, all derivatives by central differences at 480 bits): |Y| <= 3.4e-29 |Dv||B|,
  |div v| <= 4e-29 |Dv|, |d_n(Y.B)| <= 4e-26, |d_n(Y.K)| <= 9e-27 at four points off the nodes. At NF = 81 all
  residuals sit at the truncation level 1e-15: the kernel's Fourier coefficients decay like e^{-0.88 |n|}.
  Kernel saved: `runs/kernel_k2_c2_s0.04697.json` (45 digits). Output: `runs/verify_k2_a_NF161.txt`.
- 01:14 `secondorder.py` (forms from `calc.py`): given a first-order kernel (f, g), solve G(E3), G(E4), G^2(E2) for
  h = G^2 v and evaluate G^2(E1). Calibration (k = 1, s = 1/4): for both Killing fields h = G^2 v to 1e-12 and the
  residual of G^2(E1) is 5e-12 of the largest term. At exceptional tori (max |r| / largest term; converged in N):
      k = 2, s = 0.046974073670: 0.211 (N = 61 and 91; L2 norm 50.11 in both);  k = 2, s = 0.741722069405: 0.068;
      k = 3, s = 0.014217100444: 0.32;  k = 3, s = 0.402421233131: 0.096;  k = 4, s = 0.233581408072: 0.52.
  So the second-order one-torus system has NO kernel in these modes at these tori (float64, CLAIM).
- 01:16 scans: k = 6 sign changes in (0.060, 0.065), (0.575, 0.580), (0.735, 0.740), (0.775, 0.780); k = 1:
  |rho_1| <= 5e-28 on the whole scan (two Killing fields on every torus), smallest singular values of M - 1 1e-14.
