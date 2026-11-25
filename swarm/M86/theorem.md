Last updated 2026-11-25 08:12 by M86 (Claude Fable 5.2)

# M86: Lemma L (Lemma R with lengths) in general form, and the corner units at the class t = 3

Evidence words as in `rules/COMMON.md`. **Nothing here is refereed.** Sec. 1 is commutative algebra with complete
proofs and no computation; it generalises Lemma R of `swarm/M85/theorem.md` Sec. 4 (fact 2e47fe33) and is
R11 IDEAS I66. Sec. 2 says how its hypotheses are checked by computations modulo p and over Q. Sec. 3 applies it to
the corner units cut and cvt of the line g0 = 6. Computations and their status: `result.md`, `NOTES.md`.

## 0. Notation and conventions

Rings are commutative and noetherian, modules finitely generated. R is a ring and pi an element of R (in the
applications pi = p, a prime number, and R is flat over Z_(p); neither is used in Sec. 1). For an R-module M:
- M[pi] := {m : pi m = 0}, and Gamma(M) := {m : pi^k m = 0 for some k}, the pi-power torsion. "pi is M-regular" means
  M[pi] = 0, equivalently Gamma(M) = 0. Both commute with localisation.
- Ass(M) is the set of associated primes, Supp(M) the support; a prime of Supp(M) that is minimal in it is a minimal
  prime of M; an associated prime that is not minimal is embedded.
- l_B(X) is the length of a module X over a local ring B. For a prime P of R, M_P is the localisation.
- M/pi M is the *special fibre* of M. A prime Q of Supp(M) with pi not in Q is a *prime of characteristic 0* of M
  (for pi = p these are the points of the generic fibre M[1/p]).

## 1. The lemma

**Lemma L1 (pi-torsion is seen at the associated primes of the special fibre).** Gamma(M) ∩ pi M = pi Gamma(M), so
Gamma(M)/pi Gamma(M) is a submodule of M/pi M and Ass(Gamma(M)/pi Gamma(M)) ⊂ Ass(M/pi M). Consequently, for a prime
q of R containing pi:

   pi is M_q-regular  <=>  pi is M_P-regular for every P in Ass(M/pi M) with P ⊂ q.

*Proof.* Let N := Gamma(M). If n = pi m lies in N then pi^(k+1) m = 0 for some k, so m lies in N: N ∩ pi M = pi N.
Hence N/pi N -> M/pi M is injective, and the associated primes of a submodule are associated primes of the module.
"=>" of the equivalence: M_P is a localisation of M_q. "<=": suppose N_q != 0. N_q is finitely generated and pi lies in
the maximal ideal of R_q, so N_q/pi N_q != 0 (Nakayama) and it has an associated prime P R_q with P ⊂ q. By the first
part (and since Ass commutes with localisation) P lies in Ass(M/pi M). P is in the support of N, so N_P != 0: pi is not
M_P-regular. ∎

**Lemma L2 (the length count at a minimal prime of the special fibre).** Let P be a minimal prime of M/pi M, B := R_P,
and let QQ(P) be the set of primes Q of Supp(M) with Q ⊊ P. Then
1. M_P/pi M_P and M_P[pi] have finite length over B;
2. QQ(P) is finite; every Q in QQ(P) is a minimal prime of M, does not contain pi, and B/Q B has dimension 1 (so
   l_B(B/(Q + pi)B) is finite and >= 1, and l(M_Q) is finite);
3. l_B(M_P/pi M_P) = e_P + l_B(M_P[pi]), where

      e_P := sum over Q in QQ(P) of  l_{R_Q}(M_Q) * l_B(B/(Q + pi)B).

In particular l_B(M_P/pi M_P) >= e_P, with equality if and only if pi is M_P-regular.

e_P is the *characteristic-0 multiplicity at P*: l(M_Q) is the multiplicity of M along the characteristic-0
component V(Q), and l_B(B/(Q + pi)B) is the multiplicity of V(P) in the special fibre of the closure of V(Q) (it is
1 when that closure is reduced along V(P) modulo pi).

