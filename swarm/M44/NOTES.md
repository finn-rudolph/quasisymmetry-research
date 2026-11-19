Last updated 2026-11-19 02:23 by M44 (Claude Fable 5.2)

# M44 notes: an exact (W)-only equilibrium with nested tori, or a precise obstruction

Definition used everywhere here: weak quasisymmetry (W) (triple-product / symmetry-field form; with all lines closed:
every line of a surface carries the same |B| profile up to a shift). NOT the Boozer form.

## STATUS (read first)

FINAL (2026-11-19 02:17): lane ended. `result.md` (results, evidence, open ends) and `theorem.md` (statements,
derivation, checks, certificates, reproduction) are complete; nothing is running; no cluster request.
1. Gate of the brief: M7's planar S4 "floor" is an unconverged curved valley (M = 12 and 16); not decidable by that
   solver in float64 (section "Done", item 1, and the M = 16 lines below).
2. New result: the symmetric corner c_a -> 0 of L2's branch (first-order (W) bending of an axisymmetric B_phi = 0
   closed-line equilibrium) is obstructed at order r^5 for every base whose B0 has a critical point on the axis:
   exact over Q at the extrema (certificates through 4x4 minors, checked by flint and by Singular), given the
   computer-algebra normal form (cross-checked five ways). Everything is in `corner/`.
3. No exact (W)-only example; the branch at finite c_a is untouched.
If someone continues: (a) referee `theorem.md`; (b) bases with B_phi != 0; (c) profiles on which g' g'' has no zero
(symbolic g g''/g'^2); (d) the periodic count-0 problem needs a formulation without the flat directions.

## Observation before running (by reading M7; to be tested)

M7's planar S4 runs at M = 8, 12 (`swarm/M7/drive3.sh`) kept `j1 = 1` and `s1 = 0.3` FIXED (default `M7_FIX=j1,s1`), and
the parametrisation `sig' = s1 sin(th) exp(h)` puts the two extrema of B0 exactly half a period apart. M7's own Galerkin
bookkeeping (M7 NOTES R4) says: planar S4 with (j1, s1) fixed has 2 more equations than unknowns; freeing them makes
it square. A count-0 system has finitely many constants, so fixing two of them at arbitrary values generically leaves
NO solution: the "floor" 1.9e-6 with non-decaying tails would then be a finite-codimension defect (a weak singularity
at the curvature zeros, algebraic decay in M), not an obstruction of the branch. Test: free the constants (but keep
s1 away from 0: s1 -> 0 is the straight, constant-B0 limit where symmetric solutions exist; K25).

## Plan

1. `gn.py`: own Gauss-Newton / LM on M7's residual with dense Jacobian + SVD (MINPACK crawled: 1200 fev in 25 min).
   Singular spectrum at M7's checkpoints; which constants are free.
2. Planar S4 at M = 8, 12, 16 with (j1 free, s1 fixed), (both free), and with the position of the second extremum
   free; planar S3 control; planted control (S4 without Phi_5).
3. If S4 converges: planar S5 (count -2) and general S4 (count -1), same protocol.
4. Independent check of any converged solution (Cartesian map, equations (a)-(e) by a second code).

## Done

1. (00:10-00:45) Gate, first pass. Tools: `gn.py` (LM, dense Jacobian + SVD on M7's `unel.py`), `tr.py` (trust region
   on |dx|, exact SVD subproblem), `spec.py` (singular spectrum at a checkpoint), `count_gal.py` (Galerkin bookkeeping
   of the eliminated tower), driver `drive_a.sh` -> `runs/drive_a.txt`.
   - Planar S4, M = 8, constants fixed: M7's point is the LS minimum (8.529e-6). j1 free: slow drift (8.10e-6 after 40
     iterations, j1 1 -> 0.990). At M = 8 everything sits at truncation level: not discriminating (as M7 said).
   - Planar S4, M = 12 (`runs/a_N4_M12_p1_fix.npz`, |r| = 1.82e-6): the Jacobian (603 unknowns, all constants free)
     has cond 1e11 and 28 singular values in 4e-9..1e-4 carried by the top-order normal components
     X4_0c_1, X4_2c_1 (= Pv_4, the components obtained by dividing by sig' in the eliminated scheme), lam4, X3_1c_1.
     In these flat directions the Gauss-Newton model predicts a decrease of |r|^2 by 90 % with steps of size 0.3..2,
     but the actual gain is 55 % of the prediction already at |dx| = 8e-4 (`runs/b_N4_M12_p1_fix.txt`: 1.82e-6 ->
     1.78e-6 in 60 trust-region steps, rho = 0.55 throughout): a curved flat valley. Neither M7's MINPACK run nor
     mine is converged; "1.9e-6 with tails 1e-3" is NOT a resolved floor, and not a solution either.
     Evidence: numerical, float64. Control planar S3 at M = 12: 1.03e-8, stationary (as M7).
   - Reading: the gate as briefed cannot be decided by this solver in float64 (valley + cond 1e11). The periodic
     count-0 system is a two-point connection problem between the two curvature zeros; its index is unknown
     (my Galerkin count of the eliminated system: rows - unknowns = 0 or +4 with j1, s1 free, depending on whether
     4 parity rows of pt_a4 are identities; numerical ranks of the eliminated Jacobian are meaningless, cond 1e9+).

## New angle (01:00): the perturbative corner of L2's branch (not in M7, X1, X14, L2)

L2's branch has a small parameter: c_a (the tilt of the |B|-contour planes; M7 normalises c_a = 1, the corner is
j1 -> infinity). At c_a = 0 the axis is straight and the axisymmetric bumpy cylinder (mirror field, B_phi = 0, any
B0(z)) is a symmetric member of the cylinder version of the branch. First order in eps = c_a is a LINEAR problem:
incompressible displacement xi with m = 1,
    L_B(S.B) = 0 and B.S.B = 0   (S = strain of xi; i.e. S.B = A(psi) cos(phi) grad(psi)/sqrt(psi) + ...),
