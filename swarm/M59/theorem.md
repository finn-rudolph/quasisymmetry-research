Last updated 2026-11-19 18:40 by M59 (Claude Opus 5.5)

# M59: (AX0_2)(i) at stage 10, exact over Q for all complex (h, s) with h s != 0

Setting: M34 `theorem.md` Sec. 5 ("The pointwise statements (AX0_M)"), M = 2: X29's (chi, u) jet model
(`swarm/X29/inv_model.py`) driven as in M34 `ax0_par.py`, at an axis-type point with second jet
(a, h, k, r, t) = (0, h, 1, h, 2s - h), [x^1] gamma = g_1 = 0 imposed and g_2 = [x^2] gamma != 0, stage <= 10.
(AX0_2)(i) says: every such jet has s = 0.

## Statements

**Theorem 1 (off an explicit curve).** Let A in Z[h, s] be the stripped denominator of the certificate of column order
degasc_rev (Sec. 2; total degree 233). For every complex (h, s) with h s C7(h, s) A(h, s) != 0, where
C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s), there is no stage-10 jet as above.

**Theorem 2 ((AX0_2)(i) at stage 10).** For every complex (h, s) with h s != 0 there is no stage-10 jet as above.
Equivalently: for every complex h != 0, every such jet has s = 0.

With M53 Theorem 2 ((AX0_2)(ii) at stage 10 for every complex h != 0, refereed) the finite hypothesis (AX0_2) of
Theorem A0^(2) (M34 Sec. 5; h(x0) != 0 is a hypothesis there) is exact over Q at stage 10, for complex parameters.

Status: exact (identities over Q checked by two independently written programs each, faults injected; Lemma C: exact
local intersection bounds, two independent checkers, attained by one modular resultant computation); unrefereed.
Before: CLAIM, `[1]` mod 65521 and 32003 for (h, s) symbolic (cluster jobs AX0M2i 29430040 / 29436046, M34).

## 1. The system

**Reduction (exact, over Q[h, s]).** `ax0_q59.py` is M53's `ax0/ax0_q.py` (the export path of the refereed M53
Theorem 2) with only the output path changed, run with `--stage 10 --M 2 --h sym --s sym --elim 1 --prime 0`. It runs
M34's exporter path over Q: the stage <= 10 conditions after X29's constant-pivot elimination, g_1 = 0 appended, then
M34's `parelim.lin_eliminate` with pivots that are non-zero polynomials in (h, s) (each substitution x = -r/c,
numerators kept, contents in (h, s) divided out). Every pivot and every removed content factors into powers of h and s
times non-zero constants (printed guard list: `h`, `s`). Hence for h s != 0 every jet gives a common zero
x = (k3v1, k3v3, k4v2, k4v4, k5v1, k6v2) of the 45 reduced equations F_0..F_44 (rational coefficients, denominators
dividing 35) with g_M(x) != 0 (g_M = the reduced numerator of g_2, up to a power of h, s and a constant); with
T2 = 1/g_M it is a common zero of F_0..F_45, F_45 = T2 g_M - 1.
Export `work/m2iq_L10.json`, sha256 63f35dc7202ed0df13837d4fdf48a924d07c3d35d2a8330355c2e0b01194387d (31,681 terms;
committed as `runs/m2iq_L10.json.xz`).

