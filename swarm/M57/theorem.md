Last updated 2026-11-19 15:29 by M57 (Claude Opus 5.5)

# M57: (AX)(ii-a), second target, exact over Q on the whole (h0, g0)-plane (stage 10)

Model and notation as in X37 `second_chart_proof.md` and M53 `theorem.md` (M31's Cartesian normalisation, k0 = 1,
s0 = 0, invariant vacuum jets of nominal stage <= 10; r_j + i y_j = nr_j + i ni_j the coefficients of m;
b_j = s_j + (j+1) y_{j+1}/2). (AX) assumes g0 != 0 (M27 Sec. 3; W = 2 g0).

## Statements

**Theorem 1 (generic, with an explicit curve).** Let D'_1 in Z[h0, g0] be the polynomial of Sec. 1 (total degree 161,
irreducible over Q). For every complex (h0, g0) with h0 g0 (16 h0 + g0) D'_1(h0, g0) != 0, every invariant vacuum
stage-10 jet with nr2 = 0 has ni2 = 0.

**Theorem 2 (all parameters).** For every complex (h0, g0) with g0 != 0, every invariant vacuum stage-10 jet
(k0 = 1, s0 = 0) with nr2 = 0 has ni2 = 0. That is: the second target of (AX)(ii-a) holds at stage 10 for all
parameters, over C (hence over every field of characteristic 0).

Status: exact (three certificates over Q[h0, g0] checked as polynomial identities by two independently written programs,
faults injected; Lemma C below: exact local bounds plus one exact modular computation); unrefereed.
Before: CLAIM mod 65521 and 32009 for all (h0, g0) (X37 verdict 1); exact over Q on h0 = 0 (X37, ACCEPTED) and on the
line g0 = 6 (M53 Theorem 1, ACCEPTED).

## 1. The system and the certificates

**Chart B (X37, ACCEPTED reduction; M53 Theorem 1 proof, steps 1-3).** Let J be such a jet with y2 = ni2 != 0.
- If 16 h0 + g0 = 0: the raw stage-5 row D[0,0,1] reads (16 h0 + g0) b1 + g0 y2 = 0 on r2 = 0, so g0 y2 = 0: impossible.
- If h0 = 0: X37's exact certificate on h0 = 0 for all g0 != 0 (ACCEPTED, `swarm/X37/REVIEW.md` verdict 2).
- Otherwise h0 g0 (16 h0 + g0) != 0 and B = b1 != 0 (stage-5 row). X37's chart B maps J to a common zero
  x = (a6v, s1v, s2v, s5v, nr3, tt) of the 21 integer polynomials F_1..F_21 (rows of `swarm/M53/runs/planeB_Q.json`,
  sha256 9630d264bbd6e767430628ea29f43776ce6458a14bdd72a2670939ff04ce8e59) and of F_22 = G tt - 1,
  G = h0 g0 (16 h0 + g0) s1v (tt = 1/G), at the parameters (h0, g0). (`control/build_plane.py 10` rebuilds the plane file from
  X37's generator with rows and guard identical to M53's file: a serialisation check, not a second construction.)

**Certificates.** For three column orders k (the fixed-support linear system of `runs/gen.supp.json`: cofactor supports
from one Singular lift mod 2147483629 at a point of the line (3, -7) + t(2, 5), 295 unknowns; pivot columns
`runs/gen.<order>.struct.json`, square 210 x 210) the canonical solution gives polynomials D_k in Z[h0, g0] and
N^(k)_(i,m) in Z[h0, g0] with

        D_k(h0, g0) = sum_(i, m) N^(k)_(i,m)(h0, g0) x^m F_i(h0, g0, x)        in Z[h0, g0, a6v, s1v, s2v, s5v, nr3, tt].

Write D_k = h0^(a_k) g0^(b_k) D'_k with D'_k not divisible by h0 or g0.

