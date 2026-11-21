Last updated 2026-11-21 09:53 by X38 (Codex, read-only-review collaborator)

# Deterministic certificate and closure gates for the X38 plane campaign

Status: **CLAIM, unrefereed theory**, with written proofs below. These are algorithms and
conditional implications, not a report that their hypotheses have been checked on the
X38 bivariate curves. They concern one plane, h0=3, at one specified finite-field
characteristic at a time. The present stage-11 construction does not establish the
finite stage-10 assertion, a statement for all h0, or a statement over Q.

## 1. A streamed full certificate from finitely many full-line certificates

Let k be a field and let g,s be independent indeterminates. Let

    A(g,s) in Mat_(r x n)(k[g,s]),   b=(1,0,...,0)^T,

where the first row represents the constant jet monomial. Every coefficient row of
the original polynomial identity must be included. In particular A is not merely the
selected square pivot matrix. For cofactor columns indexed by (i,e), its entries are
the coefficients of x^alpha in x^e F_i(g,s,x).

Suppose a is a verified upper bound for deg_g of every entry of A. Choose L distinct
training nodes a_1,...,a_L in k, and put

    Q(g)=product_j (g-a_j),
    ell_j(g)=Q(g)/((g-a_j) Q'(a_j)).

At each training node obtain a nonzero d_j(s) and a polynomial vector n_j(s), with
the complete, untruncated identity

    A(a_j,s) n_j(s) = d_j(s) b                         in k[s]^r.       (1)

Choose any nonzero scalar c_j in k, and write dtilde_j=c_j d_j and
ntilde_j=c_j n_j. Define the following actual polynomials, regardless of whether
their coefficients are materialized:

    D(g,s)=sum_j ell_j(g) dtilde_j(s),
    N(g,s)=sum_j ell_j(g) ntilde_j(s).                                  (2)

They have g-degree at most L-1. Assume D is nonzero. Take a further a distinct
validation nodes b_1,...,b_a, disjoint from the training nodes. At every b_l obtain
another complete identity (1), with a local pair d_b,n_b and scalar c_b. Require
the following equalities of entire polynomials or polynomial vectors in s:

    D(b_l,s) = c_b d_b(s),
    sum_j ell_j(b_l) ntilde_j(s) = c_b n_b(s).                           (3)

**Certificate lemma.** Under these hypotheses,

    A(g,s) N(g,s) = D(g,s) b                                            (4)

is a polynomial identity in k[g,s]^r. Consequently

    D(g,s) = sum_(i,e) N_(i,e)(g,s) x^e F_i(g,s,x)

is a full bivariate certificate, even if the N_(i,e) have been represented only
by their Lagrange formulas and streamed validation sums.

*Proof.* Each component of R=A N-D b lies in k[s][g] and has g-degree at most
L-1+a. At every training node it vanishes by (1) and the interpolation property
ell_j(a_i)=delta_ij. At every validation node it vanishes by (1) and (3). Thus R
has L+a distinct roots in g. The factors g-c for distinct c in k are pairwise
coprime over k[s], since their differences are nonzero elements of k. Their
product therefore divides each component of R. That product has degree L+a,
larger than the degree bound, so every component is zero. This argument uses
neither a generic-rank assertion nor a guessed bound for a true rational solution.
QED.

If D is supplied independently, rather than defined by (2), first check its
degree bound deg_g D<=d_D and its equality with dtilde_j at every training node.
Then replace the number a of validation nodes by

    C=max(L-1+a,d_D)+1-L.

Check D at all C validation nodes too. The same proof applies. When d_D<=L-1,
C=a. Validation must compare all numerator coefficients, not a random projection.

### Concrete conservative count

The recorded M60 core generation in runs/core11.txt reports maximum total degree
34 for the 52 symbolic polynomials. Multiplication by a jet monomial does not
increase parameter degree, and fixing h0=3 cannot increase it. The added guard
row has g-degree one. Thus a=34 is a conservative bound, provided the campaign
checks this bound directly against the exact source core that it hashes. A sharper
bound can be obtained by inspecting the g exponents of the used core polynomials;
a degree seen on one specialized line is not such an upper bound.

With L=1399, both D and the constructed N have g-degree at most 1398. The residual
has degree at most 1432, so **1399 training plus 34 validation lines, 1433 in all**,
suffice. This is 24 more than the earlier 1409-line interpolation-only plan.
The actual numerator degree may turn out larger than the horizontal probe suggests;
then the gate fails and L must be enlarged. No failed gate may be replaced by a
statement that the generic degree is probably smaller.

### Normalization, coordinate alignment, and finite storage

One useful normalization is the existing horizontal anchor H(g) at s=s_anchor:

    c_j = H(a_j)/d_j(s_anchor),

with both numerator and denominator nonzero. The SAME scalar multiplies every
entry of n_j and d_j. Use the same formula at validation nodes. This normalization
also retains factors depending only on g: independent monic normalization of
vertical denominators would lose their relative scale. Formula (4) does not assume
that the anchor has found the minimal global denominator; successful exact gates
establish the displayed certificate directly.

Local numerators reconstructed from series are usually expressed in
z_j=s-t0_j. Before coefficientwise accumulation choose one common z=s-t0_star and
replace each polynomial n_j(z_j) by

    n_j(z + t0_star - t0_j).

The denominator must be represented in the same common coordinate when compared.
Identical random seeds usually give identical centers, but an inversion failure
can change one line's center. Comparing arrays without this translation is invalid.
An affine change of s does not change the g-degree used in the proof.

Only the a validation sums

    V_l(s)=sum_j ell_j(b_l) c_j n_j(s)

must be retained while training samples stream past. With n=844 and numerator
s-degree at most 1092, 34 validation vectors use
34*844*1093=31,364,728 field elements: about 120 MiB as uint32 or 240 MiB as
int64. Check the degree of EVERY sample; never truncate an unexpected tail to
the allocated width. The proof also works with a larger, correctly recorded width.

Weights may be computed as

    ell_j(b)=Q(b)/((b-a_j)Q'(a_j)).

For p<2^31, one int64 coefficient product plus an already reduced accumulator is
less than 2^63. Reduce after each sample contribution; summing many unreduced
products is not safe. Distributed tasks may produce partial sums over disjoint
training-node blocks. Their manifests must identify the immutable node plan,
core, pivot support, characteristic, normalization, common center, and included
sample indices. The reducer must verify that every training node occurs exactly
once. Completion of an individual denominator sample does not imply completion
of its contribution to the numerator accumulators.

The full cofactors in (2) are an implicit exact certificate. A reproducible checker
can regenerate each local vector and accumulate the same sums; it need not store
the roughly 844-by-1400-by-1100 coefficient tensor. Hashes and logs alone are not
substitutes for the reproducible local identity and interpolation checks.

## 2. Formal resultants and a rigorous interpolation bound

Let A,B in k[g,s] be nonzero, with total degrees d_A,d_B and positive formal
s-degrees m,n. Write A=sum_i a_i(g)s^i and B=sum_j b_j(g)s^j. Let

    R(g)=Res_s(A,B)

mean the Sylvester determinant with those formal degrees.

**Degree lemma.**

    deg_g R <= n*d_A + m*d_B - m*n,                                   (5)

unless R=0, in which case this remains a bound on its possible support.

*Proof.* Every monomial in the Sylvester determinant contains n coefficients of
A and m coefficients of B, with total s-index weight mn. The latter follows
directly from the row and column indices in a determinant term, equivalently from
the universal weighted homogeneity of the resultant under s->lambda*s. Since
deg_g a_i<=d_A-i and deg_g b_j<=d_B-j, the g-degree of each determinant monomial
is at most n*d_A+m*d_B-mn. Sums cannot increase this bound. QED.

This can improve the d_A*d_B bound when the s-degrees are smaller than the total
degrees. The exact maximum-weight perfect matching of the Sylvester sparsity
pattern, using deg_g a_i and deg_g b_j as weights, gives another valid upper
bound. It is an optional refinement, not needed for (5).

With B_R denoting a justified bound such as (5), interpolation from B_R+1 distinct
points at which the FORMAL resultant is evaluated is deterministic. Additional
check points test implementation faults; they do not replace the degree bound.
There must be sufficiently many distinct field elements; otherwise use a suitable
extension field or a different exact representation.

### Leading-coefficient specializations

Calling a univariate resultant routine after specialization usually uses the
actual degrees of the specialized polynomials. Those degrees need not equal m,n.
Two sound options are available:

1. Skip every g=c for which either formal leading coefficient a_m(c),b_n(c)
   vanishes, and collect B_R+1 other distinct points. Then the actual and formal
   resultants agree at every used node.
2. Keep every chosen node but correct the specialized resultant as follows.

For option 2, assume first that both specialized polynomials are nonzero, with
actual degrees m'<=m,n'<=n. Let r be their ordinary univariate resultant. Then

    m'=m, n'=n:       R(c)=r;
    m'<m, n'=n:       R(c)=((-1)^n b_n(c))^(m-m') r;
    m'=m, n'<n:       R(c)=a_m(c)^(n-n') r;
    m'<m, n'<n:       R(c)=0.                                         (6)

If either specialized polynomial is zero, R(c)=0 because m,n are positive.
Constant nonzero specializations are covered by (6) using their ordinary
degree-zero resultant conventions.

*Proof of (6).* Homogenize in (s,z) to the fixed degrees m,n. A degree drop of A
introduces a factor z^(m-m') in its homogeneous form; a degree drop of B introduces
z^(n-n'). Binary resultants are multiplicative, with
Res(z,B_hom)=(-1)^n b_n and Res(A_hom,z)=a_m. If both degrees drop, the two forms
share z, so their resultant is zero. These identities give (6); they can also be
derived by the corresponding zero rows and columns in the Sylvester determinant.
QED.

Option 2 permits regular arithmetic or geometric evaluation grids, but it needs
explicit degree-drop controls, including a case in which both degrees drop. A
coordinate shear is NOT required merely to make leading coefficients constant
for the modular closure implication below. A shear may increase degrees and turn
already closed vertical lines into less convenient boundary curves.

## 3. Closing three certificate curves by two resultants and fibre gcds

Fix k=F_p and work over its algebraic closure. Suppose full certificates imply
that every surviving jet parameter (g,s) lies on

    A(g,s)=B(g,s)=C(g,s)=0.                                           (7)

Here verified factors supported on excluded or independently closed loci have
already been removed. Such removal is valid only when polynomial division is
exact and the removed factor is nonzero on the remaining domain. A factor seen
on one line is not automatically a factor of a bivariate polynomial.

For X38 take the remaining domain

    s != 0,   V(g)=g(g-6)(g+12) != 0,                                (8)

provided the entire g=6 and g=-12 lines have been independently closed at this
same characteristic; g=0 and s=0 are outside the original guarded domain.

Compute the formal resultants

    R12(g)=Res_s(A,B),   R13(g)=Res_s(A,C).

Every common affine zero in (7) makes both resultants vanish. This necessary
implication holds even where leading coefficients vanish: the formal resultant
is an element of the polynomial ideal of its two inputs, by the adjugate
construction for the Sylvester matrix. No properness or constant-leading-
coefficient hypothesis is needed for this implication over a fixed field.

If the two resultants are not both zero, let G be their monic gcd, allowing
gcd(0,R)=the monic associate of R. Divide from G every power of the verified
vertical factors in V. Replace the remainder by its squarefree part and factor
it into distinct monic irreducibles q(g). Zero resultants or large surviving
factors are unresolved work, not a successful closure test.

**Fibre criterion.** For every surviving q let K_q=k[g]/(q), a finite field,
and reduce A,B,C to polynomials in K_q[s]. Let H_q be their monic gcd, with the
convention that the gcd of three zero polynomials is zero. If every H_q is a
nonzero constant times a power of s, then (7) has no point in the domain (8).
In particular the criterion is immediate if G has no factor after V is removed.

*Proof.* Suppose a point in (7),(8) exists. Its g-coordinate is a root of G and
not of V, hence a root of some surviving q. This chooses an embedding of K_q in
the algebraic closure of k. Under that embedding its s-coordinate is a common
root of the three reduced polynomials, hence of H_q: the usual Bezout identity
for a polynomial gcd remains valid after field extension. A nonzero multiple
of s^e has no nonzero root. This contradicts s!=0. Every other embedding is a
Frobenius conjugate, and the same algebraic argument applies. QED.

To check that H_q has only the root zero, divide out all powers of s and require
that the remaining polynomial is a nonzero constant. There is no need to ignore
multiplicities or assume separability of H_q. If H_q=0, that fibre is entirely
unresolved. The factorization of the squarefree G uses genuine extension fields;
testing only F_p-rational roots would miss allowable algebraic parameter points.

An extra factor in gcd(R12,R13) is NOT itself a common point of all three curves.
At one g-value, A and B may meet at one s-value while A and C meet at another.
The K_q[s] gcd test removes exactly this projection-collision ambiguity. Conversely,
a non-s factor in H_q identifies residual common curve points, not necessarily
jets of the original system. Such points still require tests of the original
jet ideal, or another certificate. A third full high-degree resultant is not
necessary if these fibre gcd tests are affordable.

If A,B,C have a common curve, both displayed resultants can vanish identically.
A bivariate gcd or another certified case split is then required. Do not silently
discard that curve. A generic pencil B+lambda*C may alter accidental projection
collisions, but an empirical disappearance or genericity assertion is not a
replacement for exact resultant or fibre checks.

## 4. Cost and evidence limits

For degrees around 1600, two projected resultants may each have over two million
coefficients. Their final dense arrays are manageable; materializing all evaluated
univariate coefficient arrays simultaneously is not. The existing M57 backend
does the latter. A replacement should evaluate in bounded blocks, immediately
compute the univariate resultants, and retain only the scalar values needed for
interpolation. Fast multipoint evaluation or geometric-grid convolution can
reduce arithmetic; either requires an independently checked implementation.

The fibre criterion is particularly attractive when G becomes small after its
known vertical factors are removed. It has no uniformly small cost: large
irreducible factors require high-degree extension fields, and large common curves
need a different closure. The cost of curve recovery alone is not the cost of
these elimination and fibre steps.

The streamed identity gate supplies the previously missing deterministic passage
from line certificates to a plane certificate, conditional on every stated check.
It does not itself exclude the zeros of the certificate denominators. Sections
2-3 supply a separate sufficient closure criterion at the same prime. Both steps
must be carried out for each required prime. Agreement at two primes remains a
mod-p **CLAIM** under the repository evidence rules. Passing these steps at two
primes does not automatically establish characteristic-zero emptiness; that
requires an additional exact argument or exact certificates over Q.
