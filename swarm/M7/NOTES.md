# M7 notes: closed toroidal field lines around a regular axis, (W) only, order-by-order solver

Definition met by everything here: weak QS (W) (symmetry-field / triple-product form; with all lines closed:
every line of a surface carries the same |B| profile up to a shift). NOT the Boozer form.

## Status (11-14 10:40)
tpsa_tower.py written and VALIDATED (check_cart.py: independent Cartesian recomputation; (a),(b),(c),(e) hold
to round-off 1e-14..1e-10 for N = 3 general and N = 4 planar; (d') at order n-1 equals d/ds of Phi_n (non-mean),
so the Phi_n formula is confirmed; top harmonics of Phi_n and Jac^(n) vanish identically). Valid Taylor degree
of Phi_{N+1} is K - lag (lag 5, 7, 10 for Phi_3, Phi_4, Phi_5 at the first try). Next: ranks vs K, then LM.

## R1-R2 (11-14 10:40-11:05): local Taylor version validated; linear count local; float64 Taylor too ill-conditioned
- check_cart.py: all equations reproduced to round-off (see status). rank.py (eliminated system, Jacobian of
  Phi-coefficients w.r.t. Taylor coefficients of data + free functions, random point): null dim 59, 63 at K = 10, 14
  through Phi_4 (+1 per K: one free function, as L2); 83, 79, 75 at K = 14, 18, 22 through Phi_5 (-1 per K).
  So L2's count holds LOCALLY in th (no periodicity, no inflection points needed).
- But: effective null (minus never-used top coefficients) is 49 at K = 14, i.e. the local solution set through
  Phi_5 has ~50 initial constants; the local obstruction shows only at Taylor degree ~63. At K >= 30 the float64
  singular values decay continuously to 1e-8 (no gap): Taylor jets at a point are exponentially ill-conditioned
  here (high derivative order ~10 of the data in Phi_5). Local Chebyshev on an interval has the same problem
  (D ~ 50 constants fit the extra condition to h^D). => switch to the PERIODIC problem (periodicity kills the
  initial constants; Fourier derivatives are well-conditioned), with the curvature zeros handled analytically.

## R3 (11-14 11:05-11:40): periodic smooth solver (per_tower.py, per_solve.py)
- v-frame (e_v = v/|v|): signed curvature kv = -sig' nu/sig^3 (nu = |v| = exp(eta)), so order 1 is smooth
  (A = 1/nu, beta = -j1 nu/sig); divisions by sig' only in (a)_n, (e)_n, done as Div[F] = (F - a - b cos)/sig'
  with sig' = s1 sin(th) exp(h), F(0), F(pi) kept as pointwise residuals. per_check.py: (a),(b),(c) consistent
  to 1e-13. Galerkin residual (Phi modes 1..M) + tiny Tikhonov; JIT needs SW_MEM_GB=6 (virtual mem).
- Controls: S_1, S_2 (general and planar) solve to 1e-12..1e-16. BUT S_3 (count +1, should be solvable) stalls:
  general M=8: 1.2e-3 (trf) / 4.4e-3 (lm) after 1500 fev; planar M=8: 1.3e-2..2.6e-2 (all methods), M=12: 1.7e-3
  -> algebraic decay in M, i.e. the near-solutions are NON-SMOOTH at the inflection points.
- Reason (by hand): through Div, the free function g_2 enters Phi_3 as (g_2'/sig')' ~ g_2''/s - g_2'/s^2 near
  an inflection point s = 0: Phi_3 = 0 is a REGULAR-SINGULAR ODE there (indicial roots 0, 2 -> possible log
  terms). Smooth solutions need log-free conditions at every inflection point that the count does not show.
  Next: TPSA at an inflection point (division by s with pointwise conditions) to get the formal structure there.

## Idea (M7): the obstruction is LOCAL in th, so test it at a generic point with exact Taylor series
L2's count is a count of functions of th (data 3: axis 2 + B0 profile 1; free F_n = 1/2 per odd/even order;
conditions C_n = n-1 from Phi_n). Such a count is local: on any th-interval where B0' != 0 (hence kappa != 0)
the system through Phi_5 is a system of 10 ODE conditions for 9 unknown functions. So:
- expand everything in Taylor series in s = th - th0 at a generic point (no inflection points, no periodicity,
  no closure; truncated power series arithmetic is exact, no resolution error);
- Frenet frame (sigma, kappa, tau) of the axis; per order n the equations are ALGEBRAIC in the unknown
  frame components: (b) -> T_n (non-mean harmonics, constants c_nk), (a) -> normal comp. (divide by kappa),
  (e) -> mean normal comp. (n even), (c) -> binormal comp. via the operator D[Y] = n sin z Y + cos z Y_z,
  whose kernel is cos^n z: free functions f_n = coefficient of cos^n z in P^b_n, g_n = T_{n,0} (n even);
- conditions: Phi_n th-independent (all harmonics k <= n-2).
If the local system through Phi_5 has no formal solution, there is no (W) closed-line equilibrium even on an
arc of the axis where B0 varies; if it has a finite-dimensional solution family, the global problem reduces
to finitely many conditions.

## Plan
1. tpsa_tower.py: the scheme above in JAX (TPSA in s, grid in z); validation against an independent
   Cartesian recomputation of (a)-(e).
2. Ranks vs Taylor degree K (local function count), general and planar classes.
3. Nonlinear: LM on the exact truncated systems S_4 (through Phi_4), S_5 (through Phi_5), planar S_6,
   continuation in K; dimension of the solution set (null space at solutions) vs K; floor where count < 0.
4. result.md.
