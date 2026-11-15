# X23: no invariant exceptional modes for separable axisymmetric vacuum profiles

Evidence: **LEMMA, written reduction and propagation proof, with reproducible
exact-Q polynomial-minor certificates.** The conclusion concerns the
rotation-INVARIANT sector of V(B), not its nonzero angular eigenmodes or
generalized angular modes. No nonlinear quasisymmetric field is constructed.

## Theorem V1 (the complete separable invariant sector)

Let, on R>0 with a local angular branch,

    chi = C phi + g(R) + h(z),
    Delta chi = 0,
    B = grad chi,
    V(B) = {v : div v = 0, (sym grad v) B = 0}.

Assume the background has a point in U, where

    F = |B|^2, G = B.grad F, G != 0,
    W = det(grad F, grad G, B) != 0.

Every rotation-invariant local C^6 member of V(B) is an axial translation
plus an axial rotation. The same conclusion holds for formal germs. In
particular there is no rotation-invariant non-Killing exceptional mode in
this entire additively separable family, with arbitrary real parameters.

The theorem also applies at points of this family outside U; the U
hypothesis merely removes the simpler degenerate parameter branches from
the classification relevant to the mission.

### 1. All separable harmonic profiles and normalization

The harmonic equation is

    g'' + g'/R = -h''.

Its two sides depend on independent variables, so both are constant.
Hence, with real constants a,b,d,e,

    chi = C phi + a(z^2-R^2/2) + bz + d log R + e.       (1)

If C=0, both gradients grad F and grad G and the field B lie in the
meridional plane, so W=0. If a=0, then

    F = (C^2+d^2)/R^2+b^2,
    G = -2d(C^2+d^2)/R^4,

and again W=0. Thus U requires aC!=0.

An axial translation removes bz, and multiplication of chi by a nonzero
constant does not change V(B). A spatial dilation rescales the metric by
a constant and therefore transports the equations defining V(B). Using
these operations, and the reflection phi -> -phi if a/C<0, every remaining
profile becomes

    chi = phi + z^2-R^2/2 + d log R,                   (2)
    B = A e_R + R^(-1)e_phi + D e_z,
    A = d/R-R, D=2z,

for some arbitrary real d. The normalization preserves rotation invariance
and Killing fields. No parameter d has been discarded.

For exact U guards in this normalization, put k=d^2+1. Then

    F=R^2-2d+k/R^2+4z^2,
    G=-2R^2+2d+2k/R^2-2dk/R^4+16z^2,
    W=32z[-3R^6+kR^2+2dk]/R^6.                    (2a)

Thus U is exactly R>0, G!=0, z[-3R^6+kR^2+2dk]!=0. For every real d
this is a nonempty dense open set. These formulas and the strain reduction
below are independently checked by `vacuum_separable_check.py`, whose
exact symbolic output is `runs/vacuum_separable_check.json`.

### 2. A polynomial first-order system

Write an invariant vector field as

    v = p(R,z)e_R + R q(R,z)e_phi + r(R,z)e_z.

Its six strain entries are

    S_RR=p_R, S_phiphi=p/R, S_zz=r_z,
    2S_Rphi=R q_R, 2S_phiz=R q_z,
    2S_Rz=p_z+r_R.

Consequently div v=0 and S_v B=0 are exactly the following four polynomial
equations (all multipliers used to clear denominators are nonzero on R>0):

    R p_R+p+R r_z = 0,
    2(d-R^2)p_R+R q_R+2Rz(p_z+r_R) = 0,
    (d-R^2)(p_z+r_R)+R q_z+4Rz r_z = 0,
    R^2(d-R^2)q_R+2R^3z q_z+2p = 0.                 (3)

The last three left sides are respectively 2R(SB)_R, 2R(SB)_z,
and 2R^2(SB)_phi. Thus the reduction is necessary and sufficient and
has no division by A,D,G,W or d.

### 3. The finite matrix and its known three-dimensional kernel

At a center (R0,z0), put x=R-R0,y=z-z0. Let A6(R0,z0,d) be the matrix
which sends the ordinary Taylor coefficients of (p,q,r) through total
degree six to the four left sides of (3) through degree five. There are
3*28=84 columns and 4*21=84 rows. The script
`vacuum_separable_matrix.py` gives the complete monomial ordering and
assembles every entry by polynomial multiplication and differentiation.
All entries are polynomials in (R0,z0,d), affine in d.

Two exact kernel vectors are p=0,q=1,r=0 and p=0,q=0,r=1, the axial
rotation and translation. There is also a top-degree kernel vector at
every center where (A0,D0)!=(0,0):

    ell = D0 x-A0 y,
    (p,q,r) = (A0, -(A0^2+D0^2), D0) ell^6.          (4)

