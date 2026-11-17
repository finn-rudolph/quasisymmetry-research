# M34: Lemma F at a crossing of the axis with W = 0. Statements and proofs

Evidence levels. Lemma 1 (Section 1) and Lemma F0 (Section 2) are proved: hand arguments whose machine inputs are exact
polynomial identities over Q (python-flint / sympy, scripts named; regression `lemmaF0_check.sh`), plus exact checks on
the full nonlinear equations. Theorem A0 (Section 3) is a proved implication from ONE finite statement (AX0) about
stage-9 jets; (AX0) itself is NOT proved (exact mod p on slices: CLAIM, Section 4). Section 5 (zeros of higher order) is
partly exact, partly conjecture, and says which. Section 6 states what remains when g = 0 identically, Section 7 the
resulting form of the degenerate-axis theorem with its dependency list. Jets and formal solutions are not fields.

Notation: `swarm/M27/theorem.md`, `swarm/M25/theorem.md` (Lemma 3), `swarm/M26/stellarator_vacuum.tex` (setting (Sigma),
Definition 22). l = symmetry line (x-axis); line functions k = F'/(2F), h, a (u0 = (e_par + a e_perp)/b in M26's frame),
g (W = 2 k g b^6 on l), strain s,

    4 k s = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - (1 + a^2) g,                                                  (E0)

lambda = k + i h, U = -i a'' + 2 i lambda a' + (lambda^2 - lambda')(1 - i a) (U = 0 iff u restricted to l is affine).
(L13): the five real polynomial ODEs R1 = 0, T11 = 0, D11 = 0 of M25 (levels 1 and 3), file
`swarm/M25/runs/stage6_real.pkl`. (m, a, s): M27's variables, m'/m = -i a'/(1 - i a) - lambda, U = (1 - i a) m''/m.
An axis-type point is a point of l with a = 0. On an axis-type point of a jet in normal form (k = 1): g = 2 (h - r), so
g(x0) = 0 <=> r = h <=> the transverse Hessian of psi is diag(h - t, 0): degenerate in the direction e_perp.

## 0. Summary

- **Lemma 1.** Across an isolated zero of g the line functions a, s are real-analytic (u continuous suffices for a) and
  (L13) holds on the whole segment. So the line system can be analysed at a zero of g; what it does not contain there are
  the pointwise regularity conditions (smoothness of u where W = 0), which are in the (chi, u) jets.
- **Lemma F0 (simple zero).** If g(x0) = 0, g'(x0) != 0 at an axis-type point with k(x0) != 0, and s, U vanish to second
  order at x0, then s = U = 0 on the line. Same hypothesis (H_2) as Lemma F; no condition on h(x0). The indicial factors
  are universal again: the last unknown is killed by  -2 g'(x0)^2 (j+1)(j+2)(j+3).  No resonance.
- **(AX0)** (pointwise, stage 9; three parameters (h, s, g_1) for part (i), two for part (ii)) and **Theorem A0**:
  (AX0) => at a crossing where W restricted to l has a simple zero, u is Killing; hence no nested tori there (Lemma K).
- **Evidence for (AX0)**: slices mod two primes with g_1 FREE; on every slice the saturated ideal at s = 0 is exactly the
  linear ideal of the symmetric jets. Stage 9 is the first stage that decides (one stage EARLIER than (AX)).
- **Zeros of order M >= 2** (Section 5): exact tables for M = 1..5: the same staircase with universal pivots, the last
  unknown killed by -2 g_M^2 (j+2)(j+M)(j+2M+1) (indicial polynomial rho (rho + M - 2)(rho + 2M - 1)): no resonance.
  Lemma F0^(M) (M <= 5, h(x0) != 0): s, U = O(X^(2M)) at x0 => s = U = 0. The pointwise statement (AX0_M) then needs stage
  3M + 4 (M = 2: stage 10, verified on slices). Not one finite statement for all M: jets cannot tell a zero of high order
  from g = 0, and for g = 0 there ARE real non-symmetric jets (helicoid fields with non-Killing witness).

## 1. The line system at a zero of g

Setting (Sigma) of M26, Sec. 6: N open connected, I an open segment of l in N, B = grad chi a vacuum field with a
normalised witness u in C^2(N), stellarator-symmetric about l, B != 0 on I. b, k, h, g are real-analytic on I (they depend
on B only).

**Lemma 1.** Assume k != 0 on I and g not identically zero on I. Then
 (a) a is real-analytic on I, and so are s and U;
 (b) (E0) holds on I;
 (c) (L13) holds on I.

