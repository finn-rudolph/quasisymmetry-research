# M140 brief notes (brief writer, 4 Dec)

**Closest earlier work.**
- M126's loop identities (S4.1), (LM) [4e61c220]: integrals of exact derivatives over a closed axis at level 2, the
  only closed-axis identities of this shape so far; they turn (N) into h_F >= 0 and stop there
  (`swarm/M126/lane/result.md`, l. 836-846, 2083-2100).
- P2, M4, C6 [dbf359bd, 63cf5cc4]: torus identities and identities of order <= 2 in u give no sign; the note asks for
  a multiplier search at order >= 8. X63 [7fe43306]: no finite-order first integral of level 3 at W != 0.
- X67 [4f93b5f8, 9ca6d183]: closed elliptic axes that solve level 3 and the W rows of level 4 with Xi_4 nonconstant;
  closure functionals, the mean and the Maxwell moments do not detect (III).
- M136 [e4580e3d]: (R5_sigma) stratified by the order of stationarity of the slope at a symmetry point; S3, S4
  decided, S2 finite, S1's top rung beyond 380 GB; its open question 4 is the same at a general point.
- X73, X75, X78: level 5 as first integrals, algebraic orbits Killing, (T) at generic constants (CLAIM) with the
  exceptional constants not located.

**What is new.** A Lyapunov-type identity built from the level-5 first integrals (the strategy's P2); and the weak
form at critical points of k, where reality gives a sign (max and min both occur on a closed orbit). The latter is
the strategy's candidate 2b (M136's stratification at a general point) placed at a point every closed orbit has.

**First test.** The strategy's linear programme on X67's closed axes (`brief/lp_vacuity.py`,
`brief/lp_vacuity.txt`; numerical, float64 with rtol 1e-12, internally checked; the first-order part is exact).
- Prerequisite, confirmed: X67's axes are closed orbits of the same field X (M126 (I), (II); X64's export and the
  referee's independent engine), periodic in the quotient (k, p, c, d, m, n, J). On the N = 20 axis (shooting
  residual 2.2e-13, the referee's numbers reproduced): segments match to 7e-12, the odd coordinates vanish at s = H
  to 1e-13 (reversibility closes the orbit), kappa in [0.8956, 1.0000], Xi_4 in [59.98, 81.85],
  oint (Dk)^2 ds = 0.0126 > 0 with k = kappa, oint (D Xi_4)^2 ds = 568.
- The programme is feasible with one degree-1 multiplier on the Xi_4 row. Exact first order for the whole family:
  oint z dXi_4 = -t^2 (Bv)_z A_Xi pi/sigma for the odd coordinates z = p, c, n, J, with (Bv) = (-783/52, -35/8,
  -97/13, 119/104) and A_Xi = -110912365/136448: coefficients -27190, -7900, -13473, +2066, all nonzero. N = 20
  (t = 0.0177), computed: -7.32, -2.26, -4.07, +0.95 (first order: -8.48, -2.46, -4.20, +0.64), the same signs; the
  two quadratures (direct and by parts) agree to all printed digits. And a = -D(Xi_4) works on any closed orbit
  with Xi_4 nonconstant.
- So the test cannot fail; X67's axes exclude only constant multipliers. The reason is general: the identity is
  pointwise, and off the level-5 set the multipliers absorb everything. What obstructs (SI) is an invariant measure
  on the real level-5 set with Dk not identically 0 (heuristic, by the Tobasco-Goluskin-Doering duality for
  auxiliary functions). No such object is known, and at generic constants the level-5 set has no moving real points
  (CLAIM), so there (SI) holds with V = 0 as a Nullstellensatz certificate. The content of (SI) is uniformity at the
  unlocated exceptional constants, the same place where (T) is stuck; a certificate need not locate them.
- Not run: the replacement test (Z_J and the sign of D^2 k). It needs a float or interval evaluator of G and its
  D-derivatives, which does not exist yet; X73's series code is mod p. That is about an hour of the lane's time,
  more than mine.

**Likely failure point.**
- (SI_w): at a critical point, D^2 k = k D(a + b - 2c - 2d), which contains -4 Re(c u) from Dc = c(b - a + 2c - 2d +
  u); u is a free coordinate constrained only through G. On Z_1 and Z_2 (dimensions 9 and 5) a sign is not
  expected. The question is Z_3, a curve: whether it has real non-Killing points and the sign of D^2 k there. If both
  signs occur, what remains is pointwise (R5) at a critical point, an elimination in 14 unknowns, larger than M136's
  S1 top, which did not fit.
- (SI): without structure the identity is a Positivstellensatz-type certificate. At each constant point the system
  has 7 variables and generators of high degree (D Xi_4 alone has base degree 14 and is quadratic in j, X73
  Prop. 3; U, V, DL are larger), and the certificate must be polynomial in 7 more constants. X78's emptiness results
  at fixed constants were obtained only on 5-dimensional sections, at two primes, partly on the cluster. So the lane
  pays only if there is a structured V (a lift of (S4.1), (LM), or something visible in Theorem 2's weights).
- Odds (heuristic): (SI_w) with a sign or with real emptiness at J <= 3, 5-10 %; (SI), 5 % (the strategy says 10 %).

**Recommendation.** Launch as an exploration with a hard early test. The negative is cheap and worth recording, and
a real non-Killing level-5 orbit, if the dual programmes point to one, would matter more than any identity. What the
brief changed against the problem as given:
1. The strategy's early test is replaced: it cannot fail (above). The new test looks inside the level-5 set (Z_J,
   J <= 3), and its outcomes are spelled out.
2. The weak form is a target of equal rank. It is pointwise and finite, and the strategy itself proposed it together
   with candidate 2b.
3. Scope: an orbit integral in X64's coordinates needs Q != 0 along the whole closed axis, while (R5) needs only an
   arc. Closed axes on which Q vanishes somewhere are a stratum that a success of (SI) leaves open unless V is
   regular there. This gap holds for any global argument on the axis flow. I found no fact in the graph that covers
   isolated zeros of Q (Q identically zero is [5c076437]).
4. The dual of an infeasible programme is a pseudo-invariant measure: the brief asks the lane to look at where it
   concentrates.

Outside the task: the strategy's P2 second stage proposes the same LP-type test on flux tori with real jets of low
stage. The same vacuity applies there if the test objects are not solutions of the full system: multipliers absorb
anything off the solution set.