Indeed all lower-order coefficient terms multiply degree-six unknowns
and contribute only degree >=6, which is truncated. For the principal
symbol, the physical vector coefficient is

    T=(A0,-R0(A0^2+D0^2),D0),
    xi=(D0,0,-A0), B0=(A0,1/R0,D0).

We have xi.T=xi.B0=T.B0=0. The principal symbol of div is xi.T;
that of 2S_v B is (xi.B0)T+(T.B0)xi. Both vanish. Thus (4) really
is a kernel vector. It is independent of the two constants above.

It follows that rank A6<=81 generically, and hence identically by the
polynomial-minor identity principle. Wherever an 81-minor is nonzero,
the kernel is EXACTLY these three vectors. Its projection through degree
five therefore consists only of the two axial Killing vectors. In
particular every actual solution of (3) has zero strain at such a center.

### 4. Exact parameter coverage by three minors

`vacuum_separable_certificate.py` chooses 81 independent rows and columns
at d=0 for each of three centers, and computes the resulting determinant
as a polynomial in d. Every entry is affine in d, so its degree is at
most 81. The computation evaluates the determinant by exact integer FLINT
arithmetic at d=0,...,81 and interpolates by exact finite differences;
these 82 values prove the polynomial identity. It checks one additional
integer value independently. The primitive polynomials P1,P2,P3 have
degree 42. Their row and column index lists and ALL coefficients are
recorded in `runs/vacuum_separable_certificate.json`, so no minor or
polynomial reconstruction is hidden.

The centers and relevant exact gcds are

    P1: (R0,z0)=(1,1),
    P2: (R0,z0)=(1,2),
    P3: (R0,z0)=(2,1),
    gcd_Q[d](P1,P2)=(d-1)^3,
    gcd_Q[d](P1,P2,P3)=1.                            (5)

The JSON also records their exact factorizations. The script recomputes
both gcds over Q. Therefore for EVERY real (indeed every complex) d, at
least one of these three explicit 81-minors is nonzero at its indicated
spatial center. This is a parameter-uniform exact certificate, not a
finite numerical scan or an inference from floating-point ranks.

### 5. Moving-center proof for actual and formal germs

Fix any real d. By (5), one of the three selected minors, considered as
a polynomial function Delta(R0,z0,d) of the center, is not the zero
polynomial. Its nonzero locus is dense in the connected half-plane R0>0.
At every point of that locus, Section 3 implies that any C^6 solution
of (3) has p=0 and q_R=q_z=r_R=r_z=0. These statements hold densely
in any local domain, hence everywhere by continuity. Thus q and r are
locally constant and v is an axial Killing field.

For a formal germ, the same argument is algebraic. Recenter Delta at
the formal base point; a nonzero polynomial remains a nonzero formal
power series. Form the matrix (3) of differentiated equations through
order five over the fraction field of the formal series ring. The minor
Delta is invertible there, so rank is 81 and the three explicit kernel
vectors of Section 3 exhaust the kernel. The jet of the formal unknown
solution lies in that kernel. Projection onto orders zero and one gives
p=0 and q_R=q_z=r_R=r_z=0 in the fraction field, hence in the formal
series ring, which embeds into it. The formal solution is therefore
exactly an axial rotation plus translation. This step needs neither
convergence of the formal solution nor the general finite-type theorem.
QED.

## Scope and open work

The theorem is a complete classification of invariant modes for all
separable harmonic profiles, including the arbitrary logarithmic
parameter. It excludes no nonzero angular eigenmode and no generalized
angular mode. Therefore it does NOT by itself prove that the whole
separable family is absent from the exceptional set defined by full V(B).
The root agent's independent multipole certificate handles the full V(B)
for the d=0 quadrupole subfamily and other homogeneous examples.

Subsequent X23 work closes the non-invariant gap for (1):
`full_separable_theorem.md` and `full_separable_audit.md` prove full
analytic/formal V(B)=Killing for every real parameter by two larger
stage9 polynomial minors. The proof above remains an independent,
smaller invariant-sector argument with a C^6 conclusion.

Arbitrary nonseparable harmonic profiles and a general invariant-sector
differential classification remain open.
The angular profiles of X17/X19 are nonseparable and remain the known
invariant vacuum exceptions. No new exceptional family was obtained here.

Reproduce the exact parameter-uniform result with

    swarm/sw run X23 swarm/X23/vacuum_separable_certificate.py

The bounded run completed in under one second; no process remains active.
