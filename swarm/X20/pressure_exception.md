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
