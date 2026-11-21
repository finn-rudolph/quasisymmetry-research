Last updated 2026-11-21 15:58 by X38 (Codex, residual-review collaborator)

# Reading the finite residual of the X38 certificate cover

Evidence level: **CLAIM, unrefereed theory**, with complete conditional proofs.
The statements below are exact algebra over a specified finite field. They do
not assert that any residual point is a jet, that the h=3 plane is decided, or
that a characteristic-zero conclusion follows. Actual factors and fibre checks
belong in the run logs, not in these conditional proofs.

## 1. Setup and the meaning of the residual

Let k=F_p, and let A,B,C in k[g,s] be the three nonzero certificate curves AFTER
exact removal of factors supported on excluded or independently closed lines.
For X38 the remaining g-domain excludes the zeros of

    W(g)=g(g-6)(g+12),

and the original guarded domain also has s!=0. The removed entire lines g=6,-12
must have been closed at the same characteristic. The original denominators have
additional common axis/vertical factors; their full zero sets must not be
identified with the zero set of the stripped triple A,B,C.

Put M=C+lambda B for a specified lambda in k, and compute FORMAL Sylvester
resultants with the polynomial degrees before specializing g:

    R0(g)=Res_s(A,B),    R1(g)=Res_s(A,M),    G(g)=monic_gcd(R0,R1).

Assume both resultants are nonzero. Every common affine zero of A,B,C lies above
a zero of G. This follows either from the Sylvester matrix or from the universal
resultant Bezout identity: R0 belongs to (A,B), and R1 belongs to (A,M), which is
contained in (A,B,C). This implication holds even at degree drops. The converse
need not hold: the two resultants can vanish at different points over the same g,
or because their homogenized pairs share a point at infinity.

Suppose exact division gives

    G(g)=c * W0(g) * Q(g),

where c is nonzero, W0 has only roots 0,6,-12, and Q is coprime to W. All possible
remaining triple points project to roots of Q. Multiplicities in G or Q are not,
by themselves, numbers of common triple points.

## 2. Determinant valuation bounds the fibre gcd degree

Let q in k[g] be monic irreducible, and let K=k[g]/(q). Write v_q for its
polynomial valuation. Assume q does not divide the formal leading coefficients
in s of A,B,M, so their degrees do not drop on reduction modulo q. Denote the
reductions by a,b,m in K[s], with m=c+lambda b, and their unchanged degrees by
deg(a)=r, deg(b)=t and deg(m)=u. All are positive and nonzero here.

**Lemma 1.** Under these hypotheses,

    deg gcd(a,b) <= v_q(R0),
    deg gcd(a,m) <= v_q(R1),

and consequently

    deg gcd(a,b,c) <= min(v_q(R0),v_q(R1)) = v_q(G).                 (1)

**Proof.** Work over the discrete valuation ring O=k[g]_(q), whose residue field
is K. For the pair A,B its Sylvester matrix S is a square matrix over O with
determinant equal to R0 up to sign. Since R0 is nonzero, Smith normal form over O
has diagonal entries epsilon_i*q^(e_i), where epsilon_i are units and e_i>=0.
Thus v_q(det S)=sum e_i. Its nullity after reduction to K is the number of e_i>0,
which is at most that sum.

It remains to identify that nullity. The reduced Sylvester map is

    K[s]_(<t) + K[s]_(<r) -> K[s]_(<r+t),   (f,h) |-> f*a+h*b.

Write a=d*a0 and b=d*b0, where d is the monic gcd, deg d=e, and a0,b0 are
coprime. Every kernel vector is (f,h)=(w*b0,-w*a0). The degree restrictions are
equivalent to deg w<e. Hence the kernel dimension is exactly e, establishing
the first inequality. The second follows from the pair A,M in the same way.

