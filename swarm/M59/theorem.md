Last updated 2026-11-19 19:34 by M59 (Claude Opus 5.5)

# M59: (AX0_2)(i) at stage 10, exact over Q for all complex (h, s) with h s != 0

Setting: M34 `theorem.md` Sec. 5 ("The pointwise statements (AX0_M)"), M = 2: X29's (chi, u) jet model
(`swarm/X29/inv_model.py`) driven as in M34 `ax0_par.py`, at an axis-type point with second jet
(a, h, k, r, t) = (0, h, 1, h, 2s - h), [x^1] gamma = g_1 = 0 imposed and g_2 = [x^2] gamma != 0, stage <= 10.
(AX0_2)(i) says: every such jet has s = 0.

## Statements

**Theorem 1 (off an explicit curve).** Let A_223 in Z[h, s] be the irreducible factor of degree 223 of the stripped
denominator of the certificate of column order degasc_rev (Sec. 2), and
A = A_223 (556h^4 - 19521h^3 s - 12516h^2 s^2 - 7320h^2 - 4050hs + 1080s^2) (14h^3 + 135h^2 s + 84hs^2 + 48h + 36s)
(1049h^3 + 3108h^2 s + 1290h + 360s) (total degree 233). For every complex (h, s) with h s C7(h, s) A(h, s) != 0,
where C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s), there is no stage-10 jet as above.

**Theorem 2 ((AX0_2)(i) at stage 10).** For every complex (h, s) with h s != 0 there is no stage-10 jet as above.
Equivalently: for every complex h != 0, every such jet has s = 0.

With M53 Theorem 2 ((AX0_2)(ii) at stage 10 for every complex h != 0, refereed) the finite hypothesis (AX0_2) of
Theorem A0^(2) (M34 Sec. 5; h(x0) != 0 is a hypothesis there) is exact over Q at stage 10, for complex parameters.

Status: exact (every identity over Q checked by two independently written programs, faults injected; Lemma C: exact
local intersection bounds from two independent checkers, attained by one modular resultant computation at three
primes); unrefereed.  Before: CLAIM, `[1]` mod 65521 and 32003 for (h, s) symbolic (cluster jobs AX0M2i,
29430040 / 29436046, M34).

## 1. The system

**Reduction (exact, over Q[h, s]).** `ax0_q59.py` is M53's `ax0/ax0_q.py` (the export path of the refereed M53
Theorem 2) with only the output path changed, run with `--stage 10 --M 2 --h sym --s sym --elim 1 --prime 0`. It runs
M34's exporter path over Q: the stage <= 10 conditions after X29's constant-pivot elimination, g_1 = 0 appended, then
M34's `parelim.lin_eliminate` with pivots that are non-zero polynomials in (h, s) (each substitution x = -r/c,
numerators kept, contents in (h, s) divided out). Every pivot and every removed content factors into powers of h and
s times non-zero constants (printed guard list: `h`, `s`). Hence for h s != 0 every jet gives a common zero
x = (k3v1, k3v3, k4v2, k4v4, k5v1, k6v2) of the 45 reduced equations F_0..F_44 (rational coefficients, denominators
dividing 35) with g_M(x) != 0 (g_M the reduced numerator of g_2); with T2 = 1/g_M it is a common zero of F_0..F_45,
F_45 = T2 g_M - 1. Export `work/m2iq_L10.json`, sha256 63f35dc7202ed0df13837d4fdf48a924d07c3d35d2a8330355c2e0b01194387d
(31,681 terms; committed as `runs/m2iq_L10.json.xz`).

**K57 (the export against M34's own code; a second engine on slices).**
- M34's ORIGINAL `ax0_par.py`, run verbatim with the AX0M2i command of M34 `cluster/README.md`
  (`control/run_m34_original.py` sets the working directory to a scratch tree of symlinks, so that the original's
  relative output path lands in `work/`), at 65521 and at 32003: the exact export reduced mod p equals its output in
  all 45 equations (as sets, up to scalars), in g_M and in the guard rows (s, h, h s) (`export_check.py`,
  `runs/export_check_original.txt`; the copy `ax0_par59.py` gives byte-identical files).
- Second engine: M35's adapted variables (M34's original `ax0_adapted.py --L 10 --M 2`, base system at a point),
  Singular std on its text (`control/slice_sing.py`): the unit ideal at (h, s) = (3, 2) and (-5, 7) mod 65521; not the
  unit ideal at (3, 0) (dim 5: the symmetric jets of part (ii)) (`runs/k57_slices.txt`).

