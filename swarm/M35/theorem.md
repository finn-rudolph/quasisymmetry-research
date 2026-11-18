# M35: the line system with pressure and its Lemma F: statements and proofs

Evidence levels. Sections 1-4 are proved in the sense of the swarm: hand arguments whose inputs are exact polynomial
identities over Q produced and asserted by the scripts named (python-flint `fmpq_mpoly`; regression driver
`lemmaFp_check.sh`). The inputs are: the conditions E4, E6 (Proposition 1; their derivation is machine algebra, checked
(i) against M25's vacuum R1, (ii) on the whole Killing family, (iii) by the engine's own residual assertions, (iv) by
an independent Cartesian sympy computation, Section 6), Fact 1_p, the linearisation, the indicial table and the
remainder orders. Section 5 (Theorem A_p) is a proved implication from ONE finite statement (AX_p), which is NOT
proved and has no evidence yet beyond what Section 7 records. Jets are not fields.

## 0. Setting and normalisation

One-system of the guide (class (b)): curl B = -u_o - D(p) B, u_o = (C(p) B + grad p x B)/F, div B = 0, B.grad p = 0,
F = |B|^2, with C(p) != 0. Put psi := int dp/C(p), u := u_o / C(p), P(psi) := C (as a function of psi), l(psi) := D. Then

    curl B = -P(psi) u - l(psi) B,     F u = B + grad psi x B,     div B = 0,     B.grad psi = 0,                 (S)

u.B = 1, B x u = grad psi, P = dp/dpsi. Vacuum is P = l = 0: (S) is then the (chi, u) system E of the guide with its
flux function. On solutions u(F) = 0 (M19's identity: u.grad F is a combination of the equations and of the divergence
of the first). With c(psi) := exp(int l dpsi), v := c(psi) u is the V(B)-normalised witness of M26 Lemma P1
(div v = 0, S_v B = 0, [v, B] = 0), and S_u B = -(l/2) grad psi. Symmetric solutions: v a Killing field.