| k | order | D_k = h^a g^b D'_k: D'_k total degree, deg_g, terms | numerators: unknowns, terms | coefficient bits | primes | content sha256 |
|---|---|---|---|---|---|---|
| 1 | degasc | h^4 g^9; 161, 122, 5473 | 55, 273,613 | <= 538 | 64 | 743b39f2c1629d6931a8f0db20fea4cf58ef18427c81b7ffda36e9b354b35f6f |
| 2 | nat | h^4 g^10; 223, 167, 10102 | 69, 647,576 | <= 745 | 80 | b8ce0ccb2ecfc27b7c88054790a9416edd112e507d4daae94bafc5435d2c8f44 |
| 3 | degasc_rev | h^4 g^8; 217, 163, 9581 | 102, 916,374 | <= 732 | 90 | faf8d6c69d24aeb29ab55c079b763c4479eb71c87476829513dd6a5d19df8c0b |

(Integral primitive form; "content sha256" = sha256 of the JSON dump of [D, N] (`recon_biv.content_hash`); file hashes
in `runs/manifest.json`. The files, 37-162 MB, are not in git; `rerun.sh` regenerates them. The certificates degasc and nat do not use the guard row
(every N_(22, m) = 0: D_1, D_2 lie in the ideal of F_1..F_21 alone); degasc_rev does.)

Checks: each identity is checked exactly by `verify_flint.py` (python-flint, collected by x-monomial in Z[h0, g0]: every
x-monomial that occurs, 58 / 72 / 115 of them) and by `verify_sing.py` (independently written: own parsing of both
JSON files, Singular in characteristic 0 in the full ring, S = D - sum C_i F_i == 0, term counts compared); faults
(+1 on single numerator / D coefficients, a deleted term) fail in both.

Consequence. Evaluation at a point is a ring homomorphism, so at every complex (h0, g0) and every common zero x of
F_1..F_22 there: D_k(h0, g0) = 0 for k = 1, 2, 3.

## 2. Proof of Theorem 1

Let h0 g0 (16 h0 + g0) D'_1(h0, g0) != 0 and suppose a jet with nr2 = 0, ni2 != 0 exists. By Sec. 1 (third case) it
gives a common zero of F_1..F_22 at (h0, g0), so D_1(h0, g0) = h0^4 g0^9 D'_1(h0, g0) = 0: contradiction.
D'_1 is irreducible over Q: modulo 2147483647, 2147483629 and 1000003 it has total degree 161 and is irreducible
(`factor_modp.py`); a factorisation over Z would reduce to one with the same degrees. QED

## 3. Lemma C and proof of Theorem 2

**Lemma C.** A = D'_1, B = D'_2, C = D'_3 have no common zero (h0, g0) in C^2 with g0 != 0.

**Proof of Theorem 2 from Lemma C.** By Sec. 1 only the case h0 g0 (16 h0 + g0) != 0 is left, and there a counterexample
gives D_1 = D_2 = D_3 = 0 at (h0, g0), hence (h0 g0 != 0) A = B = C = 0 with g0 != 0, which Lemma C excludes. QED

### 3.1 Tools (classical; k a field, i_P = local intersection multiplicity dim_k O_P / (F, G))

(F1) Let F, G in k[g][h], F with h-leading coefficient a non-zero constant, n = deg_h F >= 1, Res_h(F, G) != 0. Then
for every c in k-bar: ord_(g = c) Res_h(F, G) = sum_(x in k-bar) i_(x, c)(F, G).
Proof: base change to k-bar, translate c to 0, R = k-bar[g]_(g) (a DVR). M = R[h]/(F) is free of rank n (division by F).
Res_h(F, G) = lc(F)^(deg G) det(mult. by G on M); the map is injective, so ord_g det = length_R M/GM (Smith form).
M/GM = R[h]/(F, G) is finite-dimensional over k-bar, hence the product of its localisations at its maximal ideals
(h - x, g), F(x, 0) = G(x, 0) = 0, which are the local rings O_(x,0)/(F, G). Lengths add up.

