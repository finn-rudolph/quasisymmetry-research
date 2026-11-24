Last updated 2026-11-24 10:40 by M83 (Claude Fable 5.2)

# M83: lemmas for turning the mod-p UNIT of the (ii-a) first target into a proof, and the proof skeleton

Evidence words as in `rules/COMMON.md`. **Nothing here has been refereed.** Sections 1-5 are lemmas with complete
written proofs (commutative algebra; no computation enters them). Section 6 is the proof skeleton for fact f55883cb
with the finite checks it needs; Section 7 records what was measured for one escape direction (CLAIM level).
(ii-a) is NOT proved here.

## 0. Notation

- p is a prime (65521 in the application). Rings are commutative and noetherian. A *DVR above p* is a discrete
  valuation ring (O, pi) with p in pi O, fraction field K of characteristic 0 and residue field k; in the application
  O is the ring of integers of a finite extension of Q_p, and v is the valuation extended to an algebraic closure.
- For an ideal I of a ring S and a prime q of S, I_q := I S_q. For a ring map S -> k' to a field, the image of I
  generates the *fibre ideal*.
- B' := Z_(p)[h0, g0, 1/(h0 g0 (8h0 + g0))], the parameter ring with the three guards inverted. x = (a2v, a3v, s1v,
  nr2, nr3) are the unknowns of M52's chart N in ratio form (s1v and nr3 divided by nr2); f_1, ..., f_m in B'[x]
  are its stage-10 rows (m = 23; `swarm/M72/prior/chart72.py --chart N --ratio 1 --stage 10`).
- **Hypothesis (H0).** The rows exist over B' (the generator's eliminations use pivots that are p-units times
  monomials in the guards and nr2, so the same steps run over Z_(p)), and every stage-10 jet with s0 = 0, nr2 != 0
  over a point of Spec B' tensor Q gives a common zero of the f_j with nr2 != 0 (the eliminations are fraction-free
  and only unit factors are stripped, in any characteristic). Status: **exact on the line g0 = 6**
  (`work/chart72Q.py`, the generator with rational arithmetic; `runs/h0_exact.txt`): the 23 rows over Q[t] have
  denominators with the primes 2, 3, 5, 7, 13, 17, 19, 29, 61, 113, 397 only; reduced modulo 65521, 65519, 1000003
  and 2147483629 they are the generator's rows at these primes, term by term; and the reconstructed top pieces used
  in Sec. 7 and 8 are equal to the exact ones. The plane rows are not addressed.
- UNIT mod p (the input, CLAIM): M52's chart B at two primes and M61's chart AN at 65521 are the unit ideal over
  B'/p. The rows of chart N are not the rows of these two runs; Lemma S below gives: for every point Pbar of
  Spec B'/p, with values in a field, the rows f_j at Pbar have no common zero with nr2 != 0 ("UNIT(N)").