Stellarator symmetry about l (the x-axis), sigma(x, y, z) = (x, -y, -z): psi o sigma = psi, sigma_* B = -B. Complex
normal coordinate w = y + iz; beta := B_y + i B_z (even in w), B_x (odd), psi (even). On l: c_1 := B_y - i B_z,
b = |c_1|, e_par = B/b, e_perp = e_x x e_par (M25's conventions), and the line functions

    lambda := c_1'/c_1 = k + i h,     a := -psi_0' (so u = (e_par - a e_perp)/b on l),     q := (1/4) Lap_perp psi on l,
    P~_j := P^(j)(psi_0(x))/b^2,      l_j := l^(j)(psi_0(x)),      K := k - a P~_0 = (p + F/2)'/F

(' = d/dx; psi_0 = psi on l). d/dx P~_j = -a P~_(j+1) - 2 k P~_j and d/dx l_j = -a l_(j+1): the profile data enter
through a polynomial derivation, regular where a = 0. Derived functions (exact, `v0_look.py`, `plib.py`):

    g := W/(2 k b^6):   (1 + a^2) g = 2 k' a - 4 h^2 a - 4 h a (P~_0 + l_0) - 2 a a' P~_0 - 8 K q + a^2 (4 a P~_0^2 + 4 K P~_0 + 2 a P~_1),
    s_u := -b S_u(e_x, e_perp) = h + a'/2 + 2 q - K a + (1 - a^2) P~_0 / 2 + l_0 / 2,
    s^ := -b S_v(e_x, e_perp)/c = s_u - l_0 a^2 / 2 = h + a'/2 + 2 q - K a + (1 - a^2)(P~_0 + l_0)/2,              (E0_p)
    b S_u(e_x, e_par) = a l_0 / 2,       m_v := c u_c on l (u_c = u_y + i u_z = (1 - i a)/c_1),
    m_v'/m_v = -a l_0 - i a'/(1 - i a) - lambda.                                                                    (1.1_p)

In vacuum these are M25's Lemma 3 and M27's (1.1). On l the strain of v has the single component s^ (parity,
S_v B = 0, tr S_v = 0), and v restricted to l is affine in x iff m_v'' = 0. So (M26 Proposition 33 (c), valid with
pressure): S_v = O(rho^2) on a segment of l iff s^ = 0 and m_v'' = 0 there. At a = 0: g = -8 K q and W = 2 k g b^6.

## 1. Proposition 1: the line system with pressure

Let (B, psi; P, l) be a real-analytic stellarator-symmetric solution of (S) near a segment I of l with B != 0 and
K != 0 on I. Write beta = sum beta_pq w^p wbar^q, B_x = sum b_pq w^p wbar^q, psi = sum psi_pq w^p wbar^q (coefficients
functions of x). In the gauge c_1 = 1 at the point considered (all coefficients are c_1^A cbar_1^B times invariants;
covariant derivative d/dx + A lambda + B lambdabar):

(a) (Slaving.) Every coefficient is a polynomial in the jets of the line functions (lambda, a, q; P~_j, l_j), in
    Q := 1/(1 + a^2) and in 1/K. Level by level (level = normal degree n of the unknown coefficients):
    - n odd: b_pq (p + q = n) from the components of the perpendicular current equation at degree n - 1 (constant
      pivots); the remaining components are multiples of the conditions of level n - 1;
    - n even: psi_pq from (B.grad psi)_(n-1) up to q_n := psi_(n/2, n/2) (constant pivots); beta_pq, p >= 1, from
      (div B)_(n-1) and the parallel current equation (constant pivots); beta_(0,n) from the w^(n-1) coefficient of
      Qn := (F u).grad F (pivot n kappa, kappa := 1 - i a, never zero); for n >= 4, q_n from the imaginary part of the
      w^(n/2) wbar^(n/2-1) coefficient of Qn, in which q_n has the coefficient 2 n i K exactly (n = 4, 6; pivot K);
    - n = 2: q_2 = q is free; level 2 has no condition.
(b) (Conditions.) The remaining coefficients of Qn at degree n - 1 are n - 3 real differential-polynomial conditions on
    the line functions, for n = 4, 6, 8, ...: 1, 3, 5, ... conditions, as in vacuum. In closed form (exact over Q):
        level 4 ("normal order 1"):  E4 = 0                 (424 terms; jets K, k', k'', h, h', a, a', a'', q, q', P~_0..2, l_0, l_1, Q)
        level 6 ("normal order 3"):  E6_re32 = E6_re41 = E6_im41 = 0     (16771, 17145, 11911 terms; degree 2, 2, 1 in 1/K)
    (E4 = Re Qn_(2,1); E6_re32 = Re Qn_(3,2); E6_re41 + i E6_im41 = Qn_(4,1), after the substitutions of (a)).
    They hold on I for every solution as above; no assumption on W, g, h or a (only K != 0).
(c) (Vacuum limit.) For P = l = 0 and q expressed by g: E4 (1 + a^2)^2 k^3 = -(1/32) k (1 + a^2)^2 R1, where R1 is M25's
    principal ODE (42 terms). So the first-order (B, psi) system reproduces M25's level-1 equation, without the
    hypothesis W != 0 of the chi-only derivation.

Proof. (a), (b): the equations used are the components of (S) multiplied by F or i, and Qn = F u(F), which vanishes on
solutions. At each step the top-degree unknowns enter linearly with the stated coefficient, so they are uniquely
determined; `pline.py` performs these steps in the differential ring Q[jets][Q, 1/K] and then RECOMPUTES every
equation of the level and asserts that the solved components vanish identically (`verify=True`); the coefficient of
q_n is asserted to be purely imaginary and equal to a constant times K (8 K, 12 K). For an actual solution the
coefficients satisfy all components, hence coincide with the constructed ones, hence the remaining components
vanish. (c): `v1_vacuum.py` (exact; M25's R1 from `swarm/M25/runs/stage6_real.pkl`).  QED

Counting: the free functions on l are lambda (2 real), a, q and the two profiles: vacuum's four (k, h, a, g) plus the
profiles, in agreement with M19 / X32 (kernel of each level = vacuum + 2).

## 2. Fact 1_p: the Killing family

For ARBITRARY functions a(x), ARBITRARY profiles P, l, and m_v with m_v'' = 0, the line data defined by (1.1_p) and
s^ = 0 (which gives q by (E0_p)) satisfy E4 = 0 and the three E6 = 0 identically.
Verification (`v2_symfam.py`, exact): in the ring S = Q[a_j, pr, pi, P~_j, l_j, Q] (pi_v = pr + i pi = m_v'/m_v,
pi_v' = -pi_v^2) the jets of (k, h, q, K) are polynomials and the four conditions (cleared of 1/K) reduce to 0 modulo
Q (1 + a^2) = 1; the control q -> q + 1 does not. (These are the line data of the equilibria with a Killing
V(B)-witness: Grad-Shafranov solutions with Cauchy datum psi_0 on l and arbitrary profiles; X32's zero-strain theorem.)

## 3. The linearisation about the Killing family (closed form)

Perturb Killing data by m_v -> m_v (1 + nu), s^ -> sg, with a(x) and the profile functions of psi fixed. Then
b = c |1 - i a| / |m_v| changes: delta log b = -Re nu, delta P~_j = 2 P~_j Re nu; delta lambda = -nu';
delta K = -nu_r' - 2 a P~_0 nu_r; 2 delta q = sg + nu_i' + a delta K - (1 - a^2) P~_0 nu_r. Put

    M := nu'' + 2 pi_v nu'      (= N''/m_v for N = m_v nu;   M = 0 iff the perturbed m_v is affine).

**Proposition 3 (`lin.py`, exact).** For each condition E, K^e times its linearisation is a linear differential
operator in (M, sg) alone, with coefficients in S:

    L_E = sum_r ( al_r Re M^(r) + be_r Im M^(r) + ga_r sg^(r) ),

of order 0 in M and 1 in sg for E4 (39, 40, 119, 30 terms), order 2 in M and 3 in sg for E6_re32, E6_re41, order 2
and 2 for E6_im41 (coefficients up to 7052 terms). The absence of nu and nu' terms (asserted) is the invariance under
a change of the Killing field. In vacuum, L_E4 is M25's Proposition 4 (b).

## 4. Lemma F_p: unique continuation at an axis-type point with pressure

**Lemma F_p.** Let the line functions (lambda, a, q; P~_j, l_j) be real-analytic on an interval I containing x0,
coming from analytic profiles P, l as in Section 0, and satisfy E4 = 0 and the three E6 = 0 on I. Assume

    a(x0) = 0,      K(x0) != 0 (equivalently k(x0) != 0),      g(x0) != 0 (equivalently q(x0) != 0).

Define s^ by (E0_p) and m_v by (1.1_p). If

    s^(x0) = s^'(x0) = 0     and     m_v''(x0) = m_v'''(x0) = 0,

then s^ = 0 and m_v'' = 0 identically near x0. No assumption on h, on the profiles (their values and all their
derivatives at the axis are arbitrary real numbers), or on higher jets.

Proof. X := x - x0. The conditions are weighted homogeneous (weights K, k^(i), h^(i), q^(i): 1 + i; a^(i): i;
P~_j, l_j: 1 + j; Q: 0; asserted in `rem.py`), so by a dilation K(x0) = 1; all quantities depend on m_v only through
pi_v = m_v'/m_v, so m_v(x0) = 1. Put h0 := h(x0), g0 := g(x0), p0 := P~_0(x0), l0 := l_0(x0), c0 := p0 + l0,
hh := h0 + c0/2 (c0 = -J.B/|B|^2 on the axis), a(x) = a_1 X + a_2 X^2 + ..., p := m_v'(x0). At x0: Re p = -1,
Im p = -a_1 - h0, and s^(x0) = 0 with g0 = -8 q(x0) gives a_1 = g0/2 - 2 hh.

Hypothesis (H_j), j >= 2: s^ = O(X^j) and m_v'' = O(X^j). The assumption is (H_2). We show (H_j) => (H_(j+1)).

(i) Comparison data y_s: m_s := 1 + p X, s^_s := 0, the same a(x) and the same profile functions. By Fact 1_p, y_s
satisfies the four conditions. nu := m_v/m_s - 1 = O(X^(j+2)), M = nu'' + 2 pi_s nu' = m_v''/m_s, and

    s^ = sum_t s_t X^(j+t),      M = sum_t (mr_t + i mi_t) X^(j+t).        (H_(j+1)) <=> s_0 = mr_0 = mi_0 = 0.

(ii) Orders of the differences y - y_s of the jets: k^(i), h^(i): O(X^(j+1-i)); K: O(X^(j+1)); P~_j: O(X^(j+2));
q^(i): O(X^(j-i)), and O(X^(j+1-i)) if s_0 = 0; a, l_j, Q: unchanged. Each differs from its part linear in (nu, sg)
by O(X^(2j+3-i)) (P~_j: O(X^(2j+4))).

(iii) For each condition E: 0 = E(y) - E(y_s) = L_E[M, sg] + Rem_E, and from the monomials of the four polynomials
(`rem.py`, exact; the minimum over the monomials and over pairs of perturbed factors, with a = O(X)):

    Rem_E4 = O(X^(2j-1)),   Rem_E6 = O(X^(2j-3))   in general;      Rem_E4 = O(X^(2j)),   Rem_E6 = O(X^(2j-2))   if s_0 = 0.    (4.1)

(iv) The lowest coefficients of L_E at the crossing, computed exactly with j and ALL background parameters
(h0, g0, p0, l0, a_2..a_12, p_1..p_11, l_1..l_11) as indeterminates (`cross.py --NA 12 --NP 11`; asserted in
`fz2_lemma.py`); "(*)" are coefficients that also involve a_2 and are not needed:

    E4      [X^(j-1)]:  -(1/8)(16 hh + g0) j s_0
            [X^j]    :  -(1/8)(8 hh + g0) mi_0 - (1/4)(8 hh^2 - 4 hh g0 + 4 hh c0 - 1) mr_0 - (1/8)(16 hh + g0)(j+1) s_1 + (*) s_0
    E6_re32 [X^(j-3)]:  (1/192)(32 hh + g0) j (j-1)(j-2) s_0
            [X^(j-2)]:  (1/192) j (j-1) [ (16 hh + g0) mi_0 + 2 (32 hh^2 - 7 hh g0 + 8 hh c0 - 2) mr_0 + (32 hh + g0)(j+1) s_1 ] + (*) s_0
    E6_re41 [X^(j-3)]:  -(1/8) hh j (j-1)(j-2) s_0
            [X^(j-2)]:  -(1/64) j (j-1) [ 4 hh mi_0 + (24 hh^2 - 3 hh g0 + 4 hh c0 - 1) mr_0 + 8 hh (j+1) s_1 ] + (*) s_0
    E6_im41 [X^(j-2)]:  -(1/12) hh j (j-1) mr_0 + (*) s_0
            [X^(j-1)] at hh = 0:  (1/384) j [ (g0 p0 + 3 g0 l0 + 8) mi_0 + (g0 p0 + 3 g0 l0 + 16)(j+1) s_1 ] + (*) mr_0 + (*) s_0   (no mr_1)

and all lower coefficients vanish. Two determinants (exact):

    D4 := det of [re32, re41, im41 at X^(j-2); E4 at X^j] in (mi_0, mr_0, s_0, s_1)
        = g0 hh^2 j^3 (j-1)^3 (j+1) Phi / 1769472,     Phi(j = 2) = 4 (80 hh + 3 g0)      (D4 does not involve a_2);
    D3 := det of [re32, re41, im41 at X^(j-2)] in (mi_0, mr_0, s_1) = -g0 hh^2 j^3 (j-1)^3 (j+1) / 36864.

(v) Step A: s_0 = 0. By (4.1) the coefficients of E4 at X^(j-1), X^j and of the E6 at X^(j-3), X^(j-2) are those of
(iv) (2j - 1 > j and 2j - 3 > j - 2 for j >= 2).
  - j >= 3: (16 hh + g0) s_0 = 0 and hh s_0 = 0 (E4 at X^(j-1), E6_re41 at X^(j-3)); since g0 != 0 not both factors
    vanish: s_0 = 0.
  - j = 2: if 16 hh + g0 != 0, s_0 = 0 by E4 at X^1. If 16 hh + g0 = 0, then hh != 0 and 80 hh + 3 g0 = 32 hh != 0,
    so D4 != 0 and the four equations give s_0 = 0 (and mi_0 = mr_0 = s_1 = 0).
Step B: mr_0 = mi_0 = 0. Now s_0 = 0, so by (4.1) also the coefficients of the E6 at X^(j-1) are those of (iv)
(2j - 2 > j - 1).
  - hh != 0: D3 != 0, so the three E6 at X^(j-2) give mi_0 = mr_0 = s_1 = 0.
  - hh = 0: E6_re41 at X^(j-2) is (1/64) j (j-1) mr_0 = 0, so mr_0 = 0; E6_re32 at X^(j-2) is
    (1/192) g0 j (j-1)(mi_0 + (j+1) s_1) = 0, so mi_0 = -(j+1) s_1; E6_im41 at X^(j-1) becomes (1/48) j (j+1) s_1 = 0.
    So s_1 = 0 and mi_0 = 0.
Hence (H_(j+1)). All Taylor coefficients of s^ and m_v'' at x0 vanish; by analyticity s^ = 0 and m_v'' = 0 near x0.  QED

Machine verification of the inputs (all exact over Q; `lemmaFp_check.sh` runs them):
1. `pline.py 6`: the conditions, with the residual assertions of Proposition 1.
2. `v1_vacuum.py`: vacuum limit = M25's R1. `v2_symfam.py 6`: Fact 1_p.
3. `lin.py 6`: Proposition 3 with the Killing-invariance assertion.
4. `cross.py --K 3 --C 2 --NA 12 --NP 11 --tag crossF` and `fz2_lemma.py crossF_K3_NA12_NP11_v0.pkl`: the table (iv), the
   unknowns occurring at each order used, D4, D3 and the case hh = 0 ("LEMMA F_p TABLE: ALL OK").
5. `rem.py`: (4.1).
6. End-to-end on the NONLINEAR conditions (`fz3_check.py`, exact rationals): for random rational parameters
   (h0, g0, p0, l0, a_n, p_n, l_n), random nu0, nu1, sig0, sig1 and j = 2, 3, 4, 5, 6, the data
   (m_s (1 + nu0 X^(j+2) + nu1 X^(j+3)), a, sig0 X^j + sig1 X^(j+1)) are inserted in the four closed-form polynomials:
   below the orders (4.1) the Taylor coefficients of the results equal the table (iv), and all lower ones vanish
   (both with sig0 != 0 and with sig0 = 0).

Remarks. 1. The table is M27's vacuum table with h0 replaced by hh = h0 + (p0 + l0)/2 in the leading terms, plus the
terms 4 hh c0, 8 hh c0 in the coefficients of mr_0 (mr_0 + i mi_0 = (j+1)(j+2) n in M27's notation). The indicial
factors j (j-1)(j-2), j (j-1), j are again universal: the singular point a = 0 is regular, without resonances depending
on the axis parameters OR ON THE PROFILES; the only non-degeneracy conditions are K(x0) g(x0) != 0, i.e. (at the
crossing) F' != 0 and W != 0. Pressure does not create an irregular or resonant point.
2. The induction cannot start below j = 2 (the factors j (j-1) kill the level-3 information, and (4.1) fails).
3. The derivation of the conditions does not divide by W or g (only by K and 1 - i a). So in vacuum (P = l = 0) the
same conditions hold across zeros of g and on lines with g = 0 identically, where the chi-only form degenerates.

## 5. Theorem A_p: the elliptic-axis case with pressure from one pointwise statement

**(AX_p)** (finite statement; open). Adapted Taylor data at an axis-type point x0 of l (X = x - x0; K(x0) = k(x0) = 1
by scaling, m_v(x0) = 1):

    a = a_1 X + a_2 X^2 + ...,   s^ = s0 + s_1 X + ...,   m_v = 1 + p X + (nr_2 + i ni_2) X^2 + ...,
    P~^(n)(psi_c) = p_n,  l^(n)(psi_c) = l_n   (n >= 0),      a_1 = g0/2 - 2 hh + 2 s0,   p = -1 - i (a_1 + h0),

with real numbers h0, g0 != 0, s0, p0, l0 (parameters) and a_n (n >= 2), s_n, nr_n, ni_n, p_n, l_n (n >= 1) unknown. The
line functions are power series in X whose coefficients are polynomials in these (all pivots K, 1 + a^2 are units at
a = 0), and so are the conditions E_n (n = 4, 6, 8, ...; Proposition 1; `pcross.py` generates them for any n). The
conditions of stage L are the coefficients E_n [X^r], n + r <= L - 1 (for a field these involve its Taylor
coefficients of order <= L at x0). (AX_p): for some L, every REAL solution of the conditions of stage L has

    s0 = 0,     s_1 = 0,     nr_2 = ni_2 = 0,     nr_3 = ni_3 = 0

(i.e. s^ = s^' = 0 and m_v'' = m_v''' = 0 at the point). Parts: (i) s0 = 0; (ii-a) if s0 = 0 then n_2 = 0; (ii-b) if
s0 = 0 and n_2 = 0 then s_1 = 0 and n_3 = 0. Five parameters for (i), four for (ii), against three and two in vacuum;
the profile tails are unknowns. The Killing jets (s = 0, n = 0; a_n, p_n, l_n free) satisfy every condition.

**Theorem A_p.** Assume (AX_p). Let (B, p, C, D) be a real-analytic stellarator-symmetric solution of the one-system
on a connected open set N with B != 0, C(p) != 0, and let x0 in l be an axis-type point (grad p = 0 at x0) with
F'(x0) != 0 and W(x0) != 0. Then u_o = a(p) K_f with K_f a Killing field: B and p are invariant under it. In
particular, under the hypotheses of M26 Theorem 65 (closed analytic axis invariant under sigma with definite transverse
Hessian of p), (AX_p) ALONE implies axisymmetry; the statements (P_p) (stage 12, seven parameters at a generic point)
and (B_p)_L are not needed.

Proof. Pass to (S). On a segment I around x0: B != 0, K != 0 (K(x0) = k(x0) = F'/(2F) != 0), g(x0) != 0. By
Proposition 1 the line functions satisfy all conditions E_n = 0 on I, hence their Taylor coefficients at x0 (after the
scaling) solve the conditions of every stage; by (AX_p) the hypotheses of Lemma F_p hold; so s^ = 0 and m_v'' = 0 on I near x0, i.e. S_v = O(rho^2) there
(Section 0). The total pressure is not constant on I (K != 0), so M26 Corollary 64 (M24's Lemma 1G with pressure)
gives that v is a Killing field on N, and u_o = C(p) u = (C/c) v. With the axis: M26 Section 15 ("The axis") gives
F' != 0, W != 0 at the crossing of an elliptic axis with l, and the end of the proof of M26 Theorem 65 gives the
rotation field.  QED

## 6. Checks of the engine beyond the proofs

`result.md` Section 3: independent Cartesian check (sympy, random non-symmetric data with pressure), X36's exact
stage-8 jet with pressure, the explicit Solov'ev tokamak, M27's vacuum (ii-b) slice with the pointwise engine.

## 7. Evidence for (AX_p)

See `result.md` Section 4 (CLAIM level, mod p, slices): part (ii-b) holds at stage 9 on nine pressure slices at two
primes; on the line 16 hh + g0 = 0 it needs stage 10, as in vacuum. Parts (i) and (ii-a) are NOT decided at stage 10
with pressure (the stage-10 system for (i) is square and non-unit: there are stage-10 jets with non-zero strain over the
algebraic closure of F_p) and hold at STAGE 11 on the slices run on the cluster: (i) on two slices, (ii-a) on one, at
65521 and 32009. So the evidence supports (AX_p) with L = 11, one stage above vacuum's (AX).
On the slice (1, 6, 1/2, -1/3) the stage-11 ideal with s0 = 0 is the linear ideal of the Killing jets (result.md 4.1).
Part (ii-b) with one parameter symbolic (result.md 4.2): at stage 9 it fails at isolated exceptional parameter values
(16 on the p0-line; over the closure of F_p), at stage 10 it holds on the whole line off the guard points
16 hh + g0 = 0, hh = 0, 32 hh + g0 = 0. So with pressure the natural stages are 10 for (ii-b) and 11 for (i), (ii-a).
Remark (exact): under (H_1) (s^(x0) = 0, m_v''(x0) = 0) the level-1 condition alone gives (16 hh + g0) s^'(x0) = 0
(table (iv) at j = 1, where Rem_E4 = O(X)); the rest of (ii-b) needs level 5.
