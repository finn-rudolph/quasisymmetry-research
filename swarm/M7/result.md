# M7: (W)-quasisymmetric MHS equilibria with closed toroidal lines around a regular axis, |B| varying on the axis

Definition met throughout: weak quasisymmetry (W) (symmetry-field / triple-product form; with all lines closed:
every line of a surface carries the same |B| profile up to a shift). Not the Boozer form. Branch: L2's
"B0 varying along the axis" (lines close after one turn, axis curvature zero where B0' = 0, no symmetric member).
Equations: L2's closed-line form (a)-(e) (accepted by the referee) and L2's order-n condition Phi_n.

## 1. Codes (all in swarm/M7)

| file | content | validation |
|---|---|---|
| `tpsa_tower.py` | near-axis tower in exact truncated power series in s = th - th0 at a generic axis point, Frenet frame; per order T_n, Pn_n, Pb_n solved algebraically; free functions f_n = cos^n z coefficient of Pb_n (kernel of D[Y] = n sin z Y + cos z Y_z), g_n = T_n,0 (n even) | `check_cart.py`: independent Cartesian recomputation of (a),(b),(c),(e) to 1e-14..1e-10 (N = 3, 4, planar); (d') at order n-1 equals d/ds of Phi_n (confirms L2's Phi_n formula); top harmonics of Phi_n and Jac^(n) vanish identically |
| `tpsa_infl.py` | same, AT a curvature zero (v-frame e_v = v/|v|, signed curvature kv = -sig' nu/sig^3, sig'(0) = 0); divisions by kv become divisions by s with L2's pointwise conditions as residuals | `check_cart.py 4 26 infl`: all checks 1e-15..1e-9 |
| `rank.py` | Jacobian rank of the Phi-conditions vs Taylor degree K at random points | |
| `per_tower.py`, `per_solve.py` | periodic version (Fourier in th) of the eliminated scheme, v-frame, curvature zeros by Div[F] = (F - a - b cos th)/sig' with F(0) = F(pi) = 0 as residuals | `per_check.py` (1e-13) |
| `unel.py`, `unel_solve.py` | periodic, UNeliminated: every frame component of X_1..X_N unknown, (a)-(e), Phi_{N+1} as oversampled residuals (<= 2 derivatives, no division by sig') | |

## 2. Local structure (exact Taylor arithmetic): the count is local, the curvature zeros are formally harmless

Jacobian of the Phi-conditions w.r.t. the Taylor coefficients of data (sig, kap or nu, tau) and free functions,
random points, float64 SVD with clear gaps for K <= 22..26 (`rank.py`):

| point | system | null dim at K = 14, 18, 22, 26 | slope |
|---|---|---|---|
| generic | orders <= 3 + Phi_4 | 63 (K=14), 59 (K=10) | +1 |
| generic | orders <= 4 + Phi_5 | 83, 79, 75 | -1 |
| curvature zero | orders <= 3 + Phi_4 | 62, 66, 70, 74 | +1 |
| curvature zero | orders <= 4 + Phi_5 | 93, 89, 85, 81 (all pointwise rows independent) | -1 |
| generic, planar | orders <= 4 + Phi_5 | 46, 46, 46 | 0 |
| generic, planar | orders <= 5 + Phi_6 | 38 (K=18), 34 (K=22) | -2 |

So L2's function count (+1 after Phi_4, -1 after Phi_5; planar 0, -2) holds LOCALLY in th: it needs no
periodicity, no closure of the axis and no curvature zero. At a curvature zero the pointwise conditions are
independent of the rest and the slopes are unchanged: formal power-series solutions exist there with the generic
freedom (no forced logarithms at the formal level).

What the local test cannot do in float64: the local solution set through Phi_5 has about 50 free constants
(effective null 49 at K = 14), so the overdetermination makes the jet system inconsistent only from Taylor degree
about 63 (66 at a curvature zero; planar through Phi_6: about 30). From K ~ 26 (general) / 22 (planar) the singular
values decay continuously to 1e-8 (Taylor jets of a system with ~10 nested derivatives are exponentially
ill-conditioned). A local nonlinear decision needs exact or 60+ digit arithmetic (not done).

## 3. Periodic problem (closed axis, curvature zeros included): what a resolved test needs

Setting: th-periodic data in the v-frame, sig' = s1 sin(th) exp(h) (B0 has exactly one maximum and one minimum, the
two curvature zeros at th = 0, pi), nu = |v| = exp(eta), twist tau; j1 = 1 and s1 = 0.3 fixed; closure of the axis
NOT imposed (a weaker problem, so an obstruction found here holds a fortiori; a solution found here would still
have to close).

- Eliminated scheme in Fourier (`per_tower.py`): the order-n components are explicit functions of the data with
  ~2n nested derivatives, so the Phi_5 residual amplifies Fourier mode k by ~k^8 (Jacobian singular values up to
  1e11). Galerkin "solutions" have residual modes beyond M of size 1e3-1e4 (fake, as L2 found), and the count+1
  control does not converge in M. Not usable for a floor.
- Uneliminated scheme (`unel.py`): every frame component of X_1..X_N is an unknown Fourier series, equations
  (a)-(e) and Phi_{N+1} are oversampled grid residuals (at most two derivatives, no division by sig', the
  curvature-zero conditions are implicit). Started from eliminated solutions, MINPACK LM.

| system | count | M = 8 | M = 12 |
|---|---|---|---|
| planar, orders <= 3 + Phi_4 (control) | +1 | 6.2e-6 (tail 8e-5) | 1.0e-8 (tail 5e-8): spectral |
| planar, orders <= 4 + Phi_5 | 0 | 8.5e-6 (tail 1.2e-4) | see NOTES / runs/drive3.txt |
| planar, orders <= 5 + Phi_6 | -2 | 1.27e-5, still falling at 1200 fev (tail 1.5e-4) | see runs |
| general, orders <= 4 + Phi_5 | -1 | see runs (M = 6, 8) | |

(|r| = l2 norm of all residuals with weight 1/sqrt(Nth); tail = largest last-two-mode norm / block norm.)

General S_4 (count -1) at M = 6: 5.25e-4 after 600 fev (still falling, not converged).

## 4. Status of the question (W only)

- Confirmed: the order-4 (planar: order-5) overdetermination is a LOCAL function count (exact Taylor arithmetic,
  generic point and curvature zero); the curvature zeros add independent finitely many conditions and no
  log obstruction at the formal level. So there is no special mechanism at the curvature zeros that could
  rescue the branch, and none that obstructs it earlier.
- Not achieved: a resolved nonlinear floor. Locally the solution set through Phi_5 has ~50 constants (decision
  at Taylor degree ~63, beyond float64). Periodically, only the uneliminated solver resolves smooth solutions
  (spectral convergence of the count+1 control); at M = 8 all systems sit at the truncation level (6e-6..1e-5),
  so the discriminating runs are at M = 12 (control: 1.0e-8): planar count 0 and -2, general count -1
  (drive3.sh; best points checkpointed in u_c_N{N}_M{M}_p{p}.npz). Reading: a floor at M = 12 that stays near the
  M = 8 value while the control drops 600-fold = resolved obstruction; a drop like the control = solvable at
  that order (then go to the next order).
- Heuristic status unchanged: overdetermined from order 4 (5 planar), as L2's count.
