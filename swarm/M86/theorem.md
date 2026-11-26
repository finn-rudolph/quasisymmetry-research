Last updated 2026-11-25 22:38 by M86 (Claude Fable 5.2)

# M86: Lemma L (Lemma R with lengths) in general form, and the corner units at the class t = 3

Evidence words as in `rules/COMMON.md`. **Nothing here is refereed.** Sec. 1 is commutative algebra with complete
proofs and no computation; it generalises Lemma R of `swarm/M85/theorem.md` Sec. 4 (fact 2e47fe33) and is
R11 IDEAS I66. Sec. 2 says how its hypotheses are checked by computations modulo p and over Q. Sec. 3 (corner units
cut, cvt) and Sec. 4 (thick units nr2wt, nr3wt) are its uses on the line g0 = 6 at the class t = 3 mod v: lemmas
with proofs, and what has to be computed. Computations and their status: `result.md`, `NOTES.md`.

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

## 3. The corner units at the points where theta = T fails (cut, cvt at the class t = 3)

Notation of `swarm/M85/theorem.md` Sec. 0: A = Z_(p)[t, 1/g], S = A[x] the ring of a corner chart with boundary
variables T and U (u~: chart utT, variables T, U, V, R, Q; v~: chart vtT, with W in place of U), I the chart ideal
(the 23 rows in chart form), Sbar = S/pS, Ibar the image of I. For a maximal ideal q of S containing p, T, U (a
*corner point*; t0 := t mod q) let O := Sbar_q, a regular local ring of dimension 6 with maximal ideal m. In O:

   J2 := Ibar + (T^2, T U),     b := (J2 : T),     Jbar := Ibar + (T U).

All ideals below are ideals of O unless said otherwise. What has to be shown at q is Proposition F of M85 for
theta = T or for theta = T U: (T1f) theta in Ibar, and (T2f) p regular on S_q/(I + theta)_q.

**Lemma B (the exact set where theta = T fails).** T lies in Ibar if and only if b = O. So the corner points at which
(T1f) fails for theta = T are exactly the points of the closed set BB := V((Ibar + (T^2, T U)) : T) of Spec Sbar (the
quotient taken in Sbar, with zg g - 1 in the ideal).
*Proof.* If T = i + T^2 a + T U c with i in Ibar then (1 - T a - U c) T = i and 1 - T a - U c is a unit of O. The
converse is clear, and the ideal quotient commutes with localisation. ∎

BB is computed from M83's certificate basis (`work/badpts.py`); M83's D(t) generates its ideal intersected with
F_p[t, 1/g]. A root t0 of D says only that BB meets the fibre over t0; the points are what matters.

**Lemma D (the dichotomy at a reduced point of BB).** Assume (B1): b = m (q is a reduced point of the scheme BB). Then
there are elements a_y in O, one for each y of a regular system of parameters (T, U, y_1, ..., y_4) of O, such that
z_i := y_i - T a_{y_i} lies in (Jbar : T), and with c := (U, z_1, ..., z_4):
1. O/c is a discrete valuation ring with uniformiser T; c is a prime, U in c, T not in c;
2. (Jbar : T) = c + (T^n) for exactly one n in {1, 2, ..., infinity} (n = infinity: (Jbar : T) = c);
3. n = infinity  <=>  T is not nilpotent modulo Jbar  <=>  there is a prime P of O with Ibar + (U) ⊂ P and T not in
   P (a component of the boundary modulo p through q that does not lie in T = 0);
4. if n = infinity then Jbar = (Ibar + T) ∩ c;
5. if n is finite then O/Jbar has the submodule T O/Jbar = O/(c + T^n) of finite length: q is an embedded point of
   the boundary scheme modulo p.