*Proof.* Put X := M_P and m := P B. Since P is minimal in Supp(M/pi M) = Supp(M) ∩ V(pi), Supp(X) ∩ V(pi) = {m}.
(1) X/pi X and X[pi] are finitely generated B-modules killed by pi and supported in Supp(X) ∩ V(pi) = {m}.
(2) A prime Q' of Supp(X) other than m does not contain pi. B/(Q' + pi B) is supported at m, so it has finite length,
and by Krull's principal ideal theorem dim B/Q' <= 1; it is 1 because Q' != m. A chain Q'' ⊊ Q' ⊊ m in Supp(X) would
give dim B/Q'' >= 2. So every such Q' is minimal in Supp(X), and they are finitely many. The primes of Supp(X) other
than m correspond to QQ(P), and X_Q = M_Q.
(3) For a finitely generated B-module Y with Supp(Y) ∩ V(pi) ⊂ {m} put chi(Y) := l(Y/pi Y) - l(Y[pi]) (both finite, as
in (1)). The class of such Y is closed under submodules, quotients and extensions, and chi is additive on short exact
sequences 0 -> Y' -> Y -> Y'' -> 0: the snake lemma for multiplication by pi gives the exact sequence
0 -> Y'[pi] -> Y[pi] -> Y''[pi] -> Y'/pi -> Y/pi -> Y''/pi -> 0 of modules of finite length. Take a filtration of X
with quotients B/P_i, P_i in Supp(X). For P_i = m: chi(B/m) = 1 - 1 = 0. For P_i = Q != m: pi is a nonzerodivisor on
the domain B/Q, so chi(B/Q) = l(B/(Q + pi)B). The number of indices i with P_i = Q is l(X_Q), because Q is minimal in
Supp(X) (localise the filtration at Q). So chi(X) = e_P, which is (3). X[pi] = 0 iff pi is X-regular. ∎

**Theorem L (Lemma R with lengths).** Let q be a prime of R containing pi. Assume
- (L1) M_q/pi M_q has no embedded primes (every P in Ass(M/pi M) with P ⊂ q is a minimal prime of M/pi M);
- (L2) for every minimal prime P of M/pi M with P ⊂ q:   l(M_P/pi M_P) <= sum over Q in QQ(P) of l(M_Q) c_{P,Q}
  for some integers c_{P,Q} with 0 <= c_{P,Q} <= l(R_P/(Q + pi)R_P)  (c_{P,Q} = 1 is always allowed).

Then pi is M_q-regular. Conversely, if pi is M_q-regular then (L2) holds with equality for c_{P,Q} = l(R_P/(Q + pi)R_P).

*Proof.* By Lemma L2, (L2) gives l(M_P/pi M_P) <= e_P, hence equality and pi is M_P-regular, at every minimal prime
P ⊂ q of M/pi M. By (L1) these are all the associated primes of M/pi M inside q, and Lemma L1 gives the claim. The
converse is Lemma L2 (3). ∎

**Corollary R (M85's Lemma R).** If M_q/pi M_q is reduced (M = R/J) and every minimal prime of M_q/pi M_q contains a
prime of characteristic 0 of M, then pi is M_q-regular.
*Proof.* A reduced ring has no embedded primes and length 1 at each minimal prime P; QQ(P) is not empty, so the right
side of (L2) with c = 1 is >= 1. ∎

**Corollary T (transfer; the form used in Sec. 3).** Let q be a prime containing pi. Suppose that for every
P in Ass(M/pi M) with P ⊂ q there are a finitely generated R-module M' and an isomorphism M_P = M'_P such that pi is
M'_P-regular. Then pi is M_q-regular. (Lemma L1. Typically M = R/J and M' = R/J' with J_P = J'_P: the two ideals
agree at the generic point of each component, embedded ones included, of the special fibre of J; or M'_P is a
faithfully flat base change of a module on which pi is regular.)

**Corollary S (smooth points).** Let R be flat over a discrete valuation ring with uniformiser pi, M = R/J, and P a
minimal prime of M/pi M at which R/J is smooth over the valuation ring (J_P generated by c elements whose Jacobian has
rank c modulo P, c the codimension of V(J + pi) at P in the special fibre of R, R smooth at P). Then pi is M_P-regular.
(A smooth algebra is flat. This is how (L2) is obtained without knowing any Q: generically reduced complete
intersections lift.)

**Remarks.**
1. *What is new against Lemma R.* The special fibre may be thick: R = Z_(p)[x], M = R/(x^2): M/pM has length 2 at
   P = (p, x), QQ(P) = {(x)}, l(M_(x)) = 2, e_P = 2: (L2) holds with c = 1; Lemma R does not apply.
2. *The lengths see torsion.* R = Z_(p)[x], J = (x (p x - 1), p (p x - 1)), q = P = (p, x) (M83's example,
   `swarm/M83/theorem.md` Sec. 3): M_P = F_p, l = 1, QQ(P) is empty, e_P = 0: (L2) fails, and M has p-torsion.
   J = (p x, x^2): l = 2, QQ(P) = {(x)}, l(M_(x)) = 1, e_P = 1: (L2) fails; the torsion element is x.