(F2) Let F, G in k[h, g] of total degrees d_F, d_G, with deg_h F = d_F and deg_h G = d_G (the coefficients of h^(d_F),
h^(d_G) non-zero constants: [1:0:0] lies on neither projective curve) and Res_h(F, G) != 0. Then
deg_g Res_h(F, G) = d_F d_G - sum_(P at infinity) i_P(F, G).
Proof: R(g, z) = Res_h(F^hom, G^hom) (h-degrees d_F, d_G) is a form of degree d_F d_G in (g, z); R(g, 1) = Res_h(F, G).
Writing R = sum_j r_j g^(N-j) z^j: deg R(g, 1) = N - min{j : r_j != 0} = N - ord_(z=0) R(1, z), and R(1, z) is the
resultant in the affine chart g = 1, where (F1) (h-leading coefficients constant) gives ord_(z=0) R(1, z) = sum of
i_P over the points [h : 1 : 0], i.e. over all points at infinity ([1:0:0] is on neither curve).

(M) i_P(F, G) >= m_P(F) m_P(G) (Fulton, Algebraic Curves, Sec. 3.3 (5)).

(W) Weighted orders. Let F, G in k[[u, w]], weights (2, 1), ord_(2,1)(F) = min over the support of 2a + b. Then
i_0(F, G) >= ord_(2,1)(F) ord_(2,1)(G) / 2. Proof: k[[x, y]] is free of rank 2 over k[[u, w]] (u = x^2, w = y; basis
1, x), so dim k[[x, y]]/(F(x^2, y), G(x^2, y)) = 2 i_0(F, G); the left side is >= ord F(x^2, y) ord G(x^2, y) by (M),
and ord F(x^2, y) = ord_(2,1) F.

(N) Newton polygons (k = C). Let F, G in C[[h, g]] have no common factor and convenient Newton polygons N_F, N_G (they
meet both axes). Then
        i_0(F, G) = MV(N_F, N_G) + sum_(k, tau) i_(0, tau)(F~_k, G~_k)  >=  MV(N_F, N_G) + (any sub-sum),
MV(N_F, N_G) = V(N_F + N_G) - V(N_F) - V(N_G) (mixed covolume; V = area of the part of the quadrant below the
polygon, + = Minkowski sum); the sum runs over the common edge directions of weight (1, k) (h weight 1, g weight k; branches
g ~ tau h^k) and the common non-zero roots tau of the two face polynomials (sum of c_ab tau^b over the edge);
F~_k(h, s) = F(h, h^k s) / h^(w_k(F)), w_k = (1, k)-weighted order (strict transform in the chart g = h^k s).
Proof: i_0(F, G) = sum over the branches gamma of F of ord_t G(gamma(t)) (classical; e.g. Casas-Alvero, Singularities
of Plane Curves, or Wall, Singular Points of Plane Curves, Ch. 4). For a branch with ord_t h = n, ord_t g = m:
ord_t G(gamma) >= l_G(n, m) := min_(supp G) (n a + m b), and sum over branches of l_G(n, m) = MV(N_F, N_G) (N_F is the
Minkowski sum of the segments [(m, 0), (0, n)] of the branches; MV is additive, MV([(m,0),(0,n)], N_G) = l_G(n, m)).
For the branches with m = k n and g / h^k -> tau, G(gamma) = h^(w_k(G)) G~_k(gamma~) with the lift gamma~ = (h, g / h^k),
and l_G(n, k n) = n w_k(G); the lifts are exactly the branches of F~_k at (0, tau), so the excess of these branches is
sum ord_t G~_k(gamma~) = i_(0, tau)(F~_k, G~_k). All other excesses are >= 0.

Reduction mod p commutes with Res_h when the h-leading coefficients are constants not divisible by p (Sylvester matrix).

### 3.2 The exact data (from the integer coefficients; `exact_geom.py`, `origin_exact.py`)