*Proof.* For h in b: h T = i + T^2 a + T U e with i in Ibar, so T (h - T a - U e) lies in Ibar and h - T a - U e in
(Ibar : T) ⊂ (Jbar : T). U lies in (Jbar : T), so h - T a lies in (Jbar : T). By (B1) this applies to h = y_i.
(1) T, U, z_1, ..., z_4 generate m (z_i = y_i modulo T), so they are a regular system of parameters, and O/c is regular
of dimension 1 with parameter T. (2) c ⊂ (Jbar : T), and the ideals of a discrete valuation ring are 0 and the powers
of its maximal ideal; n = 0 is excluded: 1 in (Jbar : T) means T in Jbar ⊂ J2, i.e. b = O. (3) If n is finite, T^(n+1)
lies in Jbar. If T^k lies in Jbar with k >= 1 then T^(k-1) lies in (Jbar : T) and not in c (O/c is a domain in which
T != 0), so n is finite. A prime P ⊃ Jbar with T not in P contains U (T U is in Jbar); and T is nilpotent modulo Jbar
iff it lies in every prime containing Jbar. (4) Jbar ⊂ (Jbar : T) = c and Jbar ⊂ Ibar + T. Conversely let x = i + T a
lie in c, i in Ibar ⊂ c. Then T a lies in c, so a lies in c = (Jbar : T), T a in Jbar and x in Jbar. (5) Multiplication
by T is an isomorphism of O/(Jbar : T) onto T O/Jbar. ∎

**Proposition K (theta = T U at a reduced point of BB with a sheet through it).** Let q be a corner point. Assume
- (B1) b = m, and (B2) n = infinity in Lemma D; let c be the prime of Lemma D and c~ its preimage in S;
- (K2) p is regular on S_q/(I + T)_q                                   ((T2f) for theta = T);
- (K3) p is regular on (S/(I + U))_{c~}                                 (the family of the e-divisor at its sheet c).

Then p is regular on S_q/(I + T U)_q: (T2f) holds for theta = T U at q. If moreover
- (K1) T U lies in Ibar                                                 ((T1f) for theta = T U),

then T U lies in I_q, and no zero that comes from a jet reduces to q (Proposition F of M85).

*Proof.* Put E := {x in S_q : p^k x in (I + U)_q for some k}. Then S_q/E has no p-torsion and (I + T U)_q ⊂ (I + U)_q ⊂ E.
The image of E in O lies in c: if p^k x lies in (I + U)_q, then x is p-power torsion in (S/(I + U))_{c~}, hence 0 there
by (K3), so h x lies in (I + U)_q for some h in S_q outside c~; modulo p, the image of h x lies in Ibar + (U) ⊂ c and
that of h does not lie in c, so the image of x lies in c.
Let C := (I + T)_q ∩ E. Then (I + T U)_q ⊂ C, and S_q/C embeds into S_q/(I + T)_q ⊕ S_q/E, which has no p-torsion by
(K2). The image of C in O lies in (Ibar + T) ∩ c = Jbar (Lemma D (4)), i.e. C ⊂ (I + T U)_q + p S_q. Lemma N of M83
(with I + T U ⊂ C) gives C = (I + T U)_q. So S_q/(I + T U)_q = S_q/C has no p-torsion. The last sentence is
Proposition F. ∎

In the words of Sec. 1: by Lemma D (4), Ass(O/Jbar) ⊂ {c} ∪ Ass(O/(Ibar + T)); p-regularity is transferred to the
generic point of the sheet from the chart B_s (K3) and to the rest from the unit with theta = T (K2), as in
Corollary T. No reducedness of the special fibre is asked, and nothing is asked of the corner locus itself: the
proof does not need Lemma R's (R1), nor that q is not an embedded point of Ibar + T.

**Remark (Theorem L at these points; the first test of Sec. 1 on this line).** At a point q of BB with (B1), (B2),
Lemma D (4) gives Ass(O/Jbar) ⊂ {c} ∪ Ass(O/(Ibar + T)). At c the special fibre has length 1 (O/c is a domain and
(Jbar : T) = c), and its characteristic-0 multiplicity is 1 as well: one sheet of the e-divisor, simple in B_s; this
is (L2) at c, obtained by transfer (K3). At the minimal primes of Ibar + T, (L2) holds with equality by the converse
part of Theorem L, because (K2) is known. If moreover
- (alpha) U is a nonzerodivisor on O/(Ibar + T),

then no associated prime of O/Jbar contains both T and U (the primes of Ass(O/(Ibar + T)) do not contain U), every
associated prime is of one of the two kinds above, and Corollary T gives the conclusion of Proposition K directly.
(alpha) is a computation modulo p (`work/alpha.py`). Without (alpha), Proposition K still holds: its proof passes
through Lemma N and does not need to know the embedded primes of Ibar + T. What Theorem L's hypothesis (L1) would
add, that Ibar + T has no embedded primes at q at all, is not known and not needed.

