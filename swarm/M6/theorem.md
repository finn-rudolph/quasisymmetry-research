# Theorem B with the accident condition removed (M6, continues L3)

Status (14 Nov): Sections 1-3 are proofs. Section 4 is exact computation mod p (two primes) plus one probabilistic
identity test, labelled as such. Section 5 states exactly what is left. Section 6 repairs Corollary B2.
Notation: L3 `swarm/L3/theorem_all_seeds.md` (Sections 0-2) and P1 `swarm/P1/theoremA.md`.

## 0. Setting and notation

(B, p) a quasisymmetric equilibrium with C != 0, grad p != 0, B != 0, of class C^9 on a connected open Omega,
normalised label, adapted coordinates (psi, s, t), u = d_s, B = d_t, y = (E, F), pi = (b, w, C, p') independent of s,
v = d_s y. J_x = 8-jet of (y, pi) at x. M(J) := M_6(J) (231 x 168), columns graded by degree, rows by weight
(weight of the degree-beta row of a second-order equation = |beta| + 2, of the Raychaudhuri row = |beta| + 1).
- S(J) := the symbol kernel (Lemma S): 5-dimensional when a_perp != 0, spanned by vectors of degree 6 only, contained
  in ker M(J) for EVERY J, analytic in J.
- P(J): every vector of ker M(J) has zero 0-jet. R := {rank M = 163}; Z := complement. On R, ker M = S, so P holds.
- Sol := 8-jets satisfying the flatness system to the orders used by M_6 (so d_s J in ker M(J) for J in Sol).
- Sym := 8-jets of FORMAL symmetric solutions: formal power series equilibria invariant under a Euclidean Killing field
  xi (rotation, screw (-y, x, c) up to motion and scale, or translation), with C, b, E != 0.
- Low part L(J): the 3-jet of (E, F) together with the jets of (b, w, C, p') that enter the 1-jets of the coefficients
  of the linearised operator (b: 3-jet, w: w, w_p, w_pp, C: to C_ppp, p': to p'''), see Lemma D.
- Q(L) := M(J) restricted to the columns of degree >= 5 (non-zero only in the rows of weight 5, 6: L3's top block).
- A := {L : dim ker Q(L) >= 6} (the top-block accident set; ker Q always contains S).
- Lambda(delta) := [dQ(delta) a] in coker M(J0), Lambda_Q(delta) := [dQ(delta) a] in coker Q(L0), for a tangent
  direction delta of the low part, a the accident vector (below).

## 1. Lemma 1' (boundary jets are formally symmetric; no Cauchy-Kovalevskaya)

Let U := {x : v = 0 near x} and x0 in closure(U), with C, b, E != 0 at x0. Then J_{x0} is in Sym, with the Killing
field xi that u equals on every component of U accumulating at x0.

Proof. On a component U1 of U, u is a Euclidean Killing field xi_1 (P1 R2, L3 Lemma 3). If x0 is in the closure of U1
and U2, the 1-jets of u at x0 computed from U1 and from U2 agree (u is C^8), and a Killing field is fixed by its 1-jet:
xi_1 = xi_2 =: xi. All derivatives of u - xi of order <= 8 vanish at x0 (continuity from U1), so L_xi B = L_u B +
L_{xi - u} B has vanishing 7-jet at x0, likewise for p. In coordinates adapted to xi the Taylor polynomial of (B, p)
at x0 is therefore xi-invariant to the order that determines J_{x0}, and it satisfies the reduced (Grad-Shafranov,
helical or planar) equation to that order. The reduced equation is solved for one second derivative (Psi_ZZ, resp.
Phi_chichi in Section 4), so every jet satisfying it to finite order is the truncation of a FORMAL solution (free
Cauchy data, Taylor recursion); no convergence is needed. Hence J_{x0} is the 8-jet of a formal symmetric
solution. QED
(This replaces the Cauchy-Kovalevskaya sentence of L3's Lemma 1, which the referee marked as a sketch. All rank
computations here and in L3 are done on formal jets, so nothing else changes.)

## 2. Lemma D (degree counting)

For x supported in degrees >= 5, M(J) x depends only on the low part L(J).

Proof. The entry of row (m, beta) and column (comp, delta + alpha) is c_{m,alpha}[gamma] (delta+alpha)!/delta! with
gamma = beta - delta, where c_{m,alpha} is the coefficient of d^alpha in equation m. If |delta + alpha| >= 5 then
|gamma| <= |beta| + |alpha| - 5 <= 1 (second-order equations: |beta| <= 4, |alpha| <= 2; Raychaudhuri: |beta| <= 5,
|alpha| <= 1). The c_{m,alpha} are polynomials in the 2-jet of y and the jets of pi listed in linop.pkl; their 1-jets
involve exactly the low part. QED
In particular ker M(J) cap {degree >= 5} = ker Q(L(J)).

## 3. Proposition C* (accident jets are locally regular)

Let J0 in Sym cap A with low part L0 and 5-jet Y0 (s-free), and assume
- (A1) rank M(J0) = 162, a_perp(J0) != 0, and ker M(J0) = ker Q(L0) = S(J0) + span(a) (the extra kernel vector a
  is supported in degrees >= 5);
- (A2) SymFlat5 := {s-free 5-jets satisfying the 2D flatness equations to degree 3 (second-order equations) and 4
  (Raychaudhuri)} is, near Y0, a smooth manifold N;
- (A3) A cap N is, near Y0, a smooth hypersurface of N;
- (A4) Lambda(delta) != 0 for some delta in T_{Y0} N.
Then P holds at every J in Sol near J0: J0 is locally regular in L3's sense.

Proof. (0) Lambda vanishes on T(A cap N): along a curve in A cap N the extra kernel vector a(.) of Q persists
(constant corank 6 near L0 by semicontinuity), and differentiating Q a = 0 gives dQ(delta) a = -Q0 a' in im Q0, a
subspace of im M0. Both T(A cap N) and ker Lambda are hyperplanes of T N (A3, A4), so ker Lambda = T(A cap N) =
ker d mu for a local defining function mu of A cap N, and Lambda = (d mu) lambda0 with lambda0 != 0 in coker M0.

(1) Suppose P fails at Sol-jets arbitrarily close to J0. F := {J in Sol : P(J) fails} is semialgebraic (Sol is
algebraic, P is a rank condition), so by the curve selection lemma (Milnor, Singular points of complex hypersurfaces, Lemma 3.1; Bochnak-Coste-Roy,
Real Algebraic Geometry, Thm 2.5.5) there is a real analytic curve J(eps), J(0) = J0,
with J(eps) in F for 0 < eps < eps0. Near J0, rank M >= 162; on F, rank M <= 162 (rank 163 gives ker M = S and P).
So rank M(J(eps)) = 162 for small eps > 0, and the kernel bundle, of constant rank 6 for eps > 0, extends
analytically to eps = 0 with fibre ker M(J0). Hence there is an analytic b(eps) in ker M(J(eps)), b(0) = a, with
ker M(J(eps)) = S(J(eps)) + span b(eps) and b(eps)_0 != 0 for eps > 0 (S has zero 0-jet). Also
v(eps) := d_s y(J(eps)) is in ker M(J(eps)), so v = sigma(eps) + alpha(eps) b(eps), sigma in S, alpha(0) = 0 (v(0) = 0).

(2) Claim H_n: b_0, ..., b_{n-1} (Taylor coefficients in eps) are supported in degrees >= 5. H_1 holds (b_0 = a).
Assume H_n. Then v_1..v_n are supported in degrees >= 5, so y_1..y_n have s-dependence only in degrees >= 6. The
s-dependent part of degree >= 6 does not enter the second-order equations below degree 4 nor Raychaudhuri below
degree 5 (each s-derivative lowers the degree by one), so the s-free 5-jet Y(eps) of J(eps) satisfies the 2D
equations of SymFlat5 up to O(eps^{n+1}); by (A2) it agrees to order n with a curve in N. Write
M(J(eps)) = sum eps^j M_j. By H_n and Lemma D, sum_{j>=1} M_j b_{n-j} = [Q(L(eps)) b^{<n}(eps)]_n, and the lower
orders give Q(L(eps)) b^{<n}(eps) = O(eps^n).
 (i) If mu(L(eps)) = O(eps^{n+1}): by (A3) there is a curve L^(eps) in A cap N agreeing with L(eps) to order n. Along
 it Q has constant rank, so (constant-rank lemma) b^{<n} = k(eps) + eps^n e(eps) with k(eps) in ker Q(L^(eps)),
 k analytic, e supported in degrees >= 5. Then [Q(L(eps)) b^{<n}]_n = Q0 e(0), and the order-n equation
 M0 b_n = -Q0 e(0) = -M0 e(0) gives b_n + e(0) in ker M0 = ker Q0: b_n is supported in degrees >= 5.
 (ii) If mu(L(eps)) = c eps^m + ..., c != 0, m <= n: take L^ in A cap N agreeing to order m-1, k as in (i) with
 k(0) = a. The order-m equation reads M0 b_m = -dQ(delta) a - Q0 e(0) with delta = L_m - L^_m in T N, so
 dQ(delta) a is in im M0, Lambda(delta) = 0, hence d mu(delta) = 0 by (0); but c = d mu(delta): contradiction.
So H_{n+1} holds. By induction b(eps) is supported in degrees >= 5 to all orders, so b(eps)_0 = 0 identically,
contradicting (1). QED

Remarks. (0) In (A3) it suffices that A cap N CONTAINS a smooth hypersurface H of N through Y0 (run the proof with a
defining function mu of H: case (ii) shows that the curve cannot leave H, case (i) only uses curves in H). In GS
coordinates (A3) is the statement that the unique root g_2 = g*(rest) of the degree-1 maximal minor is a true
accident for all rest near rest_0 (and likewise for nearby pitch); this is the identity tested in Section 4.
(a) Compared with L3's Proposition C, condition (i) "A cap Sol is a smooth hypersurface of Sol" (about the
unknown variety Sol) is replaced by (A2), (A3), which concern the explicit finite-dimensional manifold of SYMMETRIC
5-jets; (A1) and (A4) are L3's hypotheses. (b) The s-independence of the low part along the curve is what lets the
argument stay inside N: it is produced by the induction itself. (c) Without flatness the accident set is NOT a
hypersurface (Section 4, first row), so (A2)-(A3) carry real content.

## 4. Verification at accident jets (exact mod p unless stated)

Scripts in swarm/M6: mlib.py (P1's matrix from coefficient series), dser.py (dual numbers), dgs.py (L3's GS jets
over dual numbers: exact derivatives), dhel.py (screw-symmetric equilibria, any pitch c), tangent.py, isotype.py,
helacc.py, topfree.py.

How the mod-p results are used. The accident jets are F_p-points of A obtained from random integer data (the accident
value g_2* is the root of an AFFINE function of g_2, hence rational for rational data). Each of (A1), (A2), (A4) is
the non-vanishing of a polynomial with integer coefficients on A (a minor, or the rank of the parametrisation); if
such a polynomial vanished identically on A over Q it would vanish on A mod p, so one F_p-point where it does not
vanish proves that it is non-zero on A, i.e. the condition holds on a non-empty Zariski-open subset of A (of each
component met). With real accident points existing (L3 R7) and A irreducible ((A3) identity), (A1)-(A4) therefore
hold at all real accident jets outside a proper subvariety A_sing of A. Rank statements at a single rational jet
(rank over Q >= rank mod p) are used only in this generic sense.

| item | result | file |
|---|---|---|
| A is not a hypersurface without flatness | random s-free NON-flat low jets: no accident on 6 random lines x 101 values; GS lines along g_2: exactly one accident each (3/3), mod 101 | topfree.py |
| (A1) at exact accidents (seed 11 mod 67108859, seed 12 mod 33554393; the accident is the unique root of a degree-1 maximal minor of Q_4 along g_2) | rank M_6 = 162, ker M_6 = S + a, a of lowest degree 5 (both) | tangent_s11.txt, tangent_s12_p2.txt |
| (A2) | dim T SymFlat5 = 42 (89 coordinates: E, F to degree 5, b to 6, psi-jets of w, C, p'; 65 equations of rank 47) = rank of the explicit parametrisation of symmetric 5-jets: 31 GS parameters (exact derivatives by dual numbers) + 13 gauge directions s -> s + alpha(psi), t -> t + beta(psi) + scaling u -> lam u + pitch (screw field (-y, x, c), c -> 0, dhel.py): 40 + 1 + 1 = 42 (both). Hence SymFlat5 = N is a smooth 42-manifold near Y0 (47 independent equations cut out a 42-manifold containing the 42-dimensional image) | same |
| (A4) and first-order (A3) | rank Lambda = rank Lambda_Q = 1 on all of T N (both); Lambda != 0 along R0, f0, f1-f3, g0-g2, p0, p1, q0, q1, beta0 | same |
| (A3), identity part | every random g_2-line carries an accident: 6/6 at p = 67108859, 6/6 at p = 33554393 (Monte Carlo identity test: a failure of the identity would make each success an event of probability <= D/p, D the degree of a resultant in the remaining parameters) | mc_p1.txt, mc_p2.txt |
| helical seeds (G3) | screw field (-y, x, c), random finite pitch, general profiles and Cauchy data (dhel.py: exact helical GS, checked by det g = 1 and C, p' independent of t): random jets rank 163; along g_2 the degree-1 minor's root is a true accident; there rank 162, kernel projection [0,0,0,0,0,1,6] (top block, P), Lambda(d/dg_2) != 0; 3/3 seeds mod 67108859, 2/2 mod 33554393 | helacc_p1.txt, helacc_p2.txt |
| isodynamic-type points | b_t = b_tt (= b_ttt) = 0: rank 162, extra vector of degree 5: these are accident points; b_t = 0 alone: rank 163. At a point b_t = b_tt = 0 (seed 13): (A1), (A2) (dim T SymFlat5 = 42 = rank of the parametrisation) and (A4) hold, rank Lambda = rank Lambda_Q = 1 on T N | isotype.txt, tangent_iso2.txt |

## 5. Theorem B' and what is left

**Theorem B'.** Let (B, p) be as in Section 0 and U the open set where u is Killing, U != {}. Every boundary point x
of U in Omega has J_x in Bad := {J in Sym : J not locally regular} (L3's Theorem B with Lemma 1'), and
    Bad  is contained in  B_rest := {grad P = 0} u (A \ A*) u G,
where A* := accident jets satisfying (A1)-(A4) (locally regular by Proposition C*), G := Z cap Sym minus
(A u {grad P = 0}), P = p + |B|^2/2. Consequently u is Killing on all of Omega as soon as the points of closure(U1)
whose jets lie in B_rest (U1 a component of U) are contained in a closed set with empty interior and connected
complement (L3's Lemmas 2, 3).

**Corollary B1'.** In particular a C^9 quasisymmetric equilibrium with C != 0 cannot be Euclidean-symmetric on one
side of an accident surface of its symmetric part and non-symmetric on the other, at points where the accident jet
is in A* (generic accident points): the accident surfaces, which separate and were the obstruction left in L3's
Theorem B, are not interfaces.

Size of B_rest (inside Sym, whose jets on closure(U) are those of ONE symmetric equilibrium and depend only on the
point of the 2-dimensional orbit space):
- {grad P = 0}: two conditions (b_t = 0, 2p' + b_psi = 0), codimension 2. Rank 157 there, P holds (L3); local
  regularity open (multi-dimensional top-block kernel, symbol kernel jumps).
- A \ A*: A cap Sym is the graph g_2 = g*(rest) (Monte Carlo identity, Section 4), irreducible, and contains the
  exhibited A*-points, so A \ A* is a proper closed subset: codimension >= 2 in Sym. (A1) and (A4) are open
  conditions on A; (A2) holds wherever the GS parametrisation has full rank 42 (verified at both accidents).
- G: no point found (L3: ~600 jets and full scans of one-parameter families over F_31..F_103; P1: ~300 Solov'ev
  seeds; here: every random axisymmetric and helical jet has rank 163). This is L3's G1, weakened to what is used:
  G must not contain a hypersurface of Sym.
- Isodynamic-type points: |B| constant along the line to order 2 or 3 (b_t = b_tt (= b_ttt) = 0) are accident
  points with the generic structure: (A1), (A2), (A4) hold there (tangent_iso2.txt), so they are in A* given (A3).
  Higher order: in A \ A* at the latest when (A1) fails; |B| constant along the lines on an OPEN set is exceptional.
So, apart from G1: the jets of the symmetric piece on closure(U1) depend only on the point of its 2-dimensional
orbit space O, and the set S1 above is the union of the orbits over the set O_bad of points of O whose jet lies in
B_rest. If O_bad has topological dimension 0 (for instance if it is discrete), S1 is closed with empty interior and
does not separate, and u is Killing on Omega. Since B_rest has codimension 2 in Sym, this is the generic situation;
it fails only if the symmetric piece carries a CONTINUUM of B_rest-jets in its orbit space: a degenerate ridge
(curve) of critical points of P, a curve of degenerate accidents, or an open set on which |B| is constant along the
lines. The last alternative is a genuine exception, not a gap of the method: locally isodynamic regions carry
non-symmetric deformations (P1 seed B, sheared theta-pinch), see Section 6.

Compared with L3: G2 (conditions (i), (ii) of Proposition C) is replaced by (A1)-(A4) on explicit symmetric jets,
verified exactly at accidents (two primes) except the identity in (A3) (Monte Carlo); G3 is reduced to
codimension-2 statements (helical seeds: Section 4; isodynamic-type points: accidents); G1 is needed only in the
weak form "G has codimension >= 2".

## 6. Corollary B2 repaired

L3's statement (correct, accepted): y_eps -> y_0 in C^9_loc(Omega), all with C != 0, y_0 symmetric; for every compact
K inside the locally regular set of y_0, u_eps is Killing near K for small eps. The extension to all of Omega needs
the non-locally-regular set of y_eps, not of y_0 (referee). Repair:

**Corollary B2'.** Let y_eps -> y_0 in C^9_loc(Omega) (QS equilibria, C != 0, Omega connected), y_0 symmetric with
Killing field xi_0, and assume
 (a) the non-locally-regular set S_0 of y_0 is contained in finitely many xi_0-orbits Gamma_1..Gamma_k (circles,
     helices or lines) that are NON-DEGENERATE critical orbits of the total pressure P_0 = p_0 + |B_0|^2/2
     (transverse Hessian of P_0 invertible);
 (b) every formally symmetric jet J with grad P(J) != 0 that is close to one of the jets of y_0 on S_0 is locally
     regular.
Then for every connected open Omega' with compact closure in Omega there is eps' > 0 such that u_eps is a Euclidean
Killing field on Omega' for eps < eps' (on all of Omega if the convergence is in C^9 up to the boundary and the jets
of y_0 on the boundary are locally regular).

Proof. Let T be a thin tube around the Gamma_i. The jets of y_0 on the compact set closure(Omega') \ T are locally
regular; locally regular is an open property of jets, so a finite cover gives a neighbourhood of this compact set of
jets on which P holds at every Sol-jet. By uniform convergence of 8-jets on closure(Omega'), for eps small P holds
at J^eps_x for all x in closure(Omega') \ T, hence v_eps = 0 there (P1's (F1)) and Omega' \ T lies in the Killing
region U_eps; let U1 be the component of U_eps cap Omega' containing it. Let x be a boundary point of U1 in Omega'.
Then x is in T; by Theorem B (L3) and Lemma 1', J^eps_x is formally symmetric and not locally regular, and it is
close to the jet of y_0 at a point of S_0. By (b), grad P_eps(x) = 0. Since P_eps -> P_0 in C^2 near Gamma_i and the transverse Hessian
of P_0 is invertible there, the implicit function theorem puts {grad_perp P_eps = 0} cap T, hence the critical set of
P_eps in T, inside k C^1 curves (graphs over the Gamma_i). A finite union of C^1 curves is closed, has empty interior
and does not disconnect Omega'; L3's Lemma 2 (on Omega') gives U1 dense in Omega' and L3's Lemma 3 gives u_eps Killing
on Omega'. QED

What B2' needs and why. Hypothesis (a) is generic for a symmetric y_0 once the accident surfaces are known to be
locally regular (Section 3: before this, S_0 contained the accident SURFACES of y_0, which separate, and the
extension was out of reach). It cannot be dropped altogether: if y_0 contains an open set W on which |B| is constant
along the field lines (locally isodynamic), the jets in W have b_t = 0 to all orders, the method gives no rigidity
there (at P1's isodynamic seed B the kernel of M_N grows with N), S_0 has interior, and nothing excludes
non-symmetric y_eps that differ from y_0 only inside W (isodynamic equilibria are not rigid: the exact sheared theta-pinch family is non-symmetric and
isodynamic). (b) is the local form of the open item G1 at the critical orbits.

## 7. Reproduction (all exact mod p; P1_PRIME selects the prime, default 67108859)

    swarm/sw run M6 swarm/M6/dgs.py                    # dual-number GS seed = L3's gs_seed, eps-part = derivative
    swarm/sw run M6 swarm/M6/dhel.py                   # screw-symmetric equilibria, kappa = -2 selected
    swarm/sw run M6 swarm/M6/tangent.py 11             # (A1), (A2), (A4) at an accident (about 12 min)
    P1_PRIME=33554393 swarm/sw run M6 swarm/M6/tangent.py 12
    swarm/sw run M6 swarm/M6/mc_accident.py 6 31       # (A3) Monte Carlo
    swarm/sw run M6 swarm/M6/helacc.py 3 21            # helical seeds (any pitch): rank, accident, (A1), (A4)
    swarm/sw run M6 swarm/M6/isotype.py 3 2            # |B| constant to order k along the line
    P1_PRIME=101 swarm/sw run M6 swarm/M6/topfree.py rand2d 4 2 1   # no accidents without flatness
    P1_PRIME=101 swarm/sw run M6 swarm/M6/g1scan.py 4 41            # G1 scans (g1scan_101.txt: 2 families done;
                                                                    # family 1 scans Z0, which the jets do not depend on)
    ISO2=1 swarm/sw run M6 swarm/M6/tangent.py 13      # (A1), (A2), (A4) at a point b_t = b_tt = 0