(i) deg_h A = 161, deg_h B = 223 = the total degrees; the coefficients of h^161 in A and h^223 in B are non-zero integers.
(ii) Origin. Newton polygons (vertices, (h-exponent, g-exponent)): A: (0,37) (27,10) (31,8) (52,1) (57,0);
B: (0,57) (39,18) (47,14) (80,3) (90,1) (97,0); MV = 2407. The face polynomials have no common root on the directions
k = 1, 2, 5; on k = 3 (edges (31,8)-(52,1) and (47,14)-(80,3)) their gcd over Q is tau - 64/3. At (h, s) = (0, 64/3)
the strict transforms A~_3, B~_3 have local Newton polygons (0,1)-(2,0) each (local MV 2). By (N) twice:
i_O(A, B) >= 2407 + 2 = 2409.
(iii) The four points (eta, 0), q4(eta) = 0, q4 = 32 h^4 - 16 h^2 - 3 (irreducible over Q): q4^2 divides A(h, 0) and
B(h, 0), and q4 divides the coefficient of g^1 of A and of B; so A and B have multiplicity >= 2 there and by (M)
i_(eta, 0)(A, B) >= 4. (gcd over Q of A(h, 0), B(h, 0) = h^57 q4^2.)
(iv) Infinity. In the chart g = 1 at [0:1:0] (u = h/g, w = 1/g) the term h^a g^b of A becomes u^a w^(161 - a - b);
min over the support of A of 2a + (161 - a - b) = 78, for B (223) = 112. By (W): i_[0:1:0](A, B) >= 78 * 112 / 2 = 4368.
So, over C: sum_(P in A cap B, g(P) = 0) i_P >= 2409 + 4 * 4 = 2425 =: L_0, and
sum_(P in A cap B at infinity) i_P >= 4368 =: L_inf.

### 3.3 The modular data (`closure_check.py`, prime p = 2147483647; deterministic)

A, B, C reduced mod p (no h-leading coefficient divisible by p); S-bar = Res_h(A-bar, B-bar),
T-bar = Res_h(A-bar, C-bar), each by evaluation at d_A d_B + 1 points, interpolation and 20 check points:
deg S-bar = 31535 = 161 * 223 - 4368, ord_g S-bar = 2425, and gcd(S-bar, T-bar) = g^2389 (a power of g). The same
three numbers at p = 2147483587 and p = 536870909 (one prime suffices for the proof).

### 3.4 Proof of Lemma C

Let S = Res_h(A, B) in Z[g]; S mod p = S-bar (h-leading coefficients constant, prime to p), so S != 0.
(1) By (F1) and 3.2: ord_g S = sum over the points of A cap B on g = 0 of i_P >= 2425. The coefficient of g^2425 in S
is non-zero mod p (3.3), so ord_g S = 2425 and p does not divide that coefficient.
(2) By (F2) and 3.2: deg S = 161 * 223 - (intersection at infinity) <= 35903 - 4368 = 31535 = deg S-bar <= deg S; so
deg S = 31535 and p does not divide the leading coefficient of S.
(3) Suppose A = B = C = 0 at (h0, g0) with g0 != 0. Resultants lie in the ideals, so S(g0) = 0 and T(g0) = 0 with
T = Res_h(A, C) (T mod p = T-bar). Let m in Z[g] be the primitive minimal polynomial of g0; m(0) != 0. Write
S = g^2425 S*, S*(0) prime to p by (1). m divides S* and T in Z[g] (Gauss); its leading coefficient divides that of S,
prime to p, so m-bar has degree deg m >= 1. m-bar divides S*-bar and T-bar, hence divides gcd(S-bar, T-bar) = g^2389;
it also divides S*-bar, which is prime to g (S*(0) prime to p). So m-bar is a constant. Contradiction. QED

## 4. Evidence, controls and reproduction

- **Identities.** `verify_flint.py` (python-flint fmpz_mpoly in Z[h0, g0], every x-monomial of sum N x^m F_i compared
  with D at x^0 and with 0 elsewhere; asserts D != 0) and `verify_sing.py` (written separately: own parsing of both
  JSON files, all arithmetic in Singular over Q in the full ring, S = D - sum C_i F_i, term counts compared): all
  three IDENTITY VERIFIED by both (flint 6 / 14 / 8 s; Singular 10 / 18 / 14 s, peak 0.2 / 0.5 / 0.7 GB; scripts of
  40 / 125 / 171 MB). Faults, all FAILED as they must: flint +1 on numerator coefficients 12345, 273000 (degasc),
  600000 (nat), 900000 (degasc_rev), on D coefficients 100, 9000, 50, one deleted numerator term (degasc); Singular +1
  on integer coefficients 2000 and 250000 (degasc), 640000 (nat), 900000 (degasc_rev) (`runs/verify_*.txt`).
