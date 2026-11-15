# A quadratic-surface rotational family does not supply the missing drift

Evidence: **LEMMA in the stated ansatz; exact rational identities.** This
is a negative result for a restricted symmetric-background/mode family.
It does not classify all rotational exceptions or the full incidence
kernel found by the root lane.

Consider

    t^2=a z^2+b R^2, psi=c t, I=d,
    P=c^2 b(a-b)/(2t^2)+constant,

near `(a,b,c,d)=(4,-2,1/2,1)`, with regular local square root t. These
are exact symmetric MHS backgrounds by direct separation of the GS
equation. Put `h=z/R`, `T=sqrt(a h^2+b)`, `k=d^2/c^2`.
An invariant mode of physical homogeneity one has

    v_R=R p(h), v_z=R Z(h), v_phi=R Q(h).

The divergence and strain-kernel equations reduce to

    Z'=h p'-2p, Q'=2d p/(cT),
    Z={[(b-2a)h^2-b]p'+2h(a-b-k)p}/b,
    p'/p={a(a-k)h^2+2b^2+bk}/{h(a^2h^2+b^2)}=:f.  (1)

These equations are for the nonzero mode p, which is a unit near the
base p=1. Defining Z=g p in (1), the remaining condition is
`g'+gf-hf+2=0`. Its numerator factors exactly as

    -(a h^2+b) P(h),
    P(h)=a(a^2-k^2)h^4
      +[-a^2b-a^2k+4ab^2-ak^2+4b^2k+bk^2]h^2
      +b(b+k)(2b+k),

with denominator `h^2(a^2h^2+b^2)^2`. Near the displayed seed, the
leading coefficient forces k=a and the constant coefficient forces
k=-2b. Conversely the middle coefficient then vanishes. Thus the
only nearby backgrounds in this ansatz with such a mode have

    k=a, b=-a/2.

These retain the original physical quadratic-surface shape; scaling a
can be absorbed into c. This does not enlarge the actual exceptional
base by a new shape parameter.

## Allowing the mode homogeneity to move does not create a first drift

Now set

    v_R=R^(lambda+1)p(h), v_z=R^(lambda+1)Z(h),
    v_phi=R^(lambda+1)Q(h), q=(d/c)TQ.

The exact strain/divergence equations imply

    p'=F p+G q, q'=2k p+H q,
    Z=U p+V q,

where

    D=a^2h^2+b^2, A=(b-2a)h^2-b,
    F=[a(a(lambda+1)-k)h^2+b^2(lambda+2)+bk]/(hD),
    G=lambda*a*b/[(a h^2+b)D],
    H=(lambda+1)a h/(a h^2+b),
    U={A F+h[2a(lambda+1)-2k-b(lambda+2)]}/[b(lambda+1)],
    V={A G+lambda*b/(a h^2+b)}/[b(lambda+1)].

The remaining divergence condition is the algebraic constraint

    L1 p+L2 q=0,
    L1=U'+UF+2kV-hF+lambda+2,
    L2=V'+UG+VH-hG.                                (2)

All coefficients are rational in h and the parameters, regular near the
chosen spatial and parameter base. At a=4,b=-2,k=4,lambda=0,
`L1=L2=0`, while exact differentiation gives

    partial_lambda L1=-(8h^2-1)/[h^2(4h^2+1)],
    partial_lambda L2=12h/(4h^2+1)^2.               (3)

L2 vanishes identically at lambda=0 for *every* a,b,k, so its derivatives
in those parameters are zero there. A differentiable first deformation
of (2) about the non-Killing base mode must consequently satisfy

    rational_function(h)
       +lambda' [12h/(4h^2+1)^2]q0(h)=0.            (4)

Here p0=1 and Q0'=4/sqrt(4h^2-2), so q0=2sqrt(4h^2-2)Q0 contains a
nonzero logarithmic term. It is not rational in h: along the real
component h<-1/sqrt(2), continuation to minus infinity has a nonzero
h log(-h) leading term, incompatible with a rational function. Adding
the axial Killing freedom to Q0 adds only a multiple of sqrt(4h^2-2)
and cannot remove the logarithm.

Equation (4) therefore forces lambda'=0. The remaining parameter
linearization of the polynomial above gives

    k'=a', b'=-a'/2.

Thus allowing a moving physical homogeneity does not create a first-order
shape drift in this family. This is a statement about differentiable
families of modes with the stated homogeneous form. It neither excludes
nonhomogeneous mode corrections nor promotes the finite-stage incidence
calculation to an all-order family.
