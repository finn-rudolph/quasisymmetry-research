Last updated 2026-11-23 11:46 by M80 (Claude Opus 5.5)

# M80: every point of the finite set F of M76's Theorem B passes (exact, computer-assisted)

Status: written proof with exact computer steps (python-flint: arithmetic over Z, Q and over finite fields F_l,
F_(l^k); no floating point, no Groebner basis). Internally checked (Sec. 3); not refereed.
Footing: M75's scaled N (X41's chart reduction, ACCEPTED) and M76's Theorem B (fact b10530d6, ACCEPTED) with its
factor sets `swarm/M76/scratch/chart2_K2_{0,1-2-3,4-5-6-7}.json` (sha256 as in `swarm/M76/runs/SHA256.txt`, printed
at the top of each `runs/certify_<l>.txt`; regenerable by `swarm/M76/chart2_elim.py 2 <seeds>`), and the decided
curves of `swarm/M76/REVIEW.md` verdicts 4-5.

## 0. Setting

Chart: (r, z) = (g0/h0, 1/h0^2) with z delta(r) != 0, delta = r (r+8)(r+16)(r-2)(r-8). A_2(r, z): the A2-Macaulay
matrix of M75's scaled N (rows A2^k row_i, k = 0, 1, 2; 153 rows; columns (A2-power e, Y-key); entries in Q[r, z]),
the matrix of M76's Theorem B. For a target U_m and an order s (s = 0..7: `chart2_elim.py 2 s`), C_(s,m) is the
final-row factor set; by Lemma 2' and the asserted final row, c_(s,m) e_(0,U_m) lies in the Q[r, z]-row module of
A_2, where c_(s,m) = (chart unit) (nonzero rational) prod_(f in C_(s,m)) f^(k_f).

D = the decided factors (on their zero sets every chart point satisfies Prop. 1's hypothesis at every A2; exact,
ACCEPTED): r - 3, 7r + z - 24, 18r^2 - 30r - z + 16, r + 4, r - 1, r - 4, r - 5, r - 40, r + 6, 5r - 4, 3r - 20
(`decided_M76.txt`). S_(s,m) = C_(s,m) minus D.

F_m = {chart points where every c_(s,m) vanishes} (minus the three common curves); Theorem B's F is the union over m.
F'_m = F_m minus V(D). Every p in F'_m lies, for every order s, on some f_s in S_(s,m) (the unit is nonzero on the
chart; p is on no decided curve). F'_m is finite (Theorem B), so its points are algebraic.

**Theorem C.** For m = 1, 2, 3 and every p in F'_m: rank A_2(p) = 96. Consequently every e_(0,U) lies in the row space
of A_2(p), the hypothesis of M75's Prop. 1 holds at p at every A2, and J11(h0, g0, a) restricted to v_s0 = 0 is
injective at every background over every point of X41's chart (points of F on decided curves by D, points off F by
Theorem B). With eae5508f (the five lines) this is fact 5dcb6653 for every (h0, g0) with g0 != 0.

## 1. Lemmas

**Lemma R (rank criterion).** rho := rank of A_2 over Q(r, z) is 96. If rank A_2(p) >= 96 at a point p, then
e_(0,U_m) is in the row space of A_2(p) for m = 1, 2, 3, and e_(U_m) is in the row space of N(p, A2_0) for every A2_0.
Proof. rho = 96: `rho.py` (fraction-free elimination over Z[r, z] of all 137 non-empty columns: rho := a rho - b pi
with a != 0 and divisions by nonzero gcds keep the Q(r, z)-row space of pool plus pivot rows; the 96 pivot rows are in
echelon form; the pool is empty at the end; `runs/rho_K2.txt`). By Theorem B (some c != 0 with c e_(0,U) in the
module), e_(0,U) is in the Q(r, z)-row space, so [A_2; e_(0,U)] has rank 96 over Q(r, z) and its 97-minors vanish
identically; hence rank [A_2(p); e_(0,U)] <= 96. If rank A_2(p) >= 96 the two ranks agree. Evaluation
(e, j) -> A2_0^e e_j maps A2^k row_i(p) to A2_0^k row_i(p, A2_0) and e_(0,U) to e_U (M76 Lemma 1). QED