Proof. (a) On l, grad G is perpendicular to l and real-analytic in x; write grad G = G_perp e_perp + G_par e_par,
G_perp = g b^3 (M26 Lemma 23 (c)). u(G) = 0 (M26 Corollary 9) at the points of l reads G_par + a G_perp = 0, so
a = -G_par / G_perp wherever g != 0. The zeros of g on I are isolated and of finite order, a is continuous on I, so G_par
vanishes at each zero of G_perp to at least the same order, and the quotient is real-analytic on I.
(b) (E0) is M26 Lemma 25 (d): it follows from the equations of level <= 3 at a point of l (no division by g or a), so it
holds at every point of I with k != 0; it exhibits s as a polynomial in (k, h, g, a, a', k') divided by 4k, hence s is
real-analytic, and U is a polynomial in the jets of (k, h, a).
(c) On each component J of {x in I : g(x) != 0}, W = 2 k g b^6 != 0, the witness near J is the analytic field
grad F x grad G / W (M26 Lemma 10), and M25's Propositions 2, 4, 5 give R1 = T11 = D11 = 0 on J (as used in M27, proof of
Theorem A; the polynomials were obtained from T = 0, D = 0 by a polynomial elimination and the removal of powers of k
and g only). R1, T11, D11 are polynomials in the jets of the real-analytic functions (k, h, a, g), so the identities
extend from the dense set {g != 0} to I.  QED

Remark (what (L13) forgets at a zero of g). In the chi-only form the component w^n of T reads
-(n+4)(n+3)(n+2)(n+1) V00 gamma_(n+4) + (lower) = 0 with V00 = -2 g k (a + i): where g vanishes the "lower" part must
vanish too, and u = grad F x grad G / W must stay bounded with all derivatives. These pointwise conditions at x0 are not
consequences of the ODEs (L13); they are automatically contained in the (chi, u) jets at x0, where nothing is divided by
W. This is why (AX0) below is formulated and tested in the (chi, u) jet model, while Lemma F0 uses (L13).

## 2. Lemma F0: unique continuation at an axis-type point where g has a simple zero

**Lemma F0.** Let k, h, a, g be real-analytic on an interval I containing x0 and satisfy (L13) on I. Assume

    a(x0) = 0,      k(x0) != 0,      g(x0) = 0,      g'(x0) != 0.

Define s by (E0) and U as above. If s and U vanish to second order at x0,

    s(x0) = s'(x0) = 0,     U(x0) = U'(x0) = 0,

then s = 0 and U = 0 identically near x0 (on I, if k has no zero on I).

No assumption on h(x0) or on higher jets; only R1 and T11 are used (not D11).

Proof. As in M27's Lemma F: X = x - x0; by the dilation weights we may assume k(x0) = 1; normalise m(x0) = 1,
p := m'(x0), h0 := h(x0), a = a_1 X + a_2 X^2 + ... . (1.1) of M27 and (E0) at x0 with s(x0) = 0 give Re p = -1,
Im p = -a_1 - h0, g(x0) = 2 a_1 + 4 h0. So

    a_1 = -2 h0,      Im p = h0,                                                                               (2.0)

and for the comparison data below g_s'(x0) = -4 E, E := a_2 + h0 + h0^3 (`f0_fuchs.py`, printed; by hand: k_1 = 1 + 3 h0^2,
h_1 = -2 (h0 + a_2)).

Induction hypothesis (H_j), j >= 2: s = O(X^j) and m'' = O(X^j). The assumption of the lemma is (H_2) (U = (1 - ia) m''/m).
We show (H_j) => (H_(j+1)).

(i) Comparison data: m_s := 1 + p X, s_s := 0, y_s = (k_s, h_s, a, g_s) the line data of (m_s, a, 0), same function a. By
M27's Fact 1, y_s solves (L13). m = m_s + N,

    N = sum_r (nr_r + i ni_r) X^(j+2+r),      s = sum_r sig_r X^(j+r)        (r >= 0).

Since g - g_s = O(X^j) (by (ii)) and j >= 2: g_s(x0) = 0 and g_s'(x0) = g'(x0), so E = -g'(x0)/4 != 0.
(H_(j+1)) is: sig_0 = 0, nr_0 = ni_0 = 0.