## 2. The bivariate certificates

Fixed-support linear system (K65/K67): cofactor supports from one Singular lift mod 2147483629 at t0 = 288545019 on
the line (h, s) = (3, -7) + t(2, 5) (`runs/gen.supp.json`, 620 unknowns); pivot columns from one RREF in the column
orders degasc_rev, degasc_r1, degasc_r3 (`runs/gen.<order>.struct.json`, square 422 x 422). The canonical solution
(bivariate engine `biv59.py` = M57's engine with this system; reconstruction `recon59.py`) gives for k = 1, 2, 3
polynomials D_k and N^(k)_U in Z[h, s] (U = (i, m): row i, x-monomial m) with

        D_k(h, s) = sum_U N^(k)_U(h, s) x^m F_i(h, s, x)        in Q[h, s, k3v1, k3v3, k4v2, k4v4, k5v1, k6v2, T2].

| k | order | D_k = c h^a s^b (3h-4s)^e1 (4h+3s)^e2 (quintic)^e3 D''_k | D''_k | numerators: unknowns, terms | max bits | primes | content sha256 |
|---|---|---|---|---|---|---|---|
| 1 | degasc_rev | c (413 bits) h^8 s^4, e = (1, 1, 1) | = c A, 233 = deg_h, constant h-leading coefficient | 157, 1,561,254 | 1013 | 60 | 79385bdc94f0b3432cb2ea08838d7ba2aef41aec7a30c3dbcb52a5905d9ffea9 |
| 2 | degasc_r1 | c (418 bits) h^8 s^5, e = (2, 2, 1) | 225 = deg_h, constant h-leading coefficient | 165, 1,569,349 | 1004 | 47 | 74640accfcad32d3b998a71d84d49688b2f7a4003d59637f4a0962aa505376b3 |
| 3 | degasc_r3 | c (417 bits) h^10 s^4, e = (3, 2, 1) | 252; deg_h 250, h-leading coefficient of s-degree 2 | 179, 2,128,056 | 1058 | 52 | 98f9ee9ea96d2b58561f6a7134d9c7101faaf50b79c1142927619ad0314d4ff9 |

(Integral primitive form; content sha256 = sha256 of the certificate's lines from "D ..." to "END"; the files
(0.4-0.5 GB) are not in git: `rerun.sh` regenerates them; the D blocks are committed as `runs/D_<order>.txt.xz`;
`runs/manifest.json`.) The C7 factors divide each D_k exactly in Z[h, s] (`lemmac59.py`).

**Checks.** `verify59_flint.py` (python-flint fmpz_mpoly in Z[h, s]; the identity times Lam = 35 with the integral
rows 35 F_i; every x-monomial separately: 35 D_k at x^0, 0 elsewhere; 254 x-monomials and 5595 products for k = 1) and
`verify59_sing.py` (written separately: own parsing of the export and of the certificate, rows made integral by their
own denominators, all arithmetic in Singular over Q, one y-monomial at a time, Singular's own term counts of D and of
the numerators compared): IDENTITY VERIFIED for k = 1, 2, 3 (flint 100 / 57 / 46 s; Singular 143 / 143 / 114 s, peak 0.31 / 0.31 / 0.42 GB). Faults: flint +1 on a numerator coefficient,
+1 on a D coefficient, a deleted term, an h-exponent shift, a changed row index; Singular +1 on a numerator
coefficient: all FAILED, as they must (`runs/verify_*.txt`).

Consequence: evaluation is a ring homomorphism, so at every complex (h0, s0) and every common zero (x0, 1/g_M(x0)) of
F_0..F_45 there, D_k(h0, s0) = 0 for k = 1, 2, 3.

## 3. The curve C7

Every degree-ascending column order shares C7 (prior art; here e = (1,1,1), (2,2,1), (3,2,1)). On each component a
one-parameter statement over Q(t) (M53's line tool `cert_line.py`, refereed as a tool; line systems by `mkline59.py`;
two column orders; flint `cert_line.py verify --control` and M53's independent Singular verifier `verify2_sing.py`;
gcd over Q by `cert_line.py gcd`; `runs/c7_gcd.txt`):

| component | parametrisation (all of it) | orders: deg D (coefficient slots) | primes | gcd over Q |
|---|---|---|---|---|
| 3h = 4s | h = 4t, s = 3t | degasc_rev 214 (39,990), rev 389 (138,149) | 120, 200 | t^11 |
| 4h + 3s = 0 | h = 3t, s = -4t | degasc_rev 188 (27,216), rev 384 (137,497) | 120, 200 | t^12 |
| 32h^5 + 32h^3 + 48h^2 s + 3s = 0 | h = t, s = -32 t^3 (t^2+1) / (3 (16 t^2 + 1)) | degasc_rev 984 (225,100), degdesc 1574 (560,875) | 200, 200 | t^18 (t^2+1)^3 (16t^2+1)^11 |

Content sha256: l43 830c01ed... / 57bb483b...; l3m4 d185d137... / 8080abef...; quintic a3a44aa7... / 041f5b9a...
All six certificates: flint VERIFIED (negative control detected), Singular VERIFIED.
The quintic: if 16h^2 + 1 = 0 then 48h^2 s + 3s = 0 and the equation forces 32 h^3 (h^2 + 1) = 0, impossible
(h^2 = -1/16); so every affine point has s = s(h) and h = t covers the curve. Its line system has every row
multiplied by (3(16t^2 + 1))^(s-degree of the row) and the guard row T2'(Q^B g_M) - 1: at a parameter t0 with
16 t0^2 + 1 != 0 a jet at (t0, s(t0)) gives a common zero of it.
Redundant second argument at the non-real points 4t^2 + 1 = 0, (h, s) = (+-i/2, -+i/3) (on every probed degasc-family
and rev denominator, not on degdesc's): an exact point certificate over Q(i), 1 = sum_j c_j(x) F_j(i/2, -i/3, x)
(Singular lift over Q[I]/(I^2+1), 14 non-zero cofactors; checked independently with flint in Q[I, x] modulo I^2 + 1;
a fault FAILED; at (i/2, 0) the lift is refused, as it must be: s = 0) (`pointcert59.py`, `runs/pointcert_q5_i.txt`).

## 4. Lemma C

**Lemma C.** A' = D''_1 (degasc_rev), B = D''_2 (degasc_r1), C = D''_3 (degasc_r3) have no common zero (h, s) in C^2
with s != 0.  (In this section A' is the stripped D''_1 = c A of Theorem 1; A' and A have the same zeros.)

### 4.1 Tools (classical; k a field of characteristic 0, i_P the local intersection multiplicity)

(F1), (F2), (M), (N): as in M57 `theorem.md` 3.1 (refereed). (F1): if F has a constant h-leading coefficient,
ord_(s=c) Res_h(F, G) = sum of i_P over the common points with s = c. (F2): if deg_h F, deg_h G are the total degrees
with constant h-leading coefficients, deg_s Res_h(F, G) = d_F d_G - sum of i_P over the common points at infinity.
(M): i_P(F, G) >= m_P(F) m_P(G). (N): i_0(F, G) >= MV(N_F, N_G) + sum over selected common face roots (k, tau) of
i_(0, tau)(F~_k, G~_k), for convenient Newton polygons and no common factor (all excess terms are >= 0).
(M') If F and G have a common tangent line at P, then i_P(F, G) >= m_P(F) m_P(G) + 1 (Fulton, Algebraic Curves,
Sec. 3.3, Theorem 3 (5): i_P = m_P(F) m_P(G) iff F and G have no tangent line in common at P).
(L) If L is a curve smooth at P, then i_P(F, G) >= min(i_P(F, L), i_P(G, L)). Proof: local coordinates with
L = {s = 0}, P = 0, F(x, 0) = x^k u, G(x, 0) = x^l v (u, v units, k <= l); G - x^(l-k) (v/u) F = s G1, so
i_P(F, G) = i_P(F, s G1) = i_P(F, s) + i_P(F, G1) >= k.  In (N): at a common root tau of the face polynomials of
multiplicities e_F, e_G, i_(0,tau)(F~_k, G~_k) >= min(e_F, e_G) (L = the line h = 0 of the chart).
(B) If F is smooth at 0 with dF/ds(0) != 0, then F = (s - phi(x)) * unit in k[[x, s]] and i_0(F, G) = ord_x G(x, phi(x)).
(X) (N) for an edge with normal (k, 1) (branches h ~ c s^k): exchange the variables; the chart is h = s^k (sigma + c),
c = 1/tau for the face variable tau = s^k / h of that edge.

### 4.2 Exact data (`lemmac59.py`; independently `lemmac59_check2.py`: own hulls, MV by branch sums both ways,
Singular for the stripping, gcds, factorisations, local vdim and tangent cones)

(i) d_A' = deg_h A' = 233, d_B = deg_h B = 225 (total degrees), constant h-leading coefficients.
(ii) Origin. Newton polygons A': (0,47) (2,41) (39,4) (45,2) (55,0); B: (0,43) (2,37) (36,3) (42,1) (47,0);
MV = 1713. Common edge directions (1,1), (1,5), (3,1): the face polynomials are coprime over Q. Direction (1,3): their
gcd over Q is tau - 64/15; in the chart s = h^3 (sigma + 64/15) the strict transform of A' is smooth (sigma-linear
coefficient non-zero) and B has order 6 along its branch, by (B) the local number is 6 (check2: Singular local vdim
(ordering ds) of the truncated strict transforms = 6). Hence i_O(A', B) >= 1713 + 6 = 1719.
(iii) s = 0, h != 0. gcd over Q of A'(h, 0), B(h, 0) = h^47 q2 q6 q14 (h^2 + 1)^2 (q_d irreducible of degree d,
multiplicity 1). At the 22 roots of q2 q6 q14: i >= 1. At (+-i, 0): m(A') = 3, m(B) = 2 and the tangent cones (binary
forms over Q(i)) have a common linear factor (both checkers; check2 in Singular over Q(a), a^2 + 1 = 0), so
i >= 3 * 2 + 1 = 7 by (M'). Sum >= 22 + 14 = 36.  LB_0 := 1719 + 36 = 1755 <= sum over the common points on s = 0.
(iv) [0:1:0], chart u = h/s, w = 1/s (h^a s^b -> u^a w^(d-a-b)). Polygons A': (0,152) (1,148) (51,48) (97,2) (100,0);
B: (0,148) (1,144) (51,44) (93,2) (96,0); MV = 12010. Direction (1,1): the face polynomials share an irreducible factor
of degree 6 over Q (multiplicity 1 in each): + 6 by (L). Direction (2,1): gcd tau - 320/113; exchanged chart (X)
h = s^2 (sigma + 113/320): A's strict transform smooth, B of order 2 along it (check2: vdim 2): + 2. Directions
(2,3), (4,1): coprime. LB_inf := 12010 + 6 + 2 = 12018 <= i_[0:1:0](A', B).

### 4.3 Modular data (`closure59.py`, from the exact certificates; deterministic)

At p = 2147483647, 2147483587 and 536870909: A', B, C reduced mod p (the h-leading coefficients of A', B are constants
prime to p; C's h-leading coefficient lc_C(s) is a non-constant polynomial, not zero mod p; formal degrees kept at
every evaluation point, points with lc_C = 0 skipped): S-bar = Res_h(A'-bar, B-bar), T-bar = Res_h(A'-bar, C-bar):
deg S-bar = 40407 = 233 * 225 - 12018, ord_s S-bar = 1755, gcd(S-bar, T-bar) = s^1755, at each of the three primes (`runs/closure59.txt`); deg T-bar = 44954, ord_s T-bar = 1986. Independent spot check (K40): Singular, with its own stripping by exact division over Q and its own `resultant`, evaluates Res_h(A'(h, c), B(h, c)) and Res_h(A'(h, c), C(h, c)) at three random c mod 536870909: equal to S-bar(c), T-bar(c) (`control/res_xcheck59.py`, `runs/res_xcheck59.txt`).

### 4.4 Proof of Lemma C

As M57 3.4. S = Res_h(A', B) in Z[s]; S mod p = S-bar (constant h-leading coefficients prime to p), so S != 0.
(1) By (F1) and 4.2: ord_s S = sum over the common points on s = 0 of i_P >= 1755; reduction can only raise the
order, ord_s S <= ord_s S-bar = 1755; so ord_s S = 1755 and p does not divide the coefficient of s^1755 in S.
(2) By (F2) and 4.2: deg S = 52425 - (sum at infinity) <= 52425 - 12018 = 40407 = deg S-bar <= deg S; so p does not
divide lc(S).
(3) T = Res_h(A', C) in Z[s] with the formal degrees (233, deg_h C): T lies in the ideal (A', C) and T mod p = T-bar,
non-zero. Suppose A' = B = C = 0 at (h0, s0) with s0 != 0; let m in Z[s] be the primitive minimal polynomial of s0
(m(0) != 0). Then m divides S* = S / s^1755 and T in Z[s] (Gauss); lc(m) divides lc(S), prime to p, so
deg m-bar = deg m >= 1; m-bar divides S*-bar, which is prime to s by (1), and T-bar; so m-bar divides
gcd(S-bar, T-bar) = s^1755 and is prime to s: m-bar is a unit, a contradiction.  QED

## 5. Proofs of Theorems 1 and 2

Let h0 s0 != 0 and suppose a jet exists at (h0, s0). By Sec. 1 it gives a common zero of F_0..F_45 at (h0, s0), so
D_k(h0, s0) = 0 for k = 1, 2, 3 (Sec. 2).
Theorem 1: D_1 = c h^8 s^4 C7 A with c a non-zero integer, so C7(h0, s0) A(h0, s0) = 0.
Theorem 2: if C7(h0, s0) != 0, then D''_1 = D''_2 = D''_3 = 0 at (h0, s0) with s0 != 0, excluded by Lemma C.
If 3h0 = 4s0: (h0, s0) = (4t0, 3t0), t0 = h0/4 != 0; both line certificates vanish at t0, so their gcd t^11 does:
impossible. The same on 4h0 + 3s0 = 0 (gcd t^12). On the quintic: t0 = h0, 16 t0^2 + 1 != 0, s0 = s(t0); both quintic
certificates vanish at t0, so t0 is a root of t^18 (t^2+1)^3 (16t^2+1)^11: t0 = 0 (h0 = 0) or t0^2 = -1 (then s0 = 0)
or 16 t0^2 + 1 = 0 (excluded): impossible.  QED

## 6. Evidence, controls, reproduction

- Identities: two checkers for each of the 3 + 6 certificates and the point certificate; faults (Sec. 2, 3).
- Lemma C: the exact data of 4.2 from two independently written checkers (`runs/lemmac59.txt`,
  `runs/lemmac59_check2.txt`); both scripts first reproduce M57's refereed numbers from M57's committed D's (origin
  2409, q4 points 16, [0:1:0] 4368) (`runs/m57_regression.txt`). Modular part at three primes (`runs/closure59.txt`).
- K57: Sec. 1.
- K64: the prior art's control ("the stage-9 D's share a degree-200 curve; the stage-10 D's are prime to it") is not a
  positive control: msolve eliminations (`control/elim9_msolve.py`, mod 2147483587) show that the stage-9 system has no
  solution with g_M s != 0 on the lines (3,-7)+t(2,5) and (-11,5)+t(3,-2) (elimination ideal (t - t_(s=0))), and the
  stage-10 one neither; dropping any single one of the 45 stage-10 equations leaves the same (`control/drop_probe.txt`).
  (`runs/k64_msolve.txt`). The shared degree-199 factor of the stage-9 Ds (degasc_rev, rev) on the line is an order artefact, like C7. There is
  no stage-(L-1) exceptional curve for (AX0_2)(i). The genuine solution set s = 0 (symmetric jets) is seen: every D_k is
  divisible by s, and the closure's gcd is a power of s.
- Reproduction: `bash swarm/M59/rerun.sh` (content hashes in `runs/manifest.json`).

## 7. Trust base and scope

- Trust base: X29's exporter (`inv_model.py` with M22's line-model helpers), M34's driver `ax0_par.py` and
  `parelim.lin_eliminate` (run over Q; the same code path as M34's mod-p jobs AX0M2i; its output at two primes equals
  the exact export reduced); python-flint; Singular; the classical facts of 4.1.
- Not needed: supports, pivot structures, series / Pade / CRT / LLL / rational reconstruction (they only propose
  candidates; the identities and the local data are checked exactly).
- Scope: (AX0_2)(i) at stage 10 for all complex (h, s) with h s != 0 (X29's model, M = 2: g_1 = 0, g_2 != 0).
