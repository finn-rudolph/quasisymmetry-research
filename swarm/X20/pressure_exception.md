# An axisymmetric MHS exception on the invariant rank-two stratum

Evidence: **LEMMA, complete local analytic calculations**. The lift from
the strain mode to the full linearized MHS system is supplied by
`strain_reduction.md`; no numerical rank or finite-jet extrapolation is
used here. All coordinates are local. The pressure surfaces in this example
are hyperboloids, not nested compact tori.

## 1. Exact equilibrium and its units

Use cylindrical coordinates `(R,phi,z)` with `R>0`, and put

    t = sqrt(4 z^2 - 2 R^2),    K = partial_phi.

Work on a connected patch with `t>0` and `z<0`. Fix a real constant
`I != 0`, and define

    psi = I t/2,
    B_R = 2 I z/(R t),   B_phi = I/R,   B_z = I/t,
    p = -3 I^2/(2 t^2).

An arbitrary additive constant may be added to `p`. The magnetic field is
exactly

    B = (K cross grad psi + I K)/R^2,

with the same orientation convention as X18. The functions satisfy

    div B = 0,   B(t)=0,
    curl B = -(6 I/t^3) K,
    grad p = (6 I/t^3) grad psi.

Thus `J cross B=grad p` exactly. In the full pressure-normalized one-system,

    u = a(p) K,   a = 6 I/t^3,
    C(p)=6 I^2/t^3,   D(p)=0.

All profiles are analytic locally because `dp != 0` and `t>0`. In terms of
the flux label, `P'(psi)=6 I/t^3`. The parallel current is

    J.B = -6 I^2/t^3 != 0,

so this is not the excluded zero-parallel-current class.

**Verification.** The derivatives of `t` are

    t_R=-2R/t,  t_z=4z/t.

They give `B(t)=0` and the displayed flux representation. Directly,

    (curl B)_phi = partial_z B_R - partial_R B_z
                 = -6 I R/t^3,

while the other curl components vanish because `R B_phi=I` is constant.
The divergence cancels between its radial and axial terms. Finally
`dp/dt=3I^2/t^3` and `dpsi/dt=I/2`, proving the stated pressure derivative.
These identities prove every asserted equilibrium equation.

For an entirely rational Taylor base choose

    I=1,   (R,phi,z)=(2,0,-3/2),   t=1.

Shift the pressure by `+3/2` so that its base value is zero. The resulting
profiles are

    C(p)=6(1-2p/3)^(3/2),   D(p)=0.

The positive real analytic branch is meant. At this point,

    B=(-3/2,1/2,1),        grad p=(-12,0,-18),
    F=|B|^2=7/2,          G=B(F)=3/4,
    grad F=(47/2,0,36),   grad G=(3/2,0,4),
    grad F cross grad G=(0,-40,0),
    W=(grad F cross grad G).B=-20.

In particular `dp != 0`, `C != 0`, `G != 0` and `dF wedge dG != 0` all
hold. These values follow from the exact identities

    F=2 I^2/R^2 + 3 I^2/t^2,
    G=-8 I^3 z/(R^4 t),
    p+F/2=I^2/R^2.

The equilibrium is magnetically symmetric under `K`. Its
pressure-normalized witness `u=a(p)K` has flux-scaling strain, so its own
nonzero strain is not a magnetic-asymmetry test.

## 2. An exact non-Killing strain mode

Let `q(R,z)` be the local analytic function determined by

    q_R=-4z/(R t),   q_z=4/t,

with `q=0` at the rational base. This one-form is closed: its mixed
derivatives both equal `8R/t^3`. An explicit primitive on the specified
patch is

    q=-2 arcosh(-sqrt(2) z/R)+constant.

The derivative prescription avoids any transcendental base constant and
shows that all Taylor coefficients at the rational base are rational.
Set

    v=R e_R + R q e_phi - 2z e_z.