(ii) Differences delta v = v - v_s. With Q := N/m_s:  lambda - lambda_s = -Q'/(1 + Q), and
(1 + a^2) delta g = 2 (a dk)' + 4 (h_s dk + k_s dh) - 8 (k_s dk + h_s dh) a - 4 k_s s + 4 dk dh - 4 (dk^2 + dh^2) a - 4 dk s
(dk = delta k, dh = delta h). Let delta v^lin be the parts linear in (N, s) (-Re Q', -Im Q', and the first four terms for g
with dk, dh replaced by their linear parts). Orders, for the i-th derivatives, in three situations:

    S0 (only (H_j)):          delta k_i, delta h_i = O(X^(j+1-i)),  delta g_i = O(X^(j-i));
                              delta k_i - lin, delta h_i - lin = O(X^(2j+3-i)),  delta g_i - lin = O(X^(2j+1-i))
    S1 (sig_0 = 0):           delta g_i = O(X^(j+1-i)),             delta g_i - lin = O(X^(2j+2-i))
    S2 (sig_0 = nr_0 = 0):    delta k_i = O(X^(j+2-i)),             delta g_i - lin = O(X^(2j+3-i))

(in S2: Re Q = Re N (1 + X) + h0 X Im N + ... = O(X^(j+3)) by (2.0); the corrections are Q' Q / (1 + Q) and
4 dk dh - 4 (dk^2 + dh^2) a - 4 dk s).

(iii) Expansion. For E in {R1, T11_re, T11_im}: 0 = E(y) - E(y_s) = L_E + Rem_E, L_E the linearisation at y_s applied to
the delta v^lin, Rem_E = (terms of E(y_s + delta) of degree >= 2 in delta) + sum_v (dE/dv)(y_s) (delta v - delta v^lin).
The first part is bounded monomial by monomial (`f3_remainder.py`: minimum over the monomials and over the pairs of
perturbed factors of [sum of the two orders] + [orders at x0 of the other factors on the background, where
a = O(X), g = O(X)]); the second by (ii) with the jets that occur (R1: k'', h', g'; T11: k''', h''', g'''). Result:

                      S0            S1            S2
    Rem_R1            O(X^(2j-1))   O(X^(2j))     O(X^(2j+1))
    Rem_T11_re        O(X^(2j-2))   O(X^(2j-1))   O(X^(2j))                                                     (2.2)
    Rem_T11_im        O(X^(2j-2))   O(X^(2j-1))   O(X^(2j))

(iv) The lowest coefficients of L_E, exact, with j, h0, a_2, ..., a_8 indeterminates (`f0_fuchs.py --M 1 --K 4 --C 4
--NA 8`; every entry below is machine-asserted by `f8_assert.py`; all lower coefficients vanish):

    R1     [X^(j-1)]:  64 h0 j sig_0
    T11_re [X^(j-1)]:  -64 E j (j-1) [ (64 h0^2 - 1) sig_0 + 2 h0 (j+1)(j+2) nr_0 ]
    with sig_0 = 0, and om := (j+2) ni_0 + 2 sig_1:
    R1     [X^j]    :  8 (8 h0^2 - 1)(j+1)(j+2) nr_0 + 32 h0 (j+1) om
    with sig_0 = nr_0 = 0:
    T11_re [X^j]    :  E j (j+1) { 128 h0 (j+2)(j+3) (h0 ni_0 - nr_1) - 32 (64 h0^2 - 1) om }
    with sig_0 = nr_0 = 0, om = 0:
    R1     [X^(j+1)]:  -8 (j+2) [ (j+3) a_2 + (j-1) h0^3 - (3j+5) h0 ] ni_0 + 8 (8 h0^2 - 1)(j+2)(j+3) (nr_1 - h0 ni_0)
                       + 32 h0 (j+2) [ (j+3) ni_1 + 2 sig_2 ]
    T11_im [X^(j+1)]:  contains only ni_0, nr_1, ni_1, sig_2, and
        if nr_1 = h0 ni_0:        T11_im[X^(j+1)] + 4 E (j+1) R1[X^(j+1)]  =  -32 (j+1)(j+2)(j+3) E^2 ni_0
        if h0 = 0, nr_1 = -E ni_0:  T11_im[X^(j+1)]                        =  -32 (j+1)(j+2)(j+3) E^2 ni_0

(-32 E^2 = -2 g'(x0)^2). The entries do not depend on a_3, a_4, ... except the single rows R1[X^(j+1)] ... T11_im[X^(j+1)]
through coefficients that cancel in the combination.

(v) Step A (sig_0 = 0, nr_0 = 0). j >= 2.
 - Situation S0: Rem_R1 = O(X^(2j-1)), 2j - 1 > j - 1; Rem_T11_re = O(X^(2j-2)), 2j - 2 > j - 1. So the coefficients of
   X^(j-1) of R1 and T11_re are those of (iv): 64 h0 j sig_0 = 0 and
   -64 E j (j-1) [(64 h0^2 - 1) sig_0 + 2 h0 (j+1)(j+2) nr_0] = 0. If h0 != 0 the first gives sig_0 = 0; if h0 = 0 the
   second reads 64 E j (j-1) sig_0 = 0. So sig_0 = 0 (E != 0, j >= 2), and then h0 nr_0 = 0.
 - Situation S1: Rem_R1 = O(X^(2j)), 2j > j. R1[X^j] = 8 (8 h0^2 - 1)(j+1)(j+2) nr_0 + 32 h0 (j+1) om = 0. If h0 = 0 this is
   -8 (j+1)(j+2) nr_0 = 0. So nr_0 = 0 in both cases, and h0 om = 0.
Step B (om = 0, i.e. 2 sig_1 = -(j+2) ni_0; and the relation for nr_1). Situation S2: Rem_T11_re = O(X^(2j)), 2j > j.
T11_re[X^j] = E j (j+1) {128 h0 (j+2)(j+3)(h0 ni_0 - nr_1) - 32 (64 h0^2 - 1) om} = 0. If h0 != 0: om = 0 (Step A), hence
nr_1 = h0 ni_0. If h0 = 0: 32 E j (j+1) om = 0, so om = 0.
Step C (ni_0 = 0). Situation S2: Rem_R1 = O(X^(2j+1)), 2j + 1 > j + 1; Rem_T11_im = O(X^(2j)), 2j > j + 1 because j >= 2.
If h0 != 0: the combination T11_im[X^(j+1)] + 4 E (j+1) R1[X^(j+1)] = -32 (j+1)(j+2)(j+3) E^2 ni_0 = 0.
If h0 = 0: R1[X^(j+1)] = -8 (j+2)(j+3)(nr_1 + E ni_0) = 0 (a_2 = E), so nr_1 = -E ni_0, and then
T11_im[X^(j+1)] = -32 (j+1)(j+2)(j+3) E^2 ni_0 = 0. In both cases ni_0 = 0.
Hence sig_0 = 0 and nr_0 = ni_0 = 0: (H_(j+1)). All Taylor coefficients of s and m'' at x0 vanish; analyticity.  QED

Machine verification of the inputs (`lemmaF0_check.sh` runs all of it, about 5 minutes).
1. Table (iv): `f0_fuchs.py --M 1 --K 4 --C 4 --NA 8 --eqs R1_im,T11_re,T11_im` (exact; j, h0 and every a_i that can occur
   are indeterminates), asserted entry by entry by `f8_assert.py` ("ALL OK"), including the two sub-cases h0 != 0, h0 = 0,
   which unknowns occur in each row, and that all lower coefficients vanish. `f0_fuchs.py --M 0` reproduces M27's table.
2. Remainders (2.2): `f3_remainder.py ck ch cg 1` with (ck, ch, cg) = (1,1,0), (1,1,1), (2,1,1) for S0, S1, S2 (exact, from
   the monomials), plus the hand bounds of (ii) for the correction terms (R1 contains k'', h', g' at most; T11: k''', h''',
   g'''; so the corrections are O(X^(2j)), O(X^(2j+1)), O(X^(2j+1)) for R1 and O(X^(2j-2)), O(X^(2j-1)), O(X^(2j)) for T11).