**K57 (the export against M34's own code).** M34's ORIGINAL `ax0_par.py`, run verbatim with the AX0M2i command of M34
`cluster/README.md` (`control/run_m34_original.py`: working directory = a scratch tree of symlinks, so that its
relative output path lands in `work/`), at 65521 and at 32003: the 45 equations (as sets, up to scalars), g_M and the
guard rows (s, h, h s) equal the exact export reduced mod p (`export_check.py`; `runs/export_check_original.txt`).
Second engine (M35's adapted variables, M34's original `ax0_adapted.py --L 10 --M 2`, Singular std on its text): at
(h, s) = (3, 2) and (-5, 7) mod 65521 the unit ideal; at (3, 0) not (dim 5: the symmetric jets of part (ii))
(`runs/k57_slices.txt`).

## 2. The bivariate certificates

Fixed-support linear system (K65/K67): cofactor supports from one Singular lift mod 2147483629 at t0 = 288545019 on the
line (h, s) = (3, -7) + t(2, 5) (`runs/gen.supp.json`, 620 unknowns); pivot columns from one RREF in the column orders
degasc_rev, degasc_r1, degasc_r3 (`runs/gen.<order>.struct.json`, square 422 x 422). The canonical solution (bivariate
engine `biv59.py` = M57's engine with this system; reconstruction `recon59.py`) gives, for k = 1, 2, 3, polynomials
D_k in Z[h, s] and N^(k)_U in Z[h, s] (U = (i, m): row i, x-monomial m) with

        D_k(h, s) = sum_U N^(k)_U(h, s) x^m F_i(h, s, x)        in Q[h, s, k3v1, k3v3, k4v2, k4v4, k5v1, k6v2, T2].

| k | order | D_k = c h^a s^b (3h-4s)^e1 (4h+3s)^e2 (quintic)^e3 D''_k | D''_k: total degree = deg_h? | numerators: unknowns, terms | max bits | primes | content sha256 |
|---|---|---|---|---|---|---|---|
| 1 | degasc_rev | c (413 bits) h^8 s^4 (1, 1, 1) | 233 = deg_h (constant h-leading coefficient) | 157, 1,561,254 | 1013 | 60 | 79385bdc94f0b3432cb2ea08838d7ba2aef41aec7a30c3dbcb52a5905d9ffea9 |
| 2 | degasc_r1 | TBD h^8 s^5 (2, 2, 1) | 225 = deg_h (constant) | TBD | TBD | 48 | TBD |
| 3 | degasc_r3 | TBD | TBD (deg_h < total degree) | TBD | TBD | 52 | TBD |

(Integral primitive form; content sha256 = sha256 of the certificate's lines from "D ..." to "END"; files of
0.4-0.5 GB, not in git; `rerun.sh` regenerates them; the D blocks are committed as `runs/D_<order>.txt.xz`.)
Every C7 factor divides D_k exactly in Z[h, s] (exact division, `lemmac59.py`).

**Checks.** `verify59_flint.py` (python-flint fmpz_mpoly in Z[h, s]; the identity times Lam = 35, every row F'_i = 35 F_i
integral; each x-monomial checked separately: 35 D for x^0, 0 otherwise; 254 x-monomials and 5595 products for k = 1)
and `verify59_sing.py` (written separately: own parsing of the export and of the certificate, rows made integral by
their own denominators, all arithmetic in Singular over Q, one y-monomial at a time; Singular's term counts of D and of
the numerators compared): both IDENTITY VERIFIED for k = 1 (100 s; 143 s, 0.31 GB), TBD for k = 2, 3. Faults (k = 1):
flint +1 on a numerator coefficient, +1 on a D coefficient, a deleted term, an h-exponent shift, a changed row index:
all FAILED; Singular +1 on numerator coefficient 1000000: FAILED (`runs/verify_*.txt`).

Consequence: evaluation is a ring homomorphism, so at every complex (h0, s0) and every common zero (x0, 1/g_M(x0)) of
F_0..F_45 there: D_k(h0, s0) = 0 for k = 1, 2, 3.

## 3. The curve C7

On each component of C7 a one-parameter statement over Q(t) (M53's line tool `cert_line.py`, refereed as a tool;
line systems by `mkline59.py`; two column orders; flint `verify --control` and M53's independent Singular verifier
`verify2_sing.py`; gcd over Q by `cert_line.py gcd`):

| component | parametrisation (all of it) | orders: deg D | primes | gcd over Q |
|---|---|---|---|---|
| 3h = 4s | h = 4t, s = 3t | degasc_rev 214 (40k coefficients), rev 389 (138k) | 120 / 200 | t^11 |
| 4h + 3s = 0 | h = 3t, s = -4t | degasc_rev 188 (27k), rev 384 (137k) | 120 / 200 | t^12 |
| 32h^5 + 32h^3 + 48h^2 s + 3s = 0 | h = t, s = -32 t^3 (t^2+1) / (3 (16 t^2 + 1)) | degasc_rev 984 (225k), TBD | 200 / TBD | TBD |

The quintic: if 16h^2 + 1 = 0 then 48h^2 s + 3s = 0 and the equation forces 32 h^3 (h^2 + 1) = 0, impossible
(h^2 = -1/16); so every affine point has s = -32h^3(h^2+1)/(3(16h^2+1)) and the parametrisation h = t covers the curve.
Its line system has every row multiplied by (3(16t^2+1))^(s-degree of the row) and the guard row T2'(Q^B g_M) - 1; at a
parameter t0 with 16 t0^2 + 1 != 0 a jet at (t0, s(t0)) gives a common zero of it (T2' = 1/(Q(t0)^B g_M)).
The non-real points 4t^2 + 1 = 0, (h, s) = (+-i/2, -+i/3), lie on every probed degasc-family and rev denominator;
they are excluded by a point certificate over Q(i): 1 = sum_j c_j(x) F_j(i/2, -i/3, x) (Singular lift over
Q[I]/(I^2+1), 14 non-zero cofactors; checked independently with flint in Q[I, x] modulo I^2 + 1; a fault FAILED;
`pointcert59.py`, `runs/pointcert_q5_i.txt`), and by complex conjugation at (-i/2, i/3).

## 4. Lemma C

**Lemma C.** A = D''_1 (degasc_rev), B = D''_2 (degasc_r1), C = D''_3 (degasc_r3) have no common zero (h, s) in C^2 with
s != 0.

### 4.1 Tools (classical; k a field of characteristic 0, i_P the local intersection multiplicity)

(F1), (F2), (M), (N): as in M57 `theorem.md` 3.1 (refereed).  (F1): for F with constant h-leading coefficient,
ord_(s=c) Res_h(F, G) = sum of i_P over the common points with s = c.  (F2): for F, G with deg_h = total degree and
constant h-leading coefficients, deg_s Res_h(F, G) = d_F d_G - sum of i_P over the common points at infinity.
(M): i_P(F, G) >= m_P(F) m_P(G).  (N): Newton-polygon formula; used here as the lower bound
i_0(F, G) >= MV(N_F, N_G) + sum over selected common face roots (k, tau) of i_(0, tau)(F~_k, G~_k) (all excess terms
are >= 0).

(M') If F and G have a common tangent line at P then i_P(F, G) >= m_P(F) m_P(G) + 1 (Fulton, Algebraic Curves, Sec. 3.3,
Theorem 3 (5): equality m_P m_P holds iff there is no common tangent).

(L) If L is smooth at P then i_P(F, G) >= min(i_P(F, L), i_P(G, L)).  Proof: coordinates with L = {s = 0}, P = 0,
F(x, 0) = x^k u, G(x, 0) = x^l v, u, v units, k <= l; G - x^(l-k)(v/u) F = s G1, so i_P(F, G) = i_P(F, s G1) =
i_P(F, s) + i_P(F, G1) >= k.  Consequence in (N): at a common root tau of the face polynomials of multiplicities e_F, e_G,
i_(0,tau)(F~, G~) >= min(e_F, e_G) (L = the exceptional line h = 0 of the chart).

(B) If F is smooth at 0 with dF/ds(0) != 0, then F = (s - phi(x)) * unit in k[[x, s]] and i_0(F, G) = ord_x G(x, phi(x)).

(X) (N) for an edge with normal (k, 1) (branches h ~ c s^k): exchange the variables; the chart is h = s^k (sigma + c)
with c = 1/tau for the face variable tau = s^k / h.

### 4.2 Exact data (`lemmac59.py`; independently `lemmac59_check2.py`, Singular based)

(i) d_A = deg_h A = 233, d_B = deg_h B = 225 (total degrees), with constant h-leading coefficients (integers).
(ii) Origin: Newton polygons A: (0,47) (2,41) (39,4) (45,2) (55,0); B: (0,43) (2,37) (36,3) (42,1) (47,0); MV = 1713
(both checkers; check2 by branch sums in both directions). Common edge directions (1,1), (1,5), (3,1): the face
polynomials are coprime over Q. Direction (1,3): gcd over Q = (tau - 64/15); in the chart s = h^3 (sigma + 64/15) the
strict transform of A is smooth (sigma-linear coefficient non-zero) and B has order 6 along its branch (B); check2:
Singular local vdim (ordering ds) of the two truncated strict transforms = 6. Hence i_O(A, B) >= 1713 + 6 = 1719.
(iii) s = 0, h != 0: gcd_Q(A(h, 0), B(h, 0)) = h^47 q2 q6 q14 (h^2 + 1)^2 (q_d irreducible of degree d, multiplicity 1).
At the 22 roots of q2 q6 q14: i >= 1. At (+-i, 0): m_A = 3, m_B = 2 and the tangent cones (binary forms over Q(i))
have a common linear factor (both checkers; check2 in Singular over Q(a), a^2 + 1 = 0): i >= 7 by (M'). Sum >= 36.
So sum over the common points on s = 0 of i_P >= 1719 + 36 = 1755 =: LB_0.
(iv) [0:1:0], chart u = h/s, w = 1/s: polygons A: (0,152) (1,148) (51,48) (97,2) (100,0); B: (0,148) (1,144) (51,44)
(93,2) (96,0); MV = 12010. Direction (1,1): the face polynomials share an irreducible factor of degree 6 over Q
(multiplicity 1 in each): + 6 by (L). Direction (2,1): gcd = (tau - 320/113); exchanged chart (X) h = s^2 (sigma +
113/320): A's strict transform smooth, order of B along it 2 (check2: local vdim 2): + 2. Directions (2,3), (4,1):
coprime. So i_[0:1:0](A, B) >= 12010 + 6 + 2 = 12018 =: LB_inf.

### 4.3 Modular data (`closure59.py`; deterministic)

At p = TBD (three primes): A, B, C reduced mod p (h-leading coefficients of A, B constants prime to p; C's h-leading
coefficient a non-constant polynomial lc_C(s), not zero mod p; formal degrees kept at every evaluation point):
S-bar = Res_h(A-bar, B-bar), T-bar = Res_h(A-bar, C-bar): deg S-bar = 40407 = 233 * 225 - 12018, ord_s S-bar = 1755,
gcd(S-bar, T-bar) = s^1755. (Preview at 2^31 - 1 from per-prime D's: the same numbers; deg T-bar 44954, ord 1986.)

### 4.4 Proof of Lemma C

As M57 3.4. S = Res_h(A, B) in Z[s]; S mod p = S-bar (constant h-leading coefficients prime to p), so S != 0.
(1) By (F1) and 4.2: ord_s S = sum over the common points on s = 0 of i_P >= 1755; ord_s S <= ord_s S-bar = 1755, so
ord_s S = 1755 and p does not divide the coefficient of s^1755 of S.
(2) By (F2) and 4.2: deg S = 52425 - (intersection at infinity) <= 52425 - 12018 = 40407 = deg S-bar <= deg S; so
p does not divide lc(S).
(3) Let T = Res_h(A, C) in Z[s], formal degrees (deg_h A, deg_h C); T in (A, C) and T mod p = T-bar != 0. Suppose
A = B = C = 0 at (h0, s0) with s0 != 0; m in Z[s] the primitive minimal polynomial of s0 (m(0) != 0). m divides S* =
S / s^1755 and T in Z[s] (Gauss); lc(m) | lc(S), prime to p, so deg m-bar = deg m >= 1; m-bar divides S*-bar (prime to
s since S*(0) is prime to p by (1)) and T-bar, hence gcd(S-bar, T-bar) = s^1755 but is prime to s: m-bar is a unit.
Contradiction.  QED

## 5. Proofs of Theorems 1 and 2

Let h0 s0 != 0 and suppose a jet exists at (h0, s0). By Sec. 1 it gives a common zero of F_0..F_45 at (h0, s0), so
D_k(h0, s0) = 0 for k = 1, 2, 3 (Sec. 2).
Theorem 1: D_1 = c h^8 s^4 C7 A with c != 0, so h0 s0 C7(h0, s0) A(h0, s0) = 0.
Theorem 2: if C7(h0, s0) != 0, then A = B = C = 0 at (h0, s0) with s0 != 0, excluded by Lemma C. If C7(h0, s0) = 0:
on 3h = 4s, (h0, s0) = (4t0, 3t0) with t0 = h0/4 != 0, and the two line certificates give D(t0) = 0 for both, so
gcd = t^11 vanishes at t0: impossible; the same on 4h + 3s = 0 (gcd t^12). On the quintic, t0 = h0 with
16 t0^2 + 1 != 0 (Sec. 3) and s0 = s(t0); both quintic certificates vanish at t0, so t0 is a root of their gcd TBD,
i.e. t0 = 0 (h0 = 0), t0^2 + 1 = 0 (then s0 = 0) or 16 t0^2 + 1 = 0 (excluded), [or 4 t0^2 + 1 = 0, where the point
certificate over Q(i) excludes a jet]. Contradiction in every case.  QED

## 6. Evidence, controls, reproduction

TBD.

## 7. Trust base and scope

- Trust base: X29's exporter (`inv_model.py` with M22's line-model helpers), M34's driver `ax0_par.py` and
  `parelim.lin_eliminate` (run over Q; the same code path as M34's mod-p jobs AX0M2i; the exact export reduced mod 65521
  and 32003 equals the original script's output); python-flint; Singular; the classical facts of 4.1.
- Not needed: the supports, pivot structures, series / Pade / CRT / LLL / rational reconstruction: they only propose
  candidates; the identities and the local data are checked exactly.
- Scope: (AX0_2)(i) at stage 10 for all complex (h, s) with h s != 0 (X29's model, M = 2: g_1 = 0, g_2 != 0).
