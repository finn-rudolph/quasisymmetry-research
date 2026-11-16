# Conditional pressure symmetry theorems, and the extra gap in the non-Morse case

Evidence: complete characteristic-zero proofs of the implications below.
The universal finite statements `(P_p)` and `(B_p)` are hypotheses, not
asserted computational results. The line alternative `(R_line,p)` below
is also a hypothesis. Unlike its vacuum counterpart, it has not here
been reduced to one finite statement: Section 6 states precisely the
additional continuation issue. No finite jet is identified with a field.

## 1. Setting and finite hypotheses

Let `N` be a connected open subset of Euclidean three-space, with analytic
fields `B,p` and analytic profiles `C,D` on an interval containing `p(N)`.
Assume `B` and `C(p)` are nowhere zero and the full one-system holds:

```
F = B.B,
u = (C(p) B + grad p cross B)/F,
curl B = -u-D(p)B,   div B = 0,   B(p)=0,   u(F)=0.
```

Put `G=B(F)`, `W=B.(grad F cross grad G)`, and `P=p+F/2`.
Choose the nonvanishing analytic solution

```
a'/a=(C'-D)/C,   v=u/a(p),   T=sym Dv.
```

Changing the nonzero integration constant in `a` rescales `v,T` by a
constant and does not affect any vanishing assertion. Directly, or by
M24 Corollary 1P, `div v=0`, `T B=0`, `[v,B]=0`, and `v(p)=0`.
The identities `[u,B]=0`, `div u=0`, and `B cross u=grad p` follow from
the one-system. We use `sigma(x,y,z)=(x,-y,-z)` and its fixed line
`ell={(x,0,0)}`. Assume `p o sigma=p` and `sigma_*B=-B` wherever both
sides are defined. Then `u,v` are anti-invariant, `F,P` are even and
`G` is odd. Along the line, `B,u,v` are perpendicular to `ell`,
`grad F` is parallel to it and `grad G` is perpendicular to it.

The finite hypotheses needed below are the following *universal real*
statements, allowing every higher coefficient and every analytic-profile
coefficient retained by the indicated stage.

* `(P_p)`: every real invariant X32 stage-12 jet with `C(0)!=0` and
  `W(0)!=0` has `T(0)=0`. X32's normalization is `B0=e_z`, `dp0=e_x`;
  thus this assertion is only used where `dp!=0`. It includes *all*
  second-jet strata, in particular the total-pressure-critical stratum
  `beta=0`. Modular or fixed-slice exclusions do not prove this statement.
* `(B_p[L])`: fix a finite stage `L>=4`. For every real invariant X32
  stage-L jet with `C0!=0`, `P_x(0)!=0` and `dp0=e_x`, impose vanishing
  of the visible line coefficients of `T`, for example
  `[x^j]T(x,0,0)=0` for `0<=j<=L-2`. Then
  `(d_x^2 v)(0)=0`.

The latter is one precise sufficient finite formulation. A generator
which retains fewer visible line coefficients can instead establish the
stronger statement with its explicitly recorded shorter list. On an
actual field whose strain vanishes on the line, every such finite list
vanishes. It is enough to prove `(B_p[L])` only on an open range containing
the second jets used in a theorem below, but that range must be stated.
No first sufficient stage is claimed in this note.

The normalization causes no geometric restriction away from `dp=0`.
At a line point rotate about the line to set `B0=b e_z`, orient the line
so `p_x>0`, translate, and rescale space by `L0=b^2/p_x`, `B` by `1/b`,
and `p-p0` by `1/b^2`. The corresponding profiles and witness rescale
as `Cbar=L0 C/b^2`, `Dbar=L0 D`, `ubar=L0 u/b`. This preserves the
one-system, stellarator parity, and the vanishing conditions. It gives
`Bbar0=e_z`, `dpbar0=e_x`.

## 2. A local theorem requiring only `(P_p)` and `(B_p)`

**Theorem P0a.** Suppose the setting of Section 1 holds near a nonempty
open interval `I` of `ell`. Assume `p|I` and `P|I` are nonconstant and
`W|I` is not identically zero. If `(P_p)` and `(B_p[L])` hold, then
`v` is a nonzero Euclidean Killing field on `N`; in particular `B,p`
have a continuous Euclidean symmetry.

Proof. The analytic one-variable functions `p_x`, `P_x`, and `W` each
are nonzero on a dense open subset of `I`. At every point where
`p_x W!=0`, the actual stage-12 jet satisfies `(P_p)`, so `T=0`.
Continuity makes `T=0` on `I`. At every point where `p_x P_x!=0`,
all line derivatives of `T` vanish, and the actual stage-L jet satisfies
`(B_p[L])`; hence `v0''=0`, where `v0(x)=v(x,0,0)`. Continuity gives
`v0''=0` on `I`. By M24 Proposition 2P these two line identities are
exactly `T=O(rho^2)` along `I`, `rho^2=y^2+z^2`.

