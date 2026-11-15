# X22 pressure reductions: translation pressure deformation identities

Evidence: **LEMMA, analytic proofs below; short exact symbolic check for
Lemma 1.** Lemma 1 excludes one proposed high pressure profile extension.
Lemmas 2-3 construct an all-spatial-orders first screw background/mode
pair, with a finite-order version across X20's enlarged persistent family.
They do not alone prove nonlinear rigidity or construct a nonsymmetric
field or a nonlinear exceptional screw family.

Use X20's Gaussian translation seed at mu=1. In its harmonic coordinates,

    w=H+iT, s=1-T, I=1+s=2-T,
    q=dw/dzeta=exp((w^2-(1+i)^2)/2), Q=|q|^2,
    zeta=x+i y, zeta(1+i)=0, K=partial_z,
    B_perp=grad H=J grad s, B_z=I,
    v_perp complex = -i conjugate(w)/(2q), R'(s)=-1/I.

Here J rotates planar vectors counterclockwise. All statements are local
analytic near H=T=1; in particular H,T,I,Q are nonzero. The planar base
strain E=S_xx+iS_xy is `-i conjugate(q)/(2q)`. Put h=H-1.

## 1. A scalar operator for invariant strain deformations

For a real flux perturbation `psi=s+epsilon f(H,s)` and a perturbation
`I(psi)R_epsilon'(psi)=-1+epsilon tau(psi)`, the first variation of the
planar trace-free strain, expressed as
`E=(conjugate(q)/q)Z`, is

    delta Z=f_H+i tau(s)/2.

The elementary identity

    partial_zeta^2[(conjugate(q)/q) Z]
        =Q[Z_ww-w Z_w-Z],
    partial_w=(partial_H+i partial_s)/2,

converts planar Saint-Venant compatibility to

    4 C(f)+H tau'=0,                                    (1)
    4 C(f)=f_HHH-f_Hss-2H f_HH+2T f_Hs-4 f_H.

This is an identity in first variations. It follows equally from
`Re(partial_zeta^2 E)=0`; the planar strain is trace free because the
invariant vector field is divergence free. The current-profile variation
is absorbed in tau; it is not being held fixed.

## 2. The second high pressure coefficient cannot be saved by CK freedom

**Lemma 1.** Let r>=4 and change X20's Gaussian pressure profile by
`sigma psi^r`, holding the underlying current profile fixed. Suppose the
flux perturbation starts at degree r+1 in (h,s) and the invariant witness
profile correction tau starts at degree r-1. Even allowing *all* harmonic
Cauchy-data freedoms in flux degrees r+1, r+2, and r+3, an invariant
strain mode cannot be preserved through compatibility degree r unless
sigma=0. Thus the missing coefficient `P_(L-4)` in X20's construction
cannot be added by a better invariant CK section when L=r+4>=8.

This is a first-order obstruction in sigma, sufficient to exclude any
analytic persistent family with that tangent and those lower jets fixed.
It is not a statement about non-invariant finite witness corrections.

**Proof.** The first variation of Grad-Shafranov is

    Delta_(h,s) f=-r sigma s^(r-1)/Q.

At the base,

    Q^(-1)=1-2h-2s+h^2+4hs+3s^2+O(3).

Write f_j for the homogeneous degree-j part. Particular solutions for the
first three equations are

    f_(r+1)=-sigma s^(r+1)/(r+1),
    f_(r+2)=2sigma h s^(r+1)/(r+1)
             +2r sigma s^(r+2)/[(r+1)(r+2)],
    f_(r+3)=A h^2 s^(r+1)+B h s^(r+2)+C s^(r+3),
    A=-sigma/(r+1), B=-4r sigma/[(r+1)(r+2)],
    C=[-3r sigma+2sigma/(r+1)]/[(r+2)(r+3)].          (2)

Every other solution at each degree differs by an arbitrary homogeneous
harmonic polynomial. Let `D3=partial_h^3-partial_h partial_s^2`.
On a harmonic polynomial of degree n>=3, D3 is `2 partial_h^3` and is an
isomorphism of the two-dimensional harmonic spaces in degrees n and n-3.
In compatibility degree r-2, equation (1) therefore says a harmonic
polynomial plus `(r-1)tau_(r-1) s^(r-2)` is zero. Since r-2>=2, its
Laplacian forces tau_(r-1)=0 and then the harmonic freedom in f_(r+1)
is zero.

At degree r-1 the particular residual is `-2r sigma s^(r-1)`. The same
argument forces the harmonic freedom in f_(r+2) to vanish and uniquely
sets `tau_r(s)=2sigma s^r`.

At degree r, using (2) and allowing `tau_(r+1)=c s^(r+1)`, equation (1)
has residual

    4r sigma h s^(r-1)+(r+1)(4sigma+c)s^r
          + an arbitrary harmonic polynomial of degree r.            (3)

