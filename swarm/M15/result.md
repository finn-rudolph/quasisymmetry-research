# M15 result: class (b) at chart stage 11 (continues M2, M9)

Setting and hypotheses as in `swarm/M2/result.md` and `swarm/M9/result.md`: QS-MHS in the one-system form, C(p) != 0,
s-gauge chart (p, b = |B|^2, s) with u = d_s, residual gauge fixed by X_z(p, b, 0) = 0 (M2's sfix layout), base point
(0, 1, 0), first-order non-symmetric normalisation e_s(0) = u.grad|grad p|^2 = 1. Fixed slice: C0 = C(0), |u0| = |X_s(0)|
given; free slice: C0, |u0| unknown (the invariants are C0/|u0| and e_s(0)/|u0|^4). Stage N = all equations of level <= N;
Z_N its real solutions; pi_6 = projection to the 6-jet. By M9 every chart jet of stage >= 9 is a class-(b) jet, so
"does pi_6(Z_10) meet pi_6(Z_11)" is the question whether class-(b) jets survive X-degree 11.

**Answer in one line.** Not decided, and the local evidence for an end at X-degree 11 is weaker than it looked: (exact)
stage 11 adds 19 = C(10,2) - 26 conditions at generic 6-jets and every later stage adds C(N-1,2) - 2N - 4; (numerical)
minimising the 19 stage-11 conditions over the class-(b) family pi_6(Z_10) on six branches lowers their residual by
factors 4-16 along long, strongly curved valleys without reaching a critical point (the linear models at the endpoints
still predict 10-60 times lower values, and at b1 the Hessian of the residual is indefinite); no zero was found and no
positive minimum was established. M9's local obstruction (best linear step removes <= 29%) does not extend along the family.

## 1. Formulation of the search (method; checked against M9's counts)
Unknown: the full stage-11 jet, columns L (level <= 6, 250 unknowns), H (levels 7-10, 610), Z (level 11, 235); rows: low
(level <= 6, 198, involve L only), hi (7-10, 618; affine in H with matrix M10(L)), new (level 11, 252; affine in H and Z,
top block T11 = d new/dZ depends on the 1-jet only). Stage 10 is imposed exactly: Z_10 = {low = 0, hi = 0}. At fixed L
the fiber (H in y_H + null M10, Z free) enters both the stage-10 rows and the level-11 rows affinely (stage N is affine in
levels > N/2), so obj(L) := min over the fiber of |level-11 rows| is an exact linear least-squares value and only the base
(T pi_6(Z_10), 6-dim, 8 free) is nonlinear. Rank decisions are separate, each with its own gap (`m15lib.structure`):
low rows 198 (full, gap 11-12 decades), M10 rank 572 (gap 7-9 decades), 46 stage-10 conditions on T Z_6 (dim 52;
s_46 = 1e-8 .. 6e-7), fiber block [JnH null(M10), T11] rank 233 = 207 (T11) + 26: 45 - 26 = 19 conditions remain on the
base, M9's count. The unstructured constraint Jacobian (816 x 860) has condition 1e-13 even equilibrated and gives a
polluted null space (19 spurious base directions); the structured split is clean. Steps: trust-region Gauss-Newton on
the base with exact fiber optimisation and Newton correction back to Z_10 (fresh Jacobians), |c| <= 1e-11.
obj is measured in coordinates rescaled by rho (coefficients of (xi/rho)^m; rho = .3 or .5); its decrease along a run is
the same factor in every normalisation (A: factor 16 at rho = .3, .5, .7, 1; `objrho.py`).
Local structure seen at the points reached: the projection of T pi_6(Z_10) to the 2-jet has full rank 8 (free slice;
rank 5 on the 1-jet), i.e. the class-(b) family is locally a graph over 2-jets.

## 2. Exact counts (mod p, primes 67108859 and 33554393)
`chartp.py`: the chart residual over F_p (and over Q for validation: equals the float residual to 3e-16 relative, and
Q mod p = F_p, `test_chartp.py`). `pcount.py`: at a random F_p 6-jet the stage-N elimination matrix (levels 7..N; exact by
the affine property, columns F(e_j) - F(0)) gives

| N | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|
| conditions on the 6-jet, generic (exact) | 15 | 25 | 32 | 45 | 64 | 91 |
| at solution points (M2/M9, float, clean gaps) | 15 | 25 | 33 | 46 | 65 | 92 |
| new per stage (both) | | 10 | 7 / 8 | 13 | 19 | 27 |

Top block at level l (exact, l = 7..12): kernel 2l + 6, cokernel C(l-1, 2) (the Raychaudhuri equation at degree l-3).
For N = 11, 12 the new conditions are exactly C(N-1,2) - (2N + 4): the level-(N-1) top kernel couples with full rank into
the level-N cokernel and no older fiber direction does (the fiber = null space of the elimination matrix has dimension
37, 39 at stages 10, 11 generically, 38, 40 at solution points; only the newest top kernel couples). Stage 11: 45 - 26 = 19. The one extra condition at solution points from stage 9 on is a rank drop of the
elimination matrix that is already present at stage-6 solutions (`dropcheck.py`: rank M9 = 376 vs generic 377, sv 7e-7 |
3e-17, at stage-6, 7, 8, 9 points of branch b1): it comes from the low equations (Z_6), not from class (b).
Comparison with M8 (codim of Z_L for direction fields, increments (L+1)(L-6)/2 + 1 = 16, 23, 31 at L = 9, 10, 11): the
chart's new conditions per stage are exactly these minus 4 for N = L + 1 >= 11 (19 = 23 - 4, 27 = 31 - 4); stage 10 has
13 = 16 - 3. Observation only, not derived.
Not feasible exactly: F_p points of pi_6(Z_10) (46 nonlinear conditions on the 52-dim Z_6, no seed for Hensel lifting,
no known rational points), so the stage-11 obstruction at points of the family has no exact (mod p) version here.

## 3. Search over the family (numerical)
Branches: M2's stage-10 point (C0 = .7, |u0| = 1), M9's b1 and b2 (taken to stage 10 at rho = .3), and three new ones
(`branch15.py`: random N = 4 start, homotopy stage by stage at rho = .3): A (C0 = .3, |u0| = 1), B (.7, 2), C (-.5, 1).

| branch | runs | obj start -> last (rho) | factor | state |
|---|---|---|---|---|
| M2 | fixed 42 its, free 30 its | 1.35e-4 -> 3.43e-5 (.5) | 3.9 | fixed slice: floor 75% of obj, one flat direction; free: still -0.1%/it |
| b1 | free 24 + 10 GN + 12 Newton | 5.81e-4 -> 3.93e-5 (.3) | 15 | floor 1-5e-6, Hessian indefinite to the end |
| b2 | free 20 | 1.56e-3 -> 1.80e-4 (.3) | 8.7 | still -10%/it |
| A | free 20 + 8 | 1.64e-3 -> 1.01e-4 (.3) | 16 | still decreasing; floor 9.7e-6 (10x below) |
| B | free 19 | 7.86e-7 -> 6.01e-7 (.3) | 1.3 | optimizer stall (floor 1.5e-8, 40x below) |
| C | free 20 | 4.01e-3 -> 1.09e-3 (.3) | 3.7 | still -1%/it |

(obj values are not comparable across |u0|: B has e_s(0)/|u0|^4 = 1/16.) In the free runs |u0| stays within 7% of its
start (no drift to the symmetric limit), C0 drifts slowly (A: .30 -> .25), beta0 = B.grad b stays away from 0 (.3-1.2),
the gaps stay clean, the 46th stage-10 singular value stays 1e-8 .. 6e-7. High-order coefficients grow along the valleys
(degree 7-11 up to 10-80 in rho units).
Newton on b1 (`newton.py`: trust-region Newton for obj^2/2 on the 8-dim base, Hessian by central differences of the
exact projected gradient, h = 2e-3): the Hessian has a negative eigenvalue (-2.8e-9 .. -4.4e-9 against a largest 2.5e-7;
Gauss-Newton part 2e-12 .. 2.1e-7), steps of .03, .06, .12 are taken with ratio actual/predicted 1.00, 1.08, .97, then .17
at .12; over 12 steps obj 6.41e-5 -> 3.93e-5, still -5% per step at the end, smallest Hessian eigenvalue between -0.7e-9
and -4.8e-9 at every step, GN floor 1-5e-6. So the endpoints of the Gauss-Newton runs lie in saddle-type regions of
curved valleys, not at minima. (runs/nt_b1.txt, endpoint runs/nt_b1.npy)
Degeneration check (`radius.py`, growth rate (c_10/c_4)^(1/6) of the max coefficients in rho = 1 units, ~ 1/radius of
convergence of the jet): b1 4.91 (start) -> 4.82 -> 4.78 -> 4.73 (Newton) while obj falls 11-fold: on b1 the decrease is
NOT a degeneration of the jet. A: 4.54 -> 8.19 and M2: 1.95 -> 4.11, i.e. there the radius shrinks along the valley.

## 4. What this means
- M9's statement "the best linear step removes <= 29% of the residual" is correct at M2's and b1's original points but is
  a local statement: moving along the family lowers the stage-11 residual by an order of magnitude on every branch.
- The count is exact and overwhelming (19 conditions on a 6-dim (8 free) family at stage 11, 27 more at stage 12, growing
  like N^2/2), so a surviving class-(b) jet would require the stage-11 conditions to be dependent on the family, as on
  the symmetric locus. The search neither found such a point nor excluded one: the valleys are long and curved, and the
  linear models at the points reached still point to much lower values.
- Status of "class (b) ends at X-degree 11": open (numerical evidence weaker than M9's local CLAIM suggested).
- On b1 the residual falls by more than an order of magnitude at a fixed radius of convergence (~.2): the stage-11 residual is
  not bounded below by anything visible near the branches' starting points.
- Next steps: an optimiser that follows curved valleys at reasonable cost (exact second derivatives by AD instead of
  finite differences; the Newton model holds to steps ~.1 at 4 min per step here); a scale-free measure of how the jets
  degenerate along the valleys (high-order coefficients grow, A: degree-11 coefficients 110 in rho = .3 units, so the
  radius of convergence shrinks while the residual falls; whether the infimum is reached only by degenerate jets is the
  real question); more branches and the free invariants C0/|u0| (A drifts to small C0: .30 -> .23) and e_s(0)/|u0|^4.

## Files
`m15lib.py` (layouts, rescaling, block structure, corrections), `cgn.py`, `cgn2.py` (trust-region GN on the base; qn=0),
`newton.py`, `walk.py`, `anal.py`, `objrho.py`, `branch15.py`, `chartp.py`, `test_chartp.py`, `pcount.py`, `dropcheck.py`;
logs and jets in `runs/` (cgn*_<tag>.txt/.npy, br15_<tag>.txt, nt_<tag>.txt).