**Lemma M ((K1) at finitely many points is one ideal membership).** Let Z be a finite set of maximal ideals of Sbar
and pZ an ideal of Sbar with V(pZ) = Z. Then T U lies in Ibar Sbar_q for every q in Z if and only if
T U lies in K := Ibar + T U pZ (an ideal of Sbar; a Groebner computation with t a variable).
*Proof.* Membership is local. At a maximal ideal outside Z, pZ is the unit ideal and K contains T U. At q in Z:
"=>" is clear; "<=": T U in Ibar_q + m_q T U gives (Ibar + T U)_q/Ibar_q = m_q times itself, which is 0 by Nakayama. ∎

**Lemma M' ((K1) needs the rows modulo T^2 only).** Assume (B1) and (B2) at q, and let c be the prime of Lemma D.
Then the following are equivalent: (a) T U lies in Ibar; (b) T U lies in Ibar + (T^2); (c) T U lies in
Ibar + (T^2) + T U m.
*Proof.* (a) => (b) => (c) are clear. (c) => (b): (1 - mu) T U lies in Ibar + (T^2) for some mu in m. (b) => (a): let
e := (Ibar : T). Then (Jbar : T) = e + (U) (x T = i + T U y with i in Ibar means x - U y in e), so c = e + (U) by (B2).
Write T U = i + T^2 a with i in Ibar. Then U - T a lies in e ⊂ c, so T a lies in c, and a lies in c because c is a
prime that does not contain T. Write a = e' + U a' with e' in e. Then U (1 - T a') = (U - T a) + T e' lies in e, so U
lies in e, i.e. T U lies in Ibar. (c/e is generated by U and equals T (c/e): Nakayama.) ∎

**Corollary M'' (the test that is run).** Let Z be a finite set of corner points at which (B1) and (B2) hold, pZ an
ideal of Sbar with V(pZ) = Z, and J2 := Ibar + (T^2, T U) as an ideal of Sbar. Then (K1) holds at every point of Z if
and only if T U lies in K'' := Ibar + (T^2) + T U pZ, i.e. K'' = J2. Equivalently: ((Ibar + (T^2)) : T U) + pZ is the
unit ideal.
*Proof.* As for Lemma M: at a maximal ideal outside Z, K'' contains T U; at q in Z, T U in K''_q is (c) of Lemma M'.
The last form is (b) at every point of Z. ∎

K'' differs from J2 only at the points of Z, so its Groebner basis costs what M83's certificate basis costs (a
minute), against hours and more than 128 GB for Ibar + (T^2 U, T U^2) (CERTP).

**Lemma S ((B2): a sheet of the e-divisor reaches the corner point).** Chart u~. Let K := F_p(t), let
AA := K[a2, a3, sig, m, 1/a2]/J_1(B_s) (the boundary family of the chart B_s modulo p on a2 != 0; a finite K-algebra)
and f_1 := 1/a2, f_2 := a3/a2^2, f_3 := sig/a2, f_4 := m^2/a2 in AA; on the divisor U = 0 of u~ these are T^2, V, R,
Q^2. Let Phi_j in F_p[t][X] be the primitive minimal polynomial of f_j over K, and t0 in F_p not a guard residue. Assume
- (S1) the leading coefficient of each Phi_j (as a polynomial in X) does not vanish at t0.

(Any monic multiple of the minimal polynomial with the same roots will do, for instance the characteristic
polynomial of the multiplication by f_j on AA, which is what `work/sheet2.py` computes.)
Then for every root c of Phi_4(t0, X) in the algebraic closure of F_p, one of the following holds:
- (i) there is a point of the fibre of the boundary of B_s over t0 with a2 != 0 and m^2/a2 = c; or
- (ii) there are a corner point q* of u~ over t0 with Q(q*)^2 = c and a prime P ⊂ q* of Sbar with Ibar + (U) ⊂ P and
  T not in P. Then q* lies in BB, and if (B1) holds at q*, so does (B2).

Both (i) and (ii) are invariant under the deck transformation (T, U, V, R, Q) -> (-T, -U, V, R, -Q) of u~, which maps
Ibar to itself; so in case (ii) both corner points with Q^2 = c that lie in BB carry a sheet when they are conjugate
under it. The same holds for v~ with 1/a3, a2^2/a3, sig^2/a3, m^4/a3 and f_4 := a2 m^2/a3 (on W = 0: T^4, Up^2, R^2,
Q^4 and Up Q^2) and the deck transformation (T, W, Up, R, Q) -> (i T, -i W, -Up, -R, i Q), i^2 = -1.