3. End-to-end on the NONLINEAR equations (`f4_check.py`, `f4_run.sh`, exact rationals, log `runs/f4_M1_checks.txt`): for
   random rational backgrounds with g_s(x0) = 0 and random perturbations of the form N, s above, j = 2..7, the Taylor
   coefficients of the five polynomials on the data (m_s + N, a, s) coincide with the linear table below the orders (2.2)
   in each of the situations S0, S1, S2 (and to all computed orders once the relations of Step B are imposed).

Remarks. 1. Compared with Lemma F (g(x0) != 0) the staircase is one step deeper: one mode,
(ni_0; sig_1 = -(j+2) ni_0 / 2; nr_1 = h0 ni_0), survives the first two orders and is removed at the third by the factor
-2 g'(x0)^2 (j+1)(j+2)(j+3). In second-jet terms the surviving mode is delta r = 0, delta t = delta h. 2. Again the
indicial factors do not depend on the parameters (h0, a_2, ...): no resonance, hence no place where a non-symmetric
formal solution of (L13) could branch off the symmetric family at a simple zero of g. 3. If the flux surfaces are nested
about the axis, a has a zero of odd order at x0, and then g(x0) = 0, g'(x0) != 0 force h(x0) != 0 (Section 3, Lemma 2);
the case h0 = 0 of the proof is not needed for the degenerate-axis theorem, but costs nothing.

## 3. (AX0) and Theorem A0

Jets: M26, Definition 27 (real invariant stage-L jets in normal form), second jet (a, h, k, r, t), s = (r + t)/2,
alpha_y = d_x d_y u_x (0), alpha_z = d_x d_z u_x (0), line functions of a jet varsigma(x) = (d_y u_x + d_x u_y)(x,0,0) and
gamma(x) = d_y G (x,0,0) (M26 Definition 29), u_0(x) = u(x,0,0).