M24 Lemma 1G/Corollary 3P now apply: `v` is divergence-free, `T B=0`,
the parity gives its condition `(L')`, and the field-line curvature
component along `ell` is `P_x/F`, nonzero on a dense subset. Induction
makes every normal Taylor coefficient of `T` vanish along `I`.
Analyticity gives `T=0` on an open neighborhood of `I`, and the identity
theorem gives `T=0` on connected `N`. Differentiating the Killing equation
and permuting its three indices shows `D^2v=0`, so `v=A+Omega cross x`
with constant vectors. It is nonzero because `v.B=C/a!=0`.
Finally `[v,B]=0` and `v(p)=0` express the claimed Euclidean symmetry.
QED.

## 3. Axis identities with pressure

**Lemma PA.** Let `Gamma` be a connected embedded regular closed `C^3`
curve inside `N`. Suppose `B` is nonzero and tangent to it and `dp=0`
on it. Then `F=F0>0` and `h=C(p0)/F0!=0` are constant on `Gamma`,
`u=hB` there, and

```
q := grad F = 2 F0 kappa
```

is nowhere zero on `Gamma`, where `kappa` is its curvature vector.
In particular no zero-curvature axis point is allowed under these
hypotheses.

Proof. Since `p` is constant, the algebraic formula gives `u=hB` with
`h=C(p0)/F` on the axis. Restrict `[u,B]=0` to the curve to obtain
`B(h)=0`; then `h`, and hence `F`, are constant. Differentiating `u(F)=0`
and restricting to the axis gives the homogeneous linear ODE

```
(B.grad)q=-h^(-1)(Du)^T q.
```

A zero at one point therefore forces `q=0` on the connected curve.
Force balance gives `(B.grad)B=grad P`; on the axis `dp=0` and the
speed is constant, so `q=2F0 kappa`. If `q` vanished, the entire closed
regular curve would have zero curvature and lie in a line, impossible.
QED. This is X27 Lemma A, whose proof already permits pressure.

**Lemma PB.** Write `b=sqrt(F0)`, `t=B/b`, and `Jw=t cross w` in the
normal plane to `Gamma`. Let `Q` be the transverse Hessian of `p` on
the axis. Then

```
grad G = -(h b)^(-1) Q J q,
W = -h^(-1) (Jq).Q(Jq).
```

In particular definite `Q` implies `W!=0` on the axis.

Proof. Set `w=u-hB` using the constant `h` from Lemma PA; `w=0` on the
axis. Since `w(F)=-hG`, differentiating on the axis yields
`grad G=-h^(-1)(Dw)^Tq`. Differentiation of `B cross w=grad p` in a
normal direction gives `b J(Dw)_normal=Q`, hence
`(Dw)_normal=-JQ/b` and the first formula. Both `q` and `grad G` are
normal to the curve, since `F` and `G=0` are constant on it. Taking the
scalar triple product gives the second formula. The nonzero normal
vector `Jq` and definiteness of `Q` make it nonzero. QED.

## 4. Pressure analogue of the Morse-axis theorem

**Theorem P1.** Add to the Section 1 setting a connected embedded regular
closed analytic magnetic axis `Gamma` invariant under `sigma`, on which
`dp=0`. Suppose the transverse Hessian of `p` is definite on `Gamma`.
Assume `Gamma` meets `ell` (or equivalently in this setting derive the
intersection as in the proof below). If `(P_p)` and `(B_p[L])` hold,
then `v` is a pure rotation field, `Gamma` is a circle about its rotation
axis, and `B,p` are axisymmetric near `Gamma`.

Proof. On the circle `Gamma`, the involution reverses the nonzero
oriented field `B`, so it reverses orientation. Every orientation-
reversing involution of a circle has a fixed point; hence there is a
crossing `x0 in Gamma cap ell`. At a fixed point the anti-invariance of
`B` puts the axis tangent perpendicular to `ell`. Lemma PA and parity
show `F_x(x0)!=0`, and `P_x(x0)=F_x(x0)/2!=0`. Lemma PB gives
`W(x0)!=0`. Finally the line direction is normal to `Gamma`, so
`p_xx(x0)=Q(e_x,e_x)!=0`. Thus `p|I`, `P|I` are nonconstant and `W`
is nonzero on a sufficiently small line interval `I` about the crossing.
Theorem P0a gives a nonzero Killing field `v` on `N`.

On `Gamma`, `v=(h/a(p0))B` is tangent and nonzero. Hence `Gamma` is a
closed orbit of `v=A+Omega cross x`. A translation has no nonconstant
closed orbit; a screw motion with nonzero pitch also has none.
Consequently `Omega!=0` and `A.Omega=0`: `v` is a pure rotation about
a line. Its nontrivial closed orbits are circles, giving the description
of `Gamma`. The identities `[v,B]=0`, `v(p)=0` imply axisymmetry.
QED.

