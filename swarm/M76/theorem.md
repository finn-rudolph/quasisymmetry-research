Last updated 2026-11-23 09:40 by M76 (Claude Opus 5.5)

# M76: the v_s0 = 0 half of J11 on the five removed lines (exact) and on the chart off finitely many points (exact)

Status: written proof with exact computer steps (python-flint over Z[tau] and Q: fraction-free elimination, exact
division, factorisation, exact ranks; no Groebner basis in the proof). Internally checked, not refereed.
Footing: qexp's J (`swarm/X41/prior/runs/J_L11.json.gz`, sha256 2c1d48c5...) only: X41's five line reductions
`swarm/X41/runs/guard11_<line>.json.gz` (`swarm/X41/guard_reductions.md`) are replayed exactly from qexp's J by this
lane's own code (Sec. 4).
Scope: first order along the symmetric jets L, stage <= 11, the edge s0 = 0 of fact 5dcb6653, on the lines
g0 = c h0 (c = -16, -8, 2, 8) and h0 = 0, where X41's chart reduction does not apply.

## 0. Setting

Line ell: (h0, g0) = (tau, c tau) for c in {-16, -8, 2, 8}, or (0, tau) on h0 = 0; tau != 0. X41's line reduction
eliminates 17-18 normals by pivot rows C v_j + B = 0 whose pivots C are nonzero rational multiples of powers of tau
(units on the punctured line) and whose other coefficients are polynomials in (tau, a2..a8), linear in all normal
columns (the s0 coefficient is the constant term of the normalized version). The residual rows involve only the
active normals u: (s1v, nr2, nr3) on c = -16; (ni2, nr2, nr3) on c = -8, 8; (ni2, ni3, s1v, s2v) on c = 2;
(ni2, s1v) on h0 = 0, where ni8 is free (`guard_reductions.md`, table). For kernel vectors with v_s0 = 0:

    J11(ell(tau), a) v = 0, v_s0 = 0   <=>   M(tau, a) u = 0 and the pivot rows,                          (0)

M = the residual rows with the s0 column dropped. If u = 0, the pivot rows (reverse order) give every pivot normal
as a combination of u and, on h0 = 0, of v_ni8: so v = 0 on the four guard lines, and on h0 = 0 the solutions with
u = 0 form a line, which is the span of the tail t = -8 e_s7 + e_ni8 because J11|_(h0=0) t = 0 at every background
(exact identity, `swarm/X41/guard_tail_check.py`; re-checked on all rows by `m76lib.load_raw`).

Each row of M is a sum of terms c(tau, a2) mu(a3, .., a8) u_m with mu a monomial. Y = the vector of products
mu * u_m that occur (u_m itself has mu = 1), N(tau, a2) the matrix over Q[tau, a2] with row_i = sum_k N_ik Y_k
(`m76lib.load_line`; 46-55 distinct rows, 28-30 columns). M75's Prop. 1 holds verbatim on a line (same proof):

**Prop. 1 (M75).** If at (tau0, a2_0) every e_um lies in the row space of N(tau0, a2_0), then no background with
a2 = a2_0 carries a kernel vector of J11(ell(tau0), a) with v_s0 = 0 and u != 0.

## 1. A one-parameter criterion

For K >= 0 let Mac_K be the Q[tau]-module spanned by the vectors a2^k row_i (0 <= k <= K), written in the
coordinates (e, k) = coefficient of a2^e Y_k ("Macaulay rows in a2"; A_K = the matrix of these rows).

