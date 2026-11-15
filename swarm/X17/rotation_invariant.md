# Invariant modes at a pure-rotation background

Evidence: **LEMMA, exact local analytic hand proofs.** This note gives a
two-scalar reduction for rotation-invariant members of V(B), and an
explicit symmetric U background with two independent non-Killing
linearized modes. It does not construct a nonlinear branch.

## 1. A necessary and sufficient two-variable reduction

Use cylindrical coordinates (R,phi,z), with R>0, and let

    chi=phi+H(R,z),  K=partial_phi,
    H_RR+H_R/R+H_zz=0,
    A=H_R, C=H_z, B=A e_R+R^{-1}e_phi+C e_z.

All angular coordinates here are local branches. A K-invariant vector
field has the form v=p(R,z)e_R+t(R,z)e_phi+r(R,z)e_z. Its divergence
vanishes if and only if, locally, there is a stream function psi with

    p=-psi_z/R,  r=psi_R/R.

Put t=R q. Define two linear differential expressions in psi:

    Upsi=(2A/R)psi_Rz-(2A/R^2)psi_z
           -(C/R)(psi_RR-psi_zz)+(C/R^2)psi_R,
    Vpsi=-(A/R)(psi_RR-psi_zz)+(A/R^2)psi_R
           -(2C/R)psi_Rz.                            (1)

Then v belongs to V(B)={div v=0,S_v B=0} if and only if

    q_R=Upsi,  q_z=Vpsi,
    (A^2-C^2)psi_Rz-AC(psi_RR-psi_zz)
      +(AC/R)psi_R-(A^2/R+R^{-3})psi_z=0.             (2)

Equivalently psi solves the last equation in (2) and

    partial_z Upsi=partial_R Vpsi,                   (3)

after which q is recovered by quadrature, up to a constant. No
division by A,C or G is used in this reduction.

**Proof.** The nonzero strain entries, in the orthonormal cylindrical
frame, are

    S_RR=-psi_Rz/R+psi_z/R^2,
    S_phiphi=-psi_z/R^2,  S_zz=psi_Rz/R,
    2S_Rz=(psi_RR-psi_zz)/R-psi_R/R^2,
    2S_Rphi=R q_R,  2S_phiz=R q_z.

The R and z components of S_v B=0 give the first two equations
in (2), exactly as in (1). The phi component is
A q_R+C q_z=2psi_z/R^4. Substitution gives the last equation in
(2). Local exactness of the one-form Upsi dR+Vpsi dz is precisely
(3). This proves necessity and sufficiency. QED.

The invariant Killing solutions are psi=c R^2/2+constant and
q=constant, giving an axial translation plus an axial rotation.
For comparison, any invariant solution with q constant is Killing:
the phi equation forces p=0; divergence then makes r independent
of z; the other equations give r_R A=r_R C=0. On U the planar
gradient (A,C) cannot vanish on an open set, so analyticity forces
r_R=0. Thus a non-Killing invariant mode needs a nonconstant
angular speed q. This restriction is not a classification of all
solutions of (2)-(3).

## 2. An explicit rotational exceptional background on U

Let rho=sqrt(R^2+z^2), c=z/rho, s=R/rho, and choose

    H=asinh(z/R)=atanh(c),
    chi=phi+H,  K=partial_phi.                        (4)

Here rho is spherical radius; it is distinguished from the vector
component r in Section 1. Directly,

    H_R=-z/(R rho),  H_z=1/rho,
    H_RR+H_R/R+H_zz=0.

In the orthonormal spherical frame (e_rho,e_theta,e_phi),

    B=(e_phi-e_theta)/(rho s).

The invariant quantities and their determinant are

    F=2/R^2,
    G=4z/(R^4 rho),
    W=det(grad F,grad G,B)=16/(R^6 rho^3).             (5)

Indeed F_R=-4/R^3 and G_z=4/(R^2 rho^3), so
grad F cross grad G=-F_R G_z e_phi, proving (5).
Consequently this background lies on U at every R>0,z!=0.

**Proposition 1.** For every local analytic solution Y(c) of

    (1-c^2)Y''-2cY'+6Y=0,                            (6)

the fields

    h=Y(c)/rho^3,
    v_rho=-(1-c^2)Y'(c)/(2rho^2),
    v_theta=0,  v_phi=sY(c)/rho^2,
    f=-phi h                                         (7)

