# M27: statements and proofs

Evidence levels. Lemma F (Section 2) is proved: a hand argument whose inputs are exact polynomial identities over Q
verified by the scripts named (python-flint `fmpq_mpoly`), plus an independent exact check on the full nonlinear
equations. Theorem A (Section 3) is a proved implication from ONE finite statement (AX) about jets at an axis point;
(AX) itself is NOT proved (exact mod p: on slices, and with both parameters symbolic for one of its three parts: CLAIM,
Section 4). Sections 5-7 collect further structural facts with
their levels. Finite jets and formal solutions are not fields.

Notation: `swarm/M25/theorem.md` (Lemma 3). l = symmetry line (x-axis), sigma = rotation by pi about l. Line functions:
k = b'/b = F'/(2F), h = turning rate of B0, a (direction of u0: u0 = (e_par - a e_perp)/b), g = W/(2 k b^6), strain s:

    4 k s = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - (1 + a^2) g,                                                  (E0)

lambda = k + i h = c_1'/c_1, U = c_1 (u_c)'' = -i a'' + 2 i lambda a' + (lambda^2 - lambda')(1 - i a)  (U = 0 iff u restricted
to l is affine in x). An "axis-type point" of l is a point with a = 0 (u x B = 0 there: for a field with nested tori, the
crossing of l with the magnetic axis).

The level-1 and level-3 equations of M25's line system, as polynomials in the jets of (k, h, a, g):

    R1 = 0,     T11_re = T11_im = 0,     D11_re = D11_im = 0                                                   (L13)

(R1: 42 terms, the principal ODE; T11, D11: real and imaginary parts of (Delta T)_{1,0}, (Delta D)_{1,0} after the
elimination of gamma_5, about 1150-1500 terms each; exact over Q, file `swarm/M25/runs/stage6_real.pkl`, produced by
`swarm/M25/t13_stage6.py`). They hold on every segment of l on which an analytic stellarator-symmetric solution of E has
W != 0 and B != 0 (M25 Lemma 1, Proposition 2: T = 0 and D = 0 hold identically; the elimination of gamma_5 is
polynomial, and only powers of k and g were removed from the results, so (L13) holds wherever k g != 0, with no
condition on a).

## 1. The variables (m, a, s)

Let m be the complex function on l with m'/m = -i a'/(1 - i a) - lambda (m = u_c on l up to a constant factor:
u_c c_1 = 1 - i a). Then

    lambda = -i a'/(1 - i a) - m'/m,        U = (1 - i a) m''/m,                                               (1.1)

and g is recovered from (m, a, s) by (E0). So (k, h, a, g) <-> (m, a, s) (m up to a constant factor) is a bijection of
analytic line data, and

    u is "symmetric along l" (s = 0 and U = 0)   <=>   s = 0 and m'' = 0.

(Proof of (1.1): with mu = 1 - i a, U = mu'' - 2 lambda mu' + (lambda^2 - lambda') mu = c_1 (mu/c_1)'' and
(mu/c_1)'/(mu/c_1) = mu'/mu - lambda.)

**Fact 1 (exact identity over Q; `fx6_symmetric_identity.py`).** For an ARBITRARY function a(x), a complex function m
with m'' = 0 and s = 0, the functions (k, h, g) defined by (1.1), (E0) satisfy (L13) identically.
Verification: with q = 1/(1 + a^2), pi = m'/m (pi' = -pi^2) the jets of k, h, g are polynomials in (a, a', ..., a^(7), q,
Re pi, Im pi); substituting them into the five polynomials gives polynomials with 411 - 11089 terms which vanish
identically modulo q (1 + a^2) = 1. (Geometrically these are the line data of the fields invariant under a Killing field
K with K chi = 1: a(x) is the free function of that family. The identity is an independent exact check of M25's
polynomials on the whole symmetric family.)

## 2. Lemma F: unique continuation at an axis-type point

**Lemma F.** Let k, h, a, g be real-analytic on an interval I containing x0 and satisfy (L13) on I. Assume

    a(x0) = 0,      k(x0) != 0,      g(x0) != 0.

