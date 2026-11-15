# Highest odd-order constants do not change the next planar Phi condition

## Lemma

In the reflection-planar, generic-point tower, let n>=3 be odd and hold all data through X_{n-1} fixed. Changing the integration constants c_n (the allowed sine harmonics in g_theta,z) and j_n does not change Phi_{n+1} at all. This is an identity, not just invariance of its theta derivative. In particular, the three c_5 sine constants and j_5 cannot repair a nonzero Phi_6 condition for a fixed order-four planar control.

### Proof

Set

    U(s)=sig(s)^-1 t(s)+A(s)n(s),
    V(s)=beta(s)b,
    X_1=U cos z+V sin z,
    beta=-j1/(sig A).

Here b is constant because the axis is planar, so U and U' are perpendicular to V and V'. All denominators are assumed nonzero at the base point.

The variation of equation(b) gives delta T_n=H(z)/sig, where H is an even trigonometric polynomial independent of s. The variation of equation(a) is delta T_n'-sig kap delta Pn_n=0, giving delta Pn_n=A H. There is no mean radial equation or free tangent mean at odd n. Write the remaining binormal variation as Y(s,z).

The terms in the order-n Jacobian containing X_n give, directly in the oriented (t,n,b) frame,

    delta Jac_n = -sig A [D_n Y + beta(n H cos z-sin z H')],
    D_n Y=n sin z Y+cos z Y_z.

Thus setting Y=beta Z reduces the prescribed constant delta j_n to

    D_n Z = -n H cos z+sin z H' + delta j_n/j1.

The right side is independent of s. On the odd angular subspace, D_n has no kernel (its full kernel cos^n z is even), so the unique permitted Z is independent of s. Therefore

    delta X_n=U H(z)+V Z(z).

This dependence on the changed constants is exactly linear: X_n enters the order-n equations linearly, and the forbidden even-binormal free function is zero in the reflection class.

Only the m=1,n terms of Phi_{n+1} vary. For any single vector curve W(s), angular functions a(z),h(z), and X_1=W a, delta X_n=W h, their variation equals

    (n+1)(W dot W') [partial_z(a h)-a h'-h a']=0.

The mixed U,V contributions vanish because U dot V'=U' dot V=0. Thus delta Phi_{n+1}=0, as asserted.

The same calculation, omitting delta j_n, proves that the non-mean c_n constants at even n also do not affect Phi_{n+1}; the added mean-force equation has no variation from these non-mean harmonics. This explains the two zero c_4 columns in the planar Phi_5 Jacobian. It does not assert that c_4 is irrelevant to Phi_6.