equivalently: the Lagrangian change of |B| vanishes and the displaced lines are again orbits of x'' = grad(Pi).
In the meridional plane: planar displacement V(r,z) with strain s_bb = 0, s_bn = r a(psi); xi_phi from div xi = 0;
one more scalar equation (the phi-component). Near-axis count in the corner: no free function at O(eps) (g_2 is fixed
by the base), one function condition per odd order n >= 3 on the base alone: unknowns (f = sqrt(B0), v_2, v_4, ...),
overdetermined from order 5. Decide by exact differential elimination.

Corner results so far (all exact, sympy; files in `corner/`):
- `corner.py`: the series equations (ir), (iz), (iphi) through r^5; base psi = sum a_2k(z) r^2k, a_2 = f^2/2
  (f = sqrt(B0)), Grad-Shafranov with p' = P1 + P2 psi; unknowns Vr = v0 + v2 r^2 + v4 r^4, Vz = w1 r + w3 r^3 + w5 r^5.
- Order 1: w1 = -2 alpha/f + tilt, v0' = 4 alpha/f - tilt, C0 = -2 A0 (alpha = sqrt2 A0; normalised alpha = 1, tilt 0):
  the axis slope is proportional to 1/f = flux-tube radius. No condition.
- Order 3 (`elim5.py`, first half; hand check in g = 1/f): with y = v2/f,
      (I)  y' = g g''/2 + 3 g'^2/2 + P1 g^4/4 - kappa,
      (II) g'' y = -g^2 g'''/2 - g'^3/2 + P1 g^4 g' + mu g'      (kappa, mu constants from A1, C1)
  so v2 is algebraic in the jets of f and the base must satisfy ONE 4th-order ODE  f'''' = Phi(f,f',f'',f''')
  (denominator 8 f^3 (f f'' - 2 f'^2) = -8 g'' / g^6...; 3 constants P1, A1, C1). Solutions exist locally (a 7-parameter
  family; 4 modulo translation and the two scalings): at order 3 the corner is NOT obstructed.
- Independent check (`check_euler.py`, exact): with this solution inserted, the Eulerian linearised force balance
  (3 components, B1 = curl(xi x B0), p1 = -xi.grad p0) vanishes at r^0..r^3 and the linearised triple product at
  r^2, r^4. So the strain formulation is right through order 3.
- Order 5 (`elim5.py`, second half): C5: (v4/f^3)' = src; E4: (f f'' - 2 f'^2) v4 + c0 = 0; consistency is ONE relation
  R(f, f', f'', f'''; A1, C1, P1, A2, C2, P2) = 0 (irreducible numerator, 177 terms, degree 18 in the jets, affine in
  A2, C2, P2) that must hold along a solution of the 4th-order ODE: overdetermined, as counted.