Define s by (E0) and U as above. If s and U vanish to second order at x0,

    s(x0) = s'(x0) = 0,     U(x0) = U'(x0) = 0,

then s = 0 and U = 0 identically near x0 (on I, if k has no zero on I).

No assumption on h(x0), on a'(x0), or on higher jets. Only the levels 1 and 3 of the line system are used.

Proof. Put X = x - x0. The polynomials (L13) are weighted homogeneous for the dilation weights (k, h: 1; g: 2; a: 0;
d/dx: 1) and s, U are homogeneous too, so we may assume k(x0) = 1 (replace f(x) by mu^w f(mu x), mu = k(x0)). Normalise
m(x0) = 1 and put p := m'(x0), h0 := h(x0), g0 := g(x0), a(x) = a_1 X + a_2 X^2 + ... . By (1.1) and (E0) at x0 (s(x0) = 0):
Re p = -1, Im p = -a_1 - h0, g0 = 2 a_1 + 4 h0.

Induction hypothesis (H_j), j >= 2: s = O(X^j) and m'' = O(X^j). By (1.1) the assumption of the lemma is (H_2). We show
(H_j) => (H_(j+1)); then all Taylor coefficients of s and m'' at x0 vanish and analyticity gives the claim.

(i) Comparison data. Let m_s := 1 + p X, s_s := 0, and let y_s = (k_s, h_s, a, g_s) be the line data defined by (m_s, a, 0)
(same function a). By Fact 1, y_s satisfies (L13). Write m = m_s + N, so N(x0) = N'(x0) = 0, N'' = m'' and, by (H_j),

    N = n X^(j+2) + O(X^(j+3))  (n = n_r + i n_i),      s = sig_0 X^j + sig_1 X^(j+1) + O(X^(j+2)).

(H_(j+1)) is the statement sig_0 = 0, n = 0.

(ii) The differences delta v := v - v_s of the jets. From (1.1): lambda - lambda_s = -(N/m_s)' m_s/m, so

    delta k = -Re (N/m_s)' + O(X^(2j+3)),   delta h = -Im (N/m_s)' + O(X^(2j+3)),   both O(X^(j+1));

from (E0): (1 + a^2) delta g = 2 (a dk)' + 4 (h_s dk + k_s dh) - 8 (k_s dk + h_s dh) a - 4 k_s s + O(X^(2j+1))
(dk = delta k, dh = delta h; the neglected terms are 4 dk dh, 4 (dk^2 + dh^2) a, 4 dk s). Hence for the i-th derivatives

    delta k_i, delta h_i = O(X^(j+1-i)),      delta g_i = O(X^(j+c-i)),   c = 0 in general, c = 1 if sig_0 = 0,          (2.1)

and each delta v differs from its part LINEAR in (N, s) by O(X^(2j+1-i)) (O(X^(2j+2-i)) if sig_0 = 0).

(iii) Expansion of the equations. For E in (L13): 0 = E(y) - E(y_s) = L_E + Rem_E, where
L_E := sum_v (dE/dv)(y_s) delta v^lin is the linearisation applied to the linear parts of (ii), and Rem_E collects the
terms of E(y_s + delta) of degree >= 2 in delta and the nonlinear corrections of (ii). By (2.1) and the monomials of the
five polynomials (`fx4_remainder.py`: minimum over the monomials of the sum of the two smallest orders of perturbed
variables):

    Rem_R1 = O(X^(2j-1)),  Rem_T11, Rem_D11 = O(X^(2j-3))   in general;
    Rem_R1 = O(X^(2j)),    Rem_T11, Rem_D11 = O(X^(2j-2))   if sig_0 = 0.                                              (2.2)