The cylindrical divergence is `1+1-2=0`. In the orthonormal cylindrical
frame its strain matrix is

    S_v = [[1, -2z/t, 0],
           [-2z/t, 1, 2R/t],
           [0, 2R/t, -2]].

Consequently

    S_v B=0

identically: its first component is
`2Iz/(Rt) - (2z/t)(I/R)=0`; the third is
`(2R/t)(I/R)-2I/t=0`; the second is

    I/R - 4Iz^2/(Rt^2) + 2IR/t^2
      = (I/R)[1-(4z^2-2R^2)/t^2] = 0.

The entry `(S_v)_RR=1` proves that `v` is non-Killing on every point of
the patch. It is rotation-invariant, `[K,v]=0`, and belongs to

    V(B)={v: div v=0, S_v B=0}.

At the rational base,

    S_v = [[1,3,0],[3,1,4],[0,4,-2]],

which directly annihilates `B=(-3/2,1/2,1)`.

## 3. Consequence for the full MHS linearization

The universal lifting theorem in `strain_reduction.md` applies to the
analytic symmetric data above because `K != 0` and the normalized
equilibrium has `B cross K=grad psi`, `K.B=I` and
`curl B=-P'(psi)K-I'(psi)B`.

It lifts `v` to an analytic solution of the complete linearized MHS
one-system, with the profiles held fixed in the normalized flux
description. The nonzero strain of the normalized witness variation
implies that this tangent does not come from the Euclidean-symmetric
family. In particular it is a genuine all-order infinitesimal mode,
not a finite-stage tail.

Therefore this equilibrium is an axisymmetric pressure exception to
X18's regular rank criterion. At every stage where X18's symmetric-tail
family `N_L` is defined, that family's tangent space and this lifted
mode are independent already in the low normalized-strain jet. Hence

    dim ker J_L >= 5L+14,

and the equality `rank J_L=n_L-(5L+13)` fails at every such stage.

This statement establishes nonemptiness of the all-order pressure
exceptional locus. It does **not** give a nonlinear branch. Nonlinear
compatibility of the mode, and the possibility of other modes at the
same equilibrium, require additional analysis.

## 4. How the example was obtained

This is also an exact reduction within a restricted invariant ansatz.
Take

    v_R=R,   v_z=-2z,   v_phi=R q(R,z)

and seek an axisymmetric field with `B_phi=I/R`, `I != 0`, in the
strain kernel. The radial and axial rows of `S_v B=0` give

    B_R=-I q_R/2,   B_z=I q_z/4.

The remaining row gives the eikonal equation

    q_R^2 - q_z^2/2 = 4/R^2.

The divergence equation, for constant `I`, gives

    q_zz=2q_RR+2q_R/R.

The displayed primitive for `q` solves both equations, and produces the
field in Section 1. Force balance then determines its pressure. No
classification of more general invariant modes or fields is asserted.

## 5. A restricted obstruction to continuing the vacuum exception

The X17 vacuum seed `chi=phi+asinh(z/R)` has spherical flux surfaces:
with `rho=sqrt(R^2+z^2)`, its compatible flux label is `psi=-rho`
up to the orientation and scaling of its Killing field. The following
obstruction only concerns preservation of those spherical surfaces.

**Proposition.** Let an axisymmetric MHS equilibrium have regular flux
label `psi=f(rho)` on an open patch with `R>0`, `f' != 0`, pressure
`p=P(psi)` and toroidal profile `I(psi)`. Then `P'=0`; therefore it has
no pressure gradient on that patch.

**Proof.** The axisymmetric Grad-Shafranov equation is

    Delta_* psi + I I' + R^2 P'=0,
    Delta_* = partial_RR - R^(-1)partial_R + partial_zz.

Since `Delta_* f(rho)=f''(rho)`, it becomes

    f''(rho)+I(f(rho)) I'(f(rho))+R^2 P'(f(rho))=0.

At fixed `rho`, the first two terms and `P'` are constant. The function
`R^2` varies on every open spherical patch away from the cylindrical
axis. Differentiating tangentially, or taking two such values of `R`,
gives `P'=0`. The argument at an equatorial point follows by continuity
from nearby points. Thus `dp=P'dpsi=0`. QED.

