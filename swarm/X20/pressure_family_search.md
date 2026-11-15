# Follow-up reductions for a larger rotational exceptional family

Status: exact reductions and one restricted negative result; the broader
family classification is open. No extra nonlinear branch or extra four
parameters are claimed.

## 1. An enlarged divergence-free invariant mode ansatz

Take

    v_R=R+b/R,   v_z=-2z+f(R),   v_phi=R q(R,z),

where b is a constant and f is an analytic function. Divergence vanishes
identically. Put

    A=1-b/R^2,   D=1+b/R^2,   E=f'(R)/2,
    H=2A+E^2.

Near the discovered seed H is nonzero. The strain matrix has meridional
block `[[A,E],[E,-2]]`, azimuthal entry D, and mixed entries
`R q_R/2, R q_z/2`.

For an axisymmetric field with toroidal component `B_phi=I(psi)/R`,
where `I != 0`, the first and third rows of `S_v B=0` give exactly

    B_R=-I(2q_R+E q_z)/(2H),
    B_z= I(-E q_R+A q_z)/(2H).                    (1)

The remaining row is the variable-coefficient hyperbolic eikonal equation

    q_R^2+E q_R q_z-(A/2)q_z^2=2HD/R^2.          (2)

If the field has regular flux, define `nu` by `dnu=dpsi/I(psi)`. The
flux representation is equivalent to

    nu_R= R(E q_R-A q_z)/(2H),
    nu_z=-R(2q_R+E q_z)/(2H).                     (3)

Equality of these mixed derivatives is the required linear second-order
equation for q; it is also `div(B/I)=0`. Since `B(I)=0`, it supplies
`div B=0`. Finally Grad-Shafranov reduces to

    I Delta_* nu + I I' (|grad nu|^2+1)+R^2 P'=0, (4)

where primes on I and P mean derivatives with respect to psi and
`dpsi/dnu=I`.

Equations (2)-(4) are an exact local reduction within this ansatz. The
case `b=0,f'=0` was integrated completely in `pressure_exception.md`.
The variable coefficients for `b != 0` or `f' != 0` have not been
eliminated. In particular no exclusion of this larger family follows
from the earlier anisotropic-dilation calculation.

## 2. Many symmetric equilibria on the same hyperboloids

Let `t=sqrt(4z^2-2R^2)` and choose analytic functions a(t),i(t) with

    a(t)^2+i(t)^2=c0,

where c0 is constant and both functions are nonzero locally. Set

    dpsi/dt=a(t)/2,
    B_R=2a(t)z/(Rt),   B_z=a(t)/t,   B_phi=i(t)/R,
    p=-3a(t)^2/(2t^2)+constant.                   (5)

This is an exact axisymmetric MHS equilibrium. Indeed

    |grad t|^2=4+12R^2/t^2, Delta_*t=-12R^2/t^3,

so Grad-Shafranov's coefficient independent of R is
`2a'+2i i'/a=0` (here these two primes mean t derivatives), precisely
the derivative of `a^2+i^2=c0`. Its R^2 coefficient is solved by the
displayed pressure. Equivalently its total pressure is

    p+|B|^2/2=c0/(2R^2)+constant.

Thus there are arbitrary-profile symmetric pressure deformations of
the fixed hyperboloidal geometry. They do not automatically carry an
exceptional strain mode.

## 3. A restricted attempt to continue the mode in that family fails

Preserve divergence by taking the invariant meridional stream function

    eta=-R^2 z g(t),
    v_R=-eta_z/R,   v_z=eta_R/R,

and leave the azimuthal speed q free. The discovered mode is g=1.
Eliminating q_R and q_z from `S_v B=0` for (5) yields the necessary
identity

    (i^2-a^2)g
      +[(i^2-a^2)t^2+(2i^2-10a^2)R^2
                         -18a^2 R^4/t^2] g'/t=0. (6)

For verification, put `h=g'/t` and `X=R^2,T=t^2`. The meridional
strain entries satisfy

    S_RR=g+T h-2X(T+2X)h'/t,
    S_phiphi=g+(T+2X)h,
    S_zz=-2g-2(T+X)h+2X(T+2X)h'/t,
    S_Rz=10Rz h+2Rz(T+X)h'/t.

The azimuthal kernel compatibility is

    i^2 S_phiphi
       -(a^2/T)[4z^2 S_RR+4Rz S_Rz+X S_zz]=0.

The h' terms cancel, and the bracket is
`T g+(T^2+10TX+18X^2)h`, proving (6).

At fixed t, vary R on an open patch. Its R^4 coefficient gives `g'=0`
because a is nonzero. For a nonzero mode, the remaining term gives
`i^2=a^2`; together with (5), both a and i are locally constant. Thus
this specific stream deformation recovers only the original exceptional
equilibrium up to amplitude/sign. It does not enlarge its all-order
exceptional family. General invariant stream functions, or the larger
ansatz in Section 1, remain open.