(iv) The lowest coefficients of L_E. They are computed exactly, as polynomials in (j, h0, g0, a_2, ..., a_7) with j an
indeterminate (`fx2_fuchs_sym.py`; N = n X^(j+2) + n' X^(j+3) + ..., s = sig_0 X^j + sig_1 X^(j+1) + ...; all a_i symbolic):

    R1     [X^(j-1)]:  4 (16 h0 + g0) j sig_0
           [X^j]    :  (...) sig_0 + 8 (8 h0^2 - 4 h0 g0 - 1)(j+1)(j+2) n_r + 4 (8 h0 + g0)(j+1)(j+2) n_i + 4 (16 h0 + g0)(j+1) sig_1
    T11_im [X^(j-2)]:  64 g0 h0 j (j-1) sig_0
    T11_re [X^(j-2)]:  16 g0 (64 h0^2 - 8 h0 g0 - 1) j (j-1) sig_0 + 32 g0 h0 (j-1) j (j+1)(j+2) n_r
           [X^(j-1)]:  (...) sig_0 + (...) n_r - 8 g0 j (j+1)(j+2) n_i - 16 g0 j (j+1) sig_1        (displayed at h0 = 0)
    D11_im [X^(j-3)]:  -64 g0 h0 j (j-1)(j-2) sig_0
           [X^(j-2)]:  (...) sig_0 - 8 g0 (24 h0^2 - 3 h0 g0 - 1)(j-1) j (j+1)(j+2) n_r
                       - 32 g0 h0 (j-1) j (j+1)(j+2) n_i - 64 g0 h0 (j-1) j (j+1) sig_1

and all lower coefficients vanish. The displayed coefficients do not depend on a_2, a_3, ... (only the coefficients
"(...)" of sig_0 and, in T11_re [X^(j-1)], of n_r do).

(v) Step A (sig_0 = 0 and n_r = 0). By (2.2), Rem_R1 = O(X^(2j-1)) and 2j - 1 > j - 1; Rem_T11, Rem_D11 = O(X^(2j-3))
and 2j - 3 > j - 2 because j >= 2. So the coefficients of X^(j-1) in R1 and of X^(j-2) in T11_im, T11_re, D11_im are
those of (iv):
  - 4 (16 h0 + g0) j sig_0 = 0 and 64 g0 h0 j (j-1) sig_0 = 0. Since g0 != 0, either h0 != 0 or 16 h0 + g0 = g0 != 0: sig_0 = 0.
  - if h0 != 0: T11_re [X^(j-2)] gives 32 g0 h0 (j-1) j (j+1)(j+2) n_r = 0, so n_r = 0;
    if h0 = 0: D11_im [X^(j-2)] reduces to 8 g0 (j-1) j (j+1)(j+2) n_r = 0, so n_r = 0.
Step B (n_i = 0). Now sig_0 = 0, so (2.2) gives Rem_R1 = O(X^(2j)), Rem_T11, Rem_D11 = O(X^(2j-2)), and 2j > j,
2j - 2 > j - 1 (j >= 2). With sig_0 = n_r = 0:
  - R1 [X^j]:  4 (j+1) [ (8 h0 + g0)(j+2) n_i + (16 h0 + g0) sig_1 ] = 0;
  - if h0 != 0: D11_im [X^(j-2)]:  -32 g0 h0 (j-1) j (j+1) [ (j+2) n_i + 2 sig_1 ] = 0;
    if h0 = 0: T11_re [X^(j-1)]:   -8 g0 j (j+1) [ (j+2) n_i + 2 sig_1 ] = 0.
In both cases 2 sig_1 = -(j+2) n_i, and the first equation becomes
4 (j+1)(j+2) n_i [ (8 h0 + g0) - (16 h0 + g0)/2 ] = 2 g0 (j+1)(j+2) n_i = 0, so n_i = 0 (g0 != 0).
Hence sig_0 = 0 and n = 0: (H_(j+1)).  QED

Machine verification of the inputs.
1. Fact 1: `fx6_symmetric_identity.py` (exact; all five polynomials vanish identically on the symmetric family).
2. Coefficients (iv): `fx2_fuchs_sym.py --K 2 --C 1 --NA 6` and `--K 3 --C 2 --NA 7` (exact; j, h0, g0 and all a_i that can
   occur are indeterminates; logs `runs/fx2*.txt`, pickles `runs/fx2*.pkl`); `fx5_h0zero.py` prints the case h0 = 0.
   Independent first implementation with rational backgrounds and j symbolic: `fx1_fuchs.py`. `fx7_assert.py` compares
   every coefficient used above with the fully symbolic output and checks which unknowns occur at each order used
   ("ALL OK"); `lemmaF_check.sh` runs all the checks of this list.
3. Remainder orders (2.2): `fx4_remainder.py` (exact, from the monomials).
4. End-to-end check on the NONLINEAR equations (`fx3_check.py`, exact rationals): for random rational (h0, g0, a_2, ...),
   random n, n', sig_0, sig_1 and j = 2, 3, 4, 6, 7, the data (m_s + n X^(j+2) + n' X^(j+3), a, sig_0 X^j + sig_1 X^(j+1))
   are inserted in (1.1), (E0) and in the five polynomials: the lowest non-zero Taylor coefficients of the results are
   exactly the values of (iv) (both steps), and all lower ones vanish.