**Lemma P (reduction).** K a number field, P a prime of K, M a matrix over the valuation ring O_P. Then
rank_K M >= rank of (M mod P). (A minor that is nonzero mod P is nonzero.)

**Lemma V (ultrametric).** Let g = sum c_ab x^a y^b have all nonzero coefficients P-adic units, g(x_p, y_p) = 0,
x_p y_p != 0, w = (v_P(x_p), v_P(y_p)). Then min over supp(g) of a w1 + b w2 is attained at least twice, so w is a
positive multiple of the primitive inner normal of an edge of the Newton polygon of g, and with d = (-w2, w1),
t = ac(x_p)^d1 ac(y_p)^d2 is a nonzero root of the edge polynomial E_(g,w)(t) = sum_k cbar_(A + k d) t^k (A the
first lattice point of the edge; ac = the unit part with respect to a uniformiser, reduced mod P).
Proof: the terms of minimal valuation must cancel modulo higher valuation; divide by the common power of the
uniformiser and reduce. QED
Axis complement: if y_p = 0, x_p != 0, v(x_p) > 0 and g(x, 0) is not identically 0, then g(x, 0) has unit
coefficients, a flat Newton polygon and hence no nonzero root of positive valuation; so such a point lies only on
factors divisible by y (and symmetrically for x_p = 0).

## 2. Proof of Theorem C (l = 2^61 - 1; also run at 2^62 - 57)

All computations are exact over Z, Q or F_l and its finite extensions (`certify.sh`; verdict `check_certify.py`).

Step 1 (integrality, `tropint.py`). Every nonzero coefficient of every factor in S_(s,m) is an l-unit (asserted).
Let p in F'_m and P a prime of Q(p) above l. If min(v(r_p), v(z_p)) < 0, Lemma V applied to the factor f_s of each of
the eight orders through p shows: w = (v(r_p), v(z_p)) is (a multiple of) a ray of factors of all eight orders and
their edge polynomials for w have the common root t = ac(r_p)^d1 ac(z_p)^d2. The program computes, for each target,
all such (w, root) pairs: only w = (-1, -2) with t = T = r^2/z in {1/2, 3/8} (the exact gcd over Z of the edge
polynomials is (2T - 1)(8T - 3)^5, `infpar.py`; mod l the same degree-6 gcd) and w = (0, -1) with t = r = 2 (U1, U2)
resp. r in {2, 6/5} (U3).

Step 2 (local tests at these points at infinity). The point p then reduces to the origin of one of the charts
 (u, y) = (1/r, r^2/z - T0), T0 in {1/2, 3/8} (a torus automorphism followed by a translation; `--infpar T0`):
   g = b0^M sum c_ab u^(N - a - 2b) (T0 + y)^(M - b), N = max(a + 2b), M = max b;
 (x, y) = (r - r0, 1/z), r0 in {2, 6/5} (`--infz r0`): g = b^D y^M f(r0 + x, 1/y);
with v(u_p), v(y_p) > 0 resp. v(x_p), v(y_p) > 0 (y_p = 0 or x_p = 0 only in the axis cases). Factors whose
transform has a unit constant term cannot vanish at p; the others pass exactly through the origin (all transformed
coefficients are l-units, asserted, so a constant term divisible by l is 0). For each point, the eight orders have no
common local ray (w in the open positive quadrant) with a common edge root, and no axis is covered by axis factors in
every order. By Lemma V no point of F'_m reduces there. Hence every point of F'_m is integral at every P above l.

