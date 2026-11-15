# Complete regular translation-invariant vacuum magnetic branch

All statements are local. B has a nonzero translational symmetry K, is
vacuum, and B(|B|^2)!=0. Normalize coordinates so K=partial_z and write

    B=grad chi+c partial_z,

where chi(x,y) is harmonic and c is a constant. The planar gradient is
nonzero. Let H be its harmonic conjugate, w=chi+i H, and
W=|grad chi|^2. The physical Euclidean metric and volume in these
coordinates are

    g=(dchi^2+dH^2)/W+dz^2,  mu=W^(-1) dchi dH dz,
    B=W partial_chi+c partial_z, B-flat=dchi+c dz.

We seek witnesses div u=0, [u,B]=0, u.B=1, with u not parallel to K.
These imply strong QS, as in X7 theorem.md. The planar field, and hence
W, are analytic because chi is harmonic.

## Theorem V. Magnetic classification

Such a transverse witness can exist only when, on a regular patch,
one of the following holds (all listed constants real, eta complex):

    (V0) log W=A chi+B H+L0,                 A!=0;
    (V1) log W=L0+Re(eta exp(-k w)),         k!=0, eta!=0.

In (V1) restrict to patches with partial_chi W!=0. Conversely every
such flat metric defines a local Euclidean vacuum magnetic field. If
c!=0, every listed field admits non-Killing strong witnesses. If c=0,
it admits a witness precisely on patches where the function f' below
is nonzero. All witnesses are described below.

Proof. Put b=W+c^2 and G=B(b)=W W_chi. A transverse witness and K
force db wedge dG=0 (X7 Lemma 2), so G=g(W) and W_chi!=0.
Integrating the autonomous equation W_chi=g(W)/W gives

    W=W0(s), s=chi+f(H), W0'!=0.