Remarks. 1. The induction cannot start at j = 1: the factor j (j-1) kills the level-3 information, and by the pointwise
computations the vanishing of s and U at an axis-type point to first order genuinely needs level 5 (Section 4).
2. The indicial factors are universal ((j-2)(j-1)j(j+1)(j+2) and sub-products): there is no resonance depending on the
axis parameters (h0, g0), and the only non-degeneracy conditions are k(x0) g(x0) != 0, i.e. F' != 0 and W != 0 at the
point. 3. At a point with a != 0 the same computation gives no conclusion at leading order (the coefficients are
different); the axis-type point is special because the level-3 pivots s a, h a vanish there to first order only.

## 3. Theorem A: the elliptic-axis case from one pointwise statement at the axis crossing

**(AX)** (finite statement; the only unproved input). Consider the pointwise line system at an axis-type point: k = 1,
a = 0, real parameters (h, g, s) with g != 0 (in X27's normal form: second jet (a, h, k, r, t) = (0, h, 1, h - g/2,
2s - h + g/2), W = 2g). Every real solution of the conditions of nominal stage <= 10 (equivalently: every real
invariant stage-10 jet over such a second jet) has

    s = 0,     s' = 0,     U = 0,     U' = 0       at the point

(s', U, U' are polynomials in the jets of stage <= 6 of the line functions).

**Theorem A.** Assume (AX). Let (chi, u) be a real-analytic stellarator-symmetric solution of E on a connected open set V
containing a segment I of l, and let x0 in I be an axis-type point (u x B = 0 at x0) with B != 0, F' != 0 and W != 0 at
x0. Then u is a Killing field on V.
Consequently, under the hypotheses of M24's Theorem 1 (closed axis, C^2 witness, definite transverse Hessian of the
flux function, stellarator symmetry) (AX) alone implies that no such field exists: the statements (P), (B) of M24,
respectively (P_G), (U), (S) of M25, are not needed.

Proof. Shrink I so that B != 0, F' != 0, W != 0 on I. Then k, g != 0 on I, the witness is u = grad F x grad G / W, the
line functions k, h, a, g are real-analytic on I (M25 Lemma 3), and (L13) holds on I (M25 Propositions 2, 4, 5: the
equations are the components of T = 0, D = 0; R1, T11, D11 are obtained from them by the polynomial elimination of
gamma_5 and by removing the factors g, k^2 g^4, k^3 g^4 respectively, and nothing else: `swarm/M25/t13_stage6.py`,
rerun here on a scratch copy with identical output). a(x0) = 0. The 10-jet of (chi, u) at x0 in normal
form is a real invariant stage-10 jet over an axis-type second jet with W != 0, and the jets of the line functions at
x0 satisfy all conditions of nominal stage <= 10; by (AX): s = s' = 0, U = U' = 0 at x0. Lemma F: s = 0 and U = 0 on I.
So S_u = 0 on I and u restricted to I is affine, i.e. S_u = O(rho^2) on I (M22 Proposition 2), and M22's Corollary 3
(F is not constant on I) gives that u is Killing on V.
For M24's Theorem 1: Steps 0 and 1 of its proof give exactly this situation with x0 the crossing of l with the axis
(W != 0 on the axis by M24's Lemma N (a), F' != 0 at x0 by X27's Lemma A, analyticity and anti-invariance of u by
Lemma N (b)); then u is Killing near the axis, which contradicts the definite Hessian (M24 Lemma K).  QED

