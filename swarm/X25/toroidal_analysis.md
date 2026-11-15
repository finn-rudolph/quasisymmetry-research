# X25: invariant strain modes at an elliptic circular magnetic axis

Evidence: **LEMMA, complete analytic/formal proof** for the axis theorem
below. The theorem concerns modes that extend to the magnetic axis.
It does not prove that an arbitrary local off-axis germ extends there.

## 1. A two- or three-dimensional invariant space at an elliptic axis

Let a real analytic axisymmetric divergence-free field on a neighborhood
of the circle `R=R0>0,z=z0` have the flux representation

    B=(psi_z e_R+I(psi)e_phi-psi_R e_z)/R,
    I(psi0)!=0,
    grad psi(R0,z0)=0,
    Hess psi(R0,z0)=[[a,b],[b,d]] definite.

The definite Hessian supplies locally nested compact toroidal flux
surfaces. No force balance is needed for the following assertion.

**Theorem 1.** The analytic rotation-invariant solution space

    V0(B)={v: [partial_phi,v]=0, div v=0, S_v B=0}

on a connected neighborhood of this magnetic axis has dimension at most
three. It always contains the two axial Euclidean Killing fields
`partial_z,partial_phi`. Modulo these two fields it has dimension at
most one, and the functional

    v -> partial_R v_z(R0,z0)

is injective on the normalized quotient. If `b=psi_Rz(R0,z0)!=0`, the
space consists exactly of the two axial Killing fields. The same
statements hold for formal meridional germs at the axis point.

**Proof.** Write `x=R-R0,y=z-z0` and

    v=A(R,z)e_R+R eta(R,z)e_phi+Z(R,z)e_z,
    q=psi_R, r=psi_z.

The full divergence and strain equations, with denominators cleared,
are

    R A_R+A+R Z_z=0,
    2r A_R+I R eta_R-q(A_z+Z_R)=0,
    r(A_z+Z_R)+I R eta_z-2q Z_z=0,
    R^2(r eta_R-q eta_z)+2 I A=0.                 (1)

At the axis q=r=0. The last equation gives A(0)=0; the middle two give
grad eta(0)=0. Subtract the axial Killing field
`Z(0) partial_z+eta(0) partial_phi`, so A,Z,eta all vanish at the base.
If A=Z=0 identically, the middle equations give grad eta=0, hence the
normalized v is zero. Otherwise let m>=1 be the least total degree of
a nonzero homogeneous term in (A,Z).

The middle two equations determine grad eta as products of q,r (order
one) with first derivatives of A,Z. Since I R is a unit,
`grad eta=O(m)`. The final equation then gives `A=O(m+1)`.
The first equation at degree m-1 consequently gives
`partial_y Z_m=0`, so `Z_m=alpha x^m` with alpha!=0.

Use q=a x+b y+O(2), r=b x+d y+O(2) in the middle two equations. Their
degree-m terms are

    (eta_R)_m=alpha m x^(m-1)(a x+b y)/(I0 R0),
    (eta_z)_m=-alpha m x^(m-1)(b x+d y)/(I0 R0).

Equality of mixed derivatives gives, for m>=2,

    (m+1)b x^(m-1)+(m-1)d x^(m-2)y=0.             (2)

Since definiteness implies d!=0, this is impossible. For m=1 the
same derivative equality gives 2b=0. Thus the only possible nonzero
normalized mode starts with `Z_1=alpha x`, and requires b=0.

If b!=0, no nonzero normalized mode exists. If b=0, two normalized
modes with equal partial_R Z(0) have a difference whose meridional
part either vanishes identically or has order m>=2, already excluded.
Their difference therefore vanishes. This proves the dimension bound
and injectivity. Analyticity identifies a field with its Taylor germ;
for formal germs the same lowest-degree argument works directly. QED.

The coordinate axes R,z are the physical cylindrical axes. A rotation
of the meridional coordinate plane is not being used to diagonalize the
Hessian: the condition b!=0 has actual geometric content. An off-axis
exceptional germ may fail to extend regularly to the axis, so Theorem 1
cannot by itself establish the local X18 rank criterion on U.

## 2. Relation to global periodic linearization

Theorem 2 and Corollary 3 of `pressure_modes.md` prove a complementary
statement: an invariant V(B) mode tangent to psi is a constant multiple
of the axial rotation when I!=0 and G=B(|B|^2)!=0 on an open patch.
The average of every globally periodic full linearized MHS witness
variation is tangent to psi, because averaging

    partial_phi(delta psi)=-delta k(psi)

annihilates the left side. Consequently no invariant non-Killing mode
is the zero angular component of an actual globally periodic full
linearization. This conclusion does not require extension across the
axis. Conversely Theorem 1 concerns V(B) itself and does not assume
the extra global lifting compatibility.

The complete Fourier equations and their single-valuedness limitations
are in `pressure_modes.md`. Nonzero angular modes and local-to-global
continuation of arbitrary V(B) germs remain outside Theorem 1.

## 3. A complete invariant-mode exclusion for one toroidal Solov'ev family

