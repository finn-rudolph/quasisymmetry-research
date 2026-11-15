# The all-eta high-profile rank-drop point is obstructed

Evidence: **LEMMA, exact rational reduction and a degree-preserving
finite-field certificate proving a characteristic-zero obstruction.**
This is one parameter stratum of formal near-axis P5 data, not an exact
field construction or a universal nonexistence theorem.

Use the stellarator-symmetric, circular-base, pure n=2 problem of X28,
with B0=g=kappa0=1, sigma0=0, nonzero real eta,nu, and the particular
phi-independent beta branch through radial degree3. Normalize the first
curvature variation to cos(2phi). Use the variables in
`scope_audit.md`, Section7:

    y=eta^4, x=nu^2, p=P/eta^2, w=eta^2 z/nu,
    c2*=b2*/eta^2, c3*=b3*/eta^3, c4*=b4*/eta^4,
    J=j/(eta^2 nu), K=I4/nu, Q=P2/eta^4.

At **y=3,w=2**, no nonzero-nu first-order P5 branch extends to second
order in axis amplitude. In particular no real branch does so. The
result allows arbitrary second-order axis/profile corrections and the
one remaining free high-profile base direction.

## 1. Why this stratum needs separate treatment

The order2 and order3 matrices in the normalized first-order system have
determinants

    48x^2 y(2y-1-w),
    7962624x^4 y^7(2y-2-w).

The five maximal minors of the order4 matrix in (c40,c42,c44,Q) vanish
simultaneously, with xy!=0, precisely at y=3,w=2. This follows directly
from the factorizations in `runs/normalized_pivots.json`: four contain
y-1-w, while the fifth is a nonzero monomial times 2y-4-w. The two
linear factors vanish simultaneously only at (3,2). Their otherwise
nonzero factors are powers of x,y or numerical constants. Hence one
must not divide by a generic high-profile determinant and silently omit
this real point.

At y=3,w=2 the order2 and order3 determinants become432x^2 and
34828517376x^4. Both are nonzero for x!=0. They uniquely determine
(c20,c2c,c31,c33,J,K) as rational functions of (x,p), whose denominators
are only constants times powers of x. Their complete coefficients are
the `substitutions` object in `runs/scope_rankdrop.json`.

The specialized order4 coefficient matrix has rank exactly3 for every
x!=0. All four-by-four minors vanish, while rows1,2,3 and columns
(c40,c42,Q) have determinant -8707129344x^2. Thus the two independent
left-null compatibility equations are necessary and sufficient for a
high-profile solution, with one free scalar direction.

## 2. Exact first-order algebraic branches

After removing harmless nonzero row factors, the two left-null
compatibilities are

    H1=1944p^2 x-24480p x^3+67122p x^2-6480p x-243p
       +163824x^5-83596x^4-21414x^3-33714x^2+3780x+162=0,

    H2=-3402p^2 x^2+4536p^2 x-972p^2
       +13500p x^4+32310p x^3+163512p x^2-43362p x+2997p
       +576x^6+66228x^5-202505x^4+87052x^3
       -106578x^2+24624x-1566=0.

Their resultant in p is a nonzero numerical factor times x^2 R(x), where

    R(x)=4697371298304x^12-11086444791936x^11
         +58582952880192x^10+149977580740336x^9
         -59469870103380x^8-97722107952056x^7
         +44023722161064x^6-9259991055684x^5
         +1100710628883x^4+41889063978x^3
         -24813948402x^2+1500150780x+14014296.

Canceling the p^2 terms gives, at every root of R,

    p(x)=2(1723608x^7-2773926x^6+221939x^5+217323x^4
           -192024x^3-4617x^2-324x+486)
          /[9(39120x^5-275858x^4+22248x^3-6525x^2-432x+162)].