Remarks. 1. Theorem A does not need a definite Hessian: only W != 0 at the crossing (in M22's Proposition 6 (b):
Q_perp,perp != 0). With "the axis is a strict extremum set of psi" instead of definiteness, Lemma K again gives a
contradiction. What Theorem A does not cover is a crossing with W(x0) = 0 (dG = 0 at the crossing), where M24's
Theorem 2 still needs its other statements.
2. (AX) has three parameters (h, g, s) for its first assertion and two (h, g) for the others, against four parameters
and seven unknowns for (P_G). In M25's cluster list the first assertion is job AX.
3. In the adapted variables of Section 1 (a = a_1 X + a_2 X^2 + ..., m = 1 + p X + n_2 X^2 + ..., s = s_0 + s_1 X + ...)
(AX) reads: (i) s_0 = 0; (ii-a) s_0 = 0 => n_2 = 0 (U(x0) = 0); (ii-b) s_0 = n_2 = 0 => s_1 = 0, n_3 = 0. By Lemma F the
conclusion of (ii-b) gives everything. (ii-b) is a ONE-unknown problem after linear elimination and holds, mod p, with both
parameters symbolic already at nominal stage 9 (Section 4); (i) and (ii-a) need nominal stage 10.

## 4. Evidence for (AX) (CLAIM level: exact arithmetic mod p; slices, and one part with both parameters symbolic)

- s = 0: M25 (`result.md` Section 5): unit ideal at nominal stage 10 on the slice (h, g, s) = (3, 5, 7), and with s
  symbolic for (h, g) = (3, 5) (65521; guards s, s + 2h, the latter checked separately). Not unit at nominal stage 9.
  One instance is exact over Q: X29's accepted exclusion of the second jet (a, h, k, r, t) = (0, 1, 1, 2, 1), i.e.
  (h, g, s) = (1, -2, 3/2), at stage 10 (dual certificate over Q); M25's engine reproduces it (unit at nominal stage 10,
  not at 9), a cross-check of the engine against the (chi, u) jet model at an axis-type point.
- s' = U = U' = 0 given s = 0: `ax1_axis_orders.py` / `ax1_run.sh`: at nominal stage 10 the conditions are consistent
  (3-element Groebner basis) and ALL Taylor coefficients s_1..s_6, U_0..U_5 at the point lie in the radical, for
  (h, g) = (3, 5), (1, 6), (-1, -6), (2, 10), (5, -3) at p = 65521 and (except the first) p = 32009
  (`runs/ax_slices_L10.txt`). This is what Lemma F predicts once s_0 = s_1 = U_0 = U_1 = 0: at nominal stage L the
  level-1 equation is available to x-order L - 5 and the level-3 equations to x-order L - 7.
  With the levels <= 3 alone nothing is forced at nominal stages 9, 10: the start of the induction uses level 5. (The
  level <= 3 system (L13) alone has non-symmetric jets at an axis-type point with s(x0) = U(x0) = 0 through nominal stage
  13 at least, with a_2, a_3, ... determined instead of free: `ax4_adapted_par.py --n2zero 1 --elim 1 --maxlevel 3`.)