The pressure exception above has hyperboloidal flux surfaces, so it is
not excluded by this proposition. The proposition does not exclude an
arbitrary pressure continuation of X17's vacuum seed in which its flux
surfaces deform, nor classify all axisymmetric pressure exceptions.

## 6. Classification inside the anisotropic-dilation ansatz

Here the assumptions are an axisymmetric MHS equilibrium with regular
flux, `I != 0`, together with an invariant strain mode of the form

    v=R e_R-2z e_z+R q(R,z)e_phi.

Adding an axial translation or rotation to `v` does not change its
strain. The calculation in Section 4 continues to hold for nonconstant
`I=I(psi)`: since `B(I)=0`, the divergence condition is equivalent to
`div(B/I)=0`. Hence `q` solves the two displayed equations in that section.

Set `w=sqrt(2)z`. After fixing the sign of `q_R`, write

    q_R=epsilon (2/R)cosh tau,
    q_w=epsilon (2/R)sinh tau,     epsilon in {+1,-1}.

This parametrizes the real eikonal equation exactly. Equality of mixed
derivatives, combined with `q_ww=q_RR+q_R/R`, gives

    tau_R=sinh(tau)cosh(tau)/R,
    tau_w=sinh(tau)^2/R.

The branch `tau=0` is `q=epsilon 2log R+constant`. On every nonzero
branch, differentiate `coth tau` to obtain

    partial_R(coth tau)=-(coth tau)/R,
    partial_w(coth tau)=-1/R.

Therefore `coth tau=(c-w)/R` for a real constant `c`. Up to reflections
and signs, integration gives exactly the `arcosh` primitive in Section 2,
with an arbitrary axial center `z0=c/sqrt(2)`. A nonzero branch cannot
cross `tau=0` unless it is identically zero, by uniqueness for either
of the displayed analytic first-order equations.

On the nondegenerate branch put `t=sqrt(4(z-z0)^2-2R^2)`. The flux relation
is `dpsi/dt=I(psi)/2` after fixing signs. Directly,

    |grad t|^2=4+12R^2/t^2,   Delta_* t=-12R^2/t^3,

so Grad-Shafranov becomes

    2 I I' + R^2 [3 I I'/t^2 - 6I/t^3 + P']=0.

Vary `R` at fixed `t` in the local open patch. The two coefficients
vanish separately. Since `I != 0`, this forces `I'=0` and
`P'=6I/t^3`. Integration recovers exactly Section 1.

On the logarithmic branch the flux depends only on `z`, and the same
equation gives `2II'+R^2P'=0`. Thus `I'=P'=0`; both `F` and `G` depend
only on `R`, so the invariant rank-two condition fails.

Consequently the hyperboloidal family is the complete regular
rank-two pressure family **within this particular mode ansatz**.
This is not a classification of all invariant strain modes.

## 7. An embedded six-parameter exceptional family

Translate the hyperboloid center to an arbitrary point `c`, choose an
arbitrary oriented unit axis `n`, and let `I` vary near its nonzero
reference value. Express Sections 1-2 in cylindrical coordinates relative
to this center and axis, and subtract the pressure value at the fixed
Taylor base so that `p(0)=0`. These operations transport both the exact
equilibrium and its non-Killing strain mode. The parameter count is

    center: 3,   axis direction: 2,   I: 1.

These six parameters are effective locally. Indeed X18's symmetric-jet
recovery determines the Killing generator up to its flux normalization.
Normalize its rotational coefficient to have unit length, choosing the
orientation continuously. This recovers the axis direction and its axis
line, giving four parameters. Then `I=K.B` recovers the field scale. The
remaining center displacement along the axis is recovered from

    z-z0 = R B_R/(2B_z),