**Lemma 1.** If c(tau) e_(0, um) is in Mac_K, then for every tau0 with c(tau0) != 0 and every a2_0 in C, e_um lies
in the row space of N(tau0, a2_0).
Proof. c(tau) e_(0, um) = sum_(i,k) q_ik(tau) a2^k row_i holds coordinatewise, i.e. as an identity in
Q[tau][a2]^(#Y). Evaluate at (tau0, a2_0) and divide by c(tau0). QED

**Lemma 2 (K77's Lemma over Q[tau]; `swarm/M75/theorem.md` Sec. 2, same proof).** Perform on the rows of A_K steps
(i) rho := a rho - b pi (a, b in Z[tau], pi another row) and (ii) division of a row by a common divisor g in Z[tau]
of its entries. Let S be the set of irreducible non-constant factors of the divisors g. Every row produced satisfies
c rho in Mac_K for some product c of elements of S times a nonzero rational. QED

**Lemma 3 (common roots).** Let S_1, .., S_n be sets of irreducible primitive polynomials of Z[tau] with positive
leading coefficient, and c_s a product of elements of S_s. If tau0 is a common root of all c_s, then tau0 is a root
of an element of S_1 n .. n S_n.
Proof. For each s, tau0 is a root of some f_s in S_s; the minimal polynomial of tau0 over Q divides the irreducible
f_s, so f_s is its primitive normalisation, the same for every s. QED

**Lemma 4 (a root of an irreducible f).** Let f in Z[tau] be irreducible of degree d, F = Q[tau]/(f), and
rho: F -> M_d(Q) the regular representation (rho(tau) = companion matrix of f). Then rank_Q rho(A) = d rank_F(A)
for every matrix A over F, and e_c lies in the F-row space of A iff rank_Q [rho(A); e_c (x) I_d] = rank_Q rho(A).
If this holds for A = A_K(tau mod f), then e_c is in the row space of A_K(tau0) over Q(tau0) for every root tau0 of
f (F is isomorphic to Q(tau0) by tau -> tau0), and Lemma 1's conclusion holds at (tau0, a2_0) for every a2_0.
Proof. rho is an injective ring homomorphism; Q^(d n) with the blocks rho(.) is F^n with a Q-basis of F in each
coordinate, so F-row spaces become Q-row spaces of d times the dimension, and the Q-span of e_c (x) I_d is the image
of F e_c. (F is commutative, so the block convention, rho or rho^T, does not matter: both are regular
representations in suitable bases.) QED

## 2. The theorem

**Theorem.** For every tau0 != 0 and every background a = (a2, .., a8):
(i) on g0 = c h0, c in {-16, -8, 2, 8}: J11(tau0, c tau0, a) restricted to v_s0 = 0 is injective;
(ii) on h0 = 0: the kernel of J11(0, tau0, a) on v_s0 = 0 is exactly the span of the tail -8 e_s7 + e_ni8.

Proof. By (0) and Prop. 1 it suffices to show: for every line, every tau0 != 0, every a2_0 and every active u_m,
e_um is in the row space of N(tau0, a2_0).
(a) Eliminations (`uelim.py <line> <K> <seeds>`): for each line and each u_m, fraction-free eliminations of the
kind of Lemma 2 on A_K (all columns except (0, u_m) first, in an order shuffled by the seed, (0, u_m) last; pivot =
the candidate with the smallest entry, seed 0, or random among the four smallest, seeds 1-3; seeds 101, 102 random
among all). In every one of them the last pivot row is a nonzero constant times e_(0, um) (asserted: support
{(0, u_m)}, degree 0). By Lemmas 2 and 1, Prop. 1's hypothesis for u_m holds at (tau0, a2_0) whenever tau0 is not a
root of the elimination's recorded factors (tau itself is a unit on the punctured line and is not recorded). By
Lemma 3, the tau0 != 0 left out by all eliminations of u_m are roots of the factors common to all of them:

| line | K | eliminations per u_m | common factors (the same for every u_m unless noted) |
|---|---|---|---|
| g = -16h | 2 | seeds 0, 1, 2, 3, 101, 102 | 19 tau^2 + 3 |
| g = -8h | 2 | seeds 0-3 | 80 tau^2 - 1, 1408 tau^2 - 1, 11 tau^2 + 3 |
| g = 2h | 2 | seeds 0-3 | 28 tau^2 - 1, 2 tau^2 + 3, 18 tau^2 + 1, tau^2 + 3, 2 tau^2 + 1, 10 tau^2 - 1 (s2v: all but 18 tau^2 + 1) |
| g = 8h | 2 | seeds 0-3 | 928 tau^2 - 1 |
| h = 0 | 1 and 2 | seeds 0-3 at K = 1 and at K = 2 | K = 1: one factor of degree 60; K = 2: 3 tau - 1, 3 tau + 1, 5 tau^2 - 3; common to all eight: none |

Logs: `runs/uelim_g_m16_K2.txt`, `runs/uelim_lines_K2.txt` (factor lists per elimination: the JSON files in
`scratch/`, sha256 in `runs/SHA256.txt`).
(b) Each common factor f (all irreducible, degree 1 or 2) is decided by Lemma 4 with the same K (`rootcheck.py`,
`runs/rootcheck_lines.txt`, 14 factors including the three K = 2 factors on h0 = 0, which (a) does not need): in
every case A_K(tau mod f) has the generic rank (95, 96, 108, 95, 91) and every e_(0, um) lies in its row space.
So the hypothesis of Prop. 1 holds at every tau0 != 0 and every a2_0 on all five lines. QED

Remarks. (1) Sizes: K = 2 (K = 1 on h0 = 0) suffices at a random tau0 mod 65521 (`mac_test.py`); A_2 is 147-165
rows by 261-324 columns of rank 95-108; one elimination takes 1-3 s (seeds 101, 102: 30-60 s). (2) Why the
two-parameter route was hard: with a2 a parameter, the bivariate contents of different eliminations meet in many
points (degree 3322 in tau with M75's pivot rule, `PRIOR_ART.md` item 1), all of them artefacts at which Prop. 1
holds. Linearising a2 too turns every content into a polynomial in tau alone, and two irreducible univariate
factors either coincide or have no common root (Lemma 3): the exceptional set is read off by comparing factors.
(3) All common factors are even in tau except on h0 = 0 (3 tau -+ 1). On g = 2h, 18 tau^2 + 1 is the factor X41
recorded on s2v in row T[2,1,0] (`guard_reductions.md`).

## 3. Cross-checks (internal)

- mod p, a different method (`minors_p.py g_m16 2 3`): the gcd of the determinants of three random 95 x 95 minors of
  A_2 (as polynomials in tau mod 65521) is a power of tau: no rank drop of A_2 off tau = 0 mod p, consistent with
  19 tau^2 + 3 being an artefact.
- Second engine (Singular), independent of the pivoting: `sing_quot.py <line> <K> 300 <p>` computes
  quotient(Mac_K, gen(target)), the ideal of all c(tau) with c e_(0,u) in Mac_K, and factors its generator.
  Mod 65521 and mod 65519 (`runs/sing_quot_modp.txt`, 0.2-0.5 s each): on all five lines at K = 2 the generator is a
  pure power of tau (t^8 .. t^10; t^5 on h0 = 0) for every target, so mod p there is no exceptional tau != 0 at all
  (the common factors of Sec. 2 (a) are artefacts of the pivot orders). On h0 = 0 at K = 1 the generator has degree
  66 with non-tau factors, matching the degree-60 common factor of the K = 1 eliminations. CLAIM-level (two
  primes); over Q the same Singular computation stopped at its 600 s cap (1 GB; unfinished, `sing_quot.py g_m16 2
  600`), so the exact statement rests on Sec. 2.

## 4. Footing: X41's line reductions replayed from qexp's J (exact)

`replay.py` (own loader and elimination; only the pivot sequence, normal and row label, is read from X41's files):
qexp's raw J on the line, all 22 normal columns (s0 kept), polynomials in (tau, a2..a8) over Q. At each of the
17-18 steps the recorded pivot row has a single monomial c tau^k in the pivot column (asserted: a unit on the
punctured line), and every other row R becomes c tau^k R - d P. Result (`runs/replay.txt`, 2 s per line): on all
five lines every pivot is a unit, every pivot row and the set of residual rows equal X41's after canonical
normalisation (49, 51, 55, 51, 46 rows). With the equivalence argument of `guard_reductions.md` (unit multipliers,
pivot rows kept; reverse reconstruction) this gives (0) of Sec. 0 from qexp's J alone; on h0 = 0 ni8 occurs in no
residual row, and the tail identity is re-checked on every row and monomial by `m76lib.load_raw`.

A third derivation, unfinished and not used: K77 directly on the raw J (`uelim2.py raw:<line>`, all 21 normals as
unknowns, two stages: the normals with e_(0,j) in Mac_K first (15 of 21 at K = 5 on c = -16, -8, 8; 13 of 20 at
K = 4 on h0 = 0), then the remaining 6-7 at K = 1 with the first-stage columns deleted, since Y_(mu, j) = mu(a) v_j
= 0). Stage 2 ends in e_u for every target with NO factor common to all seeds on c = -16, -8, 8 and h0 = 0. Stage 1
ends in e_u for every target and seed, but leaves common factors: quadratics and quartics in tau and, for some
targets on c = -16, -8, 8, one factor of degree 130 present in every pivot order at K = 5 and in 22 of 30 runs at
K = 6 (h0 = 0: a quadratic, a quartic, and for s3v a degree-60 factor). Singular mod p shows the intrinsic quotient
generator at K = 5 has degree 138-139 and at K = 6 is t^8-t^9, so these are artefacts of the bookkeeping; deciding
them was not pursued once the replay was exact. Logs: `scratch/raw_*.log` (regenerable, `raw_all.sh`).

## 5. The chart (I49): off a finite set of points (exact)

Setting: M75's Sec. 0 (X41's chart D != 0, reduction ACCEPTED; scaled N(r, z, A2), 51 x 29, units r, r+8, r+16,
r-2, r-8 and z). Now (r, z) are the parameters and only A2 is linearised (K = 2: 153 Macaulay rows, the same K as
on every line; `chart_mac_test.py`/`mac_test.py`). Lemma 1 holds verbatim with Q[r, z] for Q[tau].

**Lemma 2' (per-row factor sets).** In a fraction-free elimination over Z[r, z] give every row rho a set S(rho) of
irreducible polynomials: S = {} for the Macaulay rows; S(a rho - b pi) = S(rho) u S(pi); dividing a row by g adds
the non-unit irreducible factors of g. Then c rho is in Mac_K for a product c of elements of S(rho), a chart unit
and a nonzero rational. Proof: if c1 rho and c2 pi are in Mac_K, so is c1 c2 (a rho - b pi); if c rho is in Mac_K
and rho = g rho', then (c g) rho' is. QED

**Theorem B.** Let C_s (s = 0, .., 7) be the factor sets of the final rows of the eliminations
`chart2_elim.py 2 0`, `chart2_elim.py 2 1,2,3`, `chart2_elim.py 2 4,5,6,7` (for each U_m; every final row is a nonzero constant times
e_(0, U_m), asserted). Let F be the set of chart points (r0, z0) at which, for some m, an element of every C_s
vanishes, minus the three curves below. Then F is finite (already with s = 0..3), and for every (h0, g0) in the chart with
(g0/h0, 1/h0^2) not in F and every background a, J11(h0, g0, a) restricted to v_s0 = 0 is injective.
Proof. (a) Off the zero sets of the C_s: Lemmas 2', 1 and Prop. 1. (b) The irreducible factors common to all four
sets, for each of U1, U2, U3 (`combine2.py`, `runs/chart2_common.txt` for seeds 0-3, `runs/chart2_common_s0-7.txt`
for seeds 0-7; the same three already for seeds 0-3): r - 3, 7r + z - 24, 18r^2 - 30r - z + 16.
On each of these curves the hypothesis of Prop. 1 holds at every chart point and every A2, by the line method of
Secs. 1-2 with one parameter (`runs/uelim_chartcands.txt`, `runs/uelim_cylinders.txt`, root checks
`runs/rootcheck_chartcands.txt`, `runs/rootcheck_cylinders.txt`): on r = 3 (parameter z; `m76lib.load_chart_line`)
the common factors z - 88 and 7z - 177 pass; on z = 24 - 7r (parameter r; `load_chart_curve`) the non-unit common
factors r - 1, r - 4, r - 5, r + 4, 5r - 4, 22r - 75, 16r^2 - 39r + 12, 18r^2 - 23r - 8, 20r^3 + 267r^2 - 488r - 192
pass; on z = 18r^2 - 30r + 16 the factors r + 4, 25r - 28, r - 1, r - 4, 5r - 4, 90r^4 - 1691r^3 + 3144r^2 -
1216r - 768 pass (units such as r + 8, r - 2, 7r - 24 (z = 0) and 9r^2 - 15r + 8 (z = 0) are not chart points).
(c) Off the three curves a common zero of the multipliers is a common zero of the c_s' (the multipliers with
the common factors removed); these have no common factor in Q[r, z] (a common irreducible factor would be common to
all C_s), so their common zero set in C^2 is finite. QED

Remarks. (1) Theorem B sharpens fact f835a25f (injective off a curve d = 0 of the chart) to "off a finite set of
points"; F is explicit as a common zero set but not located: its r-coordinates are roots of resultants of factor
pairs of degree up to 90 (four eliminations, 32-60 factors each), not computed. (2) M75's two common cylinders: the
line r = -4 is decided as well (common factor z - 424 passes) and is no longer common once four seeds are used.
(3) With r the only parameter (Macaulay rows z^j A2^k row_i, KZ = 6, KA = 3: 1428 rows) every exceptional set
would be a finite set of r-lines, but one exact elimination did not finish phase 1 in 15 CPU-min / 2.15 GB and
the Singular quotient mod 65521 gave no answer in 900 s (unfinished runs).
(4) The size of F (mod 65521, CLAIM-level; `fmeasure.py U1`, `runs/fmeasure_U1_s0-3.txt`): the candidate
r-polynomial (union over the factors phi of seed 0 of gcd over seeds 1-3 of prod Res_z(phi, psi)) has degree 5234;
it has 133 F_p-rational roots, over which 237 F_p-points of F (all four multipliers vanish) were found; Prop. 1's
hypothesis (A2-Macaulay K = 2, mod-p ranks) holds at all 237 (rank 96, twice 95). With all eight orders
(`runs/fmeasure_U1_s0-7.txt`) the candidate r-polynomial has degree 46 (13 F_p-rational roots) and 30 F_p-points
of F remain, 17 on r = 1 and 3 on r = -4 (both lines decided exactly, (5)); Prop. 1 holds at all 30. So F shrinks
quickly with more orders and, where visible, consists of artefacts; locating it exactly through resultants was not
attempted (factor degrees up to (deg_r, deg_z) = (93, 50)).
(5) Further chart lines decided exactly by the line method (z the parameter, K = 2, seeds 0-3; `runs/uelim_chartlines.txt`,
`runs/rootcheck_chartlines.txt`): r = 1, 4, 5, 40 (r-coordinates of F_p-points of F) and r = -6 (M75's e50 test
line); 16 candidate points, all rational, all pass (rank 96, twice 95). Likewise r = 4/5 and r = 20/3 (F_p-rational
r-coordinates of F with eight orders, reconstructed as small rationals; `runs/uelim_chartlines2.txt`,
`runs/rootcheck_chartlines2.txt`; candidates z = 88/25, resp. 616 and 1861/15, all pass). These lines and r = 3,
r = -4 contain no point of F.
(6) Second engine on chart slices (CLAIM, mod 65521, `runs/sing_quot_chartlines.txt`): on r = 5/7, -11/3, 13, 1/9,
-29/5 the Singular quotient(Mac_2, gen(U_m)) over F_p[z] is the unit ideal for every m.
