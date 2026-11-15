# X23: complete classification for separated meridional strain modes

Evidence: **LEMMA, complete real local proof**, with an independent exact
symbolic identity check in `pressure_affine_check.py`. This classifies
actual fields and modes, not finite jets. The hyperboloidal family was
already known and classified for the narrower dilation ansatz in
X20 `pressure_exception.md`, Section 6. The new step is the exclusion of
the additional `b/R` term, and hence completeness for all separated
meridional components. No nonlinear branch claim is made.

## 1. Statement

Use orthonormal cylindrical components on an open patch with `R>0`.
Suppose `B,p` is a real axisymmetric MHS equilibrium admitting the regular
flux representation

    B = (psi_z/R)e_R + (I(psi)/R)e_phi - (psi_R/R)e_z,
    p = P(psi),  I != 0,
    Delta_* psi + I I' + R^2 P' = 0,
    Delta_* = partial_RR - R^(-1)partial_R + partial_zz.

Suppose it admits a rotation-invariant strain mode

    v = A(R)e_R + R eta(R,z)e_phi + Z(z)e_z,
    div v=0,  (sym grad v)B=0.                    (1)

Thus the radial component depends only on `R`, the axial component only
on `z`, and the toroidal component is unrestricted. Work in the analytic
category; the same calculation is valid for sufficiently differentiable
real solutions and for real formal germs with the displayed regularity.

**Theorem.** The following alternatives exhaust the possibilities locally:

1. `v` is an axial Euclidean Killing field: a constant combination of
   `partial_z` and `partial_phi`.
2. The mode is non-Killing, and the field has rank-one invariants and zero
   pressure gradient:

       B=(epsilon I/R)e_R+(I/R)e_phi,
       I constant !=0, p constant, epsilon=+1 or -1.

3. The mode is non-Killing. Up to an axial shift `z0`, a choice
   `sigma=+1 or -1`, and constant
   nonzero field scale `I`, the field and pressure are

       t = sqrt(4(z-z0)^2-2R^2)>0,
       B = (2 sigma I(z-z0)/(R t))e_R
                         +(I/R)e_phi+(sigma I/t)e_z,
       p = p0-3I^2/(2t^2).                       (2)

   After adding axial Killing fields and rescaling the mode by a
   nonzero constant, its form is

       v=R e_R+R eta e_phi-2z e_z,
       eta_R=-4 sigma(z-z0)/(R t),
       eta_z=4 sigma/t.                          (3)

Consequently, on `U={G!=0,dF wedge dG!=0}` with `F=|B|^2` and
`G=B(F)`, the known hyperboloidal pressure family is the **only** field
with a non-Killing mode in class (1). In particular no axisymmetric
vacuum field on U with nonzero toroidal component has such a mode.

The theorem does not assert that all invariant strain modes have
separated meridional components. X17/X19's vacuum exceptions demonstrate
why that restriction matters.

## 2. Divergence reduces the class to two constants

The divergence equation in (1) is

    A'(R)+A(R)/R+Z'(z)=0.

Its first summand depends only on R and its last only on z, so both are
constant. Integration gives

    A=aR+b/R, Z=-2az+c,                          (4)

for real constants `a,b,c`. The constant `c` is an axial translation and
has zero strain. If `a=b=0`, the only potentially nonzero strain entries
are `S_Rphi=R eta_R/2` and `S_zphi=R eta_z/2`. Since `B_phi=I/R!=0`,
the radial and axial rows of `SB=0` give `eta_R=eta_z=0`. This is case 1.

If `a=0,b!=0`, the diagonal strain entries are
`(-b/R^2,b/R^2,0)`. The axial row gives `eta_z=0`; the radial row gives
`eta_R=2b B_R/(I R^2)`. Substituting into the toroidal row gives

    b (R^2 B_R^2+I^2)/(I R^3)=0,

impossible over the reals. Thus every non-Killing mode in this class has
`a!=0`. Divide the mode by a and replace b by b/a; henceforth `a=1`.

## 3. The new Frobenius obstruction: b must vanish

Define a local flux coordinate `s` by `ds=dpsi/I(psi)`. This is valid
because I is nonzero. Then

    B/I=(s_z/R)e_R+(1/R)e_phi-(s_R/R)e_z.

The diagonal strain entries of the normalized mode (4) are
`(h,n,-2)`, where

    h=1-b/R^2, n=1+b/R^2.

The radial and axial kernel equations determine the twist derivatives:

    eta_R=-2h s_z/R, eta_z=-4s_R/R.              (5)

The toroidal kernel equation and compatibility of (5) are respectively

    h s_z^2-2s_R^2=n,
    h s_zz=2(s_RR-s_R/R).                       (6)

These equations use only strain, divergence-free flux coordinates and
the nonzero toroidal flux profile. Force balance has not yet been used.

Put `P=s_R,Q=s_z`. On a patch where `P Q h n!=0`, differentiate the
first equation of (6) and use the second together with `P_z=Q_R`.
Solving the resulting two linear equations gives

    Q_R=Q A,       P_R=P(A+1/R),
    P_z=Q A,       Q_z=2P A/h,

    A = [(R^2-2b)Q^2-(R^2+2b)]/[R(R^2+b)].     (7)