Apply the planar Laplacian. The first term gives
`4r(r-1)(r-2)sigma h s^(r-3)`, while the second gives a multiple of
`s^(r-2)` and the harmonic term gives zero. These monomials are linearly
independent. Thus sigma=0, proving the claim. QED.

`pressure_profile_check.py` verifies all displayed GS and compatibility
identities exactly with SymPy for r=4,...,10. The argument above, rather
than this finite check, proves the general integer-r statement.

## 3. Axial screw drift has an analytic first-order continuation

**Lemma 2 (positive incidence result).** The Gaussian pressure seed admits
an analytic infinitesimal axial-screw deformation of its symmetric
background together with an invariant first-order continuation of the
extra strain mode. This is an all-spatial-orders solution of the mixed
background/mode linear equation. It is not a nonlinear nonsymmetric
solution, nor an actual one-parameter family of exceptional backgrounds.

Let

    K_epsilon=partial_z+epsilon partial_phi,
    Omega=J rvec, rvec=(x,y), partial_phi=Omega.grad_2.

Choose the exact symmetric MHS family near the seed using this K, the
fixed current profile `I(s)=1+s`, and

    P_epsilon(s)=(1-I(s)^2)/2-epsilon(I(s)^2-1).       (4)

Analytic helical Grad-Shafranov CK data can be chosen so that the quotient
flux on z=0 is `s+O(epsilon^2)`. Thus its first magnetic variation on z=0 is

    B1_perp=I Omega, B1_z=-rvec.g,
    g=grad_2 s, hvec=Jg=grad_2 H.                    (5)

Its extension away from z=0 is determined by screw invariance. The sign
in (4) follows directly by checking

    curl B1=(0,0,2I+rvec.g)                         (6)

on z=0, with the screw z derivatives included. The normalized force
identity `curl B=-P'K-I'B` then gives `delta P'=-2I`, exactly (4).
Divergence, flux tangency, and the linearized cross/dot identities follow
from the helical field representation

    B=(K cross grad psi+I(psi)K)/|K|^2.

The homogeneous first flux correction is zero, so choosing its CK data
zero yields the claimed actual symmetric analytic background family.
The nonzero pressure and rank-two guards persist near the seed.

Write the base extra mode as `v0=(a,R)`, with

    a complex=-i conjugate(w)/(2q), R=1-log I,
    a.g=H/2, a.hvec=-T/2,
    J a=grad Q/(4Q^2), R'=-1/I.

Define the following explicit first correction:

    (v1)_perp=R Omega+z(Ja-Da Omega),
    (v1)_z=1/(2Q)-a.Omega-z Omega.grad_2 R.          (7)

Then

    div(v0+epsilon v1)=O(epsilon^2),
    S_(v0+epsilon v1)(B0+epsilon B1)=O(epsilon^2),
    [K_epsilon,v0+epsilon v1]=O(epsilon^2).          (8)

All coefficients in (7) are analytic at the seed. Here O(epsilon^2)
means a parameter statement whose coefficients are exact analytic spatial
identities, not a finite spatial Taylor residual.

**Proof of the strain calculation.** The bracket equation in (8) follows
immediately from the z terms of (7). It therefore suffices to check the
other equations on z=0: their first residual coefficients are invariant
under K0 because the zeroth residuals vanish and the fields satisfy the
linearized screw-invariance equations.

Let `delta R=delta(v.K)` on z=0. Formula (7) gives
`delta R=1/(2Q)`. Its full spatial first variation is NOT independent of
z: screw invariance imposes `partial_z delta R=-Omega.grad R`. This
term is essential in the K component of the strain equation.
The latter component reduces, including that z derivative, to

    hvec.grad_2(delta R)+H=0,

which holds because `Q_H=2HQ` and `hvec.grad_2=Q partial_H`.

The planar variation W=R Omega has

    div_2 W=(hvec.rvec)/I,
    E_W=(S_W)_xx-(div_2 W)/2+i(S_W)_xy
        =-conjugate(q) zeta/(2I).                   (9)

The full divergence also contains
`partial_z(v1)_z=-Omega.grad R=-(hvec.rvec)/I`, so it vanishes.
For the planar components of the strain equation, the terms involving
`S_a Omega` cancel those from the geometric magnetic variation. Removing
the known planar trace leaves the necessary and sufficient equation

    E_W hvec=-Q rvec/(2I),                          (10)

where a trace-free planar strain represented by E acts on a vector with
complex coordinate h as `E conjugate(h)`. Equation (9) gives exactly
(10), because hvec has complex coordinate conjugate(q). This verifies
every component of the first strain residual and proves (8). QED.

