# Conditional pressure symmetry theorems, and the extra gap in the non-Morse case

**Scope update after exact stage-fourteen computation.** The cylindrical
finite candidate `(R*_p[L_R])` in Section 6 is false for every
`4<=L_R<=14`. The rational jet in
`runs/RQ_L14_counterexample.json` satisfies all 2835 original M19 rows
and the direct line conditions, with `T0!=0`, `F_x=P_x=2`, but has
`alpha^2+beta*q=10`, violating (R1). It is isodynamic through every
reliably retained bulk order. See `model_audit.md`, Section 7, for the
complete exact audit. No analytic field is asserted. Section 6 remains
a proved **conditional sufficient route**, not a surviving low-stage
claim or a classification of the pressure `G=0` class; there is no
assertion that it becomes true at a higher stage. The broader target
and the remaining propagation gap are stated in
`pressure_isodynamic_gap.md`.

Evidence: complete characteristic-zero proofs of the implications below.
The universal finite statements `(P_p)`, `(B_p)`, and `(R*_p)` below are
hypotheses, not asserted computational results. Section 6 gives a
complete matching and continuation argument making `(R*_p)` sufficient
for the line alternative. The uniqueness lemma it uses is proved in
`pressure_uniqueness.md`. No finite jet is identified with a field.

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
  of the retained line coefficients of `T`, namely
  `[x^j]T(x,0,0)=0` for `0<=j<=L-3`. Then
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

**`(R_line,p)` (conditional on the sufficient candidate `(R*_p)` of
Section 6; not proved unconditionally).** In the Section 1 analytic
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

## 6. A sufficient finite `(R*_p)` and its complete continuation proof

The pressure family is broader than the vacuum helicoid. Its exact
solutions `B=f(R)e_phi+g(R)e_Z`, `p=p(R)` contain arbitrary radial
functions subject to the equilibrium and profile equations; see
`pressure_r.md`. The correct matching identities can therefore be
expressed using their fixed cylindrical geometry, rather than the
vacuum ODE for `B0`.

At a line point where `p_x!=0`, use its fixed orthogonal splitting
`R e_x + ell^perp`, and define the symmetric normal matrix

```
H=(Hess_perp p)/p_x,
B0(x)=B(x,0,0),   H'=d_x H,   B0'=d_x B0.
```

Both `H` and `H'` are genuine line tensors. There is no derivative of
a rotating frame in this definition; the normal plane is a fixed
Euclidean plane. `H'` is obtained by differentiating the quotient,
so it depends only on the third pressure jet. In normalized X32 data,
`H=[[q,-alpha],[-alpha,-beta]]`, and `det H=0` is exactly
`alpha^2+beta*q=0`.

For some finite stage `L_R>=4`, consider the following *universal real*
finite candidate statement. It is sufficient for the theorem; neither
its truth at a stage nor existence of a stage making it true is asserted:

**`(R*_p[L_R])`.** Every real invariant X32 stage-`L_R` jet with
`C0!=0`, `T0!=0`, `p_x!=0`, `F_x!=0`, and `P_x!=0`, satisfying the
direct line conditions
`[x^j]partial_y G(x,0,0)=[x^j]partial_z G(x,0,0)=0`,
`0<=j<=L_R-4`, obeys

```
det H=0,                                                   (R1)
H'+H^2=0,                                                  (R2)
partial_a partial_b B=H_ab (B0'-H B0),   a,b in ell^perp.    (R3)
```

Here `H B0` is a normal vector and the right side of (R3) is a full
three-vector with zero line component. The denominators can be cleared
by powers of the guarded quantity `p_x`; in X32 normalization it is 1.
The targets use only the third pressure jet and second magnetic jet.
A complete stage-L jet has magnetic degree L-1, so `grad G` is
unambiguously determined through degree L-3. We use the shorter range
through L-4, which is visible already in the retained stage-(L-1) jet
when the last extension is imposed only by its full cokernel. No finite
equivalence between the direct `grad G` constraints and `W` constraints
is needed or claimed. For actual fields their line equivalence under
the guards was proved in Theorem P0b. No sufficient stage or universal
validity of this candidate statement is claimed here.

