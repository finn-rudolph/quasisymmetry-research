STATUS 13:15 | now: full-rigidity test at the conic (rigid_mp.py, mpmath, background); floored scans of boxes A, B (to ~13:30); result.md drafted | since last: NEW: P* is rigid among ALL level-<=4 solutions (16 unknowns: state + all 7 constants), Jacobian of X^k Xi_4 (k <= 16..24) of rank 13 = 16 - (flow, rotation, scaling), exact mod 41, 53, 73, 89 (rigid_modp.txt) | next: conic rank, finish result.md, final sync

# M300 notes

Time: start 11:11 (Fable 5.2), stopped 12:19-12:35 by the usage limit, continued on Opus 5.5; deadline 15:25.
Cores 14-15. No INBOX.md so far.

## Route (why it differs from the brief)
- An orbit through Fix has Xi_4 constant iff the even Taylor coefficients xi_2m of Xi_4(x(t)) at t = 0 vanish
  (xi_2m = (-1)^m N_2m/(2m)!, the odd ones vanish on Fix). So V_sigma = Fix cap {xi_2 = xi_4 = ... = 0} is computed
  directly (engine A, no integration); the return to a rotated Fix is read off afterwards (engine B). A symmetric
  periodic orbit with Xi_4 constant is a pair of points of V_sigma joined by the flow.
- Chart k = 1 (the scaling, `weights.py`): unknowns w = (gam, bet, rho, hF, hFF, omF, lFF, lGG).

## Engines (all in `code/`)
- **Engine A, `eng.py`** (validated, `validate.txt`). Taylor series of the flow at a point of Fix in tau = i t,
  where every series is real (the reversor sigma; the code asserts it). Back-ends: numpy batches (complex input
  allowed: complex-step derivatives), mpmath, and F_p with first-order jets (`pstar_modp.py`).
  - Against DOP853 on the brief's complex field at a random Fix point: 2e-16 (state), 1e-14 (Xi_4).
  - Conic (kappa max): |xi_2m| <= 4e-17, m <= 12 (40 digits; the input point has 19).
  - P*: |xi_2m| <= 2e-36 ... 2e-10, m = 1..12 at 40 digits; 1e-104 at 130 digits; exactly 0 mod p (below).
    float64 fails at P* from m = 5 on (Q has a zero at complex time 0.083 i).
- **Scalings, `weights.py`**: the homogeneity conditions of field and Xi_4 have a null space of dimension exactly
  2: the rotation and one scaling (K 1, g 2, Q 1, Q' 2, J 4, hF 2, hFF 2, omF 0, lFF 0, lGG -2, Xi_4 2; omG, lFG -1).
- **Engine B, `shoot.py`**: shooting from Fix, DOP853 stages with a fixed step number, first-order dual numbers in
  the 9 unknowns (w, T), batches. Validated on the conic (`shoot_conic.txt`): Xi_4 constant to 2e-11 over the half
  cell, arrival residuals 2e-16, dual numbers against central differences 1e-9. 200 orbits with Jacobians: 14 s.
- `orbits.py` (`orbits.txt`): P* and the conic as orbits; `screw.py` (`screw.txt`): the cell's screw motion.

## Results
0. **P* is rigid among all solutions of levels <= 4** (exact mod 41, 53, 73, 89; `rigid_modp.py` -> `rigid_modp.txt`):
   16 unknowns (9 state coordinates as independent complex variables, 7 constants), rows c_k = [t^k] Xi_4(x(t)) =
   X^k Xi_4/k!, k = 1..24, jets over F_p. c_k = 0 (control); flow, rotation, scaling in the kernel exactly; rank 13
   for n = 16..24 rows (11, 12, 12 for n = 13, 14, 15). Hence near P* the solution set is the 3-dim orbit of flow,
   rotation, scaling: no deformation, symmetric or not. mpmath control at P*: `rigid_mp_test.txt`.
1. **P* is a regular isolated point of V_sigma (exact mod p).** `pstar_modp.py` -> `pstar_modp.txt` (p = 47, 53,
   67, 73; and p = 41 in a first run with m <= 8): at the reduction of P*, xi_2m = 0 mod p for m = 1..11 (positive
   control), Jacobian of xi_2..xi_16 in w of rank 8 with det = 32, 39, 25, 69 mod 41, 47, 53, 73 (det = 0 mod 67,
   rank 8 from xi_18 on). Random F_p points: xi != 0. So det J(P*) != 0 in Q(sqrt D, gam): P* is an isolated zero of
   eight of the conditions, hence an isolated point of V_sigma (up to scaling). mpmath agrees: singular values of the
   row-scaled Jacobian 3.7 ... 2.8e-33 at 90 and 130 digits (`rank_pstar.txt`, `rank_pstar_130.txt`).
2. **The conic is isolated in V_sigma** (CLAIM, numerical, mpmath 34-40 digits; `family_conic.txt`,
   `rank_conic.txt`): singular values (rows scaled, relative columns) 3.3, 1.1, 7.7e-2, 5.8e-3, 6.6e-4, 6.4e-5,
   2.4e-7, 2.8e-8, far above the Jacobian's accuracy (1e-17). Along the softest direction the curve
   {xi_2 = ... = xi_14 = 0} leaves V_sigma linearly (d_8..d_11 = 2e-11..8e-11 at distance 1e-3). Second engine for
   M277's rigidity (1d, accepted in outline, mod p).
3. **The conic's cell from M126's flow** (`screw.txt`, float64, DOP853 1e-13, Bishop frame): rotation angle
   0.8239248170 pi, cos(psi/2) = 0.273065546334, translation along the axis -0.099015990047 (M277: 0.0990159900466,
   0.273065546333). Two cells: pitch 0.198031980746 = 2 x. The return to the rotated Fix at T (kappa min) has
   residuals 1e-13; the second symmetry point in the chart k = 1 is w = (-20.46, 0.4269, -0.7562, -7.727, -39.78,
   4.107, -4.133, 0.003293) (outside box B).
4. **P* is not a periodic orbit in the strict sense** (`orbits.txt`): |K| = 1, K'/K = 0.0317188 i (helix), but
   Re(g/K) = Re(Kb g) = -sqrt(-C) tan(sqrt(-C) s), C = -0.27997 (M132: -0.28007), is monotone on (0, 2.969) and
   vanishes only at s = 0; |Q| grows from 0.0115 to 2.97 at s = 2.8. So the orbit meets no rotated Fix before the
   pole of g and Q. The brief's "data constant modulo the rotation" holds for K only. Through the pole (complex
   detour) the data are periodic mod rotation with period pi/sqrt(-C) = 5.94 (tan): meromorphic, not a real orbit.
