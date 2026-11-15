# X29: the zero-strain and a=0 strata

Evidence level: **LEMMA**, characteristic-zero written proofs. These are
local analytic germs / finite-jet statements. Every constructed field has
a continuous Euclidean symmetry; none is a nonsymmetric toroidal example.

Use X27's invariant normalization

    B0=e_z, u0=(0,a,1),
    H=D B0=[[0,h,k],[h,0,0],[k,0,0]],
    U=D u0=[[0,r,ah+k],[t,0,0],[-ah-k,0,0]],
    s=(r+t)/2, F=|B|^2, G=B(F).

The parity is sigma(x,y,z)=(x,-y,-z), chi odd, u anti-invariant.
At every stage-three solution, grad F=2k e_x and

    grad G=(0,g,-ag),   W=2 k g.

The equations are Delta chi=div u=0, [u,grad chi]=0, u.grad chi=1.

## A. The a=0 rank guard is a second-jet condition

**Lemma A.** At a=0, every stage-three solution satisfies

    g=2k(h-r),       W=4k^2(h-r).                              (A1)

In particular the a=0,h=r slice has no rank-two jet, already at stage
three, for every t. No stage-eleven elimination is needed for that slice.

Proof. The curl-free identity implies u(F)=0 through degree one at
stage three. Differentiate it at the origin:

    Hess(F) u0 = -U^T grad F.

At a=0, u0=B0=e_z. Differentiating G=B(F) therefore gives

    grad G=H grad F+Hess(F) B0=(H-U^T) grad F.

Here grad F=2k e_x and (H-U^T)e_x=(0,h-r,0), which proves (A1).
All identities use only the stated finite stages. QED.

A rank-chart implementation valid at a!=0 cannot assume that W has a
free cubic pivot at a=0: here its value has already been fixed by the
second jet. It may instead retain the exact relation
rankW-4k^2(h-r)=0 and localize rankW.

## B. Complete real zero-strain second-jet projection

**Theorem B.** Fix real a,h,k,r,t with s=0, so t=-r.
Every such second jet is realized by a real analytic harmonic potential
chi with the stated parity and by the affine Killing witness

    u=(r y+(ah+k)z, a-rx, 1-(ah+k)x).                        (B1)

For k!=0, it can be realized with W!=0 if and only if

    a!=0  OR  h!=r.                                         (B2)

For a!=0 the value of W can be prescribed arbitrarily. For a=0 its
value is necessarily the value in (A1). Thus the zero-strain second-jet
stratum is not an empty component of the invariant stage-eleven problem.

Proof of extension. Put b=ah+k. The derivative of (B1) is skew, so u is
Killing and div u=0. It is anti-invariant under sigma. Its prescribed
value and derivative are precisely u0,U above when t=-r. The normalized
second jet of chi satisfies

    u chi=1 through degree one,    Delta chi=0 through degree zero:

indeed H u0+U^T B0=0 and tr H=0. We now extend it analytically while
preserving both equations.

Since u0!=0, analytic flow coordinates (q1,q2,tau) exist near the
origin with u=partial_tau. Set chi=tau+f(q1,q2). The Euclidean Laplacian
commutes with a Killing vector field. Hence Delta(tau+f) is independent
of tau, and the harmonic equation becomes one analytic second-order
linear elliptic PDE in q1,q2. Its principal symbol is the Euclidean
norm squared of covectors annihilating u; in particular its coefficient
of partial_q2^2 is nonzero. The prescribed Cartesian two-jet determines
a two-jet of f satisfying this PDE at the base point: the other
constraints are exactly the already verified differentiated equation
u chi=1.

Prescribe analytic Cauchy data f(q1,0), partial_q2 f(q1,0) with the
required tangential derivatives through orders two and one. The analytic
Cauchy-Kowalevski theorem solves for f near the base point; its remaining
second derivative is forced by the PDE and agrees with the prescribed
two-jet. This produces an analytic harmonic chi with u chi=1 and the
required two-jet. Replace it by

    chi_odd=(chi-chi composed with sigma)/2.

Because sigma is an isometry, this preserves harmonicity. Because u
is anti-invariant, u(chi composed with sigma)=-1, so it also preserves
u chi=1. The given two-jet is already odd, hence is unchanged.
For any Killing u and scalar chi,

    [u,grad chi]=grad(u chi).

Thus [u,B]=0 follows, and all required equations hold exactly.

Proof of the rank assertion. At a=0, Lemma A proves necessity and the
same extension realizes that forced value. Suppose a!=0. Two solutions
with the same two-jet can differ to third order by any homogeneous cubic
P satisfying Delta P=0 and u0(P)=0: in the reduced elliptic CK problem
these are exactly the freely prescribable homogeneous third Cauchy
jets. One may see sufficiency by prescribing the corresponding third
Cauchy data and applying the same theorem; lower data are zero for the
difference and the homogeneous PDE then forces its remaining cubic
coefficient. Parity averaging retains odd P. In particular, take

    v=y-a z,
    P=(1+a^2)x^2 v-v^3/3.

This is odd, harmonic and u0-invariant. Its derivative P_yzz=-2a^2.
Adding lambda P to the third jet changes

    g=4hk+2 chi_yzz

