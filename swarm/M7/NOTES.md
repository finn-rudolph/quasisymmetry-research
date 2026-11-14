# M7 notes: closed toroidal field lines around a regular axis, (W) only, order-by-order solver

Definition met by everything here: weak QS (W) (symmetry-field / triple-product form; with all lines closed:
every line of a surface carries the same |B| profile up to a shift). NOT the Boozer form.

## Status (11-14 10:40)
tpsa_tower.py written and VALIDATED (check_cart.py: independent Cartesian recomputation; (a),(b),(c),(e) hold
to round-off 1e-14..1e-10 for N = 3 general and N = 4 planar; (d') at order n-1 equals d/ds of Phi_n (non-mean),
so the Phi_n formula is confirmed; top harmonics of Phi_n and Jac^(n) vanish identically). Valid Taylor degree
of Phi_{N+1} is K - lag (lag 5, 7, 10 for Phi_3, Phi_4, Phi_5 at the first try). Next: ranks vs K, then LM.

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
