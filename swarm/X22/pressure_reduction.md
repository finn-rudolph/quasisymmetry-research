# X22 pressure reductions: two routes excluded

Evidence: **LEMMA, analytic proofs below; short exact symbolic check for
Lemma 1.** Neither result proves nonlinear rigidity at the pressure seed.
They exclude two specific ways to enlarge X20's persistent singular family.
No nonsymmetric field, branch, or additional persistent family is claimed.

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

An earlier, uncommitted version of Section 3 incorrectly excluded the
screw direction. It omitted the z derivative of `delta(v.K)` and thereby
introduced a spurious `-|rvec|^2/2` in delta R. The independent X22
vacuum_profiles audit identified the missing term, then supplied the
explicit correction (7). The corrected result is the positive Lemma 2.
The previous no-go argument is withdrawn in full; it must not be cited.

Lemma 1 still excludes adding the second high pressure coefficient with
an invariant strain mode and the lower data held fixed. Lemma 2 instead
identifies a genuine all-order mixed tangent in the axial-screw direction.
Root's exact-Q stage-11 incidence calculation and modular stages 12-14
independently locate this missing direction. Neither the first pair nor
finite incidence ranks produce the persistent nonlinear singular family
needed for division. The nonlinear pressure rigidity/branch question
remains open.
