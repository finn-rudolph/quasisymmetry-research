# M6 NOTES (Theorem B without conditions; continues L3)

STATUS (14 Nov, ~11:40): main result written in theorem.md.
 - Prop C* (Sec. 3, proof): an accident jet J0 (rank M_6 = 162, extra kernel vector in degrees >= 5) is LOCALLY
   REGULAR if (A2) the s-free 5-jets solving the 2D equations form a manifold N near J0, (A3) the accident set is a
   hypersurface of N, (A4) Lambda != 0.  Curve-selection lemma + induction; L3's condition (i) on the unknown variety
   Sol is gone.  (A1), (A2), (A4) verified exactly at accidents (2 primes, axisymmetric; (A1), (A4) also helical,
   any pitch); (A3) to first order exactly + Monte Carlo identity test (12/12 lines, 2 primes).
 - Lemma 1' (Sec. 1): boundary jets are formally symmetric without Cauchy-Kovalevskaya.  Lemma D (degree counting).
 - Theorem B' (Sec. 5): what remains is a codimension-2 set B_rest = {grad P = 0} u (degenerate accidents) u G
   (G = L3's G1 remainder, never seen) plus locally isodynamic regions (genuine exception).
 - Cor. B2' (Sec. 6): no-branching on compact subdomains if y_0's non-locally-regular set lies on non-degenerate
   critical orbits of P_0 and nearby symmetric jets with grad P != 0 are locally regular; counter-scenario:
   isodynamic layers.
 - G3: |B| constant to order 2, 3 along lines = accident points; helical seeds (new exact helical-GS seed dhel.py)
   behave like axisymmetric ones.
NEXT for a successor: (A3) as an identity (closed form of the accident scalar mu_P, or a uniform 68-dim left kernel
of Q on N); local regularity at grad P = 0 (multi-dimensional top-block kernel, symbol kernel jumps); G1.

## Key idea (R1): local regularity at accident jets by the curve selection lemma
Setting as L3 (theorem_all_seeds.md): M = M_6(J) (231 x 168), Q(L) = M restricted to columns of degree >= 5
(non-zero only in rows of weight 5, 6 = L3's top block Q_6).  Degree counting: for x of degree >= 5, M(J) x depends
only on the 1-jet of the coefficients of L, i.e. on the LOW PART L = 3-jet of (E,F) and corresponding jets of
(b, w, C, p').  At an accident J0: ker M(J0) = S_6 + span(a), a of degree 5,6 (top block), rank 162.
Claim (Prop C*): if (X) the low parts of Sol-jets near J0 lie in a smooth variety X with A cap X a smooth
hypersurface of X, and (beta) Lambda(delta) := [dQ(delta) a] notin im M(J0) for delta in T X transverse to A
(L3's (ii)), then P_6 holds at EVERY jet near J0 in Sol (J0 locally regular).
Proof sketch: if not, curve selection (semialgebraic set {J in Sol cap Z: P fails}) gives an analytic curve J(eps),
J(0) = J0, rank 162 for eps > 0, analytic kernel vector b(eps), b(0) = a.  Induction on the order n: if b_0..b_{n-1}
have degree >= 5 then sum_j M_j b_{n-j} = [Q(L(eps)) b^{<n}(eps)]_n (low parts only).  If L(eps) stays in A to order n
the formal kernel of Q along a curve in A gives M0 b_n in M0(degree>=5), so b_n has degree >= 5.  If L leaves A at
order m, solvability forces Lambda(delta) in im M0 for a delta transverse to A: contradiction with (beta).  So b has
degree >= 5 to all orders, b(eps)_0 = 0: P holds.  For Sol-curves the low part stays s-INDEPENDENT (s-dependence of y
only at degree >= 6 by the same induction), so X can be taken inside SymFlat5 (s-independent 5-jets satisfying the
2D equations to degree 3/4); if T SymFlat5 = T Sym5 at J0, X = LowSym (3-jets of symmetric solutions).
## Results
R2 (topfree.py, mod 101): A is NOT a hypersurface without flatness: random s-independent NON-flat low jets, 6 random
   lines (3rd-order directions) x 101 values: no accident; GS (symmetric) lines along g_2: exactly one accident each
   (3/3).  So the codim-1 structure of A comes from the solution structure (flatness / symmetry), not an identity.
## Next
- symflat3.py: fibre of SymFlat3 over a GS 2-jet; are accidents codim 1 there too?  GS directions in the fibre?
- dual-number GS seed: T Sym5 vs T SymFlat5 at an accident; Lambda on T Sym (beta) at 2 primes.
- G3 helical; Cor B2 repair; Lemma 1 without CK; theorem.md.
R3 (tangent.py seed 11, p = 67108859; output tangent_s11.txt): exact accident J0 (GS jet, g_2 = t*, minor of degree
   1): rank M_6 = 162, ker M_6 = S_6 + a with a of lowest degree 5 (A1 holds).  First-order obstruction on ALL of
   T Sym (31 GS parameters by dual numbers + 13 gauge directions alpha(psi), beta(psi)): rank Lambda (mod im M0) = 1
   and rank Lambda_Q (mod im Q0) = 1 (A4 holds; consistent with A cap Sym a hypersurface).  Lambda != 0 exactly along
   the parameters that reach the 3-jet (R0, f0, f1-f3, g0-g2, p0, p1, q0, q1, beta0).
R4 (isotype.py, p = 67108859, 2 random GS families; isotype.txt): |B| constant along the line to order k at x0
   (b_t = ... = d_t^k b = 0): k = 1 (turning point): rank 163; k = 2, 3: rank 162 with ONE extra kernel vector of
   lowest degree 5 (top block): these points are ACCIDENTS (A contains {b_t = b_tt = 0}), P holds.  So G3's
   'isodynamic-type points' up to order 3 are accident points, not a new class.
R5 (tangent.py s11, p1): at the accident J0: dim T SymFlat5 = 42 (89 coords, 65 eqs of rank 47); span of the 40
   axisymmetric directions + scaling u -> lam u = 41; Lambda and Lambda_Q have rank 1 on ALL of T SymFlat5.  The 42nd
   direction should be the PITCH (screw Killing field (-y,x,c), c -> 0): dhel.py builds exact screw-symmetric
   equilibria for any pitch c (helical GS: Phi_chichi = -sigma[d_sigma(4 sigma Phi_sigma/|xi|^2) + FF'/|xi|^2 + p'
   - 2cF/|xi|^4], chi = Z - c phi; sign fixed by the equilibrium asserts: kappa = +2 fails, -2 passes, also at
   finite c).  p2 run (tangent_s12_p2.txt) includes pitch.
R6 (tangent.py, both primes: seed 11 mod 67108859, seed 12 mod 33554393; tangent_s11.txt, tangent_s12_p2.txt):
   at exact accidents, dim T SymFlat5 = 42 = rank of the explicit parametrisation (31 GS parameters + 13 gauges
   + scaling + pitch): SymFlat5 is a smooth 42-manifold N near J0 equal to the symmetric 5-jets (A2 holds);
   rank Lambda = rank Lambda_Q = 1 on T N (A4 holds; A3 holds to first order).
R7 (mc_accident.py; mc_p1.txt, mc_p2.txt): (A3) Monte Carlo: 6/6 random g_2-lines carry an accident (root of a
   degree-1 maximal minor of Q_4 with a true rank drop) at p = 67108859 and 6/6 at p = 33554393.  If 'A cap Sym is
   the graph g_2 = g*(rest)' failed as a polynomial identity, each success would have probability <= D/p.
R8 (helacc.py, p = 67108859; helacc_p1.txt): screw-symmetric equilibria with random FINITE pitch c (dhel.py, exact):
   random jets rank M_6 = 163; along g_2, Q_4 affine, maximal minor of degree 1, its root is a true accident; there
   rank M_6 = 162 with one top-block vector (P holds) and Lambda(d/dg_2) != 0.  So helical seeds behave like the
   axisymmetric ones ((A1), (A4), and the (A3) identity in the pitch direction).  G1 scans (g1scan.py, F_101):
   axisymmetric family along f_1: 92 generic, 4 accidents, 5 degenerate (b, C or E = 0 mod p), 0 OTHER.
R9 (tangent.py with ISO2=1, seed 13, p = 67108859; tangent_iso2.txt): at an isodynamic-type point b_t = b_tt = 0
   (an accident point, R4): (A1) rank 162 with one top-block vector; (A4) rank Lambda = rank Lambda_Q = 1 on T Sym,
   Lambda != 0 along the same 13 directions; (A2) dim T SymFlat5 = 42 = rank of the parametrisation; rank Lambda =
   rank Lambda_Q = 1 on T N.  So |B| constant to second order along the line is a GENERIC accident point, locally
   regular by Prop C* given (A3).
R10 (g1scan.py, F_101; g1scan_101.txt): axisymmetric family along f_1: 92 generic, 4 accidents, 5 degenerate, 0 OTHER;
   helical family (pitch 84) along Z0: 101 generic (Z0 is a fake parameter: the jets do not depend on it).  Stopped
   after 2 families (cost); L3's scans remain the main G1 evidence.
