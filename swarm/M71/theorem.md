Last updated 2026-11-22 14:04 by M71 (Claude Opus 5.5)

# M71: the parts of M25's line system that Theorem 1 uses, with proofs

Evidence words of `rules/COMMON.md`. "Proved" below means: a written argument whose computational steps are exact
symbolic identities (all variables independent, no sampling), checked by M71's engine `m71eng.py`, which shares no code
with `swarm/M25/` (linesys, realvars, tower, t13_stage6) or `swarm/M31/qexp.py` (K57). Where a sample-point or
per-call check is added, it is labelled as such. Notation: `swarm/M25/theorem.md` Sec. 1-3. l = x-axis, w = y + iz,
sigma(x, y, z) = (x, -y, -z); chi is sigma-odd and harmonic near l; B = grad chi, F = |B|^2, G = B.grad F,
H = B.grad G, N = grad F x grad G, W = N.B, T = N.grad H, D = N.grad W, u := N/W (where W != 0). Line functions on l
(M25 Lemma 3; M26 Def. linefn, same functions): b = |B|, k = b'/b, h (B0' = b(k e_par - h e_perp), e_perp = e_x x
e_par), a = -b u.e_perp, g = W/(2 k b^6), s = b S_u(e_x, e_par x e_x) (the strain). For a complex function f near l,
f_{pq}(x) is its coefficient of w^p wbar^q. Taylor data at x0 = 0 are "jets"; the stage of c_m^(j)(0) is m + j.

## 1. Lemma A (M25 Sec. 2.1: the harmonic expansion)

**Lemma A.** (a) A real formal series chi = sum_{p,q >= 0} f_pq(x) w^p wbar^q (f_qp = conj f_pq) is harmonic iff
f_{p+1,q+1} = -f_pq'' / (4(p+1)(q+1)) for all p, q >= 0. (b) It is sigma-odd iff f_pq = 0 whenever p + q is even.
(c) Hence the sigma-odd harmonic series are exactly
chi = Re sum_{m odd} sum_{j >= 0} a_{m,j} |w|^(2j) c_m^(2j)(x) w^m, a_{m,j} = (-1)^j m!/(4^j j! (j+m)!), with arbitrary
c_m (c_m = 2 f_{m,0}); polynomial c_m give exactly harmonic polynomials. (d) c_1 = B_y - i B_z on l. (e) In the
Taylor expansion of chi at x0, the jet c_m^(j)(x0) occurs first in total degree m + j (its stage), linearly.

Proof. (a) Delta = d_x^2 + 4 d_w d_wbar and d_w d_wbar (w^(p+1) wbar^(q+1)) = (p+1)(q+1) w^p wbar^q, so
(Delta chi)_pq = f_pq'' + 4 (p+1)(q+1) f_{p+1,q+1}. (b) sigma acts by w -> -w. (c) By (a) and induction on j,
f_{m+j,j} = (-1)^j m! f_{m,0}^(2j) / (4^j j! (m+j)!) = a_{m,j} f_{m,0}^(2j); the diagonal terms f_jj (m = 0) and all
even m vanish by (b); 2 Re(f_{m+j,j} w^(m+j) wbar^j) = Re(a_{m,j} |w|^(2j) c_m^(2j) w^m). Conversely the formula
satisfies the recursion. (d) On l, B_y - i B_z = 2 d_w chi = 2 f_{1,0} = c_1 (all other terms vanish on l). (e) The
term a_{m,j} |w|^(2j) c_m^(2j)(x) w^m contributes c_m^(2j + i)(x0) at x^i |w|^(2j) w^m, total degree m + 2j + i. QED

Checks (exact, symbolic): `symb_L13.py`: the chi built from 30 symbolic jets is exactly harmonic; B_y - i B_z = c_1 on l
to x^6 (`runs/symb_L13.txt`).

## 2. Lemma B (gauge reduction to c_1(x0) = 1)

