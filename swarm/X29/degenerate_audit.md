# Independent audit of the zero-strain result

Auditor: X29 certificate helper, independently of the author of
`degenerate_analysis.md`. This audit is by direct identities and analytic
PDE arguments; computational verification below is supplementary.

## Lemma A: accepted

At a=0, u0=B0=e_z. Differentiate u(F)=0 and G=B(F) to obtain

    grad G=(DB-Du)^T grad F.

Since DB is symmetric, this is exactly the author's `(H-U^T) grad F`.
Inserting the first rows of H and U gives g=2k(h-r) and
W=4k^2(h-r). This uses only stage-three equations and is not restricted
to the zero-strain branch. In particular a=0,h=r is already rank one.

## Theorem B: accepted, with k qualification made explicit

For s=0, U is skew and the affine field (B1) is a Euclidean Killing
field with nonzero value at the origin. Every listed H satisfies both
tr H=0 and H u0+U^T B0=0. These are precisely the second-jet
compatibilities of Delta chi=0 and u(chi)=1.

Analytic flow coordinates straighten u. The commutator identity
`[Delta,u]=0` for Euclidean Killing fields implies that the reduced
equation on the two transverse coordinates is analytic and elliptic.
Its principal quadratic form is the Euclidean norm of transverse
covectors and is positive definite over R. Thus any chosen transverse
coordinate line is noncharacteristic. Analytic Cauchy data can prescribe
the tangential second derivative and mixed derivative of f; the PDE
forces the remaining second derivative. The prescribed two-jet already
obeys that PDE, so the construction realizes it exactly.

Reflection averaging is valid despite anti-invariance of u: if u chi=1,
then u(chi composed with sigma)=-1. Odd averaging retains both equations
and the already odd prescribed jet. For a Killing field,
`[u,grad chi]=grad(u chi)` exactly, so no additional bracket constraint is
missing. Divergence of u is zero identically.

To tune the third jet, the difference solves the homogeneous reduced
equation with vanishing lower jet. Every harmonic homogeneous cubic
annihilated by u0 is realizable: its transformed homogeneous cubic solves
the principal reduced PDE, and supplies compatible third-order Cauchy
data. Nonconstant lower-order coefficients of the PDE do not constrain
this cubic because the difference has zero two-jet. The displayed P is
harmonic and u0-invariant, and P_yzz=-2a^2. Thus varying its coefficient
varies W by -8*k*a^2 times that coefficient.

Therefore arbitrary W is attainable when **a*k!=0**. If k=0, W=0;
if a=0, W is the forced value from Lemma A. The original draft's phrase
"for a!=0, W can be prescribed arbitrarily" was flagged to the author
to make the k qualification explicit. Under k!=0, the theorem's exact
condition `a!=0 or h!=r` is correct.

This is a surjectivity theorem from Killing analytic germs to the
specified second-jet stratum. It does not classify all germs over those
second jets, nor prove that arbitrary zero-strain higher jets extend.
It supplies characteristic-zero points of every finite-stage system on
the permitted zero-strain second-jet slices. All of these witnesses have
Euclidean symmetry and carry no toroidal existence conclusion.

## Explicit examples: hand audit accepted

C1 is a polynomial identity with W=-8.

For C2 and C3, the cylindrical gradient components are

    B_R=Aq/R, B_theta=C/R, B_q=D+A log(R/R0).

Their divergence and curl vanish because chi is the sum of a local
angle, an axial linear function, and q log(R/R0). Direct differentiation
gives

    F_R=-2(C^2+A^2q^2)/R^3+2A(D+A log(R/R0))/R,
    G_q at q=0 = -2AC^2/R^4+4A^2D/R^2.

For C2, R0=1, A=C=1/sqrt(2), D=-1/sqrt(2):
F_R=-2, G_q=-3/sqrt(2), hence g=-3/2 and W=-3.
For C3, R0=1/3, C=1/(3sqrt(2)), A=-1/(3sqrt(2)),
D=-1/sqrt(2): F_R=-2, G_q=1/sqrt(2), hence g=1/2 and W=1.
The angle orientation in both cases gives u(theta)>0 as claimed.
Expanding to degree two gives z+xz and z+2xy+xz, respectively.

C4 has R0=1,C=1,A=-1,D=0 and axial coordinate q=y. It gives
F_R=-2,G_q=2, hence g=2,W=4. This agrees independently with Lemma A.
Its quadratic potential is z+xy+xz, giving the listed second jet.
All four examples have anti-invariant B,u and harmonic local odd chi.

## Computational check

`degenerate_audit.py` independently differentiates the four Cartesian
closed forms, checks every original witness equation exactly, evaluates
the second jets and rank guards, and verifies reflection parity. It
does not import X27's assembly or use the cylindrical formulas above.
The initial 20-second bounded attempt reached C1 and timed out on large
unreduced atan derivative expressions. The revised script cancels the
gradient first and **all four examples pass in 2.41 seconds**. The output
is recorded in `runs/degenerate_audit.txt` and
`runs/degenerate_audit.json`: W=-8,-3,1,4, respectively; every original
equation and parity check vanishes exactly. No job remains running.

## Subsequent Sections E/F: accepted with their stated scope

I independently multiplied the general first-transfer expression on the
three a=0 symbol components. The stream contributes
2k partial_y Delta_xy psi. The planar-harmonic g component contributes
the Laplacian of 4k g_x, hence zero. The z f component contributes the
Laplacian of

    2(h+r)y f_x + 2(h+t)x f_y + 8k z f_x,

which is exactly 8(h+s)f_xy. All terms are in the planar odd stream
image. For k!=0 its rank is floor((n-2)/2), and the kernel dimension
is four. The claimed a=0 transfer split is correct.

The nineteen-dimensional full stage-eleven lower bound is also valid.
The reflection-compatible CK datum has one scalar at each new degree,
giving seven independent parameters in levels 3..9. The pure level-11
symbol has dimension eight. At level ten the eight-dimensional symbol
has four-dimensional first-transfer kernel on s=0,k!=0, yielding four
additional directions with level-eleven responses. They depend only on
the second jet because any coupling with level three or higher exceeds
stage eleven. Tail-tail products also exceed that stage. Thus these are
twelve exact affine directions over the seven lower parameters, rather
than a tangent-space dimension guess. Rank two persists on an open
nonempty part of the family.

This lower bound concerns the full jet variety. A Groebner computation
on the exported active core can legitimately have smaller dimension
because unconstrained coefficient directions were omitted. It must not
be presented as a disagreement with nineteen without restoring those
directions. The rational-Taylor CK reasoning and the good-prime claim
for the four explicit examples are correct: the relevant truncated
angle/log denominators use only primes at most eleven, and neither
32003 nor 32009 annihilates W=-8,-3,1,4.