5. **Scan statistics** (box B: gam, bet, rho in [-0.3, 0.3], hF in [-1, 0], hFF in [-3, 3], omF, lFF in [-6, 6],
   lGG in [-8, 8]): `scanA_B.txt` (engine A, LM on xi_2..xi_20, 1440 starts, 132 end points below 1e-6),
   `scanB_B.txt` (engine B, 624 starts, more than half die in blow-ups, 4 end points). Both runs stopped at the
   session break (12:34); the counts are what ran. The best end points are degenerate:
   - **W = 0 locus**: gam = hF = hFF = 0 to 1e-11 (both engines; scaled residuals 1e-15). Not a family: random
     points of {gam = hF = hFF = 0} have |xi_2m| up to 2e4 (`degenerate.txt`). Outside the question (W = 4 gam = 0,
     hF = 0 not elliptic).
   - **Q(0) -> 0 valleys**: end points with |bet| = 5e-4 ... 3e-3. With bet fixed, the minimal scaled residual is
     proportional to bet^4 (halving bet divides it by 15-16, down to 1e-16) and the other 7 unknowns converge
     (`boundary.txt`, three end points, three different limits). So these valleys end on the chart boundary
     Q = 0 at the symmetry point; no zero with |bet| >= 1e-3 along them.
   - Square Newton in mpmath from the 8 best interior-or-boundary end points diverges at once
     (`decide_scanA_B.txt`) -- but it also diverges from the conic perturbed by 1e-4 (`decide_conic_control.txt`):
     plain Newton has no power here (soft directions). LM in mpmath: `lm_mp.py`.

## Dead ends
- **Multistart on the Taylor conditions in float64** (`search.py`, `lm.py`, `sheet.py`). Newton (forward or
  complex-step Jacobians) fails from 1-3 % perturbations of the conic. LM with exact Jacobians: from 1e-3, 6 of 12
  end in the conic's valley (3e-3..2e-2 away, scaled residual 1e-11); from 1e-2, 0 of 12; from 3e-2 and 1e-1, 0.
  Sheet following (land on {xi_2..xi_12 = 0}, Newton along it): landing fails for 12 of 16 starts at 3 %.
  Conclusion: the basin of a soft isolated point is about 1e-3 relative; a random multistart in an 8-dimensional box
  cannot be expected to hit it. Negative scan results are no evidence against conic-like solutions.
- **Engine B (shooting) as a search**: more than half of random starts blow up (pole of g, Q as at P*); 3 % basin
  test of the conic: 0 of 16 (8 dead). Cost 50 x engine A.
- Complex-step derivatives in engine B: invalid (complex base state). Replaced by dual numbers.
- Brief claim check: "the shooting Jacobian has exactly one null direction (scaling)": in the chart k = 1 the
  9 x 20 Jacobian has full rank, singular values 0.91 ... 1.4e-6, 3.1e-7 (relative columns).
