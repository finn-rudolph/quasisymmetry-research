# X20: one additional finite pressure-profile parameter

Evidence: **LEMMA, local analytic/finite-jet proof.** This strengthens the
persistent family of `translation_family_tail.md` by one dimension. It
does not produce a new all-order exceptional field family. In particular
it still falls one dimension short of the later stable divided-rank count
reported by the root; no nonlinear rigidity conclusion follows here.

Fix L>=7, put m=L-2 and r=m-1=L-3. Around each member of the harmonic
translation family A of `translation_family_tail.md`, allow the additional
pressure profile coefficient

    P_sigma(psi)=(1-I(psi)^2)/(2ell)+sigma psi^r.       (1)

The flux must now change to solve GS. Choosing analytic Cauchy data as
specified below gives an actual symmetric analytic equilibrium. Its
stage-L Jacobian still has a nonsymmetric normalized-strain mode, although
that finite mode is not claimed to extend to all orders.

## 1. The scalar planar-strain compatibility

By a fixed rotation and constant flux rescaling work with K=e_z,
ell=1. For the underlying harmonic equilibrium use coordinates

    w=H+iT, s=-(T-T0), qh=dw/d(x+i y),
    Q=|qh|^2, a=partial_w log qh=alpha+i beta.

The Cartesian planar gradient of s is represented by `-i conjugate(qh)`.
The invariant extra witness has vertical component R(s); put
`t(s)=I(s)R'(s)`. Its planar trace-free strain is represented by

    E=S_xx+i S_xy=(i t/2) conjugate(qh)/qh.           (2)

For any trace-free planar symmetric tensor represented by E, local
existence as `sym Dv_perp` is equivalent to

    Re(partial_zeta^2 E)=0, zeta=x+i y.              (3)

Indeed the standard planar symmetric-gradient compatibility is
`partial_yy S_xx+partial_xx S_yy-2partial_xy S_xy=0`, which is
`-4 Re(partial_zeta^2 E)=0`. Its polynomial version is equally exact:
a degree-d E satisfying (3) is the strain of a polynomial vector field
of degree at most d+1; trace zero makes that vector field divergence free.
Explicitly, write `E=A+iB` and set

    vx=integral_0^x A(t,y)dt+f(y),
    vy=-integral_0^y A(x,t)dt+g(x).

The remaining equation is `f'(y)+g'(x)=R(x,y)`, where
`R=2B-integral_0^x A_y(t,y)dt+integral_0^y A_x(x,t)dt`.
Its mixed derivative is zero precisely by (3), so choose
`f'=R(0,y)-R(0,0), g'=R(x,0)` and integrate. This gives the claimed
polynomial and a linear choice after fixing the Killing constants.

For a factor `E=(conjugate(qh)/qh)Z`, equation (3) becomes

    Re[Z_ww-a Z_w-a_w Z]=0,                         (4)

since `partial_zeta=qh partial_w`. This identity is exact, including
nonconstant a.

## 2. High pressure forcing and the compensating witness profile

Let the new flux be `psi=s+f(H,s)`. Since the two base profiles cancel
identically, its exact GS equation is

    Q(f_HH+f_ss)+r sigma(s+f)^(r-1)=0.              (5)

Center H by `h=H-H0`. Write `Q0=Q(0)`, `alpha0=alpha(0)`,
`beta0=beta(0)`, and `t0=t(0)`. We have

    Q^(-1)=Q0^(-1)(1-2alpha0 h-2beta0 s)+O(2).

Choose analytic CK data for (5) so that its first two nonzero homogeneous
parts are

    f_(r+1)=-sigma s^(r+1)/(Q0(r+1)),
    f_(r+2)=2alpha0 sigma h s^(r+1)/(Q0(r+1))
             +2beta0 r sigma s^(r+2)/(Q0(r+1)(r+2)). (6)

These formulas directly satisfy (5) through source degree r. They can
be imposed by taking their restrictions and H derivatives as the leading
Cauchy coefficients on h=0; CK gives the full analytic solution. Products
of two f/pressure increments first enter above the degrees in (6), since
r>=4. Thus (6) is exact at these retained degrees for arbitrary sufficiently
small sigma, not merely its derivative at sigma=0.

Modify the vertical-witness profile by choosing

    I(psi) R_sigma'(psi)=t(psi)+tau(psi),
    tau(s)=-2t0 sigma s^r/Q0.                       (7)