The denominator is coprime to R. Substituting this p(x) into H1,H2 gives
numerators divisible by R. These are exact polynomial assertions checked
by `scope_rankdrop.py`. Thus no root is discarded: R and this rational
formula describe exactly the possible nonzero-x branches. An exact
Sturm isolation finds six simple real roots, four negative and two
positive. The positive roots lie in the disjoint rational intervals

    (123/709,106/611),   (408/581,125/178).

The other six roots are nonreal. This root count is descriptive: the
quadratic obstruction below excludes every complex root, so no numerical
root location or real-positivity estimate enters the exclusion proof.

## 3. Quadratic incompatibility before the free high profile enters

Take the mode4 quadratic equation at physical order2 and the two such
equations at physical order3. They are affine in the second curvature
and normalized torsion coefficients (k2,T). Their scalar coefficients
involve only c20,c2c,c31,c33,J,K and the first-order parameters. Hence
they are independent of the free high-profile direction from Section1.

The source is the independent normalized recurrence checkpoint
`runs/audit_normalized_mode2_e2_n3.pkl.gz`. Its exact equivalence through
physical order3 to the original eta recurrence is checked separately by
`audit_normalized_compare.py` and recorded in
`runs/audit_normalized_compare_n3.json`. The polynomial coordinate change
is proved in `audit_normalized.md` and `scope_audit.md`.

Substitute the six lower rational formulas and p(x), then form the
three-by-three augmented matrix M(x) with columns (k2,T,1). Its nine
rational entries and their modular reductions are stored in
`runs/scope_rankdrop_quadratic.json`. `scope_rankdrop_quadratic.py` first
clears only source denominator factors consisting of numerical constants
and powers of nonzero nu,y, verifies the even nu parity after removing a
common nu power, and then substitutes x=nu^2. It expands det M by all six
signed products in the finite algebra below, rather than relying on a
floating-point rank.

Reduce modulo101. R retains degree12, and its monic reduction r has
ascending coefficient array

    r=[5,84,29,53,72,61,82,31,25,4,88,52,1].

All rational row denominators are units modulo r. The determinant has
residue d, with inverse e, given by

    d=[24,81,24,98,57,72,9,34,84,91,2,61],
    e=[31,93,29,99,57,22,88,90,92,63,36,66].

Their product has remainder1 modulo r. Therefore the determinant
numerator is coprime to R over Q: otherwise the rational resultant would
vanish, and every legitimate degree-preserving reduction at101 would
also vanish. The invertibility calculation proves the opposite. The
same argument proves that all rational denominators used in evaluating
the determinant are coprime to R. No irreducibility of R is needed.

An independent audit, `audit_rankdrop.py`, reconstructs the pressure
resultant by an exact Sylvester determinant, checks the rational pressure
formula and its guard, and evaluates the original raw quadratic source
coefficients directly in the quotient algebra using python-flint rather
than importing the producer's rational rows. All nine entries agree;
the six-product determinant and the displayed inverse multiply to1.
The passing output is `runs/audit_rankdrop.txt` with exact machine-readable
results in `runs/audit_rankdrop.json`.

Consequently det M is nonzero at every root of R. But consistency of
three affine equations in the two unknowns (k2,T) requires det M=0.
This contradiction excludes every first-order branch, including both
positive-real branches, regardless of the unused high-profile freedom.
QED.

## Reproduction and limits

    SW_TIMEOUT=20 swarm/sw run X30 swarm/X30/scope_rankdrop.py
    SW_TIMEOUT=30 swarm/sw run X30 swarm/X30/scope_rankdrop_quadratic.py
    SW_TIMEOUT=20 swarm/sw run X30 swarm/X30/audit_rankdrop.py

The recorded runs took about2s and10s respectively. The proof depends on
the stated beta branch, stellarator symmetry, normalized nonzero first
curvature variation, and the circular-base formal hierarchy. It does
not settle the two lower exceptional divisors w=2y-1 and w=2y-2, generic
eta data, or any global field-existence question.
