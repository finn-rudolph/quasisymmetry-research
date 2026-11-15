# Nondegeneracy of the varying-B0 planar controls

The generic-point positive S4 controls keep sig(0)=1, sig'(0)=1, kap(0)=1, j1=1 and P1=1. Thus the axis is regular and curved at the base point; the field strength varies along it; the leading transverse Jacobian is nonzero; and pressure has a nondegenerate quadratic critical manifold at the axis. The controls are reflection-planar, which is a discrete symmetry, not a continuous Euclidean one. The distinct curvature-zero normalization is treated below.

## The zero-parallel-current class is not being pursued

For an actual closed-line-form solution with B=lam(r) X_theta, write E=|X_theta|^2, a=g_{r,theta}, c=g_{theta,z}, and Jc=det(X_r,X_theta,X_z). Equations(a)-(d') give E_z=0, c_theta=0, (Jc)_theta=0 and a_{theta,z}=0. Radial force balance gives

    partial_r(lam E)-partial_theta(lam a)=-p'/lam.

The exact differential-form identity B dot curl B=(B^flat wedge dB^flat)/volume then gives

    B dot curl B = -C(r,z)-D(r,z) E(r,theta),
    C=p' c/Jc,
    D=[lam^2(partial_r c-partial_z a)+lam lam' c]/Jc.

Both C,D are independent of theta; no assertion that they are flux functions is made. Near this branch's axis,

    c=-r sin z+O(r^2),  Jc=j1 r+O(r^2),  p'=P1 r+O(r^3),
    C=-(P1/j1) r sin z+O(r^2).

If B dot curl B vanished identically while E varied with theta, the displayed affine relation would force C=D=0. But C has the nonzero leading coefficient above wherever sin z!=0. This is impossible when P1,j1 are nonzero. The same leading-order argument applies to a sufficiently prolonged formal jet. These varying-B0, nonzero-pressure controls therefore cannot be identically zero-parallel-current jets. The coefficients need not have nonzero parallel current exactly on the magnetic axis.

## A continuous Euclidean symmetry cannot realize these axis data

Suppose a nonzero Euclidean Killing field xi preserved an actual equilibrium B,p with a nondegenerate pressure axis. It preserves the pressure critical curve, so xi is tangent to that axis. (Even if one assumes only preservation of B, force balance implies grad(xi.p)=0; evaluation on the pressure critical curve makes that constant zero.) A nonzero Euclidean Killing field cannot vanish along a curved arc: its zero set, when nonempty and not the whole space, is a straight rotation axis. Thus xi is nonzero along an open piece of the curved magnetic axis. Preservation of B and of the Euclidean metric makes |B| constant along xi's orbits, hence along that piece of the magnetic axis. This contradicts sig'(0)!=0.

This argument concerns any exact realization with these axis data. A finite Taylor control alone is not such a realization and is not a toroidal solution.

## Finite-jet version (proved)

Let B,p be real2-jets at a point x0, satisfying curl(B) cross B=grad p through
first Cartesian order. Suppose grad p(x0)=0, B0!=0, and Hess(p) has rank2 with
kernel span(B0). Assume also

    B0 dot grad|B| != 0,
    B0 cross ((B0 dot grad)B) != 0.

Then no nonzero Euclidean Killing field xi=a+Omega(x-x0), Omega skew, has
Lie_xi B=0 through first Cartesian order at x0.

Proof. Lie differentiation along a Euclidean Killing field commutes with curl
and preserves cross products. The assumed first jet of Lie_xi B therefore
makes Lie_xi(curl B cross B)(x0)=0. Force balance through first order and
grad p(x0)=0 give Hess(p) a=0. Hence a=t B0 for some scalar t. Taking the dot
product of Lie_xi B(x0)=DB a-Omega B0=0 with B0 gives a dot grad|B|=0.
The first displayed nondegeneracy forces t=0, so a=0. The same equation then
gives Omega B0=0. Differentiating Lie_xi B along B0 at x0 now gives

    0=DB Omega B0-Omega(DB B0)=-Omega(DB B0).

The second displayed nondegeneracy says that B0 and DB B0 are independent.
A nonzero skew3x3 matrix has a one-dimensional kernel, so Omega=0. Thus
xi=0, proving the claim using only the stated finite jets.

For the present normalized controls, the transverse Hessian is nondegenerate
because P1!=0 and the transverse map has nonzero Jacobian j1. Its kernel is
the axis tangent. B0 dot grad|B|=sig'(0)=1 and the transverse component of
DB B0 has magnitude sig(0)^2|kap(0)|=1. Thus any sufficiently prolonged exact
control jet passing the local MHS equations already fails this finite-jet
Killing test. It is unnecessary to infer a global field from a finite jet in
order to state this nonsymmetry property.

## Simple curvature-zero version (proved)

At a point with B0!=0, assume MHS through first order, grad p=0 and
ker Hess(p)=span(B0), with Hess(p) of rank2. Replace the two generic-point
nondegeneracies above by

    DB B0 = 0,
    Hess(|B|)[B0,B0] != 0,
    B0 cross D^2B[B0,B0] != 0.

Then no nonzero Euclidean Killing field preserves the second Cartesian jet
of B. The statement can be formulated using3-jets so all displayed Lie
derivatives are defined.

Proof. The same force-balance argument gives a=t B0. The identity
curl B cross B=(B dot grad)B-grad(|B|^2/2), together with DB B0=0 and
grad p=0, gives grad|B|=0 at the point. The derivative along B0 of
xi dot grad|B|=0 is therefore t Hess(|B|)[B0,B0]=0, so a=0.
The zeroth Lie-B equation gives Omega B0=0. The second derivative along B0
of Lie_xi B is now -Omega D^2B[B0,B0]: its other terms contain a or
Omega B0. Hence Omega kills two independent vectors and is zero.

The inflection normalization sig0=1,sig1=0,sig2=1,nu0=1 has signed
v-frame curvature kap=-sig' nu/sig^3, so kap0=0 and kap'(0)=-2. Thus DB B0=0,
Hess(|B|)[B0,B0]=2, and D^2B[B0,B0] has nonzero normal component-2.
Together with nonzero P1,j1, these data satisfy the stated finite-jet test.
This conditional statement does not establish an inflection solution;
residual checks and any existence certificates are separate evidence.

The exact normalization values are not needed. With sig0=1, sig1=0 and
any nonzero sig2,nu0,j1,P1, one has sig''(0)=2 sig2 and
kap'(0)=-2 sig2 nu0. Thus the same curvature-zero finite-jet test applies
to the free-physical-parameter controls. Likewise, at a generic point it
suffices that sig1,kap0,j1,P1 are nonzero; this includes the separate S5K14
certificate with negative P1. Pressure's sign does not enter either proof.