Flatness of the conformal planar metric is equivalent to
(partial_chi^2+partial_H^2)log W=0. Set L(s)=log W0(s); then

    L''(1+f'^2)+L' f''=0.

Since s,H are independent coordinates and L'!=0, there is a real
constant k with f''/(1+f'^2)=k and L''/L'=-k. For k=0 this gives
f=mH+n, L=As+B0, which is V0. For k!=0 it gives

    f=-(1/k)log|cos(kH+delta)|+n,
    L=L0+A exp(-k s),

which is V1 after absorbing n,delta and A into eta. Conversely the
displayed log W is harmonic. A holomorphic function F with
Re F=log W supplies the local developing map

    x+i y = zeta0 + integral exp(-F(w)/2) dw.

Its derivative never vanishes; its inverse makes chi harmonic in the
Euclidean plane, with |grad chi|^2=W. This proves magnetic necessity
and local Euclidean realizability. Witness sufficiency follows next. QED.

V0 is exactly the cylindrical logarithmic-potential family
chi=a log r+d phi, up to plane motions and constants. V1 is a distinct
finite-parameter family. It can be written using a local exponential-
integral primitive, but no special-function identity is needed: the
nonzero analytic derivative of the developing map suffices.

## Complete witnesses when c!=0

In (s,H,z) coordinates set

    X=partial_H+(f'(H)/c)partial_z,
    v=z-c integral ds/W0(s)-f(H)/c.

Then ALL witnesses with u.B=1 are

    u=(1/c)partial_z+F(v) X,                             (V2)

where F is an arbitrary smooth one-variable function. A flux function is

    psi=integral F(v)dv-H/c.

Proof. u(W)=0 forces u^s=0. The dot product gives
u^z=(1+f' u^H)/c, because
g=((ds-f'dH)^2+dH^2)/W0+dz^2. Thus u=K/c+U X.
The fields B=W0 partial_s+c partial_z and X commute and preserve
mu=W0^(-1) ds dH dz; both annihilate v. The bracket and divergence
equations become B(U)=X(U)=0. Since B,X are independent, their
complete local common invariants are functions of v: U=F(v).
Conversely these equations give all witness conditions. Directly

    (B cross u)-flat=F(v)dv-dH/c=dpsi.

Vacuum and u.B=1 give L_u B-flat=0, so [u,B]=0 also implies S_u B=0.
There always exist non-Killing choices: choose F(v0)=0,F'(v0)!=0.
Then the strain at that point has a nonzero contribution
F' sym(X tensor dv), while K/c has zero strain. Since X,dv are nonzero,
their symmetric tensor is nonzero over the reals. QED.

## Complete witnesses when c=0

Here u.B=1 forces u^chi=1. Combining this with u(s)=0 is possible
iff f'!=0. In (s,H,z) coordinates all witnesses are

    u=-(1/f')partial_H+[g(H)-z f''/(f')^2]partial_z,      (V3)
    psi=-z/f'-integral g(H)dH,

with g arbitrary. Indeed commutation with B=W0 partial_s says all
u components are s-independent, and divergence forces
partial_z u^z=-f''/(f')^2. The dot and flux identities follow directly.
Choosing g' freely ensures nonzero strain. If f'=0 at a point, the
dot and u(W)=0 constraints contradict one another there.

## A simple explicit V1 member, including a non-Killing witness

Take c=k=1, f(H)=-log cos H on |H|<pi/2 and

    W=exp(2 exp(-chi) cos H),
    x+i y=zeta0+integral exp(-exp(-w))dw,
    B=W partial_chi+partial_z,
    u=-tan H partial_chi+partial_H+(1+tan H)partial_z.

This is V2 with F=1. In the flat Euclidean metric above, curl B=0,
div B=div u=0, [u,B]=0 and u.B=1. Its strain is nonzero:
(L_u g)_(chi,H)=-sec^2(H)/W. Moreover

    b=W+1, G=-W^2 log W!=0.

It is a local exact analytic vacuum member of S_b, with C=1 and one
translational magnetic symmetry. The independent-coordinate expression
is an explicit local developing map, not a periodic toroidal embedding.
There is no FOUND claim.

## Marked-jet dimension of V1

On the generic V1 stratum with c!=0 the magnetic family has dimension
eight including motions of its translational axis. Its witnesses give
an embedded (L+8)-dimensional family of stage-L jets for L>=3; stage 9
therefore contains a 17-dimensional all-orders-extendible S_b subfamily.

Proof. Shift the unobservable additive constants in chi,H to normalize
the developing map to

    zeta=zeta0+A0 F_k(w),    F_k'(w)=exp(-exp(-k w)),

where k!=0 is real, A0!=0 and zeta0 are complex. Fix a primitive F_k.
Adding c and two parameters for the spatial direction of the translation
axis gives eight real parameters. They are locally recoverable from the
magnetic 2-jet at generic points, so this is an exact dimension count.

First the null eigenvector of Hess b identifies the axis when both
planar eigenvalues are nonzero. In that plane put P=dw/dzeta=B_x-i B_y,
with primes denoting zeta derivatives. Direct differentiation gives

    L=log(A0 P)=exp(-k w),
    P'=-k P^2 L,       P P''/(P')^2=2+1/L.

Thus P,P',P'' give L, then k=-P'/(P^2 L), A0=exp(L)/P,
w=-log L/k and zeta0=zeta-A0 F_k(w), up to discrete branch choices.
The axial field component gives c. This is an analytic local inverse.
The regular set is nonempty: at k=A0=1,w=0, the two planar Hess b
eigenvalues are 8 exp(4), -4 exp(4), P'=-exp(2) and L=1.

For fixed B, the L Taylor coefficients of the arbitrary function in
V2 through degree L-1 are independent because X!=0 and dv!=0. They
do not change B and extend by polynomial choice of that function.
This proves dimension L+8 and all-orders extendibility. QED.

The sample Hessian eigenvalue ratio -2 also distinguishes V1 from the
cylindrical V0 family, whose nonzero eigenvalue ratio is -3.

## Limits

This classifies the regular TRANSLATIONAL vacuum magnetic branch and
its witnesses, not rotational/screw vacuum fields or constant nonzero
Beltrami fields. V0 and V1 supply respectively 16- and 17-dimensional
raw stage-9 subfamilies, not the dimension of the whole S_b locus or
dimensions in M16's generic quotient. Rank-one strata can have different
stabilizers and symbol ranks.