3. *(L1) cannot be dropped* when only minimal primes are tested. R = Z_(p)[x, y], J = (x y, x^2, p x), q = (p, x, y):
   M/pM = F_p[x, y]/(x y, x^2) has the minimal prime P = (p, x) with l = 1 = e_P (at P, y is a unit and J_P = (x)),
   and the embedded prime q; x is p-torsion. By Lemma L1 the torsion is visible at the embedded prime: M_q is not
   p-regular there. Without (L1), Corollary T is the tool: regularity must be shown at the embedded primes too.
4. *(L1) is not necessary.* Two disjoint lines of characteristic 0 that meet modulo p, R = Z_(p)[x, y, z],
   J = (x, y) ∩ (x - p, z): R/J is p-torsion-free (an intersection of two primes not containing p), and its special
   fibre has an embedded point at the origin. So a failure of (L1) is not an obstruction; it only means that the
   embedded primes need Corollary T.
5. *Any pi.* The parameter t - a of a family can play the role of pi (flatness of a family over a curve at a special
   value), and so can a boundary function.
6. *Relation to multiplicity theory.* For a minimal prime P of M/pi M, l(M_P/pi M_P) - l(M_P[pi]) is the multiplicity
   e(pi; M_P) (M_P has dimension <= 1), and (3) of Lemma L2 is the associativity formula; the proof above is
   self-contained. Theorem L says: M is flat at q over a DVR with uniformiser pi iff the special fibre of M is the
   specialisation of its generic fibre as a cycle at every minimal prime, and nothing is hidden at embedded primes.

## 2. How the hypotheses are checked

Setting: S a polynomial ring over Z_(p) (or over A = Z_(p)[t, 1/g]), J an ideal with generators that are integral at
p, q a maximal ideal containing p and J, M = S/J. Jbar is the image of J in Sbar = S/pS.

1. **(L1): modulo p.** A primary decomposition of Jbar near q; or, for a closed set Z through q that contains every
   candidate embedded component, the saturation test (Jbar : I_Z^infinity)_q = Jbar_q (no associated prime inside Z),
   or a nonzerodivisor test ((Jbar : f)_q = Jbar_q for one f vanishing on Z and on no minimal component).
2. **The left side of (L2): modulo p.** l((Sbar/Jbar)_P): the multiplicity of Jbar along its minimal prime P (degree
   of the P-primary component divided by the degree of P).
3. **The right side of (L2): over Q, plus specialisation.** The minimal primes Q_j of J tensor Q and the
   multiplicities m_j = l((S/J)_{Q_j}) (a primary decomposition over Q, or over Q(t) for the components that dominate
   the base). For c_{P,Q_j} one needs to know that V(P) lies in the closure of V(Q_j), and for more than c = 1 with which
   multiplicity. Three ways:
   - (a) a Groebner basis G_j of Q_j over Q whose elements are monic with coefficients in Z_(p): then
     Q_j ∩ S = (G_j), S/(G_j) is Z_(p)-free (M83's Lemma G), and c_{P,Q_j} = l((Sbar/(G_j mod p))_P) exactly;
   - (b) a module M' = S/J' as in Corollary T, known to be p-regular (by Lemma G'' of M85, Lemma E, or Theorem L
     for a smaller problem), with J'_P = J_P: then nothing has to be counted at P;
   - (c) Corollary S at a smooth point of V(P).
4. **Dominating components are a statement over a DVR.** If P ∩ A = pA (V(P) dominates the parameter line modulo p),
   R_P is a localisation of Lambda[x], Lambda = A_(p) a DVR with residue field F_p(t): then M83's Lemma G over Lambda
   (the reduced Groebner basis of J over Q(t) is integral at p and has the same leading monomials modulo p) gives
   p-regularity of M_P directly, with bases over Q(t), which are small.
5. **For (AX)(i)'s Route C** (lifting a mod-p UNIT, I67): the unit ideal modulo p leaves the boundary points of a
   chart; at such a point q the Nakayama step (`swarm/M83/theorem.md` Sec. 2, Proposition F of M85) needs
   pi = p regular on M = S_q/(I + theta^k)_q. Theorem L reduces this to (L1), a mod-p decomposition of the boundary
   scheme at q, and to (L2) at the generic points of its components: one Groebner basis over Q or Q(t) per component
   that passes through q, of the component and not of the whole boundary ideal, or a smooth point on it.