solve the complete linearized normalized vacuum witness equations
at (4). Every nonzero solution Y gives a non-Killing v. The two
initial values (Y(c0),Y'(c0)) give two independent base-point strain
directions at every -1<c0<1.

**Proof.** The spherical divergence of v is zero: rho^2 v_rho is
independent of rho, v_theta=0, and the phi component is invariant.
Its strain entries are

    S_rhorho=s^2 Y'/rho^3,
    S_thetatheta=S_phiphi=S_thetaphi=-s^2 Y'/(2rho^3),
    S_rhotheta=S_rhophi=-3sY/(2rho^3).                 (8)

The equality between the last two entries uses (6):
S_rhotheta=s[(1-c^2)Y''-2cY']/(4rho^3).
The theta and phi columns of S are therefore identical, so S_v B=0.
The two distinct coefficient patterns in (8) are nonzero multiples
of Y and Y', respectively. Since a solution of (6) cannot have
both initial values zero unless it vanishes identically, the strain
is nonzero for every nontrivial mode and spans a two-dimensional
space as the initial values vary.

The contraction is B.v=h. Equation (6) is exactly the angular
Legendre equation making rho^{-3}Y(c) harmonic. Furthermore phi
is harmonic off the cylindrical axis and grad phi.grad h=0.
Thus f=-phi h is harmonic and Kf=-h. Together with div v=0 and
S_v B=0, these are the full linearized equations (X15 LM1). QED.

**Corollary 2.** Every stage-L truncation of (4) on U satisfies

    dim ker J_L >= 3L+16,  L>=6.                      (9)

In particular (R_L) fails for every L at this pure-rotation germ.

**Proof.** X15's exact tail family contributes a tangent subspace
of dimension 3L+14, whose vectors have zero base strain. The two
modes (7) have independent base strains, so their truncations are
independent modulo that tangent subspace. QED.

This is a distinct rotational subset of Exc; it shows that the
translation family in translation.md does not exhaust Exc.

## 3. An elementary mode and a rational Taylor base

Choose Y=(3c^2-1)/3. Then

    h=(2z^2-R^2)/(3rho^5)=(1/3)partial_zz(1/rho),
    v_rho=-c s^2/rho^2,
    v_phi=s(3c^2-1)/(3rho^2),  v_theta=0.              (10)

The formula for h independently confirms harmonicity away from the
origin. A convenient rational base point in Cartesian coordinates is

    (x,y,z)=(3/5,0,4/5),  rho=1,
    B=(-4/3,5/3,1),  K=(0,3/5,0),
    G=2000/81,  W=250000/729,
    v=(-108/625,23/125,-144/625),  h=23/75.            (11)

The additive constant H=log 3 is irrelevant. All Cartesian Taylor
coefficients of the background after removing that constant, and of
the elementary mode (10), are rational at (11). The derivatives use
only rational operations and rho=1.

For two rational independent modes, solve (6) at c0=4/5 with initial
values (Y,Y')=(1,0) and (0,1). Its rational analytic coefficients give
rational Taylor recurrences, so these modes also have rational
Cartesian jets. The familiar second Legendre solution contains a
logarithm, but no logarithmic constants are needed in these normalized
Taylor data.

## 4. A third invariant mode

Fix any positive reference radius R0. In cylindrical components set

    v_R=R z/rho,
    v_z=-(3R^2+2z^2)/rho,
    v_phi=2R log(R/R0),
    h=2log(R/R0)-3,   f=-phi h.                       (12)

Equivalently v_rho=-2rho c, v_theta=3rho s, while the azimuthal
component is as above. Its spherical strain entries are

    S_rhorho=-2c,
    S_thetatheta=S_phiphi=S_thetaphi=c,
    S_rhotheta=S_rhophi=s.                            (13)

Thus the strain is trace free and its theta and phi columns agree;
it annihilates B. The divergence is its trace and is zero, B.v=h,
and h and f are harmonic off the axis. This proves another exact
full linearized solution. It is independent modulo Killing fields
of the two Legendre modes: its strain is homogeneous of degree zero
under radial scaling, while their strains have degree minus three.

Taking R0=3/5 makes every Cartesian Taylor coefficient rational at
the base (11). No logarithmic constant is needed. Combining this
mode with the two modes of Proposition 1 improves (9) to

    dim ker J_L >= 3L+17,  L>=6.                      (14)

The three modes need not have three independent base strains, since
the trace-free strain annihilating a fixed nonzero B has dimension
two. Their strains through degree one are independent: a constant
linear combination whose strain and its radial derivative vanish
has zero Legendre part by the degree-minus-three homogeneity, and
then zero logarithmic coefficient by (13).

The independently derived `rotation_spectrum.md` classifies the
whole invariant V(B) at this background: these three modes, together
with the axial translation and axial rotation, span it. No ordinary
Fourier-mode completeness assumption is used in that invariant
classification.

## 5. A six-dimensional exact symmetric family carrying the modes

Move the spherical center to an arbitrary point p, choose an arbitrary
unit axis n, and choose a nonzero scalar sigma near 1. Relative to that
center and axis set

    chi=sigma[phi+asinh(z/R)],
    K=sigma^{-1} n cross (x-p).                       (15)

After suppressing the additive constant of chi, this is an embedded
six-dimensional local family of symmetric germs on U: p contributes
three parameters, n two, and sigma one. The affine Killing jet K
recovers the axis line and angular speed, giving five parameters.
The remaining location of the spherical center along its axis is
recovered from

    G=4sigma^3 z/(R^4 sqrt(R^2+z^2)),

whose derivative with respect to axial displacement is nonzero at
R>0. Thus the family is already embedded in stage 3. The two radial
modes and the logarithmic mode transport by Euclidean changes of
coordinates; for chi scaling by sigma, keep v and scale f by sigma^2.
This gives three smoothly varying independent non-Killing linearized
modes throughout the family.

This six-dimensional family is a lower bound on the dimension of the
rotational exceptional set, not a classification. Its stage-1 image
also satisfies |B0|^2|K0|^2=2, so it does not submerse onto all five
unrestricted stage-1 symmetric data. A tail construction which needs
to remove a mode's level-1 component can instead use tangents to the
full symmetric family, whose stage-1 map is a submersion.

## 6. Scope and remaining nonlinear work

The reduction (2)-(3) is exact for all invariant v at a pure-rotation
background. The explicit families (7) and (12) give three all-order
non-Killing infinitesimal directions at the special background (4),
with the invariant classification supplied in rotation_spectrum.md.
This does not classify every rotational or screw background.

No nonlinear branch has been established. In particular, the
one-dimensional exceptional normal-coordinate argument used at the
inverse-Gaussian translation seed does not automatically apply to
this example, whose normal quotient already has dimension at
least three. Nonlinear compatibility of these three directions and
the finite-tail structure remain to be analyzed. The general screw
case has not been reduced in this bounded follow-up.