- Clean variables (`gy.py`): g = 1/f = B0^(-1/2), y = v2/f. Order 3 is the POLYNOMIAL flow X on (g, g1, g2, y):
      g' = g1, g1' = g2, g2' = (-2 g2 y - g1^3 + 2 P1 g^4 g1 + 2 mu g1)/g^2, y' = g g2/2 + 3 g1^2/2 + P1 g^4/4 - kappa
  (a1 = sqrt2 A1 = -kappa + 3 mu/2, c1 = sqrt2 C1 = 6 kappa - mu; checked identically against `ord3.pkl`).
  Order 5: y4 = g^3 v4, y4' = g^3 src, g2 y4 = g^6 c0; consistency Rt = Rt0 + g^4 (alpha g2^2 + beta g1 g3)
  + gamma g^7 (3 g g2^2 + 16 g1^2 g2 - 4 g g1 g3) = 0 along the flow (92 terms; alpha, beta, gamma <-> a2, c2, P2).
  On g'' = 0 (g linear: the monopole field B0 = 1/z^2, P1 = 0, mu = g1^2/2) Rt vanishes trivially (Rt carries a factor
  from g2): that conical component is not periodic and must be treated apart (not done).
- Order-5 checks: (1) `ord5_num.py` (exact fmpq power series in z along the flow, unreduced pipeline) reproduces the
  symbolic R at a random rational point. (2) `check_euler5.py` (exact): Eulerian force residuals at r^4, r^5 and the
  linearised triple product at r^6 are non-zero for random (a2, c2, P2) and vanish at the base point exactly when
  (a2, c2, P2) are chosen with R = R' = R'' = 0 there; order-3 residuals vanish identically. So R is the order-5
  solvability condition (independent derivation).
- Generic points: rank test (exact) at 3 random rational points: [R0 | Ra | Rc | RP] has rank 4 on rows k = 0..7:
  order 5 fails generically. Power-law solution g = z^m (8 m^3 - 13 m^2 + 8 m - 2 = 0, m = 0.71602): fails order 5
  for every mu (the mu-independent monomial of R0 is not in the span of the columns; `power_scan.py`).
- RESULT (01:15, CLAIM mod p): `gy_slice.py`. Every non-constant periodic profile has a minimum and a maximum of
  g; there g' = 0, g'' != 0 (g' = g'' = 0 forces g = const), and the scalings normalise (g, g', g'') = (1, 0, +-1).
  The conditions E_k = (4 g^2 X)^k Rt, k = 0..13, at that point (14 polynomials of degree 3..16 in y, P1, mu, kappa,
  a2, c2, P2) generate the UNIT ideal at 65521 and 32003 (min and max; 3 s each), and K = 17 at 2147483629.
  K = 9: positive-dimensional (y = 0 forced: the profile is mirror-symmetric about its extrema, odd conditions
  vanish identically); K = 11: 142 points over F_p-bar; K = 13: none (K7 pattern). So: NO first-order (W) bending of
  an axisymmetric B_phi = 0 closed-line equilibrium whose B0 has a critical point on the axis survives order r^5.
  Generic-point slices (g = g1 = 1, g2 = c): c = 3/7: [1] at 65521 (K = 13, 25 s); more running. Positive control:
  the slice g2 = 0 (contains the trivial conical component) is NOT unit, positive-dimensional (81 s).
  `check_gy.py`: R = -Rt/(96 g^7 g2^2) at 3 random rational points (the two forms agree).
- More (01:20-01:27): generic slices (1,1,3/7), (1,1,-5/3): [1] at 65521 and 32003 (K = 13/17, 25 s each).
  Inflection slice (1,1,0) with guard P1 != 0: [1] at 65521 (K = 13, 17) and 32003 (K = 17), 135 s each; the case
  P1 = 0, guard 2 mu - 1, is NOT run yet. Singular (second engine): std = 1 at 65521 (min) and 32003 (max).
  `check_ek.py`: E_k, k = 0..13, equal the independent series evaluation at a random rational point (exact).
  Parity split (`sing_split.py`): at g' = 0, E_k has parity (-1)^k in y; case A (y != 0, K = 9) and case B (y = 0,
  K = 13) are both unit mod 65521 (1 s each); control case B with K = 11: not unit (119 elements).