This theorem excludes *non-Euclidean-symmetric* solutions in the stated
class, not all pressure equilibria. M24's vacuum Lemma K uses a
homogeneous vacuum Grad--Shafranov equation and does not carry over:
the pressure equation has source terms and admits flux extrema.

## 5. What suffices without a Morse assumption

Here is a precise line alternative which would finish that case:

**`(R_line,p)` (unproved in this note).** In the Section 1 analytic
setting on a connected domain containing a line interval `I`, suppose
`p|I`, `F|I`, and `P|I` are nonconstant, `grad G=0` on `I`, and
`T|I` is not identically zero. Then `G=0` on the domain.

**Theorem P0b.** Assume `(P_p)`, `(B_p[L])`, and `(R_line,p)`.
For every solution in the Section 1 setting for which `p|I`, `F|I`,
and `P|I` are nonconstant, either `v` is Killing or `G=0` identically.

Proof. If `W|I` is not identically zero, use Theorem P0a. Otherwise
`W=0` on `I`. At a line point where `F_x!=0`, the vectors `grad G`,
`B`, and `u` are normal to `ell`, while `u(G)=0` follows from
`[u,B]=0` and `u(F)=0`. The condition `W=0` says `grad G` is parallel
to `B`. Since `u.B=C!=0`, necessarily `grad G=0`. Such points are
dense, so `grad G=0` throughout `I`. If `T=0` on `I`, the `(B_p)`
and propagation part of Theorem P0a applies without `W`. Otherwise
apply `(R_line,p)`. QED.

**Theorem P2.** Assume the finite hypotheses and line hypothesis of
Theorem P0b. In addition to the Section 1 setting, let `Gamma` be a
regular closed analytic magnetic axis invariant under `sigma`, with
`dp=0`, and suppose it is a strict local extremum set of `p`: near
`Gamma`, `p!=p(Gamma)` at every point off the curve. Suppose that a
punctured tube is foliated by connected regular pressure tori and
`|B|` is nonconstant on at least one of them. Then `B,p` are axisymmetric
near `Gamma`; no transverse-Hessian assumption is needed.

Proof. As in Theorem P1 there is a symmetry-line crossing. Lemma PA
makes `F_x` and `P_x` nonzero there. The strict extremum and the fact
that the line crosses the curve transversely make `p|I` nonconstant.
Theorem P0b applies. In its `G=0` alternative, at every regular pressure
point the vectors `B,u` are independent (their cross product is `dp`)
and span the tangent plane of the pressure surface. Both annihilate
`F`, so `F` is constant on each connected regular pressure torus.
This contradicts the specified nonconstant strength. Thus `v` is
Killing, and the closed-orbit argument of Theorem P1 gives axisymmetry.
QED.

If the assumptions only furnish a different flux label `psi` with
`p=P_profile(psi)`, then the required strict extremum and regularity of
`p` must be separately checked; they are not inferred when
`P_profile'` vanishes. All three theorems assume `C!=0`; they do not
settle `C=0`, the zero-parallel-current lane, or a singular pressure
normalization.

## 6. Why this is not yet a three-finite-statement pressure reduction

In vacuum, M24 proves a special continuation lemma using harmonicity:
matching the helicoid line data to finite transverse order forces the
whole harmonic potential to be the helicoid. That analytic step turns
its finite `(R*)` into the field-level line alternative.

With pressure, curl B is generally nonzero and there is no harmonic
potential. The exact `G=0` cylindrical pressure families also contain
arbitrary analytic radial profiles (see `pressure_r.md`), so their
line data need not obey the vacuum helicoid ODE. Therefore simply
replacing the vacuum finite jets by X32's pressure jets in M24 `(R*)`
is not justified.

One exact possible route is to identify integers `L,m` and prove both:

1. a universal real finite statement `(R_p[L,m])`: invariant stage-L
   jets with nonzero normalized line strain, the stated nondegeneracy
   guards, and every visible derivative of `W|ell` zero, have the
   normal Taylor coefficients of `G` through order `m-1` equal to zero;
2. a pressure continuation statement `(PC_p[m])`: an analytic solution
   under those guards with `G=O(rho^m)` on a line interval must have
   `G=0` nearby.

Their combination, applied at the dense set where the guards hold and
continued analytically, proves `(R_line,p)`. Alternatively one may
force finite agreement with a suitable exact `G=0` family and prove
uniqueness of that agreement. Neither a suitable finite `m` nor that
pressure continuation theorem is established in this note. A finite
second-jet hypersurface alone, however many samples support it, is
insufficient for Theorem P2. Theorem P1 is the clean pressure reduction
which needs only the two finite assertions `(P_p)` and `(B_p)`.
