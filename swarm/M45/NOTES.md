Last updated 2026-11-19 01:08 by M45 (Claude Fable 5.2)

# M45 NOTES: the one-torus test (M28's G7) at the linear level

**STATUS (19 Nov 01:08):** gate computed in float64 at s = 1/4: kernel of (S1) is 0 for k = 2, 3, exactly the two
Killing fields for k = 1, three-dimensional for k = 0 (CLAIM, numerical). Next: scan s (resonant tori), 30 digits,
second engine.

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

- 00:55 `onetorus.py check`: Killing fields annihilate the six symbolic equations (k = 0, +-1); f_tt and G^2 v drop out
  (1e-29); collocation operator = direct evaluation on a polynomial test field (2e-8 at N = 41).
- 01:00 `onetorus.py sv` (6N x 6N DAE collocation, s = 1/4): k = 0: 3 singular values at round-off; k = 1: 2;
  k = 2, 3: none. But two singular values drift like 1/N for every k: NOT weak solutions; the DAE has index 2
  (y1' = y2, y1 = r has approximate null vectors of frequency n with ratio 1/n). Use the regular form instead.
- 01:05 **Regular form** (`regular.py`): state w = (f_R, f_P, f_Z, pi, gamma), pi = grad psi . f' / 2, gamma = g_P;
  E1, E2 -> f'; E3, E4 -> g; E5 - 2 d/dt E3 -> pi'; E6 -> gamma'. NO division by P_t: M28's singular points
  P_t = 0 of (C1)/(C2) are artefacts of eliminating beta. (S1) in mode k is a regular linear ODE system w' = A_k(t) w
  of dimension 5 on the circle Gamma; kernel <=> eigenvalue 1 of the monodromy M_k(s). Symbolic checks
  (`regular.py checksym`): E1, E2 free of g; E3 = (grad psi . f' + B . g)/2 + ...; E5 = B . g' + ...; E6 = R g_P'/2 + ....
  Collocation of w' = A w, s = 1/4, N = 31, 51, 71 (all singular values converged to 4 digits):
      k = 0: three zeros, next 0.119;  k = 1: two zeros (the Killing fields), next 0.0624;
      k = 2: smallest 0.0288;  k = 3: smallest 0.0378.
  Monodromy (DOP853, rtol 1e-12): k = 2: eigenvalues 8.67-45.2i, .847+.532i, -.838+.545i, -.063+.998i, .004-.021i,
  det(M - 1) = -59.4 + 38.3i; k = 3: det(M - 1) = 648 - 48i. Spectrum symmetric under lambda -> 1/conj(lambda).