- Inflection slice with P1 = 0, guard 2 mu - 1: [1] at 65521 and 32003 (0.6 s). With the P1 != 0 runs: every
  profile on which g' g'' has a zero is excluded, except g'' = 0 identically (trivial trajectory; shown by hand that
  it is the only one through (g'' = 0, P1 = 0, mu = g'^2/2)).
- Exactness over Q (01:30-01:40): plain Singular `std` over Q on the full extremum system (11 min) and on split
  case A (11.5 min) gave no answer; stopped. Better route found: HOMOGENISE the generators (`sing_hom.py`): 1 in I
  <=> h^N in J = <E_i^h>; modulo 65521 the homogeneous std has 277 (case B, N = 12) and 197 (case A, N = 8)
  elements, seconds. For homogeneous generators Singular's `modStd` result is a standard basis "for sure"
  (modstd.lib header), so modStd(J) + reduce(h^N) = 0 is an exact statement over Q (one engine).
  Timing modulo 65521 (homogenised std): case A 14 s, case B 43 s.
  RUNNING (01:41, background task): `sing_hom.py min A 9 2700` (modStd over Q, setcores(3)). Still to run after it:
  `min B 13`, `max A 9`, `max B 13`. NOTE on memory: modStd forks one process per prime; ps shows 0.2 GB RSS each
  (4.6 GB summed for 23 processes) but the pages are shared: real use was 0.3 GB (free before / after).
  PITFALL (mine): never stop processes by a name pattern: another lane's Singular was running at the time (the
  attempt was refused by the permission system, rightly). Stop only the own background task, or a process group
  / PID whose command lines all carry swarm/M44 (check with ps first).
- `gy_gen.py 14 65521 1200` (all profiles at once: g = g1 = 1, g2 a variable with guard; 9 variables): NO ANSWER,
  stopped by me after 779 s at 1.9 GB and growing. More generic slices instead (background task, 01:43):
  g g''/g'^2 = 1/5, 1, 2, 5, -1/4, -1, -3, 12 at 65521 (1/5: [1]).
- `conical.py` (exact): on the trivial component g'' = 0 (monopole profile B0 = 1/(z - z0)^2, P1 = 0, mu = g1^2/2)
  the order-5 condition is h = g^6 c0 = 0 and it HOLDS iff P2 = 0 and 20 a2 + 2 c2 = 9 g1^4 - 16 g1^2 kappa. So that
  one profile is not obstructed at r^5 (not periodic, B0 unbounded; higher orders not examined).
- Scope of the consequence (theorem.md): families analytic in eps whose leading non-axisymmetric term is the bending;
  if an m >= 2 term comes first the m = 1 equation is inhomogeneous (not covered).
- (01:57) Generic slices done: g g''/g'^2 = 1/5, 1, 2, 5, 12, -1/4, -1, -3: all [1] at 65521 (K = 13, 40 s each).
  `check_euler5.py 7` (second random point): same pattern as seed 3.
  Gate at M = 16 (`tr.py 4 16 1 runs/b_N4_M12_p1_fix.npz runs/b_N4_M16_p1_fix.npz 25`): 1.78e-6 -> 9.04e-7 in 25
  trust-region steps, still falling (rho 0.6 at |dx| = 4e-4), worst tail 2.5e-4, same flat directions in the
  spectrum (s = 1e-8.., Gauss-Newton steps O(1)): unconverged, as at M = 12.
  RUNNING (background tasks): `sing_hom.py min A 9 2700` (modStd, second round of primes; started 01:41);
  `cert_la.py min A 9 8` (explicit certificate sum c_i E_i^h = h^8 over Q by linear algebra + exact flint check;
  started 01:48, 1.1 GB). If it works, run `cert_la.py max A 9 8`, `cert_la.py min B 13 12`, `cert_la.py max B 13 12`
  (case B: 18564 x ~6400 Macaulay matrix: may need SW_MEM_GB=6 or the cluster).