**Lemma B.** Let R_theta be the rotation by theta about l, mu > 0, x0 in l, and chi~(p) := mu^(-1) chi(R_theta^(-1) p)
translated by -x0. Then chi~ is sigma-odd harmonic, c~_m(x) = mu^(-1) e^(-i m theta) c_m(x + x0), and
F~ = mu^(-2) F o R^(-1), G~ = mu^(-3) G o R^(-1), H~ = mu^(-4) ..., N~ = mu^(-5) R N o R^(-1), W~ = mu^(-6) W o R^(-1),
T~ = mu^(-9) T o R^(-1), D~ = mu^(-11) D o R^(-1), u~ = mu R u o R^(-1) (all translated). The line functions k, h, a, g,
s (as functions on l) and lambda = c_1'/c_1, gamma_m = c_m conj(c_1)^((m-1)/2) / c_1^((m+1)/2) are invariant. With
theta = arg c_1(x0), mu = |c_1(x0)| (B(x0) != 0) one gets c~_1(0) = 1. The w^p wbar^q components of every Taylor
coefficient of T, D, W at x0 are multiplied by non-zero constants (mu^(-9) e^(-i(p-q)theta) etc.), so "the
coefficient vanishes" is invariant.

Proof. B~ = mu^(-1) R B o R^(-1); |B~| = mu^(-1) |B| o R^(-1); each further gradient is rotated, and det R = 1, so the
scalars F, G, H, W, T, D are composed with R^(-1) and scaled by mu^(-(number of chi factors)); N and u are vectors.
b~ = b/mu and k~ = k; e_par, e_perp rotate rigidly, so h~ = h and a~ = -b~ u~.e~_perp = a; g~ = (W/mu^6)/(2k b^6/mu^6)
= g; s~ = s since b~ u~ = b u. On w, R_theta acts as w -> e^(i theta) w, so Re(c_m w^m) o R^(-1) = Re(c_m e^(-im theta) w^m).
QED

So every pointwise statement "a polynomial identity between Taylor data of chi at x0 and the jets of (k, h, a, g) at
x0, under invariant vanishing conditions on Taylor coefficients of T, D" may be proved at x0 = 0 with c_1(0) = 1; the
base point is then a GENERAL point of l (k0, h0, a0, g0 and all higher jets free).

## 3. Lemma 3 of M25 (the dictionary), with proofs

**Lemma 3.** Let chi be sigma-odd harmonic near l, x0 in l with B, k, W non-zero at x0. At x0 (normalised c_1(x0) = 1):
(a) u_c c_1 = 1 - i a on l (u_c = u_y + i u_z), V00 := 2(F_x G_wbar - G_x F_wbar)(x0) = -2 g k (a + i), Om00 := i W(x0)
    = 2 i k g;