When taking a partial R derivative of A in the next display, hold Q
fixed. Equality of the two mixed derivatives of Q in (7), after
cancelling `2P/h`, gives

    A_R - A(h'/h-1/R)=0.

Direct differentiation yields the exact identity

    A_R-A(h'/h-1/R)
      = 4b [(R^4-bR^2+b^2)Q^2+(R^4+bR^2+b^2)]
           /[R^2(R^2-b)(R^2+b)^2].             (8)

For real `R>0,b!=0`, both quadratics

    R^4 +/- bR^2+b^2
       = (R^2 +/- b/2)^2+3b^2/4

are strictly positive. Hence the numerator in (8) cannot vanish.

The divisions do not lose a real solution with b nonzero. The functions
h and n cannot vanish on an open patch. If `P=0` on an open patch then
s depends only on z, and (6) requires
`Q^2=(R^2+b)/(R^2-b)`, impossible for b nonzero. If `Q=0` on a patch,
then (6) gives `P_R=P/R`, so `P=cR`, while the first equation requires
`-2c^2R^2=1+b/R^2`, again impossible on an open patch. Therefore any
smooth solution would have a nonempty subpatch with `P Q h n!=0`, where
(8) contradicts positivity. This proves `b=0`.

For formal real germs, work initially in the fraction field of the
formal power-series domain. Unless P or Q is identically zero, every
division in (7)-(8) is legitimate there. The polynomial in square
brackets in (8) has strictly positive constant term for real `R0>0`
and b nonzero, so cannot vanish. The identically-zero cases are excluded
by the same coefficient identities just given. Thus the formal claim
also follows without assuming convergence.

## 4. Integrating the remaining b=0 system

For completeness, here is a direct proof of the remaining classification,
equivalent to X20's calculation. With b=0, (6) becomes

    Q^2-2P^2=1,  Q_z=2(P_R-P/R),  P_z=Q_R.

Locally write

    Q=epsilon cosh tau, P=epsilon sinh(tau)/sqrt(2),

where epsilon is a constant sign. Substitution gives

    tau_R=sinh(tau)cosh(tau)/R,
    tau_z=sqrt(2)sinh(tau)^2/R.                 (9)

If tau vanishes at a point, uniqueness for this analytic first-order
system makes it identically zero near that point. This branch is
`s=epsilon z+s0`.

Otherwise differentiating coth(tau) gives

    (coth tau)_R=-(coth tau)/R,
    (coth tau)_z=-sqrt(2)/R,

so `coth tau=-sqrt(2)(z-z0)/R` for a constant z0. Necessarily
`4(z-z0)^2-2R^2>0`. The ratio `s_R/s_z=-R/[2(z-z0)]` then implies
`s=f(t)`, with t as in (2). The eikonal equation gives `4f'^2=1`;
thus `s=sigma t/2+s0` for a constant sign sigma. These are all branches.

## 5. Force balance fixes the profiles

For the branch `s=epsilon z+s0`, `psi_z=epsilon I(psi)` gives
`Delta_* psi=I I'`. The Grad-Shafranov equation is

    2I I'+R^2P'=0.

Since psi depends only on z, varying R forces `I'=P'=0`. The resulting
field is case 2. Its F and G both depend only on R, so it is outside U.

For `s=sigma t/2+s0`, the flux relation is
`psi_t=sigma I(psi)/2`. The identities

    |grad t|^2=4+12R^2/t^2,
    Delta_* t=-12R^2/t^3

reduce Grad-Shafranov exactly to

    2I I' + R^2 [3I I'/t^2-6 sigma I/t^3+P']=0.

At fixed t, psi, I and P are fixed, while R varies on a local open patch.
Therefore `I'=0` and `P'=6 sigma I/t^3`. Integration gives precisely
the pressure and field (2), and (5) gives (3). The two derivatives in
(3) have equal mixed derivatives, so the twist exists analytically
locally. This completes necessity. Direct substitution, or the exact
checker, proves sufficiency.

## 6. Exact guards and scope

For the hyperboloidal family let `Z=z-z0`. Its invariants are

    F = 2I^2/R^2+3I^2/t^2,
    G = -8 sigma I^3 Z/(R^4 t),
    W = (grad F cross grad G).B
      = -32 sigma I^6 (R^2+16Z^2)/(R^6 t^5).

Because `R,t,I` are nonzero and `t^2=4Z^2-2R^2>0`, both G and W are
nonzero throughout the real patch. Also

    J.B=-6 sigma I^2/t^3,
    dp!=0, C=P'I=6 sigma I^2/t^3!=0.

Thus this is genuinely on the pressure regular rank-two stratum and
outside the excluded zero-parallel-current class. Its pressure surfaces
are hyperboloids and are not compact nested tori. X20's universal lifting
theorem makes its non-Killing v a full all-order infinitesimal MHS mode;
the theorem here classifies backgrounds supporting that mode class and
does not construct a nonlinear nonsymmetric solution.

`pressure_affine_check.py` checks (8), twist closure, `div B=0`,
`J cross B=grad p`, `S_v B=0`, and derives the displayed invariants using
exact SymPy arithmetic. No numerical evidence is used in this proof.
