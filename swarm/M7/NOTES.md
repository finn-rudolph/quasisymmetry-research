# M7 notes: closed toroidal field lines around a regular axis, (W) only, order-by-order solver

Definition met by everything here: weak QS (W) (symmetry-field / triple-product form; with all lines closed:
every line of a surface carries the same |B| profile up to a shift). NOT the Boozer form.

## SUMMARY / STATUS (read first; 11-14 ~13:00)
Definition: weak QS (W) only. L2's branch (B0 varying along a closed regular axis).
1. Local exact-Taylor towers (tpsa_tower.py generic point, tpsa_infl.py at a curvature zero; both validated by an
   independent Cartesian recomputation, check_cart.py): L2's function count holds LOCALLY (Jacobian null dim
   +1/degree through Phi_4, -1/degree through Phi_5; planar 0 and -2), also at a curvature zero, where the
   pointwise conditions are independent (formally harmless). Local solution set through Phi_5 has ~50 constants,
   so a local nonlinear decision needs Taylor degree ~63 (float64 loses rank gaps from K ~ 26): not done.
2. Periodic eliminated solver (per_tower.py): ill-conditioned (residual ~ k^8), Galerkin solutions fake. Dropped.
3. Periodic UNELIMINATED solver (unel.py, unel_solve.py; all frame components unknown, (a)-(e)+Phi_{N+1} as
   oversampled residuals, no division by sig'): count+1 control (planar S_3) converges spectrally
   (|r| 6.2e-6 at M=8 -> 1.0e-8 at M=12). Running drive3.sh -> runs/drive3.txt: planar S_4 (count 0), planar S_5
   (count -2), general S_4 (count -1) floors vs M. Checkpoints u_c_N{N}_M{M}_p{p}.npz (best point, every 2 min).
   To resume: rerun drive3.sh lines from the checkpoints (start arg U:<npz>). Use SW_MEM_GB=6 (virtual memory).
4. result.md written (sections 1-4). Floors so far (unel, |r|): control planar S_3 6.2e-6 (M=8), 1.0e-8 (M=12);
   planar S_4 (count 0) 8.5e-6 (M=8); planar S_5 (count -2) 1.27e-5 (M=8, still falling); general S_4 (count -1)
   5.25e-4 (M=6, 600 fev, still falling). M=8 is truncation-limited for all: NOT discriminating.
   NEXT: the M=12 runs (planar S_4, planar S_5) and general S_4 at M=8 (drive3.sh lines 4-6; resume from the
   checkpoints with start U:swarm/M7/u_c_N{N}_M{M}_p{p}.npz). Discriminating reading: floor at M=12 vs the
   control's 1.0e-8. Faster LM would help (each M=12 run ~25 min for 1200 fev).
CAUTION: pkill -f kills your own shell; kill by PID.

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

## R4 (11-14 11:40-12:20): inflection point is formally harmless; S_3 control solvable with a good start
- tpsa_infl.py: Taylor tower AT a curvature zero (v-frame, sig'(0) = 0, division by s with the degree-0
  numerators as pointwise residuals); validated by check_cart.py (N=4, K=26, all checks 1e-15..1e-9).
  rank.py ...0i: null dims 62,66,70,74 (S_3, K = 14..26) and 93,89,85,81 (S_4): same slopes +1/-1 as at a
  generic point, all pointwise conditions independent (full row rank). So formal power series solutions exist
  at the inflection point with the generic freedom (no forced log terms at the formal level).
- Planar class at a generic point: S_4 null 46 const (count 0), S_5 slope -2 (K* ~ 30; float rank lost at 22).
- Periodic LS: the S_3 stall was a bad start. planar S_3, M=8, seed 2: LM (MINPACK) converges to 3.6e-9
  (reg-limited); embedded in the general class it is a general S_3 solution (6e-9). Random general starts
  stall at 0.1-0.24 (local minima). => use embedded planar solutions as starts.
- Galerkin bookkeeping (j1, s1 fixed): general S_4 has 2M+2 more equations than unknowns, planar S_4 has 2
  (finite: pointwise + periodicity), planar S_5 ~ 4M. Freeing j1, s1 removes 2.
- Running: drive1.sh -> runs/drive1.txt (S_3 control M=12,16; S_4 general/planar M=8,12,16).

## R5 (11-14 12:20-12:50): eliminated periodic LS is ill-conditioned; uneliminated solver unel.py
- Eliminated scheme in Fourier: residual of Phi_4/Phi_5 amplifies mode k by ~k^8 (nested derivatives through
  the orders); Galerkin "solutions" at M=8 have residual modes 9..12 of size 5e3 (fake, like L2's); controls do
  not converge with M (planar S_3: 3.6e-9, 1.4e-7, 1.6e-4 at M = 8, 12, 16, xtol stops); general S_4 at M=8:
  4.8 with sv up to 1e11. Not a usable floor. drive1 stopped.
- unel.py / unel_solve.py: all frame components of X_1..X_N unknown (Fourier, modes <= M), equations (a)-(e)
  and Phi_{N+1} as grid residuals (oversampled, at most 2 derivatives, NO division by sig': curvature-zero
  conditions implicit). Start from eliminated solutions. planar S_3, M=8: 109 -> 2e-5 in 300 fev (still falling).
- CONTROL OK: planar S_3 (count +1) converges spectrally in unel: |r| 6.2e-6 (M=8), 1.0e-8 (M=12), last-mode
  norm 1.6e-3 -> 1.0e-6 (block norm 21): smooth solutions through the curvature zeros are resolved.
- Running: drive2.sh -> runs/drive2.txt (S_3 controls M=8,12,16; S_4 general/planar M=8,12,16; planar S_5 M=8).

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