*Proof.* Fix an extension v of the (t - t0)-adic valuation of K to an algebraic closure Kbar. The roots of Phi_j in Kbar
are the values of f_j at the Kbar-points of Spec AA, and by (S1) they are integral at v. Phi_4(t0, X) is, up to the unit
Phi_4's leading coefficient at t0, the product of the X minus the residues of these roots, so c is the residue of
f_4(x) for a Kbar-point x. Write w := f_1(x) = 1/a2(x), integral at v.
If v(w) = 0, then a2(x) = 1/w, a3(x) = f_2(x)/w^2, sig(x) = f_3(x)/w are integral and m(x)^2 = f_4(x)/w is, so m(x) is:
x is a v-integral point of the boundary of B_s and reduces to a point of its fibre over t0 with a2 != 0 and
m^2/a2 = c: case (i).
If v(w) > 0: choose a square root T_x of w in Kbar and put V_x := f_2(x), R_x := f_3(x), Q_x := m(x) T_x (so
Q_x^2 = f_4(x)). On T != 0 the chart u~ is the double cover T^2 = 1/a2 of the part a2 != 0 of B_s (a2 = T^-2,
a3 = V T^-4, n = T U, sig = R T^-2, m = Q T^-1), and there the rows of the two charts differ by powers of T (the
exponents of U in u~ and of n in B_s agree on every monomial of the jet unknowns). So (t, T_x, U = 0, V_x, R_x, Q_x)
is a zero of Ibar + (U) with T != 0, all of whose coordinates are integral at v, with v(T_x) > 0. It defines a
homomorphism psi from Sbar to the valuation ring of a finite extension of K at v, with psi(Ibar + U) = 0,
psi(T) != 0 and psi(T), psi(t - t0) in the maximal ideal. P := ker psi and q* := the preimage of the maximal ideal
(a maximal ideal of Sbar: its residue ring is a domain algebraic over F_p) are as claimed, and Q(q*)^2 is the residue
of f_4(x), which is c. q* lies in BB: otherwise T lies in Ibar Sbar_q* ⊂ P Sbar_q*. (B2) is (3) of Lemma D.
The deck transformation multiplies every monomial of the jet unknowns by +1 and the monomial shifts of the rows by
a sign (u~), resp. a fourth root of unity (v~), so it maps Ibar to itself. ∎

