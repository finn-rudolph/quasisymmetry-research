# Exact Laurent reduction of the generic all-eta mode-2 system

**Evidence: proved algebraic equivalence, independently checked over Q.**
This reduces input degree. It does not establish that either ideal is the
unit ideal, and does not make an existence or nonexistence claim for fields.

Let `f_0,...,f_5` be the six nonsaturation polynomials of
`swarm/X30/runs/generic_h.ms`, and let its saturation equation be

\[
s\,g-1=0,\quad
g=xyD_1D_2D_3Z,
\]
\[
D_1=2y-1-w,\quad D_2=2y-2-w,\quad D_3=y-1-w,
\quad Z=x(y-1)(3y-2w)-y.
\]
All statements below use those exact saved coefficients, not just their
formal degrees. The nonsaturation equations are in `(h,p,w,x,y)`.

## Proposition

The original saturated system and `swarm/X35/toric_generic_Q.ms` define
isomorphic affine schemes over Q. In particular, their ideals are the unit
ideal simultaneously, and their complex zero sets are empty simultaneously.
The change is bijective on real points as well; it preserves `x>0,y>0` as
`X>0,Y>0`.

The new coordinates, with saturation variable `t`, are

\[
X=x^{-1},\quad Y=y,\quad W=w,\quad
H=h/x,\quad P=py^2/x^2,\quad t=sx^3.
\]

Write

\[
\widehat Z=(Y-1)(3Y-2W)-XY,
\quad G=XY(2Y-1-W)(2Y-2-W)(Y-1-W)\widehat Z.
\]

The new nonsaturation equations are

\[
\widehat f_i=X^{k_i}
 f_i\left(H/X,\,P/(X^2Y^2),\,W,\,1/X,\,Y\right)=0,
\quad (k_0,\ldots,k_5)=(6,6,6,8,8,9),
\]

and the new saturation equation is `tG-1=0`. Each displayed
`hat f_i` is an ordinary polynomial with integer coefficients. Its total
degree is respectively `12,11,11,15,17,18`, versus
`17,16,16,21,23,24` for the original equations. The corresponding term
counts are unchanged: `509,465,531,1476,1957,2993`.
The leading coefficient of the pressure cubic is now

\[
\operatorname{lc}_P(\widehat f_0)
 =48(Y-1-3W)(Y-1-W)^2.
\]

### Proof

The saturation equation makes every factor of `g` a unit in the original
quotient algebra, hence in particular `x,y` are units. Thus the displayed
new coordinates are well defined. The nonsaturation substitution is a
bijective map of Laurent polynomial rings because its inverse is

\[
x=X^{-1},\quad y=Y,\quad w=W,\quad
h=H/X,\quad p=P/(X^2Y^2),\quad s=tX^3.
\]

In the new coordinates `Z=hat Z/X`, so `g=G/X^3`. Therefore

\[
s g-1=(tX^3)(G/X^3)-1=tG-1.
\]

Conversely, `tG-1=0` makes `X,Y` units. The inverse expressions are
therefore defined in the new quotient algebra. The two ring maps compose
to the identity on every generator, including `s` and `t`. The six
nonsaturation equations transform by the units `X^{k_i}`, so they define
corresponding ideals in these rings. This proves the scheme isomorphism.

For completeness, every old monomial
`h^a p^b w^c x^d y^e` in row `i` maps, after multiplication by `X^{k_i}`,
to

\[
H^aP^bW^cX^{k_i-a-2b-d}Y^{e-2b}.
\]

Exact examination of all source monomials shows that both final exponents
are nonnegative. The exponent map is injective and preserves coefficients,
so it gives the complete new polynomial without cancellation or a removed
factor. Its inverse takes the new polynomial, substitutes the inverse map,
and multiplies by `x^{k_i}` to recover `f_i` exactly. These identities,
the complete saturation identity, the stated degrees and the pressure
leading coefficient are independently verified by `toric_audit.py`.
The map sends `x>0,y>0` exactly to `X>0,Y>0`. QED.

## Reproduction and evidence boundary

`toric_export.py` generates the model from X30's gzipped coefficient source.
It records source SHA256 and row powers in `toric_generic.json.gz`.
`toric_audit.py` independently reads the original and new `.ms` files,
imports no producer code, and proves the inverse identities by exact sparse
coefficient comparison. It also checks every coefficient of the two
modular inputs against arbitrary-precision reduction of the Q input;
this avoids the known msolve large-integer parser defect.

```
PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=10 swarm/sw run X35 \
  swarm/X35/toric_audit.py
```

The completed audit writes `toric_audit.json` with `verified=true`.
`toric_support.py` found this substitution by a small numerical linear
program on integer exponent supports, followed by integer evaluation.
That discovery step is not used in the proof; no global degree-optimality
claim is made. The exact coefficient identities alone certify the model.