X20's analytic lifting theorem then supplies the corresponding full
first background/mode pair for the original MHS linearization: its
elliptic CK solution operators depend analytically on the background
parameter, and differentiating them is legitimate. Equivalently (8)
shows why the normalized strain incidence has an all-order axial-screw
tangent. It does not show that (7) extends to second or higher order in
the screw parameter. Such an extension is the needed next question.

## 4. Audit correction and remaining question

An earlier draft of Section 3 incorrectly excluded the
screw direction. It omitted the z derivative of `delta(v.K)` and thereby
introduced a spurious `-|rvec|^2/2` in delta R. The independent X22
vacuum_profiles audit identified the missing term, then supplied the
explicit correction (7). The corrected result is the positive Lemma 2.
The previous no-go argument is withdrawn in full; it must not be cited.

Lemma 1 still excludes adding the second high pressure coefficient with
an invariant strain mode and the lower data held fixed. Lemma 2 instead
identifies a genuine all-order mixed tangent in the axial-screw direction.
Root's exact-Q stage-11 incidence calculation and modular stages 12-14
independently locate this missing direction. The first pair alone is not
a nonlinear result. Its persistent dual-number extension below, combined
with the independently certified curvature, now supplies the separate
second-division closure in `pressure_geometry.md`: the Gaussian translation
pressure seed is nonlinearly rigid. The rotational pressure case remains
open.

## 5. Universal first twist lemma (the full exceptional base is covered)

The Gaussian formula in Lemma 2 is a special case of the following
stronger identity. This removes any restriction to kappa=0 or a constant
separation factor in X17's harmonic family.

**Lemma 3.** Let an arbitrary analytic translation-symmetric MHS
background have the normalized representation

    K0=partial_z, g=grad_2 s, hvec=Jg,
    B0=(hvec,I(s)), Delta_2 s+P'(s)+I(s)I'(s)=0.

Suppose `v0=(a,R(s))` is invariant, `div_2 a=0`, and `S_v0 B0=0`.
Choose an analytic planar stream function eta with `a=J grad_2 eta`.
No harmonicity of s or special current profile is assumed.

There is a formal first-order screw deformation of the symmetric
background with

    K_epsilon=partial_z+epsilon Omega, Omega=J rvec,
    I_epsilon=I, (delta P)'=-2I,
    delta s on z=0 equal to zero,
    B1 on z=0 equal to (I Omega,-rvec.g).            (11)

It extends to an actual analytic symmetric background family by solving
the helical GS equation with these parameter-dependent analytic CK data.
Only its first parameter derivative is specified in (11).

An invariant first correction of its extra mode is explicitly

    (v1)_perp=R Omega+z(Ja-Da Omega),
    (v1)_z=2eta-a.Omega-z Omega.grad_2 R.            (12)

It obeys the three identities (8). Thus **every** translation-symmetric
background with an invariant strain mode has an all-order-in-space first
screw incidence direction. This includes arbitrary I and the entire
seven-profile X17 separated harmonic family, not only its Gaussian point.

**Proof.** Local existence of eta follows from `div a=0`, since
`-Ja` is curl free. Screw invariance determines the first spatial z
derivatives of B1. Direct differentiation gives

    (curl B1)_perp=(Delta_2 s)Omega,
    (curl B1)_z=2I+I' rvec.g.                      (13)

For example the planar expression is
`(J Hess(s)+Hess(s)J)rvec=(Delta s)Omega`.
The derivative of `curl B=-P'K-I'B` with I fixed is

    -(delta P)' K0-P' Omega-I' B1.

Equations (11), the base GS equation, and (13) make these expressions
identical. The magnetic cross/dot/divergence identities follow from the
helical representation. Hence the first flux correction zero has zero
source in the linearized quotient GS equation; zero CK data select it,
and analytic CK supplies an actual background family with that tangent.

Formula (12) gives `[K0,v1]+[Omega,v0]=0` directly. Its divergence is zero:
`div_2(R Omega)=R' g.Omega` cancels the z derivative of the last component,
and `div_2(Ja-Da Omega)=0` because the planar rotation preserves the
Euclidean divergence and div a=0.

It remains to check the first strain residual on z=0. Let A=sym(Da).
The first correction there has

    W=(v1)_perp=R Omega, c=(v1)_z=2eta-a.Omega,
    partial_z(v1)_perp=Ja-Da Omega,
    partial_z(v1)_z=-R' Omega.g,
    grad_2 c=-2Ja+Ja-(Da)^T Omega
             =-Ja-(Da)^T Omega.