**Lemma CM (cylindrical matching).** Let an actual analytic solution in
the Section 1 setting satisfy `p_x P_x!=0` on a line interval `J` and
the three identities (R1)-(R3) throughout `J`. Then it agrees near `J`
with an exact cylindrical `G=0` solution with the *same* profiles `C,D`.

Proof. First differentiate `B(p)=0` in normal directions on the line.
Parity gives `B_x=0`, `grad_perp p=0`, and the only possibly nonzero
first normal magnetic derivatives are those of `B_x`. Therefore

```
partial_a B=-e_x (H B0)_a.                                (7)
```

The line component of force balance `(B.grad)B=grad P` now gives
`P_x=-B0.H.B0`. Since `P_x!=0`, `H` is nonzero. Being real symmetric
and satisfying (R1), it has rank one. Put `lambda=tr H!=0`.
Equation (R2) and the rank-one identity `H^2=lambda H` give
`lambda'=-lambda^2` and `(H/lambda)'=0`. On a shorter interval if
necessary there is a fixed unit normal vector `w` and a constant `xc`
with

```
H=w w^T/(x-xc).                                           (8)
```

Let `n=e_x cross w` and write the analytic line functions as
`B0=f(x)w+g(x)n`, `p0=p(x,0,0)`. Define a cylindrical extension about
the fixed line `xc e_x+R n` by using signed radial coordinate
`s=x-xc` on `J`. One may assume `s>0` after choosing its radial
orientation; alternatively use the analytic signed square root
`r=sign(s0)*sqrt((x-xc)^2+y^2)` in the `(e_x,w)` plane. In these
coordinates set

```
B_h=f(xc+r)e_phi+g(xc+r)n,
p_h=p0(xc+r),
```

where `e_phi=(-y e_x+(x-xc)w)/r`; at the line it equals `w`.
This gives `B_h=B0`, `p_h=p0` on the line. Its first normal magnetic
jet is (7), its normal pressure Hessian is `p_x H`, and its second
normal magnetic jet is precisely

```
(B_h)_{ab}=H_ab(B0'-H B0).
```

All first normal pressure derivatives vanish and all remaining jets
of these orders agree by parity. Hence `(B_h,p_h)` and `(B,p)` have
the same complete normal two-jet along `J` by (R3).

It remains to verify that the constructed extension is an actual
solution with the given profiles; it is not enough to match jets.
By its cylindrical form `div B_h=0`, `B_h(p_h)=0`, and the algebraic
witness `u_h` is tangential to its cylinders, hence `u_h(F_h)=0`.
The curl equation residual
`curl B_h+u_h+D(p_h)B_h` has cylindrical components depending only on
`r`. It vanishes at every point of the radial interval `J`, because
the original solution obeys it and this equation uses only first
jets of `B,p` and values of the same `C,D`, all of which agree there.
Consequently every radial coefficient vanishes and the residual is
zero in a neighborhood of `J`. This proves the full one-system for
the model with exactly the prescribed profiles.

Finally Theorem U_p of `pressure_uniqueness.md` applies: the fields
share those profiles, agree through normal order two, and their
common line total pressure is nonconstant. They agree near `J`.
The cylindrical model has `G=0`, giving the conclusion. QED.

**Proposition RP.** `(R*_p[L_R])` implies `(R_line,p)`.

Proof. In the hypotheses of `(R_line,p)`, the analytic scalar functions
`p_x`, `F_x`, `P_x` and at least one component of `T|I` are not
identically zero. Choose a nonempty interval `J` where all guards
hold. The actual stage-`L_R` jet at each point satisfies all the direct
line conditions, since `grad G=0` on the entire line. Applying
`(R*_p[L_R])` gives (R1)-(R3) on `J`. Lemma CM gives `G=0` on an open
neighborhood of `J`, and analyticity extends this to connected `N`.
QED.

Thus Theorems P0b and P2 are proved conditional consequences of three
finite algebraic candidate assertions: `(P_p)`, `(B_p[L])`, and the explicit
`(R*_p[L_R])` above. Their *universal validity*, including exceptional
real second jets, remains open. The pressure continuation step is
proved, while finding a sufficient stage and proving the finite
cylindrical matching targets is the outstanding algebraic issue.
In particular the cone (R1) alone does not suffice: it neither fixes
a common cylinder axis along the line nor supplies the normal
magnetic two-jet required by the uniqueness theorem.