**(AX0)** (finite statement at stage 9; the only unproved input). Let (chi, u) be a real invariant stage-9 jet in normal
form with second jet

    (a, h, k, r, t) = (0, h, 1, h, 2s - h)        (axis-type point with W(0) = 0)

and with g_1 := [x^1] gamma = d_x d_y G (0) != 0. Then
 (i)  s = 0;
 (ii) alpha_y = alpha_z = 0,  [x^1] varsigma = 0,  and  d_x^3 u_y (0) = d_x^3 u_z (0) = 0.

For the jet of a solution: [x^0] gamma = g(x0) b^3 = 0 automatically (r = h), g_1 = g'(x0) (normal form), [x^1] varsigma =
2 s'(x0) when s(x0) = 0, and given s(x0) = 0, [x^1] varsigma = 0 the equations alpha_y = alpha_z = 0 say u_0''(x0) = 0
(alpha_y = [x^1] varsigma - d_x^2 u_y, alpha_z = -d_x^2 u_z + 2 d_x S_xz and S_xz = (s/b) e_perp.e_z vanishes to second
order). With U = c_1 (u_c)'' : (ii) <=> s'(x0) = 0, U(x0) = U'(x0) = 0. Parameters: (h, s, g_1) for (i), (h, g_1) for (ii).

**Theorem A0.** Assume (AX0). In the setting (Sigma) with u in C^infinity(N), let x0 in I be an axis-type point
(u x B = 0 at x0) with F'(x0) != 0 such that W restricted to l has a SIMPLE zero at x0 (g(x0) = 0, g'(x0) != 0). Then there
is a Killing field K which is a normalised witness of B on N, and u = K on N.
Consequently: under the hypotheses of M26's Theorem B (closed axis Gamma, smooth normalised witness, regular nested flux
surfaces, stellarator symmetry), if at one of the two crossings of Gamma with l the function W restricted to l has a simple zero,
(AX0) alone gives a contradiction: no such field exists. (P_G), (U), (S), (S0), (R*) are not needed in this case.