by -4a^2 lambda, leaving the entire second jet unchanged. Hence every
real g, and therefore every real W when k!=0, is attainable. QED.

All finite truncations of these germs solve the corresponding invariant
jet systems. The theorem does not assert that every zero-strain jet
must have a Killing continuation; it asserts existence of at least one
such continuation over each permitted second jet.

## C. Explicit rational-Taylor germs for checking non-unit outputs

The following formulas are real analytic near the origin. Logs have
positive arguments there and arctan is its local branch vanishing at
zero. Despite square roots in cylindrical coordinates, their Cartesian
Taylor coefficients are rational. They provide characteristic-zero
points at every finite stage.

### C1. Polynomial translation witness

    chi=z+x(z-y),        u=(0,1,1).

This has (a,h,k,r,t)=(1,-1,1,0,0), s=0. Directly

    B=(z-y,-x,1+x),
    F=1+2x+2x^2+(z-y)^2,
    G=(4+8x)(z-y).

Thus g=-4 and W=-8. Harmonicity, div u=0, u chi=1 and [u,B]=0
are direct polynomial identities. The displayed parity holds.

### C2. Umbilic rotation witness

Put

    R=sqrt((1-x)^2+(y+z)^2/2),
    q=(y-z)/sqrt(2),
    theta=atan((y+z)/(sqrt(2)*(1-x))),
    chi=theta/sqrt(2)+q*(log R-1)/sqrt(2),
    u=(y+z,1-x,1-x).

Then (a,h,k,r,t)=(1,0,1,1,-1), s=0, g=-3/2 and W=-3.
The coordinates R,theta,q are Euclidean cylindrical coordinates about
the line parallel to (0,1,-1) passing through (1,0,0), with the local
angle orientation chosen so u(theta)=sqrt(2). Thus chi is harmonic:
theta, q and q log R are separately harmonic. Also u(R)=u(q)=0 and
u chi=1. The affine u is Killing, giving [u,B]=0 and div u=0.
Under sigma, R is fixed while q and theta change sign.

To verify the guards, in the orthonormal cylindrical frame write

    C=A=1/sqrt(2), D=-1/sqrt(2),
    B_R=Aq/R, B_theta=C/R, B_q=D+A log R.

Consequently

    F=(C^2+A^2 q^2)/R^2+(D+A log R)^2,
    G=q*(-2 A C^2/R^4+4 A^2(D+A log R)/R^2)
      -2 A^3 q^3/R^4.

At R=1,q=0, F_R=-2 and G_q=-3/sqrt(2), so grad F=2e_x
and grad G=(0,-3/2,3/2). Expanding chi to degree two gives exactly
chi=z+xz+O(3), proving h=0,k=1. Differentiating u gives r=1,t=-1.

### C3. Non-umbilic rotation witness

Put

    Rbar=sqrt((1-3x)^2+9(y+z)^2/2),
    theta=atan(3(y+z)/(sqrt(2)*(1-3x))),
    chi=theta/(3sqrt(2))-(y-z)/2-(y-z)*log Rbar/6,
    u=(3(y+z),1-3x,1-3x).

Then (a,h,k,r,t)=(1,2,1,3,-3), s=0, g=1/2 and W=1.
Use actual cylindrical radius R=Rbar/3, q=(y-z)/sqrt(2),
C=1/(3sqrt(2)), D=-1/sqrt(2), A=-1/(3sqrt(2)). The same calculation
as C2, with log(R/R0), R0=1/3, gives harmonicity and the exact equations.
Here F_R=-2 and G_q=1/sqrt(2) at the base point. The degree-two
expansion is chi=z+2xy+xz+O(3), and the stated g,W follow.

### C4. a=0 rotation witness

    R=sqrt((1-x)^2+z^2), theta=atan(z/(1-x)),
    chi=theta-y log R,         u=(z,0,1-x).

This has (a,h,k,r,t)=(0,1,1,0,0), g=2, W=4. It is the same cylindrical
harmonic construction with axial coordinate y, C=1, A=-1, D=0.
It obeys every equation exactly, and its rank follows either by the
calculation in C2 or directly from Lemma A. Its Taylor coefficients
are rational and it has the stated stellarator parity.

## D. The invariant a=0 symbol has the same dimension

For completeness, at a=0 the displayed X27 A/B generators coalesce,
but the symbol dimension does not jump. Write the level-n symbol as
chi_n=P and u_(n-1)=V. Its equations are

    Delta P=0, div V=0, partial_z(grad P-V)=0,
    partial_z P+V_z=0.

The last two imply P_zz=0. Therefore

    P=z f(x,y)+g(x,y),
    V_xy=z grad f+grad g+(psi_y,-psi_x),    V_z=-f,

where f,g are planar harmonic homogeneous polynomials of degrees n-1,n,
and psi is homogeneous of degree n. The invariant parity requires f
even in y, g odd in y and psi even in y. Each harmonic part has one
real dimension, and the stream part has floor(n/2)+1 dimensions.
The displayed parametrization is injective for n>=2, so the invariant
symbol dimension is floor(n/2)+3, exactly as at nonzero a. This count
does not establish the same transfer ranks at a=0.