The additive constant is retained from R. At the required orders, the
change of the factor Z in (4) is

    delta Z=-t f_H+(i/2)(t' f+tau).                 (8)

To verify (8), the new gradient ratio is
`grad psi/overline(grad psi)
 =-(conjugate(qh)/qh)(1+2i f_H)+O(2r)`;
substitution in `E=-(i I R'/2)grad psi/overline(grad psi)` gives (8).

All degrees below r-1 in (4)'s new residual vanish. Its degree-(r-1)
part from f is

    t0 alpha0 sigma r s^(r-1)/(2Q0),

coming from `-t0 f_H` in (8) and the `-partial_ss/4` part of
`partial_ww`. The pure imaginary leading part `i t' f/2` contributes
nothing at this degree. The contribution of tau is
`alpha0 tau'/4`, which cancels it exactly by (7). Hence the new strain
factor satisfies (4) through degree r-1=L-4.

Take its Cartesian Taylor polynomial through degree d=L-2=r+1.
By (3), this polynomial is the trace-free strain of a divergence-free
polynomial `v_perp` of degree at most L-1. Choose its Killing constants
to agree with the old mode. Set `v_z=R_sigma(psi)` analytically. Then

    div v=0, [K,v]=0, S_v B=O(|x|^(L-1)).           (9)

The vertical component of the strain equation is exact because
`B_perp(R_sigma(psi))=0`; the other components follow from the
constructed planar strain. The base strain of v is unchanged and nonzero.

## 3. A finite version of the invariant lift

The explicit lift of `translation_pressure.md`, Proposition T1, works
to stage L under (9). Use its definitions of q,b,b0 and solve its scalar
elliptic equation for q0 exactly. The cross, dot, divergence and bracket
linear equations are exact, since they need only `div v=0`, invariance,
and `v_z=R(psi)`. If `epsilon=S_v B`, the difference from the exact
force proof consists of terms linear in epsilon and of z times one
derivative of epsilon. Both are `O(|x|^(L-1))` under (9). Therefore
the force linearization vanishes through degree L-2, as required.

For completeness, the normalized quasisymmetry variation is exactly

    v(|B|^2)+K(2B.b)=2(S_v B).B,

because `K b=-[v,B]`. Thus it also vanishes through degree L-2.
The pressure-tangency equation follows exactly from the cross identity.
This verifies every retained original Cartesian linear row, including
the independently retained Q rows; no sufficiency of a weaker truncation
has been assumed.

Thus every equilibrium in (1), with the chosen CK section, has a genuine
stage-L kernel vector with nonzero normalized base strain.

## 4. Dimension and persistent high tails

The stage-m base family obtained by adjoining sigma has dimension

    (m+10)+1=m+11.                                  (10)

To see independence, recover K as in Lemma A of
`translation_family_tail.md`. The new flux first differs from the
underlying harmonic flux at degree m=r+1, so its jet through degree m-1
still recovers all seven harmonic-profile parameters (m-1>=4). Recover
I through degree m-1 from `B.K`, and P through degree m from p and the
new flux. The coefficient of degree m-1 of
`P+(I^2-1)/(2ell)` is precisely sigma, hence is independently recovered.
Then p_m recovers I_m as before. This is an analytic left inverse, proving
(10). The level-1 submersion and extra-mode normalization are unchanged.

Apply the same seven-dimensional restricted penultimate kernel and the
full (L+7)-dimensional top kernel as in `translation_family_tail.md`.
Its tail-persistence proof only needs a stage-L extra mode at each base,
not an all-order one; its level-1-normalized mode and transfer identities
are unchanged. We obtain an embedded persistent singular family of
dimension

    (L+9)+7+(L+7)=2L+23.                            (11)

This adds ONE dimension to the prior construction. It must not be
silently doubled: adding P_m itself does not give a new low-base
parameter, because its stage-m effect coincides with the opposite I_m
change. After canceling those low effects, the remaining penultimate
direction has `b3=0` and is already in the seven-dimensional tail family.

The second independent pressure coefficient P_(m-2) would require one
further planar compatibility order; the cancellation above does not
prove that order. The invariant Gaussian calculation in fact leaves a
nontrivial next-order term. Arbitrary non-invariant finite witness
corrections could behave differently, and remain open here.