- **Reconstruction stability.** The same content hash from 40 and from 64 primes (degasc), from 55 and from 80 primes
  (nat), from 60 and from 90 primes (degasc_rev). Every prime gave the same shapes, supports and degrees; the spare interpolation lines
  (10-14 above the h0-degree) vanished at every prime.
- **Exact local data** (Sec. 3.2): `exact_geom.py`, `origin_exact.py` on the exact certificates
  (`runs/exact_geom.txt`, `runs/origin_exact.txt`), and a second, independently written checker `lemma_c_check2.py`
  (plain integers and Fractions: support above the claimed Newton edges, branch-sum bound 2407, face polynomials zero
  at 64/3, strict-transform coefficients, q4 multiplicities, weighted orders): ALL CONFIRMED
  (`runs/lemma_c_check2.txt`). Irreducibility data `runs/factor_modp.txt`.
- **Modular part** (Sec. 3.3): `closure_check.py` from the exact certificates at 2147483647, 2147483587 and
  536870909: the same numbers at all three (`runs/closure_check.txt`). Independent spot check (K40): Singular's own
  `resultant` of A'(h, c), B'(h, c) and of A'(h, c), C'(h, c) at three random c mod 536870909 equals the interpolated
  S12(c), S13(c) (`control/res_xcheck.py`, `runs/res_xcheck.txt`; Singular's resultant needs p < 2^29).
  Consistency of the local bounds: `origin_exact.py` gives exact lower bounds 2409, 2373, 3717 at the origin for the
  pairs (1,2), (1,3), (2,3), and the mod-p resultants give exactly ord_g - 16 = 2409, 2373, 3717 (orders 2425, 2389,
  3733 of Res_h at 2147483587 and 2147483647); the deficits 4368, 4212, 6048 equal the weighted bounds 78*112/2,
  78*108/2, 112*108/2. So every exact lower bound is attained mod p, for all three pairs.
- **K57 (second engine).** `control/k57_point.py`: at (h0, g0) = (5, -23) mod 2147483629 and (-7, 11) mod 2147483587,
  M50's independently written exporter e50 and M31's export (the input of X37's chart B) give the same ideal on
  nr2 = 0 at stage <= 9 and <= 10 (Singular, text written outside qslib); e50 alone gives ni2 = 0 there; a planted
  monomial in one e50 stage-10 row is detected (`control/k57_point_*.txt`).
- **K64 (positive control).** The same pipeline on the STAGE-9 chart-B plane (`control/build_plane.py 9`: 10 rows in
  (h0, g0, a5v, s1v, s2v, s4v, nr3) from X37's generator; support 716 unknowns from one Singular lift; order degasc,
  square 492) gives D9(h0, g0) mod 2147483587 of bidegree (466, 349), 41,598 terms (`biv_cert.py --plane ... --Donly`,
  675 s, spare lines zero). On g0 = 6 the stage-9 chart B is non-empty exactly over the 336 roots of its eliminant
  E(h0) (`control/elim_line.py`, Singular, same prime, squarefree, degree 336 = M40's 336 points). Result: E divides
  D9(h0, 6), while gcd(E, D(h0, 6)) = 1 for all three stage-10 denominators (`control/k64_check.txt`). So the pipeline
  sees a genuine exceptional curve when there is one.
- **Reproduction.** `bash swarm/M57/rerun.sh` regenerates the certificates, all checks and Lemma C's numbers (about
  1.5 h on 4 cores); the content hashes are in `runs/manifest.json`.

## 5. Trust base and scope

- Trust base: M31's export `qexp` and X37's chart-B construction (as for X37's ACCEPTED h0 = 0 certificate and M53's
  ACCEPTED Theorem 1); python-flint; Singular; the classical facts (F1), (F2), (M), (W), (N) of 3.1.
- Not needed: the pivot structures, the series / Pade / CRT pipeline (`biv_cert.py`, `recon_biv.py`): they only propose
  candidates; the identities and the local data are checked exactly.
- Scope: the second target of (ii-a) (chart nr2 = 0), stage 10, s0 = 0, k0 = 1, all (h0, g0) with g0 != 0. The first
  target (no jet with nr2 != 0) is not touched.