- EXACT over Q (02:05-02:13), explicit certificates checked with flint (no Groebner engine in the check):
  * `cert_la.py min A 9 8`: sum_i c_i E_i^h = h^8 (case A = y != 0 at a minimum; Macaulay matrix 6435 x 5988, rank
    4901, exact solve 9 min; 4315 cofactor terms, rationals up to 2410 digits; 15 min, 1.9 GB). File
    `corner/runs/cert_min_A_K9_D8.pkl` is 20 MB: NOT in git (regenerate).
  * `cert_minors.py min B 13 24` and `... max B 13 24`: case B (y = 0) is affine in (a2, c2, P2): a zero puts
    (1, a2, c2, P2) in the kernel of the 7 x 4 matrix M(P1, mu, kappa), so all 35 minors vanish; certificate
    sum_S c_S D_S^h = h^18 (7 minors used, 1084 terms, rationals up to 4924 digits; 65 s each). Files
    `corner/runs/certminors_{min,max}_B_K13_D18.pkl`, 10 MB each: NOT in git (regenerate, 1 min).
  * Singular modStd on the homogenised case A system: three rounds of primes in 20 min, no result; stopped.
  * (02:15-02:20) `cert_minors.py min A 9 16 28` and `max A 9 16 28`: case A through minors too: sum_S c_S D_S^h = h^9
    (7 minors, 603 terms, 1376 digits; 6 s; files 1.6 MB, in git). All four systems (min / max x A / B) now have
    exact certificates. `check_cert_sing.py`: independent Singular check of all four identities: 0 (after fixing
    my checker: Singular divides small integers as ints; write number(a)/number(b)).
  The unregistered cluster request (`cluster/README.md`) was deleted: not needed.
 If the local modStd route
  ends for all four systems, delete the request; if it is too slow, rewrite it with `sing_hom.py` and register.
- `theorem.md` (statement, derivation, checks, reproduction) and `result.md` are written; update their Sec. 5 / 2
  when the Q runs end.
- `poly_u.py` (general polynomial g'^2 = u(g), sympy solve) timed out at 600 s: not completed; the quartic family
  was done by hand and in `quartic.py`.
- Superseded run: `gy_gen.py 10 65521 1200` = msolve on E_k = (4 g^2 X)^k Rt, k = 0..10, normalised g = g1 = 1,
  guard g2 (9 variables, degrees 5..15) -> `corner/runs/o5_K10_p65521.log.txt`. K = 5 (positive-dimensional): timeout.
  `poly_u.py`: solutions with g'^2 a polynomial in g (elliptic profiles) at order 3, then order 5.
  By hand: g'^2 = c g^4 + d with P1 = 31c/5, mu = d/2, kappa = 3d/20 solves order 3.

## Dead ends

- Reading M7's periodic least-squares numbers as a floor (item 1 of "Done"): unconverged valley, cond 1e11.
- Plain Singular `std` and `modStd` over Q on the 7-variable extremum systems: no answer in 10-20 min. Use the
  linear structure in (a2, c2, P2) (4x4 minors, 3-4 variables) and a Macaulay-matrix certificate instead.
- One Groebner run with the ratio g g''/g'^2 symbolic (9 variables, K = 10 and K = 14): no answer (stopped at
  1.9 GB). Slices in that ratio are 25-45 s each.
- `ord5_search.py`, `ek_search.py` (numerical multistart for common zeros): superseded by the exact slices; slow
  (50 s resp. 4 s per start) and never needed.