- Both parts on more slices (`ax_sweep.sh`, `runs/ax_sweep.txt`): part (ii) on 13 pairs (h, g), among them h = 0, 16h + g = 0,
  8h + g = 0, g = 4h (a'(x0) = 0), 10 of them at two primes, and on the 8 guard points of the sub-case below (4 mod each
  prime): all five targets in the radical; part (i) on 30 triples at two primes and on 4 triples of the locus s = -2h (a
  parameter guard of M25's job AX): unit.
- Adapted variables (a_j, s_j, n_j: Taylor coefficients of a, s and m = u_c at the point; `ax3_adapted.py`): on the slice
  (h, g) = (1, 6) the ideal of the nominal-stage-10 conditions with s(x0) = 0 IS the linear ideal (s_1, .., s_6, n_2, .., n_7):
  exactly the symmetric jets, reduced.
- Lemma F re-derived by M25's pointwise engine (independent code): with the levels <= 3 only and (H_2) imposed, the ideal at
  nominal stage L = 9, 10, 11 is the linear ideal (s_2..s_(L-4), n_4..n_(L-3)) for (h, g) = (1, 6); for (0, 5) it is
  (s_2..s_(L-5), nr_4..nr_(L-3), ni_4..ni_(L-4), s_(L-4) + (L-3) ni_(L-3)), the relation 2 sig_1 = -(j+2) n_i of the proof.
- **Sub-case U(x0) = 0 of part (ii), BOTH parameters symbolic** (`ax8_lazy.py --n2zero 1`, p = 65521): after the linear
  elimination one unknown is left, s_2 (n_3 is a multiple of it, s_1 = 0), every condition is s_2 times a cofactor, and at
  nominal stage 9 already s_2 lies in the radical (msolve `[1]`, 22 s) for all (h, g) outside the guards
  g, h, 16h + g, 8h + g, 192 h^3 - 72 h^2 g - 17 h g^2 - g. On the guard lines: h = 0: all targets vanish identically;
  8h + g = 0: `[1]`; 16h + g = 0: not decided at stage 9 (the slice (1, -16) is decided at stage 10).
  So, mod p and for generic (h, g): s(x0) = 0 and U(x0) = 0 already imply the hypothesis of Lemma F.
  Both primes (65521, 32009) for the generic part and the loci h = 0, 8h + g = 0, C3 = 0 (`axb_loci.sh`, `runs/axb_loci.txt`);
  the sub-guard points on the guard lines (the points where they meet C3 = 0: h^2 = 1/40 on 8h + g = 0 and h^2 = 1/188 on
  16h + g = 0; four points mod 65521) are decided on slices. On the line 16h + g = 0 at stage 10
  (`ax9_post.py --n2zero 1 --g0 '*-16'`): target s_1 `[1]` (149 s, 2.3 GB); then, with the relation s_1 = 0 added to the
  system, target s_2 `[1]` (2 s); same at 32009, where the guard points are decided on slices too. So this sub-case is decided
  for ALL (h, g) with g != 0, at both primes.
- Independent model: in the (chi, u) jet model of X29 / M22 (`xu_point_s0.py`, a copy of M22's `point_s0.py`; no line
  conditions) the Killing 2-jet (alpha_y = alpha_z = 0, i.e. U(x0) = 0) lies in the radical at stage 10 over the axis-type
  zero-strain second jets (0,1,1,-2,2), (0,-1,1,2,-2) (p = 32003) and (0,2,1,-3,3) (p = 65521), and not at stage 9
  (`runs/xu_point_s0.txt`): the same answers as M25's engine, at the same stages.
- Parametric versions of the remaining parts (U(x0) = 0 itself, and s(x0) = 0): NOT decided. Generated locally for part (ii)
  (`ax9_post.py`: 25 conditions in 11 variables, guards g, h, 8h + g); msolve needs more than the lane's 3 GB even on a
  one-parameter line (g = 6, any order of the three targets): cluster jobs AXP2, AXP1, AX (`cluster/README.md`).
- Characteristic zero: none of the above is certified over Q. An exact run on one slice of the independent model did not
  finish (`xu_exactQ.py`, `runs/xuQ_rab.txt`).

## 5. The line statements (U) and (S) depend on the levels 1 and 3 only (CLAIM, slices)

- Umbilic line (h = 0 identically, s g a k != 0). EXACT (over Q, `u4_C8.py`): on h = 0 the four level-3 equations are
  linear in (g''', k''', g'') of rank 3 and consistent, so that k''' = Nk/Delta, g'' = Ng/Delta AND g''' = N3/(s g k Delta)
  are functions on the phase space (k, k', k'', g, g', a, s) (Delta = a^2 k^2 Delta_0, Delta_0 of 96 terms; Nk, Ng, N3: 806,
  483, 1850 terms). The compatibility g''' = X(g'') along the flow X is a non-trivial condition C8 = 0, C8 irreducible with
  32799 terms (degree 46). So levels 1, 3 are NOT a free flow on the umbilic line (correction to the remark after
  Proposition 5 of M25's theorem.md); C8 is the single condition seen by M25's engine at nominal stage 8.
  CLAIM (mod p, slices): with the levels <= 3 alone the solution set over a fixed (a, g, s) has dimension 2, 1, 0 at
  nominal stages 8, 9, 10 and is empty at nominal stage 11 (4 slices x 2 primes, `u3_umb_dim.py`, `runs/sweep_ml3.txt`).
- Zero-strain line, non-symmetric sub-branch (U_re != 0 with M25's automatic guards): with the levels <= 3 alone the
  conditions on (k', U_re, k'') are 1, 3, 8, 13 at nominal stages 8, 9, 10, 11 and the ideal is the unit ideal at
  nominal stage 11 (one slice, `s2_s0a.py`). Same mechanism (h'' and h''' are both determined at level 3).
