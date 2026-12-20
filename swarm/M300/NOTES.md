STATUS 13:50 | now: DONE, result.md final; nothing running; the 13:46 sync and the 13:48 killing_rank run were DENIED by the permission system (not retried, LANE.md): this directory needs one `swarm/sw sync M300` | since last: NEW: the conic is rigid among ALL level-<=4 solutions, EXACT mod 1000537 and 1000721 at all 16 sign choices each (conic_modp.txt; rank 13 from 16 rows, same profile as P*); mpmath agrees (rigid_conic.txt); floored scans done (no end point below 1e-10); certification section written | next: sync (by the orchestrator); killing_rank.py; see result.md "Next steps"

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
2a. **The conic is rigid among all level-<=4 solutions, EXACT** (`conic_modp.py` -> `conic_modp.txt`, 13:40):
   M277's exact point (q of degree 20, irreducible; h, g; Nsol = A(4s-5)/(2(A^2-1)(A^2+1)(s-1)^2(2s-3)) from X31's
   pp = 0) at p = 1000537 (A = 755436, s = 332286) and p = 1000721 (A = 909291, s = 416276); symmetry point from the axis
   series (M126 Thm 3(b) dictionary a = +sigma, om0 = -n, hF = -n^2); constants solved mod p from M126's C3 (rank 3)
   and w11, e03, e12 (rank 4), omG = lFG = 0 come out. All 16 sign choices (i, n, e, k): c_k = 0 for k <= 24, kernel
   exact, rank 11, 12, 12, then 13 for 16..24 rows (same profile as P*). Pitfall: Q2 and Qb2 at the symmetry point
   give ONE equation (reversor), and X64's Q2 contains the state J, so the constants must come from M126's
   polynomials, not from X64's Q2.
2b. mpmath full test at the conic (`rigid_conic.txt`, 20 rows, 30 digits): 13 singular values >= 3.2e-8, then
   6.6e-19, 5.5e-20, 3.6e-30 (noise 1e-18: input point has 19 digits).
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
   - Floored scans (|gam|, |bet| >= 0.01, hF <= -0.01; `lm.py`, M300_FLOOR): box B seed 31, 384 starts, 20 below
     1e-6 (time limit); box B seed 32, 864 starts, 50 (30-min cap); box A seed 41, 720 starts, 16 (30-min cap). No
     end point below 1e-10 with the floors: the 1e-13..1e-16 end points of the unfloored runs were all W = 0 or
     Q(0) -> 0. The 1e-9..1e-10 ones are interior near-solutions, undecided (`interior_scanA_Bf.txt`).

## Denied, not retried (LANE.md)
- 13:46 `swarm/sw sync M300 ...` (with a cd to the repo root: the session's working directory had moved to
  swarm/M300). Everything after the 13:15 commit is uncommitted; the files are complete here.
- 13:48 the run of `code/killing_rank.py 32 41 53 1000537` (written, not run).

## Next (see result.md for the full list)
- Sync this directory (`swarm/sw sync M300 "..."`).
- `killing_rank.py`: does the Killing point's rank 7 rise to 8 with 32 rows?
- Decide the interior near-solutions (needs a basin-free method); the second target (R4^per without symmetry).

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