**Lemma S (UNIT(B) and UNIT(AN) give UNIT(N)).** Let A be a ring and L in A. If A/LA = 0 and A[1/L] = 0, then A = 0.
*Proof.* A/LA = 0 says that L is a unit of A; A[1/L] = 0 says that L is nilpotent; a nilpotent unit exists only in
the zero ring. QED
Use: A = (B'/p)[x, zt]/(f_1, ..., f_m, zt nr2 - 1), the ring of chart N modulo p, and L the linear form of the
generator's step 4 (E0 = u L a3v + r0, L linear in s1v with a unit coefficient c). Chart AN has the rows of chart N
and the inverse of nr2 L: its ring is A[1/L]. Chart B adds the row L and eliminates s1v through it: the
substitution s1v -> -(L - c s1v)/c is the isomorphism of A/LA with the ring of chart B (the generator performs it
fraction-free and strips units, which changes no ideal over B'[1/nr2]). So UNIT(B) is A/LA = 0, UNIT(AN) is
A[1/L] = 0, and A = 0 is UNIT(N). (This rests on the generator doing what its docstring says in steps 3 and 4:
`swarm/M72/prior/chart72.py`, read, not re-derived; a [1] obtained from a subset of rows or after a Kummer
substitution is a [1] of the full ideal.)

- Weighted charts. For w in Z_{>0}^5 write every row as f_j = sum_{i >= 0} l_{j,i}, l_{j,i} the part of w-degree
  D_j - i (D_j the w-degree of f_j, over B'; at a parameter point where a coefficient of l_{j,0} vanishes the true
  degree drops: such points are special, Sec. 6). For an index c with w_c = 1 the chart c is x_c = 1/tau,
  x_i = y_i tau^(-w_i) (i != c), and Phi_j(tau, y) := tau^(D_j) f_j = sum_i tau^i l_{j,i}(y, x_c = 1). For w_c > 1 the
  same formulas with x_c = tau^(-w_c) give a mu_{w_c}-cover of the chart (as in M46 Sec. 0); statements below are
  checked on the cover. The *order-k boundary ideal* is J_k := (Phi_j^{<k}, tau^k), Phi_j^{<k} := sum_{i<k} tau^i l_{j,i}:
  it depends only on the k top w-pieces of the rows. J_1 = (top forms, tau).

## 1. Lemma U (what a UNIT mod p excludes)

**Lemma U.** Let S be a ring and I an ideal with I + pS = S. If V is a local ring with p in its maximal ideal m_V,
there is no ring homomorphism phi: S -> V with phi(I) = 0.

*Proof.* 1 = i + p s with i in I gives 1 = p phi(s) in m_V. QED

With S = B'[x, z]/(z nr2 - 1): a common zero of the rows in characteristic 0 all of whose coordinates, the
parameters, 1/guards and 1/nr2 included, lie in the valuation ring of a place above p, does not exist. Every other
zero has, at that place, a non-integral parameter or guard inverse (Sec. 6, strata (c)), a non-integral jet
coordinate (strata (a)), or nr2 in the maximal ideal (stratum (n)).

## 2. Lemma N (the Nakayama step) and its three uses

**Lemma N.** Let S be a noetherian ring, q a prime of S with p in q, and I ⊂ C ideals of S. Assume
- (N1) C_q ⊂ I_q + p S_q (modulo p the two ideals agree at q);
- (N2) p is a nonzerodivisor on S_q / C_q.

Then C_q = I_q. Hence there is f in S \ q with f C ⊂ I, and for every homomorphism phi: S -> V to a local ring
(V, m_V) with phi(I) = 0 and phi^{-1}(m_V) ⊂ q we have phi(C) = 0.

*Proof.* Let c in C_q. By (N1) c = i + p s with i in I_q, s in S_q. Then p s = c - i lies in C_q, so s lies in C_q by
(N2). Hence C_q = I_q + p C_q. The S_q-module M = C_q / I_q is finitely generated and M = pM with p in the maximal
ideal of S_q, so M = 0 (Nakayama). C is finitely generated, so some f outside q multiplies its generators into I.
If phi^{-1}(m_V) ⊂ q then f is not in phi^{-1}(m_V), so phi(f) is a unit of V and phi(c) = phi(f)^{-1} phi(f c) = 0.
QED

**Corollary T (thick boundary).** Let theta in S, k >= 1, and assume
- (T1) theta^k lies in I_q + p S_q;
- (T2) p is a nonzerodivisor on S_q / (I + theta^k S)_q.

Then theta^k lies in I_q; if V is reduced, every phi as in Lemma N has phi(theta) = 0.
(Lemma N with C = I + theta^k S.)

**Corollary E (M46's Lemma E with L0 = 0, over Z_(p)).** Let C ⊃ I be an ideal with theta in C such that S_q / C_q
has no p-torsion and C_q ⊂ I_q + p S_q. Then theta lies in I_q. (Lemma N.) In M46's words: C is the ideal of a flat
family of boundary schemes that contains the zero scheme of I, and "L0 = 0" is (N1), the equality of the two ideals
modulo p at the point.

**Corollary R (rigidity along a family cut out by r equations).** Let C = (n_1, ..., n_r) ⊃ I and f_1, ..., f_r in I
with f_i = sum_j a_ij n_j. If det(a_ij) is not in q, then C_q = I_q. (The matrix is invertible over S_q; no
hypothesis on p.) For L = {s1v = nr2 = nr3 = 0} in raw coordinates this is the rigidity statement: where the
Jacobian of the stage-10 rows in the three normal directions has rank 3 at a point of L modulo p, every zero of the
rows through that point (values in a local ring dominated as in Lemma N) lies in L.

Remarks.
1. **Which hypothesis is which.** (N1) and (T1) are statements modulo p at one point: a Groebner or linear-algebra
   computation in characteristic p. For C = I + theta^k S with theta vanishing exactly off the set that the UNIT
   empties, (T1) holds for some k by the Nullstellensatz. (N2) and (T2) are statements about characteristic 0 and
   characteristic p together. I ⊂ C is trivial in Corollary T and is the characteristic-0 content in Corollary E
   (the rows vanish on the family C: polynomial identities over Q).
2. **Mod-p data cannot give (T2).** S = Z_(p)[tau], I = (tau^2 - p), theta = tau, k = 2: (T1) holds, S/(I + tau^2)
   = S/(tau^2, p) has p-torsion, and I has the zero tau = sqrt(p), which reduces to the boundary tau = 0. Modulo p
   this I is (tau^2), the same as for I = (tau^2). So every use of Lemma N needs one input from characteristic 0;
   what the lemma buys is that the input concerns only I modulo theta^k (Sec. 0: the k top pieces of the rows),
   not the rows.
3. **Arc form.** In the application S is taken over a DVR O above p, not over B': for an O-point P of Spec B' with
   reduction Pbar, S = O[tau, y], I = I(P) the ideal of the Phi_j at P, q a closed point (pi, tau, y - ybar) of the
   special fibre. Then (T1) is a statement about the fibre ideal at Pbar alone (theta^k in I(Pbar) at the boundary
   point), and (T2) is the O-flatness of O[tau, y]/J_k(P) at that point. Lemma N is used with pi in place of p (same
   proof).
4. **Against M46's Lemma E.** M46 works over a complex parameter base N, asks O/CC flat over N, and for L0 >= 1 a
   lower bound of a length on a dense set. Here the parameters are either coordinates of S (plane form) or fixed by
   the arc (Remark 3); only flatness over the DVR is asked. The case L0 >= 1 of M46 is replaced by a non-reduced C
   (Corollary T): no generic lower bound of a length, but a flatness statement for a thick boundary scheme.
5. **L0 = 0 needs no radical.** If tau lies in I(Pbar)_q, Corollary T with k = 1 applies: C = J_1 = (top forms, tau),
   whatever its nilpotents. "Flatness of the boundary family" is (T2) for J_1: a statement about the top forms
   alone. Computing rad(I + tau) (as `prior/lengthE.py` does) is not needed and can hide a jump.

6. **(T1) is also a statement about top pieces.** In a chart, with theta = tau and q a boundary point:
   tau^k lies in I(Pbar)_q if and only if tau^k lies in J_{k+1}(Pbar)_q. (If tau^k = i + tau^{k+1} a with i in I, then
   (1 - tau a) tau^k = i and 1 - tau a is a unit at q; the converse is trivial.) On a parameter set where J_k and
   J_{k+1} have the same leading ideal they are equal, so (T1) holds at all boundary points of the chart. So the
   whole boundary analysis, (T1) and (T2), uses the k + 1 top pieces of the rows only, and not the UNIT; the UNIT is
   used for stratum (u) and guarantees that some k exists at every boundary point.

## 3. Flatness over the DVR from Groebner data (how (T2) is checked)

**Lemma F (Hilbert functions).** Let T = O[X_0, ..., X_n], graded by positive integer weights, J a homogeneous
ideal, HF_K(d) = dim_K (T_K / J T_K)_d and HF_k(d) = dim_k (T_k / J T_k)_d. Then HF_k >= HF_K, and T/J is O-flat if and
only if HF_k(d) = HF_K(d) for all d. If so, (T/J)_(f), the degree-0 part of the localisation at a homogeneous f of
positive degree (the chart f != 0), is O-flat.

*Proof.* N_d = (T/J)_d is a finitely generated O-module, N_d ⊗ K and N_d ⊗ k are the two graded pieces (tensor
products are right exact), and a finitely generated module over a DVR is free plus torsion: dim_k N_d ⊗ k = rank +
number of torsion summands. T/J is flat iff every N_d is torsion-free. A localisation of a torsion-free module is
torsion-free, and so is its submodule of degree 0. QED

**Lemma F' (families).** Let J be a homogeneous ideal of B'[X]. For a point s of Spec B' let HF_s be the Hilbert
function of the fibre ideal. If s' lies in the closure of s then HF_{s'} >= HF_s (upper semicontinuity of the fibre
dimension of the finitely generated B'-modules (B'[X]/J)_d). Hence, if a closed point Pbar of the special fibre has
HF_Pbar = HF_eta, eta the generic point (characteristic 0), then for every DVR O above p and every O-point P with
reduction Pbar, HF_P = HF_Pbar and O[X]/J(P) is O-flat.

**Lemma G (Groebner criterion, affine, local base).** Let Lambda be a local domain with maximal ideal m, residue
field k and fraction field F, S = Lambda[x_1, ..., x_n], J an ideal of S, < a monomial order. Assume
- (G1) the reduced Groebner basis G of J S_F has all its coefficients in Lambda;
- (G2) LM(Jbar) = LM(J S_F), where Jbar is the image of J in k[x] (the same leading monomials modulo m).

Then J S_n = (J S_F ∩ S) S_n for every maximal ideal n of S containing m, and S/(J S_F ∩ S) is a free
Lambda-module. So S/J is Lambda-flat at every point over the closed point of Spec Lambda, and for every local
homomorphism Lambda -> O to a DVR the O-algebra O[x]/J O[x] is flat at every point of its special fibre.

*Proof.* The elements g_i of G are monic with coefficients in Lambda, so division by G works over Lambda: every a
in S is a = sum q_i g_i + r with q_i, r in S and no monomial of r in <LM(g_i)>. The remainder r is unique (two
remainders differ by an element of J S_F without a monomial in LM(J S_F), which is 0), so S = (G)S ⊕ Std, with Std
the free Lambda-module on the standard monomials, and NF: a -> r is Lambda-linear with kernel (G)S. If a lies in
Jsat := J S_F ∩ S then r lies in J S_F, so r = 0: Jsat = (G)S, and S/Jsat = Std is free. Reducing modulo m,
k[x] = Jsatbar ⊕ Std_k, so LM(Jsatbar) = <LM(g_i)>. Now Jbar ⊂ Jsatbar and by (G2) both have the leading ideal
<LM(g_i)>, so Jbar = Jsatbar, i.e. Jsat ⊂ J + m S. Let a in Jsat, a = j + sum m_nu s_nu with j in J, m_nu in m. Then
0 = NF(a - j) = sum m_nu NF(s_nu), so a - j = sum m_nu (s_nu - NF(s_nu)) lies in m Jsat. So Jsat = J + m Jsat, and
the finitely generated S-module Jsat/J vanishes at every maximal ideal n containing m (Nakayama). Flatness is
stable under base change. QED

**Lemma G' (local form; G need not be the basis of J).** Let Lambda be a local domain with maximal ideal m,
residue field k and fraction field F, S = Lambda[x], J an ideal of S, and G = {g_1, ..., g_r} ⊂ S monic for a
monomial order. Assume
- (G'1) G is a Groebner basis of the ideal (G) S_F it generates;
- (G'2) J ⊂ (G) S (every generator of J has remainder 0 on division by G);
- (G'3) the image Jbar of J in k[x] has the leading ideal <LM(g_i)>.

Then J S_n = (G) S_n for every maximal ideal n of S containing m, and S_n / J S_n is Lambda-flat.

*Proof.* As in Lemma G: division by the monic G over Lambda gives S = (G)S ⊕ Std (an element of (G)S has a
remainder in (G)S_F without a monomial in LM((G)S_F), which is 0, by (G'1)), so S/(G)S is free and, modulo m,
LM((Gbar)) = <LM(g_i)>. By (G'2) Jbar ⊂ (Gbar), and by (G'3) the leading ideals agree, so Jbar = (Gbar): (G)S ⊂ J + mS.
The normal-form argument gives (G)S = J + m (G)S, and Nakayama gives J S_n = (G) S_n. A localisation of a free
module is flat. QED

Lemma G is the case G = the reduced basis of J S_F. Lemma G' asks less: J S_F may have further components (they do
not meet the closed fibre), and G may come from anywhere, for instance from Groebner bases modulo several primes
by rational reconstruction; (G'1) and (G'2) are then exact verifications (remainders 0), cheap compared with
computing a basis over Q. This is the form used in Sec. 7.

**The hypothesis (G1) cannot be dropped, and the comparison of leading ideals alone proves nothing.** Lambda =
Z_(p), J = (x (p x - 1), p (p x - 1)) in Lambda[x]: J S_F = (x - 1/p), Jbar = (x), both with leading ideal (x); but
S/J has p-torsion at the point (p, x) (the class of p x - 1, a unit there), and the zero x = 1/p is not integral.
(G1) fails: the reduced basis {x - 1/p} is not integral. The same example shows that equal fibre lengths
(1 and 1) do not give integrality for a system that is not a complete intersection (`PRIOR_ART.md` Sec. 3.4).

**What has to be computed for (T2) at a boundary point (Pbar, z) of the chart c, order k.** One of:
- (i) (exact, plane) the reduced Groebner basis over F = Q(h0, g0) of the chart ideal J_k (with the inverse row
  zt nr2 G - 1 in chart form if only the part nr2 != 0 of the chart is wanted); then for every Pbar at which no
  denominator of that basis vanishes modulo p and at which the Groebner basis of J_k(Pbar) modulo p has the same
  leading monomials, Lemma G (Lambda = the local ring of Spec B' at Pbar) gives (T2) at all boundary points of the
  chart over Pbar, for all arcs through Pbar. The exceptional set is a curve of the plane mod p, known from the
  basis: the *special locus* of the direction (Sec. 6).
- (i') (exact, cheaper) by Lemma G' the basis need not be computed over Q(h0, g0): reconstruct a monic G from
  Groebner bases modulo several primes and verify (G'1), (G'2) over Q(h0, g0) (remainders 0). Done on the line
  g0 = 6 over Q(t) in Sec. 7.
- (ii) (exact, one arc) the same over Q at one rational P with Lambda = Z_(p): (T2) for that P only.
- (iii) (CLAIM) the leading monomials of J_k at the same rational points modulo several primes: equal leading
  ideals at five primes make (G2) plausible and say nothing about (G1).
J_k involves the pieces l_{j,i}, i < k, only: for k = 1 the top forms alone.

## 4. Lemma V (a non-integral zero reduces to a boundary zero of a chart)

**Lemma V.** Let O be a DVR above p, P an O-point of Spec B', x in K^5 a common zero of the rows at P with a
non-integral coordinate, and w in Z_{>0}^5. Put mu := max_i (-v(x_i)/w_i) > 0 and let c be an index where the maximum
is attained. Over K' = K(lambda), lambda^{w_c} = 1/x_c, the point tau := lambda, y_i := x_i lambda^{w_i} of the chart c
has v(tau) = mu > 0, v(y_i) = v(x_i) + mu w_i >= 0, y_c = 1, and Phi_j(P; tau, y) = tau^{D_j} f_j(P; x) = 0. So it is a
point of the chart with values in the valuation ring of K', and its reduction (0, ybar) is a common zero of the top
forms at Pbar: l_{j,0}(Pbar; ybar) = 0 for all j. The reduction lies in the torus of the boundary (all ybar_i != 0)
iff v(x_i) = -mu w_i for all i.

*Proof.* The valuations are computed in the statement; Phi_j(tau, y) = sum_i tau^i l_{j,i}(y) with y_c = 1 equals
tau^{D_j} f_j(x) by homogeneity of the pieces; reducing Phi_j(tau, y) = 0 modulo the maximal ideal gives
l_{j,0}(Pbar; ybar) = 0. QED

So for ONE weight vector w every escaping zero is seen in some chart of the weighted projective closure, but only
the zeros whose valuation vector is proportional to w land in the torus; the others land on coordinate strata of
the boundary, where the w-top forms are not their initial forms (Sec. 6, "directions").

## 5. Lemma I (integrality; complete-intersection form)

**Lemma I.** Let g_1, ..., g_n in B'[x_1, ..., x_n] (n equations, n unknowns), X' = Spec B'[x]/(g), and U ⊂ X' the
open set where X' -> Spec B' is quasi-finite. For a point s of Spec B' let N(s) := dim_{kappa(s)} O(U_s), the length
of the quasi-finite part of the fibre.
1. U -> Spec B' is flat.
2. If s' lies in the closure of s then N(s') <= N(s).
3. Let O be a DVR above p and P an O-point of Spec B' with reduction Pbar such that the fibres of X' over P and over
   Pbar are finite. Then N(Pbar) <= N(P), with equality if and only if every Kbar-point of the fibre over P has all
   coordinates integral over O.
4. If moreover N(Pbar) = N(eta), eta the generic point of Spec B', then every Kbar-point of the fibre over P is
   integral over O and reduces to a point of the fibre over Pbar.

*Proof.* 1. Let u in U over s; u is closed in its fibre, so the local ring of B'[x] at u is regular of dimension
dim B'_s + n. Its quotient by the n elements g has dimension >= dim B'_s, and <= dim B'_s + 0 because the fibre is
artinian at u. So g is part of a system of parameters, the quotient is Cohen-Macaulay of dimension dim B'_s, and it
is flat over the regular ring B'_s (Matsumura, Commutative Ring Theory, Thm 23.1).
3. Replace O by its completion (fibre lengths do not change; a Kbar-point is integral over O for all extensions of
   v iff it is so over the completion, the set of Kbar-points being Galois-stable). A = O[x]/(g(P)) is a finitely
   generated O-algebra, quasi-finite over O at the points of its special fibre; O being henselian, A = A_1 x A_2
   with A_1 finite over O and A_2 ⊗ k = 0 (EGA IV 18.5.11). A_1 is flat by 1., hence free, of rank dim_k A_1 ⊗ k =
   N(Pbar). So N(P) = N(Pbar) + dim_K A_2 ⊗ K. A Kbar-point of A_1 has a finite O-algebra as image: it is integral. A
   Kbar-point of A_2 with all coordinates integral would extend to the valuation ring and reduce to a point of
   A_2 ⊗ k = 0: so the points of A_2 are exactly the non-integral ones.
2. The same decomposition over the henselisation of B'_{s'} gives a part of U finite and flat of rank N(s') over
   it; its fibre over (a point above) s is contained in U_s. (This is the lower semicontinuity of the degree of a
   flat, quasi-finite, separated morphism: Deligne-Rapoport, Les schemas de modules de courbes elliptiques, II 1.19.)
4. N(Pbar) <= N(P) <= N(eta) by 3. and 2. QED

**Use for chart N, and its price.** The stage-9 system of chart N (9 rows and the inverse row, 6 unknowns x, zt) is
not a complete intersection, and for it the conclusion of 3. is false in general (the example of Sec. 3). Take
g = (five Z-linear combinations of the nine rows, zt nr2 h0 g0 (8h0 + g0) - 1): six equations in six unknowns; its
zero set X' contains the stage-9 cover V9. If N'(Pbar) = N'(eta) for this subsystem, every point of V9 over every P
reducing to Pbar is integral, and the UNIT (Lemma U) excludes a stage-10 jet over P. The hypotheses are: (a) the
fibre of the SUBSYSTEM over Pbar is finite, of length N'(Pbar) (mod p, one Groebner basis per point; N' can be far
larger than 338); (b) N'(eta), the generic degree of the subsystem in characteristic 0 (one exact computation over
Q(h0, g0), or a proof that no sheet of X' is non-integral for the Gauss valuation). (b) is again a
characteristic-0 input; N'(eta) >= N'(eta_p) always, with equality iff no generic sheet escapes p-adically.
**The lemma is not needed for the skeleton of Sec. 6**: a zero that is not integral reduces to a boundary point
(Lemma V) whether or not Pbar lies on the drop locus of V9, and Sec. 6 has to treat every boundary zero of the
stage-10 top forms over every Pbar anyway (Sec. 7: the boundary structure of the stage-10 rows does not see the
drop locus). Lemma I is a shortcut for single points P (the panel's use), not a stratum of the proof.

## 6. The proof skeleton for f55883cb (no stage-10 jet with s0 = 0, nr2 != 0, g0 != 0, in characteristic 0)

**Scope (checkpoint 1, correction (i)).** B' inverts the three guards, so this skeleton is about part 80ed3538 of
f55883cb: h0 g0 (8h0 + g0) != 0. The parts on h0 = 0 and on 8h0 + g0 = 0 (dc3541db, c4655d1a) are other facts with
their own line UNITs. Strata (c2), (c3) below are about parameter points whose guards are non-zero but not units
at the place, not about guards equal to 0.

Suppose a jet exists over a point of the plane with algebraic coordinates (if one exists over C, one exists over
Qbar: the set of failing points is a constructible set over Q). Choose a place above p, O the valuation ring of
the completion of a number field containing all coordinates. By (H0) it gives a zero x of the rows with nr2 != 0
over a K-point P. Exactly one of the following holds, and a proof has to close each.

| stratum | the zero | closed by | finite checks | status |
|---|---|---|---|---|
| (u) | P in Spec B'(O), x integral, nr2 a unit | Lemma U and the plane UNIT at p | the UNIT at 65521 (charts B and AN together) | CLAIM (M52, M61) |
| (n) | P in Spec B'(O), x integral, v(nr2) > 0 | Corollary T with theta = nr2 at the point xbar of {nr2 = 0}; void if the rows have no common zero on nr2 = 0 modulo p | (n1) the ideal of the 23 rows with nr2 = 0 is the unit ideal over B'/p (four unknowns); if not: (T2) for S/(I + nr2^k) at its zeros | (n1) holds on three lines mod 65521 (Sec. 7, CLAIM); plane: run stopped at 4.2 GB after 19 min (unfinished) |
| (a) | P in Spec B'(O), x not integral | Lemma V, then Corollary T at the boundary zero (Pbar, z) of a chart, theta = tau y_nr2 (theta = tau in the chart nr2): (T1) from J_{k+1} (Remark 6 of Sec. 2), k = k(Pbar, z); (T2) from J_k by Lemma G or F | for a finite set of weight vectors covering all valuation vectors (below): the boundary zeros of the top forms; k; the Groebner basis of J_k over Q(h0, g0) (exact), its special locus; (T1) and (G2) at the non-special Pbar; each special curve separately | one direction worked on one line (Sec. 7): chart nr2 closed for all parameter points on the line g0 = 6 whose reduction is not one of two special values (Lemma G' over Q(t), reconstructed rows; CLAIM); the same over Q(h0, g0), the two special points, the other charts and directions: open |
| (c1) | h0 or g0 not integral | the same analysis on a chart at infinity of the parameter plane (weights of (h0, g0) to be chosen so that the rows stay integral) | not analysed | open |
| (c2), (c3) | a guard in the maximal ideal: v(g0) > 0, v(h0) > 0 or v(8h0 + g0) > 0 | the guard lines are the boundary of the parameter chart: Corollary T with theta = guard (the plane UNIT gives (T1) off the lines only), or the line UNITs (CEN3; AXP2b, X37) in their own charts with a comparison of coordinates | not analysed here | open |

Strata (b) and (b') of `PRIOR_ART.md` (reduction into L, or onto nr2 = 0 off L, in raw coordinates) are, in the
ratio chart, parts of (n) and (a): a raw-integral zero with nr2 -> 0 has integral ratios (stratum (n)) or a ratio
tending to infinity (stratum (a)). In raw coordinates they are closed by Corollary R (rank 3 of the normal Jacobian
along L modulo p: b1f6d4ba on X41's chart, CLAIM; five lines open) and by V(rows) ∩ {nr2 = 0} ⊂ L modulo p (T3 as a
set statement; five points). Either formulation may be used; the ratio form needs (n1) instead.

**Stratum (a) in detail: what "closed" means, and what is open.**
1. *Charts (corrected at checkpoint 1: no fan is needed, but it pays).* By Lemma V every non-integral zero reduces
   to a boundary point of one of the five charts of ONE weight vector w, and Corollary T may be used at that point
   with whatever order k it has, in the torus or not. Two remarks organise the work.
   (i) *Overlap.* A boundary point of the w-closure whose x_c-coordinate is non-zero lies in the chart c, and a
   zero reducing to it is an integral point of the chart c (its coordinates there are y_i / y_c^(w_i/w_c), with y_c
   a unit; a root of y_c is taken on the cover). So a boundary point is closed as soon as it is closed in one
   chart that contains it, and after the charts c_1, ..., c_r only the points with x_(c_1) = ... = x_(c_r) = 0 are
   left.
   (ii) *Where the order is high, blow up (Lemma V', local).* Let q be a boundary point of a chart and u_1, ..., u_s
   chart functions vanishing at q, with weights omega_i > 0 (tau among them). A zero reducing to q with u_1 != 0
   has rho := min_i v(u_i)/omega_i > 0; if the minimum is attained at i = c, then over an extension with
   U^(omega_c) = u_c the functions U and u_i / U^(omega_i) are integral: the zero is an integral point of the chart c
   of the weighted blow-up of {u_1 = ... = u_s = 0}, and it reduces to its exceptional divisor {U = 0}. If the
   minimum is attained ONLY at c, and c is not tau, it reduces to the corner {U = 0, tau / U^(omega_tau) = 0}.
   (Proof: valuations, as in Lemma V.) The charts of the blow-up are monomial in the ratio coordinates, with two
   boundary variables (the old tau, rescaled, and U); Corollary T is used with theta = their product, and
   theta^k in I(Pbar)_q iff theta^k in (I + theta^(k+1))(Pbar)_q as in Remark 6.
   (iii) *Empty corners cost nothing.* If the chart ideal modulo p has no zero on a locus of the boundary, no zero
   of the rows reduces there (the reduction of a zero is a zero). This needs no input from characteristic 0.
   On the line g0 = 6 this is carried out in Sec. 8.
2. *Generic points of the plane.* For a direction, the boundary zeros of the stage-10 top forms exist over every
   Pbar (they do not know the drop locus of V9), and their scheme structure is constant on the complement of the
   special locus. There, (T1) is one computation modulo p at a generic point and (T2) is check (i) of Sec. 3.
   The order k is 1 where tau lies in I(Pbar) at the boundary point ("L0 = 0"); it is 3 on the component C_b of
   direction (2, 3, 1, 1, 1) (Sec. 7).
3. *Special locus.* For a direction, a chart and an order k: the Pbar where a leading coefficient of the family
   Groebner basis of J_k or J_{k+1} vanishes. It is a curve of the plane mod p (for direction (2, 3, 1, 1, 1), chart nr2, on
   three lines: the lines g0 = 6h0 and g0 = 9h0, Sec. 7). Over a special Pbar the global
   criteria (Lemma F, Lemma G) apply only to arcs P with the Hilbert function of Pbar, i.e. arcs inside a
   characteristic-0 curve that reduces to the special curve and carries the same structure (checked over Q at the
   two rational points of Sec. 7). For an arc that leaves that curve they do not apply; (T2) is then a local
   question at each boundary point over Pbar, and it can fail with a real zero behind it that leaves no trace
   modulo p (model: I = (tau^2 - a tau, b tau) with a = p, b = h0 - hbar has the zero tau = p over h0 = hbar; modulo
   p it is (tau^2, (h0 - hbar) tau): a jump at hbar and no solution off tau = 0). Typically a boundary component
   leaves the chart there (C_a at g0 = 9h0) and the question moves to another chart. Closing a special curve needs
   Lemma N with a flat C built from characteristic-0 knowledge of the family near the curve (the M46-M49 kind of
   work), in mixed characteristic over a 2-dimensional parameter germ. **This is the part of (a) that the mod-p
   data and the generic checks do not reach.**
4. So: stratum (a) is closable off the special loci by finitely many exact computations on top pieces (small ones:
   the bases of J_k over Q(h0, g0)) plus mod-p checks on top pieces; it is not closable by mod-p checks alone at any
   point (Remark 2 of Sec. 2); the special loci are few for the one direction measured (two points of a line) but
   each is an open local problem. (The list of directions is not an obstacle: item 1 and Sec. 8.)

## 7. The direction w = (2, 3, 1, 1, 1): measurements (CLAIM; g0 = 6, h0 = t; Singular, msolve; two charts)

Scripts `work/`, logs `runs/` (commands in the log headers). Rows mod p from `chart72.py` on the line (0,1,6,0).
- The w-top forms of all 23 rows contain only a2v, s1v, nr2. In the chart s1v with the inverse row (the part
  nr2 != 0), for t = 12345, 777, 31962 (the open place of `PRIOR_ART.md`), 32763 mod 65521: the chart ideal I(t) has
  dimension 2, multiplicity 5, tau^3 in I(t), tau^2 not in I(t); components C_a (reduced, (y_a2v, y_nr2) depending
  on t), C_b ((y_a2v, y_nr2) = (-3/16, -3/16), multiplicity 4, tau^2 in the primary ideal) and an embedded line
  y_nr3 = c(t) of C_b. Singular std and msolve -g 2 give the same leading ideal, in the charts s1v and nr2
  (`runs/gate1_N10_s1v.txt`, `gate2_N10_s1v.txt`, `gate_ms_N10.txt`).
  So k = 1 on C_a ("L0 = 0") and k = 3 on C_b: Corollary T applies with J_3, never Corollary E with the radical.
- The stage-9 sheet escaping at t = 31962 lands on C_b, on the embedded line, at (y_a2v, y_a3v, y_nr2, y_nr3) =
  (-3/16, -7598, -3/16, 12883) (a 0-dimensional embedded component of the stage-9 chart ideal there, absent at
  generic t; the chart nr2 gives the same point; `runs/gate3_*.txt`). The stage-10 ideal has no extra component at
  that point: its leading ideal at t = 31962 is the generic one.
- Families over the line (msolve, block order with t last; Gianni-Kalkbrener: off the roots of the leading
  coefficients the specialised basis is a Groebner basis with the same leading monomials). Chart nr2 (all boundary
  points with nr2-coordinate != 0 of the closure of weights w): J_3 and J_4 have the same 15 minimal leading
  monomials, and their leading coefficients vanish only at t = 0, -3/4 (guards), t = 1 (g0 = 6h0), t = 2/3
  (g0 = 9h0); the same at p = 65519 (`runs/jk_family_N10.txt`, `runs/jk_family_N10_k4.txt`,
  `runs/jk_family_checks.txt`). Hence for EVERY t0 of the line other than these (any residue degree): J_4(t0) =
  J_3(t0), so (T1) holds with k = 3 at all boundary points of the chart (Remark 6), and J_3(t0) has the generic
  leading ideal. The open place t = 31962 is not special. At t = 1 and t = 2/3, tau^3 still lies in I(t0), but the
  structure changes (at 2/3 the component C_a leaves the chart: multiplicity 4; `runs/gate1_N10_special.txt`).
- The components over Q(t) (Singular, top forms of the reconstructed rows; `runs/top_components.txt`), chart nr2:
  C_b: (a2v/nr2^2, s1v/nr2) = (-16/3, -16/3); C_a: (a2v/nr2^2, s1v/nr2) = (-76, 68)/(9t - 6). C_a leaves the chart at
  t = 2/3, which explains that special value; t = 1 is not visible in the top forms.
- t = 1 is probably a coordinate artefact of the chart nr2 (mod-p half, CLAIM): in the chart s1v with the inverse
  row the family has the roots 0, -3/4, 2/3, 39/16 and a cubic place, not 1, and J_3(1) has the generic leading
  ideal there; at t = 1 all boundary zeros have s1v-coordinate != 0, so lie in that chart; and 39/16 and the cubic
  place are not roots in the chart nr2. The two charts together leave t = 2/3 only. Over Q this needs Lemma G' in
  the chart s1v (not run).
- Two more lines mod 65521, chart nr2 (`runs/jk_family_other_lines.txt`): on (h0, g0) = (5, t) and on
  (1 + t, 2 + 3t) the family bases of J_3 have the same 15 minimal leading monomials, and their leading coefficients
  vanish only on the guards and where g0 = 6h0 or g0 = 9h0 (t = 30, 45; t = -4/3, -7/6), as predicted from the line
  g0 = 6. So on three lines the special locus of this direction is the pair of lines g0 = 6h0, g0 = 9h0 (CLAIM).
- Characteristic 0. The three top pieces of the 23 rows over Q[t] were reconstructed from 8 primes and validated
  at 4 (`work/recon_rows.py`; coefficients of at most 36 bits from a 248-bit modulus; denominators prime to 65521);
  this replaces an exact run of the generator and is not exact data in the sense of the rules. (Exact spot check,
  `runs/h0_spot.txt`: the four core polynomials over Q that contain none of a4v, a5v, a6v are rational multiples of
  the reconstructed rows r0, r3, r8, r18, term by term; the other 19 rows pass through the eliminations.)
  (a) Lemma G' on the whole line (`work/recon_gb.py`, `runs/recon_gb_nr2_k3.txt`). G: for each of the 14 minimal
  leading monomials of J_3 (chart nr2, no inverse row) one element of the block-order basis, reconstructed over
  Q[t] from msolve bases at 28 primes (868 bits; coefficients of at most 125 bits; validated at 65521, 65519,
  1000003). Verified in Singular over Q(t): (G'1) std(G) has the 14 leading monomials of G; (G'2) all generators of
  J_3 reduce to 0 modulo G. (Cross-check: at t0 = 7, 31962, 5/2, -1/3, 123/7 the ideal of G(t0) equals J_3(t0),
  computed by Singular std over Q directly; `runs/check_gb_point.txt`.) The leading coefficients of G factor over Q into t, t - 1, 3t - 2, 4t + 3 only; the
  integer denominators of G have the prime factors 2, 3, 5, 7, 17, 29, 37, 61, 67, 12756917. So for p = 65521 and
  every point t0 of the line mod p, of any residue degree, other than 0, 1, 2/3, -3/4: G is monic over the local
  ring Lambda of Spec Z_(p)[t] at t0, (G'3) holds (G mod p consists of elements of J_3 mod p, and J_3 mod p lies in
  (G mod p), so the leading ideals agree at t0), and J_3 is Lambda-flat at every boundary point over t0. With (T1)
  from the previous item, Corollary T gives:
  **for every algebraic t and every place v above 65521 at which t is integral and not congruent to 0, 1, 2/3 or
  -3/4, no zero of the 23 stage-10 rows over (h0, g0) = (t, 6) is non-integral at v with nr2 of maximal
  (2, 3, 1, 1, 1)-rate.** (CLAIM: the rows over Q are reconstructed, (H0), one engine for the verification, lemmas
  unrefereed. It covers every escape place of V9 on the line in this cone, t = 31962 and the non-rational places
  included, for parameter points ON the line; arcs that leave the line need the same over Q(h0, g0). The same
  statement holds at the places above 65519: G is validated there, 65519 divides no denominator, and the families
  J_3, J_4 mod 65519 have the same leading monomials and roots, `runs/jk_family_checks.txt`.)
  (b) Lemma G at single rational points (`work/exact_point.py`, `runs/exact_point_nr2_k3.txt`): at t0 = 7, 777,
  12345, 31962, 5/2, -1/3 and at the special values 2/3 and 1 the reduced Groebner basis over Q of J_3(t0) has no
  denominator divisible by 65521 (G1) and the leading monomials of J_3(t0) mod 65521 (G2): the jumps at 2/3 and 1
  modulo p are the reductions of the jumps in characteristic 0.
  Unfinished: Singular std over Q with t an unknown (23 min, no answer; `runs/exact_family_nr2_k3.txt`); the plane
  family mod p (3 GB exceeded; `runs/jk_plane_k3.txt`).
- Weaker evidence, superseded by the two items above: the leading ideal of J_3(t), J_3^h(t), J_4^h(t) is the same at
  p = 65521, 65519, 32003, 1000003, 2147483629 for t = 7, 777, 12345, 31962 (`runs/j3_lm_primes.txt`,
  `runs/jkh_lm_primes.txt`); a scan of the whole line modulo 251 and 257 finds 10 and 17 values where the
  weighted-homogeneous J_3^h is not generic (`runs/scan_special_small.txt`), all but t = 2/3 (and t = 1 in the
  chart nr2) sitting on nr2 = 0 (`runs/gate1_N10_special251.txt`, `runs/j3_lm_special251.txt`).
- Another chart, not carried through: nr2 = 1/tau with M72's weights (2, 4, 1, 1, 2). At t = 12345, 16089 (an escape
  place of V9 with exactly these pole orders), 31962 and 32763 the chart ideal of the full rows has the same
  invariants: boundary of dimension 1, multiplicity 7, tau^4 in I(t), tau^3 not (`runs/gate1_N10_w24112_nr2.txt`).
  So k = 4 there, again independent of the escape places; this chart contains the cone treated above and the
  measured sheet types (2,4,1,1,2), (4,6,2,2,2), (6,11,3,3,4). Its families J_4, J_5 were not computed.
- Stratum (n) on this line: the 23 stage-10 rows restricted to nr2 = 0 (ratio form), with t an unknown and the
  guard polynomial inverted, are the unit ideal modulo 65521 (msolve -g 2 and Singular std, 1 s; `runs/n1_line.txt`,
  `work/n1_line.py`): no zero of the rows on nr2 = 0 over any point of the line, so (n) is void there; the same on
  the lines (5, t) and (1 + t, 2 + 3t) (`runs/n1_other_lines.txt`). (The nine stage-9 rows are not the unit ideal
  on nr2 = 0 over the line g0 = 6: finitely many t.)
- Scaling. The top forms are jointly homogeneous with (h0, g0) (two gradings); the top two pieces together are
  not: only the w-grading survives (`runs/joint_grading.txt`, exact linear algebra on the supports of the plane
  rows). So the statements on the line g0 = 6 do not extend to the plane by scaling.

## 8. Stratum (a) on the line g0 = 6 after checkpoint 1: the cover, and what is closed (CLAIM; p = 65521)

All computations: `work/tfam.py` (families modulo p, msolve, block order), `work/trecon.py` (Lemma G' over Q(t):
reconstruction from 28 primes, verification in Singular), `work/corner.py`, `work/toric.py`; chart formulas in
`work/units.sh`; bookkeeping of the cones in `work/cover.py`. The rows over Q are exact (Sec. 0).
nu = (alpha2, alpha3, sigma, n, m) denotes minus the valuations of (a2v, a3v, s1v, nr2, nr3) of a zero.

**8.1 What one closure leaves.** For w = (2, 3, 1, 1, 1) the charts nr2 (order 3, Sec. 7), a2v (order 3) and a3v
(order 4) cover, by the overlap remark of Sec. 6, every boundary point except the line Lambda_0 = {a2v = a3v = nr2 = 0}
= P^1 with coordinates [s1v : nr3]. On Lambda_0 the order of tau is 7 (8 at 12 points and at the vertex [0 : 1]);
J_8 is nearly the full system, so Corollary T is not used there directly (`runs/orders5_s1v.txt`, `orders5_nr3.txt`).

**8.2 One weighted blow-up resolves the line (s1v side).** In the chart s1v, l_0 = {y_a2v = y_a3v = y_nr2 = 0} is the
locus of the raw-finite zeros with nr2 -> 0 (a2v, a3v and s1v_raw = nr2 s1v finite). Blow-up of l_0 with weights
(tau, y_a2v, y_a3v, y_nr2) = (1, 2, 3, 2) (Lemma V' of Sec. 6):
- chart tau = B_s (a2v, a3v, sig = s1v_raw, n = 1/s1v, m = nr3/s1v): the chart ideal at t0 = 12345 is 20 points on
  n = 0 and contains n: order 1;
- charts u, v, r (a2v, a3v, nr2 leads; two boundary variables T, U with T the strict transform of the old boundary
  and U the exceptional divisor; the cone spanned by w and (0, 0, 1, -1, 1)): order 3 in T U.
  Only their corners {T = U = 0} are new. Over the whole line the corner of u and the corner of r carry no zero of
  the rows modulo p except at t = 2/3 (`runs/corners.txt`): no zero reduces there, at no cost in characteristic 0.
  The corner of v carries the curve kappa_v = {Up = R = 0}, the strict transform of the boundary component
  C_0 = {y_a2v = y_nr2 = 0} of the w-closure.
- At kappa_v all components of the zero set lie in T = 0, so T alone is nilpotent there, and Corollary T is used
  with theta = T: J'_k = I + T^k is generated by the top k w-pieces written in the chart, as cheap as a w-chart.
  **Unit vT (closed):** J'_4 = J'_3 modulo p off the roots below, so T^3 lies in I(t0) at every point with T = 0;
  Lemma G' over Q(t) for J'_3: 22 leading monomials, std(G) keeps them, all 24 generators reduce to 0; leading
  coefficients: t - 3, t - 6, 8t - 45, 11t^2 - 33t + 288 and the guards; bad primes of G: 2, 3, 5, 7, 11, 17, 19,
  41, 61, 149, 433, 829, 72871 (`runs/tfam_line.txt`, `runs/trecon_vT_k3.txt`).
- **Unit a2vw (closed):** the w-chart a2v (mu_2-cover), k = 3: J_4 = J_3 modulo p; Lemma G' over Q(t): 11 leading
  monomials; leading coefficients 3t - 2, 4t - 9, 244t - 173 and the guards; bad primes 2, 3, 19, 61
  (`runs/fam5_line.txt`, `runs/recon5_a2v_k3.txt`).
- t = 1, special in the chart nr2 (Sec. 7), is not special in the chart a2v, and at t = 1 every boundary zero of
  the chart nr2 has a2v-coordinate != 0 (C_a = (-76, 68)/3, C_b = (-16/3, -16/3)): by the overlap remark t = 1 is
  closed for the cone "nr2 of maximal rate".
So with w the s1v side is: nr2w, a2vw, vT closed; open: the w-chart a3v (order 4; (T1) done; the reconstruction
needs more than 28 primes) and B_s (order 1, 20 points; many special values). The nr3 side (the vertex [0 : 1] of
Lambda_0) is worse: the corners of the analogous charts carry curves at mp = s1v/nr3 = 0, and the families are
heavy (`runs/toric_probes_nr3.txt`, `runs/toric_nr3_thetaT.txt`, `runs/vertex_nr3.txt`).

**8.3 The adapted cover: M72's weights wt = (2, 4, 1, 1, 2).** w is special: its top forms do not contain a3v and
nr3, which makes the boundary zero sets 2-dimensional and creates the vertex problems of 8.2. For wt the boundary
zero sets are curves and the corner zero sets are finite (`runs/probe5_w24112.txt`, `runs/vertex_s1v_wt.txt`,
`runs/toric_wt_corners.txt`, t0 = 12345):
| unit | chart | theta, order |
|---|---|---|
| nr2wt, a2vwt, a3vwt, nr3wt | the charts nr2, a2v, a3v, nr3 of the wt-closure | tau; 4, 4, 1, 5 |
| Bs | blow-up of the remaining point [0:0:1:0:0] (the s1v vertex), weights (1; 2, 4, 2, 1): chart tau = B_s | n; 1 |
| utT, vtT, rtT, qtT | the other four charts of that blow-up (cone spanned by wt and (0,0,1,-1,1)): only their corners are new; finitely many corner zeros (4, 8, 4, 3 points) | T; 4, 1, 4, 5 or 6 |
The nine cones cover every nu with max(nu) > 0 (checked on all integer vectors of a box by `work/cover.py`; the
proof is Lemma V for wt, the overlap remark, and Lemma V' at the vertex). The orders 4, 4, 5 and 5-6 of this
table sit on one point and one curve; Sec. 9 has the cover that is being finished (orders 1 where possible).

**8.4 Special values.** Each closed unit excludes the roots of its leading coefficients (and of D of Lemma C);
the list for the cover that is being finished is in 9.4. t = 2/3 (g0 = 9h0) is in several of them (in the w-closure
C_a leaves the chart nr2 there and the corners of u and r acquire zeros); t = 1 is special for the w-chart nr2 only.

## 9. The cover of stratum (a) on the line g0 = 6 that is being finished (CLAIM; p = 65521)

This section replaces the plan of 8.3. It uses M72's weights wt = (2, 4, 1, 1, 2), the rays e = (0, 0, 1, -1, 1) and
e'' = (0, 0, 1, -2, 2), and nothing from the w-cover of 8.1-8.2 (those units stay valid but are not needed).
Chart formulas: `work/units.sh`; all runs go through `cluster/job.sh` (locally: `work/jobrun.py`).

**9.1 Where the order is high** (full rows modulo p at 5 to 19 values of t0, Singular; `runs/orders5_wt.txt`,
`runs/orders_at_wt.txt`, `runs/corner_orders_at.txt`, `runs/orders_new_units.txt`, `runs/orders_at_e2.txt`).
In the wt-closure the order of tau is 1 at every boundary zero except
- one point Pb of the charts nr2, a2v, s1v: (a2v/nr2^2, s1v/nr2) = (-16/3, -16/3), a3v/nr2^4 = nr3/nr2^2 = 0 (the
  component C_b of Sec. 7 collapsed to a point): order 4;
- the curve Lambda' = {a2v = a3v = nr2 = 0} (coordinates [s1v : nr3]): order 5 on the axis of the chart nr3,
  9 at the vertex [0:0:1:0:0].
After the blow-up of the vertex (8.3) the corner points of u~, v~, r~ have T-order 1 (the order 4 reported in 8.3
is Pb, which lies in their open parts); the origin of q~, the end of Lambda', has order 6.
Transversally to the axis {tau = y2 = y3 = yn2 = 0} of the chart nr3 the rows are quasi-homogeneous for the weights
(1; 2, 4, 3) (minimal transversal monomials of the rows: yn2, y3, y2^2, tau y2, tau^3 for four rows, and the weight-4,
5, 6 analogues for the others). This is the direction e'': a2v, a3v finite, s1v ~ 1/tau, nr2 ~ tau^2, nr3 ~ 1/tau^2,
i.e. S = s1v nr2 -> 0, nr2 -> 0, N = nr3 nr2 finite: raw-finite. In the charts adapted to e'' the order is 1.

**Lemma C (certificate form of (T1), with localisation).** Let Sbar = F_p[t, zg][chart variables], Ibar the chart
ideal modulo p (the rows and zg g(t) - 1, g the guard polynomial), theta the boundary function, k >= 1,
h_1, ..., h_r in Sbar. If D(t) theta^k lies in Ibar + theta^(k+1) Sbar + (h_1, ..., h_r) theta^k Sbar for a polynomial
D(t), then for every t0 in the algebraic closure of F_p with D(t0) g(t0) != 0, theta^k lies in Ibar(t0) locally at
every point q of the fibre over t0 with theta(q) = h_1(q) = ... = h_r(q) = 0.
*Proof.* Specialise D theta^k = i + theta^(k+1) s + sum h_j theta^k s_j at t0: (D(t0) - theta s - sum h_j s_j) theta^k lies
in Ibar(t0), and the first factor is a unit at q. ∎
This is (T1) of Corollary T at q. `work/t1cert.py` finds D: one reduced Groebner basis G of
J = Ibar + theta^(k+1) + (h_j theta^k) for degrevlex with t an ordinary variable (msolve), then the first F_p-linear
relation among the normal forms of t^i theta^k modulo G (Singular) gives D, and reduce(D theta^k, G) = 0 is checked.
(Only "(G) inside J" is taken from msolve; a reduction to zero is a representation in (G).) D is the generator of
(J : theta^k) ∩ F_p[t]; it is usually much smaller than the list of roots of leading coefficients of the two
block-order families of Remark 6, and for several units it is 1.

**9.2 The cover.** Let x be a zero of the rows over P = (t, 6), not integral, t integral with reduction t0.
1. (Lemma V for wt.) x is an integral point of the wt-chart c for every c that maximises nu_c / wt_c, and reduces to
   a boundary zero of that chart.
2. If c = a3v is possible: unit **a3vwt** (every boundary point; k = 1). If c = nr2 is possible: unit **nr2wt** (every
   boundary point; k = 4). If c = a2v is possible and neither of the two: the boundary point of the chart a2v has
   y3 = yn2 = 0: unit **a2vwt** (k = 4, used at the boundary points with yn2 = 0, where the order is 1).
3. Otherwise only s1v and nr3 maximise. If nr3 does: the boundary point lies on the axis of the chart nr3: unit
   **nr3wt** (k = 5, used on the axis).
4. Otherwise x reduces to the origin of the wt-chart s1v. Lemma V' for (tau; y2, y3, yn2, yn3) with the weights
   (1; 2, 4, 2, 1): if tau attains the minimum, x is an integral point of B_s reducing to n = 0: unit **Bs** (k = 1,
   every boundary point). If not, x reduces to a corner point T = U = 0 of u~, v~, r~ or q~; a corner point of q~
   with Up, Vp or R != 0 is a corner point of u~, v~ or r~: units **cut, cvt, crt** (theta = T, k = 1, at the corner
   points).
5. Otherwise x reduces to the origin of q~ (T = Y = 0, Up = Vp = R = 0). Lemma V' for (T; Up, Vp, R) with the weights
   (1; 2, 4, 3): if T attains the minimum, then a2v, a3v, N = nr3 nr2, nr2/N = T^2 Y and s1v/nr3 = T are integral: x is
   an integral point of B_n reducing to n = 0: unit **Bn** (k = 1, every boundary point). If not, x is an integral
   point of Z2, Z3 or ZN (Up, Vp, R leading) and reduces to its triple corner T = U = Y = 0.
   The triple corner of ZN carries no zero of the rows modulo p; the triple corner zeros of Z3 have W != 0, so that
   x is then an integral point of Z2 as well: unit **Z2** (theta = T, k = 1, at its triple corner).
So ten units and two emptiness statements close stratum (a) on the line off the union of their exceptional values:
a3vwt, nr2wt, a2vwt, nr3wt, Bs, cut, cvt, crt, Bn, Z2. (`work/cover.py` confirms on the box [-4, 4]^5 that the
cones of {nr2wt, a2vwt, a3vwt, nr3wt, Bs, Bn, cut, cvt, crt, Z2, Z3, ZN} contain every nu with max > 0.)
Alternative to step 5: the corner of q~ with theta = T, k = 6 (unit cqt of 8.3); it is the heaviest computation and
is only a fallback (cluster request QTT).

**9.3 The units: status at the hand-back (2026-11-24 10:40).** Copy of the table of `result.md` Sec. 2; `result.md` Sec. 5 says
how the answers of the pending cluster jobs are put in (cells of this table, the lists of 9.4, and the sentence
below).

| unit | chart; theta; k; where it is used | (T1) modulo p | (T2): Lemma G' over Q(t) | status |
|---|---|---|---|---|
| a3vwt | wt-chart a3v; tau; 1; every boundary point | done: D = 1 (`runs/cert_order1_65521.txt`); also J_2 = J_1 (`runs/batch_t1_65521.txt`) | done: 29 leading monomials (`runs/trecon_a3vwt_k1.txt`) | **closed** |
| a2vwt | wt-chart a2v; tau; 4; boundary points with yn2 = 0 (the others lie in the chart nr2) | done: order 1 there, D = 1 localised at yn2 = 0 (`runs/cert_order1_65521.txt`) | done: 61 leading monomials (`runs/trecon_a2vwt_k4.txt`) | **closed** |
| nr3wt | wt-chart nr3; tau; 5; the axis y2 = y3 = yn2 = 0 (the others lie in the charts above) | done twice: J_6 = J_5, 24 minimal leading monomials, sha256 7e1113e442f97280: local (`runs/batch_t1_65521.txt`) and cluster job 30349428 (`rounds/R10/cluster_out/M83_T1HIGH/T1HIGH_30349428.txt`) | done: 23 leading monomials (`runs/trecon_nr3wt_k5.txt`) | **closed** |
| nr2wt | wt-chart nr2; tau; 4; every boundary point (order 4 only at Pb) | done: D = 1, cluster job 30349426 (`rounds/R10/cluster_out/M83_T1HIGH/T1HIGH_30349426.txt`; 189 basis elements, 569 s, 3.1 GB) | done: 33 leading monomials (`runs/trecon_nr2wt_k4.txt`) | **closed** |
| Bs | chart B_s; n; 1; every boundary point (20 over a generic t) | done: D = 1, cluster job 30349430 (`rounds/R10/cluster_out/M83_BSU/BSU_30349430.txt`; 269 basis elements, 218 s, 4.1 GB; locally it was killed at the 3 GB cap) | **pending: RECON72** job 30350453 (28 primes: reconstruction failed, `runs/trecon_Bs_k1.txt`) | (T2) pending |
| cut | corner T = U = 0 of u~ (chart utT); T; 1 | done: D of degree 9, localised at U = 0 (`runs/cert_corners_65521.txt`) | **pending: RECON72** job 30350455 (28 primes: reconstruction failed, `runs/trecon_utT_k1.txt`) | (T2) pending |
| cvt | corner T = W = 0 of v~ (chart vtT); T; 1 | done: D of degree 9, localised at W = 0 (same log) | **pending: RECON72** job 30350456 (local run with 28 primes: reconstruction without failures, 424-bit coefficients, 44 leading monomials, (G'1) passed, (G'2) not reached: Singular stopped at the wrap-up, `runs/trecon_vtT_k1.txt`) | (T2) pending |
| crt | corner T = Z = 0 of r~ (chart rtT); T; 1 | done: D of degree 8, localised at Z = 0 (same log) | done: 24 leading monomials, 387-bit coefficients (`runs/trecon_rtT_k1.txt`) | **closed** |
| Bn | chart B_n; n; 1; every boundary point | done: D = 1 (`runs/cert_order1_65521.txt`) | **pending: RECON72** job 30350454 (not run locally) | (T2) pending |
| Z2 | chart Z2 of the cone (wt, e'', e); T; 1; its triple corner T = U = Y = 0: the one point R = 0, V = -2/(3t) | **pending: Z2U** jobs 30349452, 30349455 | **pending: Z2U** jobs 30349457/59/61/62, 30349463 | both pending |
| (ZN) | triple corner of ZN | no zero over the whole line: UNIT with t an unknown (`runs/corner_Z_line.txt`) | not needed | **done** |
| (Z3) | triple corner of Z3 | its zeros are R = 0, W^2 = -3t/2; with W = 0 added: UNIT (same log), so they lie in Z2 | not needed | **done** |
| cqt (fallback for Bn + Z2) | corner of q~ (chart qtT); T; 6 | done: J_7 = J_6, 25 minimal leading monomials, sha256 bbfcbd0548dcaf8a, cluster job 30349465 (`rounds/R10/cluster_out/M83_QTT/QTT_30349465.txt`) | pending: QTT jobs 30349466-69, 30349470 | only needed if Z2U fails |

When all ten units are closed (or cqt in place of Bn and Z2), the statement proved is: *for every algebraic t, integral
at the place above p = 65521, whose reduction is not a guard (0, -3/4) and not a root of the list of 9.4, the rows of
chart N over (t, 6) have no non-integral zero with nr2 != 0* (stratum (a) of Sec. 6 on this line; CLAIM: one prime,
one engine per step, Lemmas N, G', V, V', C unrefereed).

**9.4 Exceptional values.** For a unit with order k: the roots modulo p of (a) the leading coefficients of the basis G
of J_k over Q(t) (Lemma G'), (b) the leading coefficients of the block-order family of J_k modulo p (equal leading
ideals at t0), (c) D(t) of Lemma C, or the leading coefficients of the family of J_(k+1); the guards are excluded
throughout. In all units computed so far (a) and (b) coincide. `work/lists.py` assembles them:
`runs/lists_65521.txt` (every factor, modulo p), parts in `runs/lists_65521.json`. As the lists stand:
- union over the nine units computed: 103 irreducible factors modulo 65521 (59 linear, i.e. 59 residues t0 in F_p; 44 of
  degree 2 to 60, the three largest, of degree 38, 47, 60, from the family of Bn): 372 values in the algebraic closure;
- per unit: a3vwt 12 factors, a2vwt 10, nr3wt 15, nr2wt 5, crt 13, cut 20, cvt 28, Bn 18,
  Bs 21 (parts (a) pending where (T2) is pending; in the units computed (a) and (b) coincide, so they should add nothing);
- exceptional among the values tested: 3 (all nine units), 6 and 27/5 (Bs, Bn and the three corners), 9/4 (a3vwt, a2vwt,
  the corners), 2/3 (a3vwt, nr2wt, cvt), 21/8 (a3vwt, cvt), 15/4 (a2vwt, cut), 3/4 (crt, cvt), 27/4 (nr3wt), 1 (Bs only);
- NOT exceptional: the eight escape places of the stage-9 cover on this line, 31962, 16089, 17766, 30594, 42376, 31325,
  11923, 54288 (`PRIOR_ART.md` Sec. 3.2), and 5/2, 2.
In the lists the corner units appear under their chart names: crt = rtT, cut = utT, cvt = vtT.
The overlap remark could shorten the list (a value is special for stratum (a) only if every unit that contains the
boundary point excludes it); this was not done.