Step 3 (enumeration and ranks, `floc.py`). Base order b (fewest undecided factors). For p in F'_m take phi in S_(b,m)
through p. For every order s with phi not in S_(s,m), P_s(r) = prod_(psi in S_(s,m)) Res_z(phi, psi) lies in the
ideal of (phi, f_s), so P_s(r_p) = 0, and its reduction (the z-leading coefficients are nonzero mod l, asserted, so
Res commutes with reduction) vanishes at the reduction of r_p (r_p, z_p are integral by Step 2). So rbar_p is a root
of G = gcd_s P_s mod l (orders with P_s = 0 mod l skipped). For each irreducible factor e of G (F_q = F_l[r]/(e)),
zbar_p is a root of H = gcd of phi(rbar, z) (if phi involves z) and of prod_psi psi(rbar, z) over the orders (zero
ones skipped; H = 0 never occurs, checked by the empty flag list). For each irreducible factor h of H over F_q the rank of A_2 at the point is computed over
E = F_q[z]/(h) (regular representation: F_l-rank = [E : F_l] rank_E; checked against plain elimination,
`test_rank.py`). By Lemma P, rank A_2(p) >= the rank at the orbit of its reduction.

Step 4 (the low-rank orbits). Every orbit has rank 96 except the reductions of five non-chart rational points:
(r, z) = (-8, 40) (rank 39), (0, -1), (0, 16), (0, 24) (rank 22), (2, 0) (rank 94), the same five for U1, U2, U3 at
both primes. At each, `tropint.py --at` applies Lemma V to f(r0 + x, z0 + y) (rays in the open positive quadrant;
axes as in Step 2): no common ray with a common edge root, except at (0, -1), where all eight orders share the tangent
direction (z + 1)/r = -501/160 (w = (1, 1)); there the blow-up chart r = x, z = -1 + x(-501/160 + y) (strict
transforms, `--blowup 0,-1,-501/160`) has no common ray with a common edge root. (x_p = r_p != 0 on the chart.)
So no point of F'_m reduces to a low-rank orbit.

Conclusion: every p in F'_m reduces to an orbit of rank 96, so rank A_2(p) >= 96 (Lemma P), hence = 96 = rho, and
Lemma R applies. QED

Runs: `runs/certify_2305843009213693951.txt` (floc logs `runs/floc_U{1,2,3}_2305843009213693951.txt`: 44, 42, 44
(factor, orbit) incidences), verdict `runs/check_certify_2305843009213693951.txt`: "certificate complete for all
three targets: True". About 4 minutes per target.

## 3. Internal checks (not independent: own code)

- Second prime l = 2^62 - 57: the whole of Sec. 2 again (`runs/certify_4611686018427387847.txt`, verdict True), the
  same obstructions and the same five low-rank points (42, 40, 42 incidences).
- rho = 96 again with another pivot order (`rho.py 2 1`, `runs/rho_K2.txt`).
- `autocert.py`: Steps 1-4 with the obstruction points found by the program (general toric charts
  u = r^a z^b, T = r^d1 z^d2 with a w1 + b w2 = 1, recursive local tests, no fixed list): the same points, the same
  verdict for U1, U2, U3 (`runs/autocert_m76_2305843009213693951.txt`).
- `test_rank.py`: rank_at (regular representation) equals plain Gaussian elimination over E at random points of
  degrees [E : F_l] = 1, 2, 2, 6, and nmod_mat ranks at the low-rank points (`runs/test_rank.txt`).
- `tropcheck.py`: Newton polygon edges, normals and edge polynomials recomputed with qhull (scipy) for all 254
  distinct undecided factors: identical (`runs/tropcheck.txt`).
- Enumeration against brute force (`brute.py`, all of F_p^2 at p = 1009, U1: the same 17 F_p-points as floc's
  F_p-rational orbits, `runs/brute_p1009.txt`) and against M76's `fmeasure.py` at 65521 (its seven F_p-points of F off
  the decided curves are among floc's orbits).

## 4. Remarks

(1) No point of F is located individually: the proof bounds the rank at the reductions of all its points at once.
(2) The obstructions are structural: all eight orders have branches to the boundary where X41's chart reduction
degenerates (h0 -> 0 with g0^2 = 1/2, 3/8; the origin along g0 = 2h0, and for U3 g0 = (6/5) h0) and through the
non-chart points of Step 4; none meets the branches of the other orders there.