Evidence: **LEMMA, exact polynomial certificates over Q[c] and Q[c]/f**.
The certificates are necessary Taylor conditions used to exclude actual
fields; no finite jet is promoted to a field.

Consider, for every real c>0,

    psi=(R^2-1)^2+c R^2 z^2, I=1,
    B=(2c Rz)e_R+R^(-1)e_phi
                -[4(R^2-1)+2c z^2]e_z,
    p=-(8+2c)psi+constant.                         (3)

These are exact MHS fields because
`Delta_*psi=(8+2c)R^2`, so Grad-Shafranov holds with I'=0 and
P'=-(8+2c). Their circle R=1,z=0 is a nonzero magnetic axis; its
meridional Hessian is diag(8,2c). For 0<s<1 the levels psi=s are
compact nested tori. To see this directly, put u=R^2: the level is

    (u-1)^2+c u z^2=s,
    1-sqrt(s)<=u<=1+sqrt(s),

and consists of the two graphs
`z=+/-sqrt([s-(u-1)^2]/(c u))`, joining smoothly at their two endpoints.
The levels have no critical point because psi_z=0 requires z=0 and
then psi_R=4R(R^2-1) vanishes only at psi=0. Their sublevels for s<1
give smooth bounded solid tori around the axis.

**Theorem 2.** Every real analytic rotation-invariant member of V(B)
for (3) that is defined on a connected neighborhood including the magnetic
axis is a constant linear combination of `partial_phi` and `partial_z`.
The conclusion holds for every c>0, and also for formal meridional
germs at the axis. It is invariant under constant nonzero magnetic-field
scaling and Euclidean transport.

**Proof.** Subtract the two axial Killing values as in Theorem 1. A
nonzero remaining mode must have partial_R Z(1,0)!=0. Divide by that
constant to normalize partial_R Z(1,0)=1. Such a mode would supply a
solution of the finite linear system now specified completely.

Use x=R-1,y=z, R=1+x and the psi in (3). Let A,eta,Z be unrestricted
polynomials through total degree seven, with monomials ordered by
total degree 0,...,7 and, within each degree, by increasing power of x.
Concatenate the coefficients of A,eta,Z in that order into a vector
w of length108. In order, take every coefficient through total degree
six of each of the four left sides in (1), with I=1, ordered in the
same monomial order. Append

    A(0)=0, eta(0)=0, Z(0)=0, Z_x(0)=1.

This gives the fully specified polynomial system

    M(c) w=b, M in Mat_(116,108)(Q[c]),

where b is zero except for its last entry1. Every actual normalized
mode supplies a solution; the fact that a few highest polynomial
coefficients are not fully constrained is harmless for necessity.

Define

    f(c)=7040c^3-35248c^2+32229c-9472.

The first saved certificate, `runs/invariant_axis_degree7_certificate.json`,
is a polynomial vector l(c) of length116. Direct multiplication proves

    l(c)^T M(c)=0,
    l(c)^T b=32 c^2 f(c).                          (4)

Thus a normalized mode with c!=0 would require f(c)=0. This condition
alone is only necessary and does not produce an exceptional field.

The second certificate, `runs/invariant_axis_cubic_certificate.json`,
is a vector m(c) of rational polynomials of degree at most two, and
direct polynomial division proves

    m(c)^T M(c)=0 mod f(c),
    m(c)^T b=1 mod f(c).                           (5)

At ANY complex or real zero c of f, (5) would give 0=1 for a solution
of M(c)w=b. This rules out every remaining parameter. No division by
a polynomial that could vanish at such a c is used in (5). The cubic
is irreducible over Q; exact elimination over its number field gave
rank M=99 and augmented rank100, but the polynomial-remainder identity
(5) is the sufficient certificate and does not require trusting a rank
estimate. Equations (4)-(5) exclude all c!=0. Theorem 1 supplies the
necessary normalization for every c>0, completing the proof. QED.

`invariant_axis.py` assembles the matrix directly from (1), generates
both certificates using exact rational polynomial arithmetic, and has
an independent replay path that only multiplies polynomials and divides
by f. Reproduction from the repository root:

    swarm/sw run X25 swarm/X25/invariant_axis.py --degree 7 --verify swarm/X25/runs/invariant_axis_degree7_certificate.json
    swarm/sw run X25 swarm/X25/invariant_axis.py --degree 7 --verify swarm/X25/runs/invariant_axis_cubic_certificate.json

To regenerate, use --degree 7 alone for (4), or --degree 7 --exception
for (5), with SW_TIMEOUT=300 and output redirected inside X25/runs.
The original generic-expression nullspace implementation was stopped
without a conclusion; exact polynomial DomainMatrix elimination
completed both computations. The saved certificates are below2MB.

This theorem excludes the invariant strain sector for the whole stated
family, including the potential cubic roots left by the first test.
It does not classify arbitrary local germs away from the axis, and
does not exclude nonzero angular modes for every c. The separate full
X18 Jacobian certificate in this lane concerns c=2 at an off-axis U
point and supplies a stronger local conclusion there.