where `B_z != 0` here. All these operations are analytic on the indicated
patch. They give a local analytic left inverse to the six-parameter map
into finite symmetric jets, proving that it is embedded. The family
therefore supplies an explicit six-dimensional subset of exceptional
symmetric pressure germs carrying a smoothly varying non-Killing mode.

The statement only supplies a lower-dimensional exact family, not the
whole exceptional set or the dimensions of its finite-stage tail fibers.

## 8. Complete rotation-invariant strain spectrum at this pressure seed

This section uses an exact rational-function elimination, reproduced by
`invariant_pressure_modes.py --symbolic`. Its output and factorized
nonzero minor are retained in
`runs/invariant_pressure_modes_symbolic.{json,txt}`. The elimination is
over `Q(h)`, not a sampled numerical or finite-field rank.

**Theorem.** Every local smooth or formal rotation-invariant member of
`V(B)` at the hyperboloidal field is a constant linear combination of
the two axial Killing fields and the mode in Section 2. In particular
the invariant solution space has dimension three.

**Reduction.** Write an arbitrary invariant field as

    v=P(R,z)e_R+R Q(R,z)e_phi+Z(R,z)e_z,
    f=P/R.

The divergence and three kernel equations, using the field in Section 1
with `I` divided out, give

    Z_z=-2f-R f_R,
    Z_R=-R f_z-(4z^2-R^2)f_R/(2z),
    Q_R=-4z f/(Rt)-(4z^2+R^2)f_R/(2zt),
    Q_z=4f/t+(4z^2+R^2)f_R/(Rt).                 (8.1)

All divisions are legitimate: `R>0`, `t>0` implies `z != 0`.
For clarity, the initial strain equations before eliminating `Z` are

    t Q_R=-4z P_R/R-P_z-Z_R,
    t Q_z=-2z(P_z+Z_R)/R-2Z_z,
    2z Q_R+R Q_z=-2t P/R^2.

Their substitution with `div v=0` gives (8.1). The compatibility of the
two derivatives of `Z`, and separately of `Q`, gives the two polynomial
operators

    L1 f = 2Rz^2(f_RR-f_zz)
           -z(4z^2-R^2)f_Rz+(2z^2-R^2)f_R = 0,

    L2 f = -2z^2 R(4z^2+R^2)f_RR
           -z R^2(4z^2+R^2)f_Rz-8z^3 R f_z
           +(R^4-14z^2R^2+8z^4)f_R = 0.           (8.2)

Conversely, (8.2) makes the one-forms in (8.1) closed, so it recovers
`Z,Q` locally up to constants. Thus the scalar reduction is exact.

**Exact elimination proof.** Differentiate each operator in (8.2) by
every `partial_R^i partial_z^j` with `i+j<=3`. At a point normalize
`R=1,z=h` by a simultaneous dilation of the meridional coordinates.
This preserves the system up to nonzero row/column scale factors:
`L1` is homogeneous of coefficient-minus-derivative degree one and
`L2` of degree three.

Use columns `f_(i,j)` in increasing total derivative order `d=1,...,5`,
and within degree `d`, increasing `i=0,...,d`, with `j=d-i`. There are
20 columns; `f` itself does not appear. Use the ten `L1` rows followed
by the ten `L2` rows, each ordered by increasing differentiation degree
and then increasing number of R derivatives. The exact matrix entries
are given by Leibniz' rule

    A_(ell,alpha),beta+gamma =
      sum_(gamma<=alpha) binom(alpha,gamma)
           [partial^(alpha-gamma) a_(ell,beta)](1,h),

where `Lell=sum_beta a_(ell,beta) partial^beta` and repeated column
indices are added. This formula fully specifies the finite matrix.

Exact Gaussian elimination over `Q(h)` gives 19 pivot columns, precisely
columns 0 through 18. Its first 19 rows in reduced echelon form are
`[Identity_19 | c]`, and its last row is zero, with

    c=(0,0,0,0,0,0,0,0,0,0,0,0,0,0,
       32h^5,-16h^4,8h^3,-4h^2,2h).