A polynomial divides a,b,c if and only if it divides both gcd(a,b) and
gcd(a,c+lambda b). Therefore the triple gcd divides both pair gcds, and its degree
is bounded by the minimum of their degrees. Finally, the valuation of the gcd
of two nonzero univariate polynomials is the minimum of their valuations. This
gives (1). The argument works for every degree of irreducible q; it does not
require q to split over k. QED.

**Corollary 1.** If v_q(G)=1 and the no-degree-drop hypotheses hold, the triple
gcd is either 1 or a monic linear polynomial. One exhibited common root in K
therefore determines the COMPLETE triple fibre gcd and rules out additional
triple points over extensions of K.

This inference uses the multiplicity of q in the actual resultant gcd. A merely
squarefree LIST of factors, without verification of their original exponents,
would not suffice. The degree-preservation hypotheses also matter: at simultaneous
leading-coefficient drops the fixed-size Sylvester nullity can include infinity.

## 3. Using a common pair curve to exhibit the root cheaply

Suppose F in k[g,s] is nonzero, with exact verified divisions

    A=F*A0,    C=F*C0.

For a residual irreducible q satisfying Corollary 1, let f be the reduction of F
in K[s]. A positive-degree polynomial T=gcd(f,b) divides gcd(a,b,c). Consequently
if T is nonconstant, it must be monic linear and is exactly the full triple gcd.
One can check its divisibility by f and b by polynomial remainders; the global
divisions then establish divisibility by a and c as well.

If f=alpha*s+beta with alpha!=0 in K, the root is simply

    s = -beta/alpha in K.

Evaluate b at this root. A zero value certifies existence; Corollary 1 certifies
uniqueness and completeness of the fibre. This can avoid taking a gcd of two
degree-thousand polynomials over a large extension field.

**Failure limitation.** If gcd(f,b)=1, this does NOT exclude a triple point away
from F=0: the equations A0=C0=B=0 could still have a solution. A full fibre gcd
or another exhaustive argument is needed for that branch. Likewise, finding F
as a common factor of two selected certificates does not show that it is an
obstruction intrinsic to the original jet equations or to every certificate
with the learned support.

### Specialized rational-curve lemma for the observed pair factor

Assume p does not divide48 and exact division establishes that A and C both
contain the factor

    F(g,s)=g*s-N(g),
    N(g)=(g^2+18g-1008)/48=(g-24)(g+42)/48.                     (2a)

Exact zero substitution A(g,N/g)=C(g,N/g)=0 is also sufficient to establish
this divisibility. Over k(g)[s] the factor theorem gives F|A and F|C. Since
gcd(g,N)=1 (here N(0)=-21 is nonzero at the two primes), F is primitive in
k[g][s], so Gauss's lemma gives the divisions already in k[g,s]. Alternatively,
the zero substitutions directly prove the root-existence steps below without
constructing either quotient. No numerical sampling replaces these identities.

Assume deg_s B=n=1087 and deg_s C<1087, as in the recorded campaign. Define
the UNIVARIATE polynomial

    T(g)=g^n B(g,N(g)/g)
        =sum_(j=0)^n b_j(g) N(g)^j g^(n-j),                 (2b)

where B=sum b_j(g)s^j. The second expression is polynomial and gives a cheap
exact computation; no extension-field gcd is required. In particular,

    T=Res_s(F,B).

The upper bound on deg T is n+deg_total(B)=1087+1573=2660. One can compute T by
Horner multiplication by the quadratic N and monomial shifts of the b_j's.

Suppose additionally that:

1. Q is the squarefree degree2318 residual of G after removing only g=0,6,-12;
2. Q is coprime to all formal leading coefficients needed in Corollary 1;
3. Q=(g+48) Qoff, and the polynomial T, after maximal exact removal of g=0,6,-12,
   has the same monic normalization as Qoff;
4. Qoff(24) and Qoff(-42) are nonzero;
5. A(-48,0)=B(-48,0)=C(-48,0)=0.

**Lemma 2.** Under these checkable hypotheses, the entire common zero set of
the stripped A,B,C off g=0,6,-12 consists of the boundary point (-48,0) and
exactly2317 distinct points represented by

    Qoff(g)=0,    48*g*s-g^2-18*g+1008=0.                    (2c)

