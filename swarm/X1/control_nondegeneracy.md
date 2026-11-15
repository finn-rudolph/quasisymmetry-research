# Nondegeneracy of the varying-B0 planar controls

All numerical controls keep sig(0)=1, sig'(0)=1, kap(0)=1, j1=1 and P1=1. Thus the axis is regular and curved at the base point; the field strength varies along it; the leading transverse Jacobian is nonzero; and pressure has a nondegenerate quadratic critical manifold at the axis. The controls are reflection-planar, which is a discrete symmetry, not a continuous Euclidean one.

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