**(K3) from the chart B_s.** Let P be a prime of Sbar (chart u~ or v~) with p, U in P, T not in P, contained in a
corner point q over t0, and assume that the fibre over t0 of the boundary of B_s modulo p is finite. Then
P ∩ F_p[t] = 0: otherwise t - t0 lies in P, and the image of V(P) \ V(T) in B_s (under the finite covering above) is
a subset of positive dimension of that fibre (V(P) has positive dimension, since P != q). So P lies over the generic
point of the special fibre of A, and its image P' in B_s is a point of the special fibre of Lambda[x]/J_1(B_s),
Lambda = A_(p). If the reduced Groebner basis of J_1(B_s) over Q(t) has its coefficients in Lambda and J_1(B_s) has
the same leading monomials over F_p(t) ((G1), (G2) of M83's Lemma G; `swarm/M85/REVIEW.md` verdict 5: checked at
65521 and 65519 by the lane and by the referee), Lambda[x]/J_1(B_s) is Lambda-flat at P', so p is regular on
(S(B_s)/J_1(B_s))_{P'}. S(u~)[1/T] is free of rank 2 over S(B_s)[1/a2] (rank 4 for v~ over S(B_s)[1/a3]) and
(I + U) S(u~)[1/T] = J_1(B_s) S(u~)[1/T], so (S/(I + U))_P is a localisation of a free module over
(S(B_s)/J_1(B_s))_{P'}, and p is regular on it. This is (K3) for c~ := P.

**Summary: what closes cut (cvt) at the class t = t0, here t0 = 3.**
1. BB over t0 is computed (Lemma B; `work/badpts.py`). At a corner point over t0 outside BB: theta = T, with (T2f) of
   I + T.
2. At a point of BB over t0: (B1) from the same basis (`work/badpts.py`); (B2) by Lemma S (`work/sheet2.py`:
   characteristic polynomials over F_p(t); `work/sheet.py`: the same by elimination, slower); (K1) by Corollary M''
   (`work/k1c.py`; `work/k1b.py` is its second form); (K2) = (T2f) of I + T; (K3) from B_s. Then Proposition K.
(B1), (B2) and (K1) are computations modulo p; (K2) and (K3) are the two inputs from characteristic 0 (a Groebner
basis over Q with t a variable for I + T; the basis over Q(t) of the e-divisor in B_s). Neither M85's certificate for
theta = T U (CERTP) nor the reducedness of the chart ideal modulo p (RADP) is used.

## 4. Thick units at a special residue: from M83's bases over Q(t) to the family form (nr2wt, nr3wt)

Setting: a unit (chart, theta, k), J := I + theta^k, M := S/J, Jbar its image in Sbar; Lambda := A_(p), the local ring
of A = Z_(p)[t, 1/g] at the generic point of its special fibre: a discrete valuation ring with uniformiser p, residue
field F_p(t), fraction field Q(t). A prime P of S with p in P is *dominating* if P ∩ A = pA, and *vertical over t0*
if P ∩ A is the maximal ideal of t0.

**Lemma G_Lambda (what a basis over Q(t) proves; no condition at any t0).** Let G be a finite subset of Lambda[x]
whose elements have leading coefficient 1 for a monomial order (coefficients in Q(t), integral at p). Assume
(G'1) G is a Groebner basis over Q(t); (G'2) the generators of J reduce to 0 modulo G; (G'3) J F_p(t)[x] has the
leading ideal generated by the leading monomials of G. Then p is regular on M_P for every dominating prime P.
*Proof.* M83's Lemma G' with Lambda = A_(p): Lambda[x]/J is Lambda-flat at every maximal ideal of Lambda[x] above p,
hence at every prime above p; S_P is a localisation of Lambda[x] at such a prime. ∎

This is what M83's verified bases give (`swarm/M83/runs/trecon_<unit>_k<k>.txt`: (G'1), (G'2) in Singular over Q(t);
no denominator divisible by p; validated against the block-order family modulo p, whose minimal leading monomials
are those of J F_p(t)[x]). M83 used them one arc at a time, where every root of a leading coefficient became an
exceptional residue class; here they are used only at the generic point of the special fibre, where a leading
coefficient is a unit as soon as it is not 0 modulo p.

**Proposition V.** Let q be a maximal ideal of S containing p and J, over the residue t0, and pi0 in F_p[t] the minimal
polynomial of t0. Assume
- (V1) p is regular on M_P for every dominating prime P ⊂ q (Lemma G_Lambda);
- (V2) every P in Ass(Sbar_q/Jbar_q) that contains pi0 (a vertical associated prime) satisfies: theta lies in
  Ibar Sbar_P (the order of theta at P is 1), and
- (V3) p is regular on S_P/(I + theta)_P for these P ((T2f) of the unit with k = 1 at P).

Then p is regular on M_q: (T2f) holds at q.
*Proof.* Lemma L1: it is enough that p is regular on M_P for every P in Ass(M/pM) with P ⊂ q. P ∩ A is a prime of A
that contains p and lies in the maximal ideal of t0, so it is pA (then (V1)) or that maximal ideal. In the second case
(V2) is (T1f) with k = 1 at the prime P and (V3) is (T2f) with k = 1 there, so Lemma N (M83) at P gives theta in I_P;
then J_P = I_P = (I + theta)_P and M_P = S_P/(I + theta)_P, on which p is regular by (V3). ∎

**Corollary V0 (no torsion over the parameter line modulo p).** If pi0 is a nonzerodivisor on Sbar_q/Jbar_q, in
particular if (Jbar : pi0) = Jbar in Sbar, then (V1) alone gives (T2f) at q: the family form at the residue t0 follows
from the basis over Q(t) and ONE ideal quotient modulo p.
*Proof.* No associated prime of Sbar_q/Jbar_q contains pi0, so (V2) and (V3) are empty. ∎

**Lemma V2 (how (V2) is tested for all points over t0 at once).** Let s := pi0, Sat := (Jbar : s^infinity) in Sbar
and Gamma := Sat/Jbar, the s-power torsion of Sbar/Jbar. Then the associated primes of Sbar/Jbar that contain s are
exactly the associated primes of Gamma. Let BB := ((Ibar + theta^2) : theta) (so theta lies in Ibar Sbar_P iff P does
not contain BB: Lemma B of Sec. 3 with one boundary variable) and B0 := BB + (s). Then

   (Jbar : B0) ∩ Sat = Jbar   <=>   no associated prime of Gamma contains B0   <=>   (V2) holds at every q over t0.

*Proof.* A prime is associated to a submodule or to the quotient; Sbar/Sat has no s-torsion, so its associated
primes do not contain s, and every associated prime of Gamma contains s (each element is killed by a power of s).
((Jbar : B0) ∩ Sat)/Jbar = Hom(Sbar/B0, Gamma), which is non-zero iff some associated prime of Gamma contains B0
(if P = Ann(x) contains B0 then x is killed by B0; conversely an associated prime of the non-zero submodule of
elements killed by B0 contains B0). ∎

**Lemma W ((V3) by transfer between wt-charts).** In the chart nr3wt (coordinates tau, y2, y3, ys, yn2) let P be a
prime with p in P and y3 not in P. Then p is regular on S_P/(I + tau)_P if (T2f) holds for the unit a3vwt with k = 1
at every prime above p (M85: Lemma G'' for a3vwt, `swarm/M85/REVIEW.md` verdict 2).
*Proof.* Let S' := S(nr3wt)[1/y3][rho]/(rho^4 - y3), free of rank 4 over S(nr3wt)[1/y3]. The substitution
tau_3 = tau/rho, y2' = y2/rho^2, ys' = ys/rho, yn2' = yn2/rho, yn3' = rho^-2 (the coordinates of a3vwt: a3v = tau_3^-4,
nr3 = yn3' tau_3^-2) makes S' the double cover rho^2 = 1/yn3' of S(a3vwt)[1/yn3'], free of rank 2. Every monomial of
the jet unknowns has the same image in both charts, so the rows in chart form differ by powers of the unit rho, and
tau = rho tau_3: (I + tau) S' = (I_3 + tau_3) S'. p is regular on S(a3vwt)/(I_3 + tau_3) localised at any prime above
p, hence on the free extension S'/(I_3 + tau_3) S' = (S(nr3wt)[1/y3]/(I + tau)) ⊗ S', hence on
S(nr3wt)[1/y3]/(I + tau) localised at P (S' is faithfully flat over S(nr3wt)[1/y3]). ∎

Remarks.
1. *What the test is.* (Jbar : (t - t0)) = Jbar says that the family of boundary schemes modulo p is flat over the
   t-line at t0. Where the boundary jumps at t0 modulo p (a3vwt, utT, vtT at t0 = 3: a fibre of dimension 2) it fails,
   and those units need the basis over Q with t a variable (Lemma G'' of M85), which exists for them. Where it holds,
   a root t0 of a leading coefficient of the basis over Q(t) only means that points of the generic fibre leave the
   chart at t0, and costs nothing.
2. *Relation to Sec. 1.* Proposition V is Corollary T: p-regularity is transferred to each associated prime of the
   special fibre from an object on which it is known, the generic point of the special fibre of the base for the
   dominating primes and the unit of order 1 for the vertical ones.
3. *All t0 at once.* With Jsat := Jbar F_p(t)[x] ∩ Sbar (the saturation of Jbar by the nonzero polynomials in t),
   the residues at which the test fails are the roots of the generator d(t) of (Jbar : Jsat) ∩ F_p[t, 1/g]: a
   certificate polynomial for (T2f), like M83's D for (T1).

**Application at t0 = 3 (computations: `result.md` Sec. 2).**
- nr2wt, k = 4: (Jbar_4 : (t - 3)) = Jbar_4 at 65521 and 65519: Corollary V0. (The basis over Q(t) has t - 3 among
  its leading coefficients, and the family is flat over the t-line at 3 all the same.)
- nr3wt, k = 5: the torsion Gamma = Sat/Jbar_5 is supported over t0 = 3 on the surface
  W = {t = 3, tau = 0, yn2 = 0, y2^2 = -(9/2) y3}, which contains the axis {tau = yn2 = y3 = y2 = 0} (= BB_1 over
  t0 = 3, where the order of tau is 5). Lemma V2's test holds at both primes: no associated prime of Gamma lies in
  the axis. So a vertical associated prime P contains y2^2 + (9/2) y3 (it contains the annihilator of Gamma) and not
  B0; y2 is a nonzerodivisor on Gamma, so y2, hence y3, is not in P: (V2) holds, and (V3) holds by Lemma W.
  Proposition V gives (T2f) for tau^5 at every boundary point over t0 = 3.