All2317 points in (2c) have s!=0, and there are no additional points over the
same g-values or away from the displayed rational curve.

**Proof.** Every surviving triple point projects to Q=0. At a root alpha of
Qoff, the coordinate alpha is nonzero and is not6 or-12. By hypothesis3 and
(2b), B(alpha,N(alpha)/alpha)=0. Equation(2a), together with F dividing A and C,
then makes all three curves vanish at that point. The simple multiplicity of
the irreducible factor of alpha in G and the preserved-degree hypotheses allow
Corollary1 to be applied. The displayed point is therefore the ONLY triple
point above alpha, even over an algebraic closure of its residue field.

Since Qoff is squarefree of degree2317, it has exactly2317 distinct roots over
the algebraic closure. Hypothesis4 and the factorization of N show that none
has N(alpha)=0, hence none has s=0. At g=-48 hypothesis5 exhibits the common
point s=0. Corollary1 again gives uniqueness, so the whole fibre gcd is s.
There are no other roots of Q, and therefore no other triple points in the
remaining g-domain. QED.

The boundary point (-48,0) is NOT on F: N(-48)=9, while the F-root at g=-48 is
-3/16. Thus this one boundary point and the2317 points on F are distinct parts
of the certificate-cover intersection. Their geometric explanation need not
be the same.

There is a useful internal consistency identity. With A=F*A0 and M=C+2B, the
degree assumption deg_s C<deg_s B gives Res_s(F,M)=2T. Multiplicativity of
resultants therefore yields

    R0=T*Res_s(A0,B),
    R1=2T*Res_s(A0,M).

Thus T must divide G up to a nonzero scalar. The simple residual factors of T
are genuine points on the shared pair curve, not merely projection collisions.
This factorization also explains why replacing C by C+2B repairs a zero
anchored resultant but cannot remove basepoints on F=0,B=0.

The small rational coefficients in (2a) are hypotheses to check separately
at BOTH primes. Reducing one prime's residue representatives at the other
prime would not establish them. The resulting statement remains about the
three certificate curves over these finite fields, not about actual jets or Q.

## 4. Exact representations and counts of simple residual points

Suppose Q is squarefree, with distinct monic irreducible factors q_i. For each i
suppose an exhaustive fibre calculation, or Corollary 1 plus an exhibited root,
gives

    h_i(s)=gcd(A mod q_i, B mod q_i, C mod q_i)=s-r_i,
    r_i in K_i=k[g]/(q_i).                                      (2)

Store r_i as its canonical polynomial representative of g-degree less than
deg(q_i). The pair of equations

    q_i(g)=0,    s-r_i(g)=0                                    (3)

is an exact finite-field representation of that fibre's point orbit. Since a
finite field is perfect, q_i has deg(q_i) distinct roots over an algebraic closure.
Equation (3) gives one point for each g-root. Hence the number of DISTINCT affine
triple points above Q is

    sum_i deg(q_i) = deg Q.                                   (4)

An irreducible factor of degree d represents d conjugate geometric points, not
one geometric point. Conversely, different factors give disjoint point sets
because their g-coordinates are disjoint.

If r_i=0 in K_i, the entire orbit lies on the excluded line s=0. If r_i!=0, it is
a unit in K_i and NONE of the conjugate s-values is zero. Thus the number of
off-boundary points is the sum of deg(q_i) over r_i!=0. In particular, if
deg Q=2318 and the only zero-root component is q=g+48, then there are exactly
2318 distinct stripped-triple points above the residual and2317 with s!=0.
This numerical conclusion is conditional on all the specified fibre checks.

The Chinese remainder theorem gives a unique polynomial r(g) modulo Q whose
restriction modulo every q_i is r_i. Consequently the finite set can also be
represented as

    Q(g)=0,    s-r(g)=0.