Thus its mixed planar/z strain block is `-A Omega`, while its planar
strain block is
`(Omega tensor grad R+grad R tensor Omega)/2`.
The planar component of `S_v1 B0+S_v0 B1` is

    (R'/2)g(Omega.hvec)-I A Omega
            +I A Omega-(R'/2)g(rvec.g)=0,

because `Omega.hvec=rvec.g`. Its vertical component is

    -hvec.A Omega-I R' Omega.g+(I R'/2)g.Omega
       =-Omega.(A hvec+I R'g/2).                  (14)

The parenthesis is exactly the planar component of `S_v0 B0`, so (14)
vanishes. The base vertical strain equation is automatically satisfied
because `hvec(R(s))=0`. Invariance of the full residual transports this
identity away from z=0, proving (8). QED.

### Finite-order version required for X20's added pressure coefficient

Assume instead that v0 is analytic, invariant, has `div a=0` exactly,
`v0_z=R(s)` exactly, and

    S_v0 B0=O(|x|^(L-1)).                          (15)

X20's `translation_finite_profile.md` constructs precisely these data.
The same formulas (11)-(12) still apply. On z=0 the planar first residual
is zero and (14) is the negative contraction of the base planar error
with Omega. Since Omega vanishes to first order at the Taylor origin,
this has order at least L. Away from z=0 the first residual is its
screw-equivariant transport. Its z-linear term is
`z[J E_perp-DE Omega]` (and the analogous scalar component), where E is
the base error. Each term has order at least L: differentiation loses one
order, multiplication by Omega restores it, and multiplication by z adds
one. Thus the new mixed strain error is O(|x|^L). Divergence and the
linearized invariance identities remain exact.

Consequently (15) gives a valid stage-L extra mode over the dual-number
screw deformation. The original O(|x|^(L-1)) base residual already passes
stage L; its first screw derivative passes at least the same order.
X20's finite lifting argument (`translation_finite_profile.md`, Section
3) is algebraic in these identities plus an analytic elliptic CK solve,
and therefore applies over the dual numbers as well. This produces the
full mixed original-Cartesian stage-L kernel equation, not merely the
strain subsystem. No extra spatial convergence assumption is being added:
the finite invariant witness is already an analytic polynomial/profile
construction, and the exact symmetric background is supplied by CK.

### Relation to the persistent tails

The stage-(L-2) exceptional base in X20, including its extra finite
pressure coefficient, has an analytic screw incidence lift by this
lemma. Its level-one submersion persists over the dual numbers, so the
extra mode can still be normalized to have zero level one by subtracting
a tangent to the symmetric base. Such subtraction preserves its strain.

X20's seven-dimensional persistent penultimate space and all L+7 top
symbol directions are constructed using constant-rank analytic right
inverses and identities valid for every symmetric second jet. Their
proof can therefore be differentiated in this screw parameter. This
extends the first screw incidence direction across the entire constructed
D_L of dimension 2L+23. Its low magnetic Killing gradient has a nonzero
axial rotational derivative, whereas all tangents to D_L have zero
magnetic Killing gradient because their low symmetric base is a
translation. It is consequently transverse to D_L.

This last observation constructs a **persistent tangent to the incidence
condition**, not a new embedded family of actual exceptional points. A
second-division argument needs the separately computed curvature and a
careful finite-dimensional geometry step; this file does not infer that
step from the parameter count alone.

### Explicit finite lift defects for the nontranslation dual-number K

For completeness the finite lift is valid for the screw generator, not
only the explicit translation lift. At any symmetric analytic background
with Killing K and ell=|K|^2, let div v=0 and E=S_v B be a possibly nonzero
error. Choose q by `Kq=-v(psi)` and define b by X20's exact cross/dot
formula (8) of `strain_reduction.md`. Direct differentiation of those
identities, retaining E, gives

    r:=[K,b]+[v,B]=-2(K.E)K/ell,
    div b=-2(K.E)/ell,
    e cross K=2[E-(K.E)K/ell],
    e=curl b+P'v+P''qK+I'b+I''qB,
    div e=I' div b.                               (16)

Indeed the modified Lie-v dot identity is
`K.[v,B]-B.[K,v]=I'v(psi)-2K.E`; its combination with the unchanged
cross identity gives the first two formulas. The one-form identity
`L_v B^flat+L_K b^flat=r^flat+2E^flat`, followed by Cartan's formula,
gives the cross-force equation. Divergence uses the exact cross/dot
relations and leaves only I' div b.

If E has order L-1, then `e=cK+O(|x|^(L-1))`, and its divergence implies
`Kc=O(|x|^(L-2))`. Therefore c has a K-invariant analytic extension whose
jet agrees through degree L-2: use coordinates along the nonvanishing K
flow and restrict to a transverse section through the Taylor origin.
Solve X20's invariant elliptic quotient equation (13) to cancel that
extension. The resulting e has order L-1, and div b also has order L-1,
so every retained force/divergence row vanishes. The exact cross/dot
relations give the pressure-tangency rows, and the QS variation has the
same order as E. These arguments and their analytic right inverses work
over the dual numbers, proving the finite lifting assertion used above.