So both line statements are statements about the five explicit ODEs (L13).

## 6. Self-similar line solutions (CLAIM, mod p, all constants as unknowns)

Ansatz lambda = Lam/x, gamma_m = Gam_m/x^(m-1) (k, h ~ 1/x, g ~ 1/x^2, a constant; fixed points of the dilation-reduced
flow; the fields invariant under a dilation combined with a rotation about l). Every generator T^k_p, D^k_p of the line
system becomes a polynomial in the constants (`ss1_selfsimilar.py`, exact over Q). With all generators of actual stage
<= 7 (16 equations with their conjugates) and the guard k g a (1 + a^2) s != 0 the ideal in the real constants
(k x, h x, a, g x^2) and gamma_5, gamma_7 is the unit ideal mod 65521 (`ss2_solve.py`): no self-similar line solution with
non-zero strain. With the levels 1, 3 alone such solutions exist (fixed points of the generic flow), and without the
strain guard the symmetric self-similar solutions remain.

## 7. The complex exceptional locus 4h^2 + k^2 = 0

(lambda - 3 lambdabar)(3 lambda - lambdabar) = -4 (k^2 + 4 h^2). M24's helicoid ODE (Lemma ODE) reads in the line variables

    lambda' = lambda^2 (3 lambdabar - lambda)/(lambda + lambdabar)

(c_1 = v1/(x - x0) + v2 with v1.v2 = 0 gives lambda' + lambda^2 = c_1''/c_1 = 4 lambda^2 lambdabar/(lambda + lambdabar)). So the
locus where M22 / M24 found complex exceptional jets is the locus where the helicoid value of lambda' (or of its
conjugate) vanishes. Along a line it would mean c_1 = const conj(c_1)^3, hence |c_1| constant for real data, i.e. k = 0:
this is the "positivity" behind the absence of real points. All complex exceptional points known (M22 R(9); M24 B(9) on
a = 0, where r = h means g = 0; M26 (S0)) lie in W = 0 strata; on W != 0 the zero-strain statement holds at h = +- i/2 on
the slice tested (`e1_s0_complex.py`, CLAIM).
Hand identity used: the coefficient of w in G is G_10 = -(1/4) conj(Q) c_1^2 conj(c_1) with
Q := lambda^2 - 4 lambda lambdabar - 2 lambdabar^2 + lambda' + 2 lambdabar' - 24 conj(gamma_3) = 2 g (a + i), so W = 0 on l iff
Q = 0 (c_3 determined by c_1).