(b) 24 gamma_3 = (-5k^2 - 3h^2 + 3k' - 2ga) + i (2g - 6kh + h');
(c) with r := d_{e_perp'} u_x and t := d_x (u.e_perp') at x0 (e_perp' := e_par x e_x, M26's frame):
    2k r = 2kh - 2k^2 a - 2a(2h^2 - k') - (1 + a^2) g,  t = a' + h - k a, and
    4 k s = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - (1 + a^2) g                                         (E0)
No equation of the witness system is assumed: (a)-(c) hold for u := N/W for every such chi ("off shell").

Proof. By Lemma B take x0 = 0, c_1(0) = 1, so B(0) = e_y, b(0) = 1, e_par = e_y, e_perp = e_x x e_y = e_z. By Lemma A
the 3-jet of chi at 0 is Re[w + lambda0 x w + (nu/2) x^2 w - (nu/8) |w|^2 w + c3 w^3] with lambda0 = c_1'(0) = k0 + i h0,
nu = c_1''(0) = lambda' + lambda^2 = (k1 + k0^2 - h0^2) + i (h1 + 2 k0 h0), c3 = c_3(0) = gamma_3(0); here
k_j, h_j are the x-derivatives of k, h at 0 (lambda = k + i h by (d) of Lemma A and the definitions of k, h).
- Hess chi(0) has the entries chi_xy = k0, chi_xz = -h0 only; grad F(0) = 2 Hess chi grad chi = (2k0, 0, 0).
- G = 2 chi_i chi_j chi_ij, so G_l(0) = 4 (Hess^2)_{l y} + 2 chi_{y y l}, with Hess^2 e_y = (0, k0^2, -k0 h0) and, from the
  cubic part, chi_yyx = 0, chi_yyy = 6 Re c3 - (3/4) Re nu, chi_yyz = (1/4) Im nu - 6 Im c3. Hence G_x(0) = 0,
  G_y(0) = (5/2) k0^2 + (3/2) h0^2 - (3/2) k1 + 12 Re c3,   G_z(0) = -3 k0 h0 + h1/2 - 12 Im c3.
- N(0) = 2k0 e_x x (0, G_y, G_z) = 2k0 (0, -G_z, G_y); W(0) = N.B = -2 k0 G_z; u(0) = (0, 1, -G_y/G_z);
  a0 = B_z u_y - B_y u_z = G_y/G_z; g0 = W(0)/(2 k0) = -G_z.
(b): G_z = -g0 is 24 Im c3 = 2 g0 - 6 k0 h0 + h1, and G_y = a0 G_z = -a0 g0 is 24 Re c3 = -5k0^2 - 3h0^2 + 3k1 - 2 a0 g0.
(a): u.B = N.B/W = 1 everywhere, so u_c c_1 = (u_y + i u_z)(B_y - i B_z) = u.B - i (B_z u_y - B_y u_z) = 1 - i a on l. The
identity V = -i (N_y + i N_z) (expand both sides) gives V00 = -i 2k0 (-G_z + i G_y) = -2 k0 g0 (a0 + i); Om00 = i W(0).
(c) is M26 Lemma third (d) (with Lemmas nf, third (b)); its proof uses only u.B = 1, u(F) = 0 near the point and
[u, B] = 0 at the point. For u = N/W the first two hold identically, and M64's identity W^2 [u, B] = T A' (M64 result.md
(1), ACCEPTED, `swarm/M64/REVIEW.md` v1) gives [u, B] = 0 on l because T is sigma-odd (M25 Lemma 1 (c)) and vanishes on l.
Parity of u = N/W (M25 Lemma 1 (c)) gives the entries of Du(0) used there. QED

Since x0 is arbitrary, (a)-(c) are identities of functions on l, hence of their Taylor series to every order.

Checks (exact, symbolic, general point; `symb_L13.py`, `runs/symb_L13.txt`). The engine is parametrised by the line
jets: c_1 = exp(int_0^x lambda), c_3 = gamma_3 c_1^2/conj(c_1) with gamma_3 from (b), c_5, c_7 free (30 independent
jets of stage <= 7: k_0..k_5, h_0..h_5, a_0..a_4, g_0..g_4, c_5(0), c_5'(0), c_5''(0)/2, c_7(0)). From the Cartesian
fields it recomputes, as identities in these 30 variables: B_y - i B_z = c_1 (x^0..x^6); (B.B') = k |B|^2,
B_z B_y' - B_y B_z' = h |B|^2 (x^0..x^5); W = 2 k g |B|^6, a W = B_z N_y - B_y N_z, N_x = 0, u.B = 1 (x^0..x^4);
u_c c_1 = 1 - i a (x^0..x^4); V00 = F_x (G_y + i G_z)(0) = -2 g0 k0 (a0 + i); W(0) = 2 k0 g0; r and t at 0; (E0) as
x-series (x^0..x^3). Negative control `--bad-dict` (-5 -> -4 in (b)): every a-dependent identity fails
(`runs/symb_L13_baddict.txt`).
Consequence used below: the map Phi: (line jets with g0 != 0) -> (c_1, c_3)-jets with c_1(0) = 1 is a bijection onto
{k0 != 0, W(0) != 0} (k0 != 0 assumed on both sides), with inverse "geometric line jets". Indeed Phi is triangular by
stage: for s >= 4 the stage-s output (c_1^(s-1)(0), c_3^(s-3)(0)) is affine in the stage-s inputs (k_{s-2}, h_{s-2},
a_{s-3}, g_{s-3}), given the lower ones, with the identity block for lambda and the block [[-2 g0, -2 a0], [0, 2]]/24
for (a, g) -> (Re, Im) gamma_3 (determinant -g0/144); at s = 3, (a0, g0) -> gamma_3(0) is (-2 g0 a0, 2 g0)/24 plus
terms in (k0, h0, k1, h1), a bijection from {g0 != 0} x R. So Phi is injective on {g0 != 0}; it is onto the c-jets with
k0 != 0, W(0) != 0 because by (b) every such c-jet satisfies c = Phi(its geometric line jets) (apply (b) on l near 0 to
the harmonic polynomial with these jets, Lemma A); and "geometric line jets o Phi = id" is checked symbolically above.

## 4. Proposition L13 (the input of M27's Lemma F, symbolic)

Let R1, T11_re, T11_im, D11_re, D11_im be the polynomials of `swarm/M71/runs/L13_polys.txt` (sha256 d01b2f37...afa87),
the text dump of `swarm/M25/runs/stage6_real.pkl` (sha256 d49b230d...2828, regenerated byte-identically by
`regen/t13_stage6_m71.py`). Write ' for x-derivatives, k_j = k^(j)(x0) etc.

**Proposition L13.** Let chi be sigma-odd harmonic near l and x0 in l with B, k, W non-zero at x0; normalise
c_1(x0) = 1 (Lemma B), x0 = 0. Put aT := -120 V00 = 240 k0 g0 (a0 + i) and A := 120 i V00 = 240 k0 g0 (1 - i a0).
(a) (level 1, M25 Prop. 4 (a)) E1 := D_{1,0}(0) + 2 k0 i T_{1,0}(0) satisfies Re E1 = 0, Im E1 = -g0 R1(jets at 0), and
    E1 involves no c_5, c_7 jet.
(b) (pivots, M25 Prop. 2 (i) for n = 1, 3) T_{1,0}(0) = A c_5(0) + b0 and [x] T_{1,0} = A c_5'(0) + A1 c_5(0) + b1 with
    A1, b0, b1 free of c_5, c_7 (no conjugate of c_5 occurs); [w^3] T(0) = 840 i V00 c_7(0) + (free of c_7, conj c_7).
(c) (level 3) (Delta T)_{1,0}(0) and (Delta D)_{1,0}(0) involve no jet of stage 7. Substitute c_5(0) = N0/A,
    c_5'(0) = N1/A^2 (N0 = -b0, N1 = A1 b0 - A b1: the unique solution of T_{1,0}(0) = [x]T_{1,0} = 0) and multiply by
    A^3 conj(A) (fraction-free). Then, identically in the jets,
       Re, Im of aT^3 conj(aT) i (Delta T)_{1,0}(0) = -(240^4/2) k0^2 g0^4 (T11_re, T11_im),
       Re, Im of aT^3 conj(aT)   (Delta D)_{1,0}(0) =  240^4 k0^3 g0^4 (D11_re, D11_im).
    Equivalently, with T11 := T11_re + i T11_im, D11 := D11_re + i D11_im and on T_{1,0}(0) = [x]T_{1,0} = 0:
       T11 = -2 i k^2 (a + i)^2 (1 + a^2) (Delta T)_{1,0},     D11 = k (a + i)^2 (1 + a^2) (Delta D)_{1,0}.
(d) (necessity) If T = 0 and D = 0 near x0 (e.g. on a solution of the witness system, M25 Lemma 1 (a)), then
    R1 = T11_re = T11_im = D11_re = D11_im = 0 at x0. By Lemma B this holds at every point of l with B, k, W != 0.

Proof. By Lemma B and Sec. 3 (bijection Phi) it suffices to prove (a)-(c) as polynomial identities in the 30 line
jets; this is what `symb_L13.py` does (41 checks, `runs/symb_L13.txt`, ALL OK, from the .txt dump and from M25's
original pkl): every jet of stage <= 7 is an independent variable, the stored polynomials are read in the same
variables (no composition), and the fraction-free substitution uses the powers (3, 1) of M25's `elim5`. The engine also
prints which jets enter: T_{1,0}(0) uses stage <= 5, [x]T_{1,0} stage <= 6; the jets k5, h5, a4, g4, c_5''(0), c_7(0)
drop out of (Delta T)_{1,0}, (Delta D)_{1,0}; after the substitution D11 involves k4 but not h4 (M25 Prop. 5 (a)).
Negative controls: one coefficient + 1 in each stored polynomial is detected. (d): on T = D = 0 the actual c_5(0),
c_5'(0) solve T_{1,0}(0) = [x]T_{1,0} = 0, whose solution is unique (A != 0), so (Delta T)_{1,0}(0) = 0, (Delta D)_{1,0} = 0
and E1 = 0 at that solution; divide by the non-zero factors (k0 g0 != 0, aT != 0 for real a0). QED

Remarks. 1. The stripped factors are powers of k, g and constants only (no (1 + a^2), checked by the identity), as
M27 Sec. 0 states. 2. The minimal fraction-free multiplier is A^2 conj(A): the monomials of (Delta T)_{1,0},
(Delta D)_{1,0} in (c_5, conj c_5, c_5') are 1, c_5, conj c_5, c_5', c_5 conj c_5. M25's `elim5` multiplies by the
per-variable degree bound aT^(d0 + 2 d1) conj(aT)^(e0 + 2 e1) = aT^3 conj(aT), one extra complex factor
aT = 240 k g (a + i), so T11 and D11 carry the factor (a + i) (they are Re, Im of (a + i) times the minimal
numerator, up to real factors). For real a this changes nothing (a + i != 0); for complex parameters a = -i would be a
spurious zero. Lemma F and Theorem 1 use real a. 3. The identities also hold where g or k vanish (both sides are
polynomials), but there they carry no information; M34's Lemma F0 uses (L13) at a zero of g by continuity from the
dense set g != 0, which (d) covers.

## 5. Fact E (qexp's exports)

Setting: `swarm/M31/qexp.py` (sha256 8c026667...45a6), M31 `theorem.md` Sec. 1.1-1.2: an axis-type point x0 = 0 in
normal form (c_1(0) = 1, k(0) = 1, a(0) = 0, m(0) = 1), adapted variables p = (h0, g0, s0, a_n, s_j, nr_n, ni_n),
c_1, c_3 built from p by M31's recipe (c_1 = (1 - i a)/m, (E0) for g, (b) for gamma_3, c_3 = gamma_3 c_1^2/conj c_1),
c_m (m >= 5) unknown Taylor coefficients c_{m,j}; at stage w = 5, ..., L the rows are the Taylor coefficients of total
degree w - 4 of T and D; the stage-w unknowns c_{m,w-m} are solved from rows of degree 1 in them whose coefficient is a
"unit" (rational x g0^e zg^e', zg = 1/g0; rational x h0^e on a line g0 = c h0; rational for numeric g0), and
substituted; each remaining row is multiplied by a power of the unit and by a rational (`clear_z`, `primitive`): the
raw conditions F_i.

**Proposition N (necessity).** Let (chi, u) be a real-analytic stellarator-symmetric solution of the witness system E
near an axis-type point x0 with B, F', W != 0 at x0, normalised as above, and p its adapted data (Taylor coefficients at
x0 of h, g, s, a and m := u_c, which is 1 at x0). Then every raw condition of every qexp export (any L; the parameters
of the call specialised consistently with p) vanishes at p.

Proof. (1) By Lemma A and Lemma 3 with M27 (1.1) (m'/m = -i a'/(1 - i a) - lambda, u_c c_1 = 1 - i a), qexp's chi built
from p and the solution's c_{m,j} (m >= 5) is the degree-L Taylor polynomial of the solution's chi at x0. (2) T = D = 0
near x0 (M25 Lemma 1 (a)), so every row vanishes at (p, c_{m,j}). (3) A solve step replaces a row f2 by f2 - (A/cf) f
(f the pivot row, cf its unit coefficient, A = df2/du in Q[variables, zg]); the solved expression u - f/cf (free of u)
equals the true c-jet at p because f vanishes there. By induction every row and every solved expression is a
Q[variables][1/g0]-combination of the original Taylor coefficients that vanishes (resp. is correct) at p. (4) The raw
condition is rational x unit^e x (the row), e in Z; it vanishes where the row does (unit != 0). QED
The same holds for e50 (M50), whose raw rows are the same Taylor coefficients; its D[1,1,0] partner is qexp's row divided
by h0, which equals a unit times D[0,0,1] by D[1,1,0] = h0 D[0,0,1] (M62 REVIEW v7, M64 REVIEW v5), so it is necessary
everywhere too.
Checks (per call, exact): `factE_calls.py`, `runs/factE_calls.txt`: for the seven calls behind the exact facts (M62
REVIEW v1, v4: CORE10 (10, sym, sym, sym); (10, 1, -2, 3/2); (9, sym, sym, 0, n2zero); (9, 0, sym, 0, n2zero);
(9, sym, *-16, 0, n2zero); (10, sym, *-16, 0, n2zero); (10, sym, sym, 0)) the fresh exports are byte-identical to the
files the certificates read, every pivot candidate examined is exactly rational x g0 (rational x h0 on the line,
rational at numeric g0), no non-unit coefficient is ever met, and every condition is rational x unit^e x row with
e in {-3, ..., 2}: only powers of the unit are stripped.

**Lemma S (principal symbol).** At stage w the rows of degree w - 4 depend on the stage-w unknowns (the c_{m,w-m},
m >= 5) only linearly, through
   [T]_{w-4} = 2 W0 (u0.grad)(B0.grad)^3 chi_w + (rest),   [D]_{w-4} = 2 W0 (u0.grad)((B0 x grad F0).grad)(B0.grad)^2 chi_w + (rest),
where chi_w is the degree-w part of chi, W0 = W(x0), u0 = u(x0), B0 = B(x0), grad F0 = F'(x0) e_x, and "rest" is free of
stage-w unknowns. At c_1(0) = 1: W0 = 2 k0 g0, B0 = e_y, u0 = e_y - a0 e_z, B0 x grad F0 = -2 k0 e_z; at an axis-type
point in normal form the symbols are 4 g0 d_y^4 and -8 g0 d_y^3 d_z.
Proof. T = N.grad H with N of order 3 in chi and H = B.grad G, G = 2 chi_i chi_j chi_ij, so the order-4 terms of T are
N^l 2 B^i B^j B^k chi_ijkl; likewise W = (B x grad F).grad G gives the order-4 terms N^l (B x grad F)^m 2 B^i B^j
chi_ijml of D. A stage-w unknown occurs only in chi_w (Lemma A (e)), so in a product of Taylor coefficients of total
degree w - 4 it can only enter through a fourth derivative of chi at degree w - 4, all other factors at degree 0. QED
Check: `factE_symbol.py` (S1): the identity d[T]_{w-4}/dq = 2W0 (u0.grad)(B0.grad)^3 dchi/dq and its D analogue hold
symbolically at a general point for w = 5, 6, 7 (q = c_5(0), c_5'(0), c_5''(0), c_7(0)); control detected.

**Lemma R (rank).** For every w >= 5 the real-linear map (c_{m,w-m})_{m = 5, 7, ..., <= w} -> (u0.grad)(B0.grad)^3 chi_w^top
(chi_w^top the part of chi_w containing them) is injective for every real a0.
Proof. Write d_y = d_w + d_wbar, u0.grad = (1 - i a0) d_w + (1 + i a0) d_wbar. A monomial x^i w^al wbar^be contributes
to the pure holomorphic component w^(m-4) (no wbar) only if be <= 4 and al + be = m. In chi_w^top the holomorphic half of
a_{m',j} |w|^(2j) c_{m'}^(2j) w^(m') is w^(m'+j) wbar^j, the antiholomorphic half has be = m' + j >= 5. So the component
of x^(w-m) w^(m-4) involves c_{m,w-m} (j = 0, coefficient (1/2)(1 - i a0) m(m-1)(m-2)(m-3) != 0) and otherwise only
c_{m-2j, w-m+2j} with 1 <= j <= 4, i.e. smaller m. The system is triangular in m with non-zero diagonal; a complex
triangular system with non-zero diagonal is real-injective on (C)^K. QED
Check: `factE_symbol.py` (S2): full column rank of the T-part at every stage 5..15 at a0 = 0, 3/7, -5/2.

**Proposition E (Fact E in full).** For every call of qexp (any L >= 5; h0, g0, s0 symbolic or numeric, or g0 = c h0
with c != 0; n2zero or not) and wherever its unit is non-zero (g0 != 0, resp. h0 != 0):
(i) at every stage w qexp solves every unknown c_{m,w-m} at its own stage (pending [] always), with pivots rational x unit;
(ii) the conditions of nominal stage <= L (all Taylor coefficients of degree <= L - 4 of T and D, as polynomials in p and
the c-jets) vanish iff the c-jets equal qexp's solved expressions and all raw conditions vanish.
Proof. By Lemma S at an axis-type point the stage-w block of the coefficient matrix of all rows (T and D) in the
unknowns is g0 times a rational matrix (times c on a line), of full column rank by Lemma R (the T-rows alone have it).
qexp eliminates by row operations with non-zero pivots; for a matrix of full column rank every Schur complement keeps
full column rank, so every unknown finds a row whose coefficient is non-zero, hence a unit (all entries stay
rational x unit). This gives (i) and that the solved expressions are the unique solution of the pivot rows. (ii): if
all coefficients vanish, the pivot rows force the c-jets to be the solved expressions and the remaining rows (unit
multiples of the raw conditions) vanish; conversely, with the solved expressions the pivot rows vanish identically
and the others are unit multiples of the raw conditions. Induction over w (lower c-jets are substituted by their
expressions in later stages). QED
With Lemma 3 off shell (Sec. 3) the raw-condition variety (unit != 0) is therefore exactly the set of chi-only stage-L
jets (M26 Def. chijet) at axis-type points in normal form, in qexp's coordinates: every chi-only jet with W(0) != 0
arises from qexp's parametrisation, and every point of the variety with the solved c-jets is one. This is what the
existence-type facts (stage-9 covers, E_T points, "fails at stage 9", X40's closure) need; whether such a jet extends
to a solution is not claimed. The same argument applies to e50 (same rows, any non-zero-pivot elimination).