The determinant of the square matrix from the first 19 rows and columns
of the original matrix is exactly

    14495514624 h^33 (2h^2-1)^3 (4h^2+1)^3
        (144h^4-128h^2+31).                       (8.3)

The script constructs all entries directly from (8.2), performs the
rational-function row reduction, asserts that the first two echelon
rows are the two coordinate rows, and independently computes (8.3).
The last factor in (8.3) is strictly positive for real `h`: as a
quadratic in `h^2` its discriminant is `-1472<0` and its leading
coefficient is positive. The domain `t>0` gives `h^2>1/2`, so (8.3)
does not vanish anywhere in the stated real patch. Therefore this
elimination applies at every point, not just a sampled base point.
In particular its first two rows give `f_z=f_R=0` exactly. The same
rational differential identities hold in formal power series because
their denominators are units at every allowed base point.

Thus `f=a` is constant. Equations (8.1) integrate to

    P=aR,   Z=-2az+c,   Q=a q+d,

with constants `a,c,d` and the `q` of Section 2. These are exactly the
claimed three fields. Every one satisfies the original equations,
as checked in Section 2 and by the Killing property. This proves both
directions and completes the classification. QED.

For a smooth solution, five derivatives suffice for the displayed
elimination; repeated application on its open domain gives the same
conclusion. The theorem imposes rotation invariance on the mode. It does
not on its own classify arbitrary non-invariant or generalized
`Lie_K` modes, and it makes no nonlinear branch assertion.

## 9. The exceptional family's first-level map is a local diffeomorphism

The family in Section 7 has six parameters and submerses onto all six
one-system level-one data. This is stronger than its finite-jet embedding.

Level-one data can equivalently be recorded as the pair `(B0,u0)`:

    g0=grad p0=B0 cross u0,   c0=B0.u0,
    u0=(c0 B0+g0 cross B0)/|B0|^2.

The requirement `B0.g0=0` removes one of the seven entries `(B0,g0,c0)`.
We give a local inverse from the six unrestricted entries `(B0,u0)` to
the hyperboloidal family's parameters near the rational base. Put

    F=B0.B0,   U=u0.u0,   C=B0.u0,
    A=C^2/U,   H=(F-2A)/3.

At the chosen base `F=7/2,U=144,C=6`, so `A=1/4,H=1` are positive.
The geometric and amplitude variables are recovered by

    t=6H/C,
    I=t sqrt(H),   R=I/sqrt(A),
    z=-sqrt(t^2+2R^2)/2.                           (9.1)

To verify these formulas, the family satisfies
`C=6I^2/t^3`, `U=36I^2R^2/t^6` and
`F=2I^2/R^2+3I^2/t^2`. These identities yield (9.1) directly.

For the orientations define

    e_phi=u0/sqrt(U),
    Bp=B0-(C/sqrt(U))e_phi,
    b_R=2Iz/(Rt),   b_z=I/t,
    n=[b_z Bp-b_R(e_phi cross Bp)]/(b_R^2+b_z^2),
    e_R=e_phi cross n.                            (9.2)

The identities in (9.1) imply `|Bp|^2=b_R^2+b_z^2`, so `n` is a unit
vector perpendicular to `e_phi`. The two-dimensional inversion in
(9.2) gives `Bp=b_R e_R+b_z n` and `n cross e_R=e_phi`.
If the physical base point is `x0`, the center is

    center=x0-R e_R-z n.                          (9.3)

Equations (9.1)-(9.3) are analytic near the base with all square-root
branches fixed continuously, and reconstruct a unique family member
with the prescribed `(B0,u0)`. They are therefore an explicit analytic
local inverse. The first-level parameter map is a local diffeomorphism.

As a consequence, any smoothly varying full linearized mode along this
family can be normalized to have zero entire level-one component by
subtracting a uniquely chosen family tangent. Its normalized-witness
strain remains nonzero, since family tangents have Killing normalized
witness variations. This is the normalization needed in the finite-tail
construction `rotational_tail_family.md`.