Proof. Normal form at x0 (translation, rotation about l, (chi, u) -> (chi/b, b u), dilation making k(x0) = 1): the Taylor
polynomials of (chi, u) at x0 form a real invariant stage-9 jet (M26 Lemma 28) with a = 0, hence g = 2(h - r) = 0 means
r = h, and g_1 = g'(x0) != 0. By (AX0): s(x0) = s'(x0) = 0 and u_0''(x0) = u_0'''(x0) = 0, i.e. U(x0) = U'(x0) = 0.
Shrink I to an interval around x0 on which k != 0 and x0 is the only zero of g. By Lemma 1 the line functions are
real-analytic on I and satisfy (L13). Lemma F0: s = 0 and U = 0 on I. So S_u = 0 on I and u restricted to I is affine,
i.e. S_u = O(rho^2) on I (M22 Proposition 2 = M26 Proposition 33). F is not constant on I, and W is not identically zero on
N (it is not on I). M26 Proposition 35 (smooth witnesses): there is a Killing normalised witness K with u = K on the
closure of {W != 0}, which is N (W is analytic, N connected).
For the consequence: at a crossing x0, F'(x0) != 0 (M26 Lemma 17) and a(x0) = 0; u is anti-invariant because W is not
identically zero (M26 Lemma 10 (c)); so Theorem A0 applies on a connected sigma-invariant neighbourhood of Gamma, u is a
Killing field near Gamma, and M26 Lemma 20 (Lemma K) contradicts the nested flux surfaces.  QED

**Lemma 2 (not needed above; for orientation).** If psi - psi(Gamma) has one sign off the axis (nested surfaces), then on l
the function a = -d psi/dx has a zero of odd order at the crossing x0. If moreover g(x0) = 0, s(x0) = s'(x0) = 0 and
U(x0) = 0, then h(x0) = 0 implies g'(x0) = 0. So at a simple zero of g on a nested configuration: h(x0) != 0, i.e. the
transverse Hessian of psi has rank exactly one (psi_xx = 2 h0 in the normal form).
Proof. (E0) at x0 (k = 1): 4 s = 2 a' + 4 h - g, so a'(x0) = -2 h(x0). If h(x0) = 0 then a'(x0) = 0, hence a''(x0) = 0 (odd
order). U(x0) = lambda^2 - lambda' = 0 gives h'(x0) = 2 k h = 0, and the derivative of (E0) at x0 reads g' = 4 k h' = 0.  QED

## 4. Evidence for (AX0) (CLAIM level: exact arithmetic mod p on slices; two independent jet models)

Model J: X29's exact exporter `swarm/X29/inv_model.py` ((chi, u) jets; nothing is divided by W) with the second jet above;
drivers `ax0_point.py` (h, s, g_1 fixed), `ax0_par.py` (h, s fixed or symbolic, g_1 FREE with the guard T2 g_1 = 1). In this
model the symmetric jets with s = 0 are exactly {all kernel coordinates of u of level >= 3 vanish} (u affine); the kernel
coordinates of chi (one per level) are the free parameters of the symmetric family.
Model A: M35's engine `swarm/M35/pcross.py` in vacuum mode (first-order (B, psi) system on the line, adapted unknowns
a_n, s_n, n_n; no inverse of g), driver `ax0_adapted.py` (g from (E0), g_1 free with guard).

- Part (ii), s = 0, g_1 free, h on slices, model J, stage 9: for each of 20 values of h (and h = 0), at p = 65521 and 32003,
  the Groebner basis of the system with the guard is {the u kernel coordinates, the guard relation}: the ideal saturated by
  g_1 is EXACTLY the linear ideal of the symmetric jets, and the five targets alpha_y, alpha_z, [x] varsigma, d_x^3 u_y,
  d_x^3 u_z give the unit ideal (Rabinowitsch). About 1 s per test. So on these slices (ii) holds for ALL g_1 != 0 (mod p).
  Logs: `runs/ax0_sweep_ii_*.txt`, `runs/ax0_sweep_M1_L9_h0_65521.txt`. In fact stage 9 forces more: [x^i] varsigma = 0 for
  i <= 4 and d_x^i u_0 = 0 for i <= 5 (slice h = 1): s = O(X^5), U = O(X^4).
- Part (i), s != 0, (h, s) on slices, g_1 free, model J, stage 9: unit ideal on 24 pairs at both primes and on 10 more pairs
  (two with h = 0) at 65521. Logs: `runs/ax0_sweep_i_*.txt`.
- Model A, stage 9, h = 1, g_1 free: base ideal = (nr_2, ni_2, nr_3, ni_3, ni_4, ni_5) + guard relation, and s_1, n_2, n_3
  give the unit ideal: the same answer from an independent exporter.
- Stage: at stages 6, 7, 8 the same systems are not decided (non-unit with s != 0; targets not in the radical): stage 9 is
  the first deciding stage. (For (AX), g(x0) != 0, it is stage 10: the regularity conditions at W = 0 help.)
- h symbolic: not obtained locally (msolve reaches 2 GB in 5-10 minutes in four formulations: model J plain, 21 variables;
  h localised, 15; parameter-pivot elimination `parelim.py`, 14; model A, 13 variables / 11 equations). Cluster jobs:
  `cluster/README.md`.
- Characteristic 0: part (i) on the slice (h, s, g_1) = (1, 1, 3) is EXACT over Q (identity 1 = sum T_i E_i with 5 of the 19
  generators, Singular lift verified by python-flint: `cert_run.sh`, `runs/cert_i_1_1_3.txt`). No certificate for part (ii)
  (lift not finished in 15 minutes on one slice); no parametric (all h) decision.

## 5. Zeros of g of higher order at the crossing

Let g vanish to order M >= 1 at x0 (g = g_M X^M + ..., g_M != 0). For the symmetric comparison family this fixes
a_1, ..., a_M as polynomials in h0 (g_(i-1) is affine in a_i): a_1 = -2 h0, a_i = -h0 (1 + h0^2)^(i-1) (i >= 2), and
g_M = -2 (M+1) E_M, E_M := a_(M+1) + h0 (1 + h0^2)^M (verified for M <= 6). The symmetric family with g = 0 identically is
a = -h0 X (2 - cX)/(1 - cX), c = 1 + h0^2: helicoid fields with Killing witness.

**Table for order M (EXACT for M = 1, ..., 5, with j, h0 and every a_i that can occur as indeterminates;
`f0_fuchs.py --M M --K 2M+2 --C 2M+2 --NA 2M+6 --eqs R1_im,T11_re,T11_im`, asserted by `f9_assertM.py`; M = 6 with
a_7 symbolic only; M = 7, 8 at one rational parameter point with j symbolic, `f9c_num.py`).** Let h0 != 0. After sig_0 = 0 (row R1[X^(j-1)] = 64 h0 j sig_0):
 - the rows R1[X^(j-1+r)] determine sig_r, pivots 64 h0 (j + r);
 - the rows T11_re[X^(j+M-2+r)] determine nr_r, pivots -64 (M+1) h0 E_M (j+r-1)(j+r)(j+r+1)(j+r+2); in particular nr_0 = 0;
   again 2 sig_1 = -(j+2) ni_0 and nr_1 = h0 ni_0;
 - the rows T11_im[X^(j+M-1)], ..., T11_im[X^(j+2M-2)] vanish identically on these relations, and

       T11_im[X^(j+2M-1)]  =  -2 g_M^2 (j+2)(j+M)(j+2M+1) ni_0 .                                              (5.1)

For h0 = 0 (then nestedness forces M even) the roles of R1 and T11_re are exchanged (nr_r from R1[X^(j+r)], pivots
-8 (j+r+1)(j+r+2); sig_r from T11_re[X^(j+M-2+r)]) and (5.1) holds unchanged: asserted for M = 2, 4 (`f9b_assert_h0.py`),
and for M = 1 in Section 2. In terms of nu = Im N ~ X^rho, rho = j + 2, the indicial polynomial is
rho (rho + M - 2)(rho + 2M - 1): the leading part of the reduced equation for nu is ((g^2 nu')'/g)' = 0. All its roots
are <= 1: NO RESONANCE for any of these M, and none is to be expected for larger M.

**Lemma F0^(M) (M = 2, 3, 4, 5; h(x0) != 0).** Let k, h, a, g be real-analytic near x0 and satisfy (L13), with a(x0) = 0,
k(x0) != 0, h(x0) != 0, and let g have a zero of exact order M at x0. If s = O(X^(2M)) and U = O(X^(2M)) at x0, then
s = 0 and U = 0 near x0.
Proof. As for Lemma F0, with (H_j) for j >= 2M. The remainder table (2.2) holds verbatim for every M (`f3_remainder.py
ck ch cg M`: the worst monomials contain no g), and (ii) is unchanged. S0: R1[X^(j-1)] is exact (2j - 1 > j - 1), so
sig_0 = 0. S1: the rows R1[X^j], ..., R1[X^(j+M-2)] (remainder O(X^(2j))) and T11_re[X^(j+M-2)] (remainder O(X^(2j-1)),
and j + M - 2 < 2j - 1) are exact; by the table nr_0 = 0. S2: all rows of R1 up to X^(j+2M-1) are exact (remainder
O(X^(2j+1)), j >= 2M - 1), and all rows of T11_re, T11_im up to X^(j+2M-1) (remainder O(X^(2j)), j >= 2M). The table
and (5.1) give ni_0 = 0. Since g - g_s = O(X^j) and j > M, the comparison family has the same g_M.  QED
(Machine inputs: `f9_assertM.py` on the fully symbolic tables, "M = ...: ALL OK", log `runs/f9_assert_M2345.txt`; the
pivots are checked to contain only h0, E_M and factors (j + c) with c >= -1. Nonlinear end-to-end checks for M = 2:
`f6_check_auto.py`, j = 3, 4.)

Remarks. 1. The start order 2M comes from the crude remainder bounds: the staircase reaches X^(j+2M-1) while quadratic
terms start at X^(2j). It is not sharp: for M = 2, j = 3 the exact nonlinear data still agree with the linear table on
every row used (`f6_check_auto.py`), but for M = 2, j = 2 the row R1[X^(j+3)] does get a quadratic correction. Whether
(H_2) suffices for M >= 2 is open. 2. For M = 1 the bound 2M = 2 is the hypothesis of Lemma F0.

3. h(x0) = 0, M = 2, 4 (the transverse Hessian of psi vanishes at the crossing; a = a_(M+1) X^(M+1) + ...): by the tables
(`f9b_assert_h0.py`, ALL OK) the same scheme works with the roles of R1 and T11_re exchanged: in S0 the rows R1[X^j]
(= -8 (j+1)(j+2) nr_0 + multiples of sig_0) and T11_re[X^(j+M-2)] give sig_0 = nr_0 = 0, then the staircase and (5.1).
Stated here without a separate write-up of the remainders (they are those of (2.2)).

**The pointwise statements (AX0_M).** (AX0_M), stage L: every real invariant stage-L jet in normal form with second jet
(0, h, 1, h, 2s - h), [x^i] gamma = 0 for i < M and [x^M] gamma != 0 has s = 0 and the Taylor coefficients
[x^i] varsigma (i < 2M), d_x^i u_0 (0) (2 <= i <= 2M + 1) equal to zero (i.e. s, U = O(X^(2M)) at the point).
On the slices tested (Section 4 and `result.md`): at stage L and order M the jets force s, U = O(X^(L-4-M)) (M = 1: L = 9;
M = 2: L = 9, 10; M = 3: L = 9, 11, 12, 13), so (AX0_M) needs stage L = 3M + 4: stage 10 for M = 2 (verified on 11 values
of h, g_2 free, and 10 pairs (h, s), at two primes: `runs/ax0_sweep_M2_L10_*.txt`), stage 13 for M = 3 (verified on a few
slices, 2 minutes each: `runs/ax0_sweep_M3_L13_65521.txt`); M = 4, 5 would need stages 16, 19 (not run).

**Theorem A0^(M) (M = 2, ..., 5).** Assume (AX0_M). In the setting of Theorem A0 let W restricted to l have a zero of
exact order M at the axis-type point x0, and h(x0) != 0. Then u = K is a Killing field on N.
Proof: as Theorem A0, with Lemma F0^(M).  QED

**Why not one statement for all M.** A stage-L jet sees only finitely many Taylor coefficients of g. Real invariant jets
with g = 0 to every visible order, a = 0 and s != 0 (or s = 0, u_0'' != 0) exist: the jets of helicoid fields
chi = d phi + c Z with witness alpha(R) d_phi + beta(R) d_Z at a radius where u is parallel to B (M22 Proposition 4:
s = (R^2 c^2 + d^2) alpha'/(2Rc)). So any pointwise statement at a crossing with W = 0 must carry a guard on the order of
the zero of g, and its stage must grow with that order. What is uniform in M is the absence of resonances.

## 6. g identically zero on the line near the crossing

Then W = 0 on I, the chi-only line system and (L13) are empty (every equation carries g), and neither Lemma F nor Lemma F0
applies. What remains is exactly M26's Case B of Theorem 56: on a subsegment J with a k != 0, either s is not identically
zero and (R*) + M24's Lemma S / Propositions R1, R2 (M26 Lemma 37, Propositions 40, 41) make B a helicoid field, which
contradicts M26 Lemma 21 (W not identically zero near a closed axis with regular nested surfaces); or s = 0 on J and (S0)
gives u_0'' = 0 on J, then M26 Propositions 33, 35. So for this case the two line statements (R*), (S0) (generic points of
the line, line conditions W = 0 [and zero strain] imposed) stay; a pointwise replacement at x0 would need a unique
continuation lemma for the line system of a higher invariant (e.g. the pair (F, B(B(G))) in place of (F, G)), not done.

## 7. The degenerate-axis theorem after this lane: dependency list

Setting of M26's Theorem B (closed axis Gamma, stellarator symmetry about l, smooth normalised witness, regular nested flux
surfaces). Let x0 be a crossing of Gamma with l; k(x0) != 0, a(x0) = 0 (M26 Lemmas 7, 17). Exactly one of:

    (I)   g(x0) != 0                        (AX) + Lemma F                [M27 Theorem A; (AX) open, cluster]
    (II1) g(x0) = 0, g'(x0) != 0            (AX0) + Lemma F0              [this lane: Theorem A0; (AX0) on slices]
    (IIM) zero of g of order M >= 2 at x0   (AX0_M) + Lemma F0^(M)        [M <= 5, h(x0) != 0: Theorem A0^(M); (AX0_2) on slices]
          or, as before, (P_G) + (U) + (S) at generic points of l         [M26 Theorem 56, Case A]
    (III) g = 0 identically near x0 on l    (R*) + (S0)                   [M26 Theorem 56, Case B]

and in every case the conclusion "u Killing near Gamma" contradicts the nested surfaces by Lemma K (M26 Lemma 20); in
case (III) the helicoid alternative contradicts M26 Lemma 21. Used and proved elsewhere: M25 (line system; derivation
accepted in outline), M27 Fact 1 and Lemma F, M22 Proposition 2 / M26 Propositions 33, 35, M26 Lemmas 10, 17, 20, 21, 23,
25, 28. Used and proved here: Lemma 1, Lemma F0, Lemma F0^(M) (M <= 5), Theorems A0, A0^(M). Finite statements: (AX), (AX0)
pointwise at x0; (AX0_M), or (P_G), (U), (S); (R*), (S0).

**Theorem D (summary; a proved implication).** In the setting of M26's Theorem B, let x0 be one of the two crossings of the
axis with l. (a) If W restricted to l does not vanish at x0 or has a simple zero there, then (AX) and (AX0) (two pointwise
statements at x0, stages 10 and 9) suffice for the contradiction: no such field. (b) If it has a zero of order M in
{2, ..., 5} and h(x0) != 0, (AX0_M) suffices. (c) In the remaining cases the statements of M26's Theorem B are used as
before. Proof: M27 Theorem A, Theorems A0 and A0^(M), M26 Theorem 58, and Lemma K.  QED
The crossing can be chosen: a field escapes (a), (b) only if at BOTH crossings (and on every symmetry line) W restricted
to the line vanishes to order >= 6, or to order >= 2 with h = 0, or identically.