For the off-boundary set omit the factors with r_i=0 and apply the same Chinese
remainder construction to the remaining factors. If some h_i=1, that fibre is
empty and is omitted as well; it is a projection artifact rather than a point.

### When scheme-theoretic simplicity follows

A linear fibre gcd alone does not universally rule out transverse nilpotents.
Here the VERIFIED squarefree resultant gcd supplies the missing condition.
Let J=(A,B,C) in k[g,W^(-1),s]. By univariate Bezout, G is a k[g]-linear
combination of R0,R1, so G belongs to J. Since W0 is a unit in this localization,
Q belongs to J. The Chinese remainder theorem identifies

    k[g,W^(-1),s]/(Q) = product_i K_i[s].

Under this identification the image of J in the i-th component is precisely
the principal ideal (h_i). If every h_i is linear as in (2), the quotient by J is
the product of the fields K_i. It is therefore reduced: the stripped triple
intersection in this g-domain has no hidden point multiplicities. Components
with h_i=1 contribute the zero ring and may simply be omitted. Localizing further
at s removes exactly the components with r_i=0.

This is a statement about the localized ideal of the stripped THREE CURVES.
It is not a statement about the scheme of jets, nor about the full raw-denominator
ideal before removing its common axis factors. The large multiplicities on g=0,
6,-12 are not covered by this simplicity argument, since those fibres are inverted.

## 5. Separating finite points, projection coincidences and infinity

For a residual factor q, compute over its residue field

    U=gcd(a,b),    V=gcd(a,c+lambda b),    H=gcd(a,b,c)=gcd(U,V).

The following causes can overlap.

- H=1 means no affine triple point. If U,V nevertheless both have positive degree,
  their disjoint root sets give a genuine projection coincidence: the two resultants
  vanish at different points over the same g.
- H=s^e, e>0, means the only affine triple point on that fibre is s=0, which is
  excluded. Remove powers of s from U,V before describing any additional
  off-boundary projection coincidence.
- deg H>ord_s H means genuine off-boundary points of the certificate cover remain.
  This alone supplies no jet and no counterexample to (AX).
- Simultaneous formal-degree drops of a pair create a common point at infinity
  in its homogenization. They can force the formal resultant to vanish even if
  the actual univariate gcd is 1. At a fibre with a zero polynomial, record that
  degeneracy separately instead of treating degree -1 as an ordinary finite degree.

In this campaign the stripped formal s-degrees are1084,1087,1085. With lambda=2
and p!=2, M=C+2B has degree1087 and lc_s(M)=2*lc_s(B). Thus every common factor
of lc_s(A) and lc_s(B) forces both formal resultants to vanish at infinity. It
need not divide lc_s(C), and it need not support a finite triple point.

At fibres where finite points and infinity coexist, a resultant valuation cannot
be partitioned into those contributions from gcd SUPPORT information alone.
Such a partition requires additional local intersection analysis. Record the
valuation and all detected causes without calling that valuation a point count.

Finally, irreducible factor degrees can differ between two primes because splitting
types differ. Report each literal factorization, then compare total degrees and
the degrees assigned to structural strata. Agreement of such numbers is useful
evidence but does not identify the finite-field coefficients or prove a theorem
over Q.

## 6. What a nonempty finite residual says about the cover

The nonempty common zero set of three denominators consists of basepoints of
THIS chosen certificate cover: all three certificates become unable to assert a
nonzero parameter value there. If all these points lie on F=gcd(A,C) and B=0,
the shared pair curve explains how the third section leaves a finite set of holes.
This identifies a dependency among the selected sections, not necessarily an
intrinsic obstruction of the full learned support or of the jet ideal.

To distinguish the latter possibilities one could check the full coefficient
support at a particular point or find another certificate nonzero there. A fibre
rank inconsistency for a fixed support would still concern that support, not the
existence of a jet. Closing all genuine remaining points requires another valid
argument; completing resultant recovery or recognizing their structure does not
by itself decide the plane.
