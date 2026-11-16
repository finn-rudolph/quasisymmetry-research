# The broader pressure R alternative: isodynamic defect and the open propagation step

Evidence: Sections 1-3 contain complete hand proofs. The finite
`R_iso[L,m]` and analytic `PC_iso[m]` in Section 4 are separately
stated candidate assertions. They are not asserted universally.
The fixed-slice modular cubic result in Section 5 is computational
CLAIM evidence; its bounded exact-Q lift timed out without a
certificate. Finite jets are not fields.

The cylindrical finite target in `pressure_global.md` is now disproved
through stage fourteen by an exact real jet: low data
`(c,alpha,delta,d,c1,r,q)=(1,2,1,1,2,1,3)`, normalized strain `t=3`,
`alpha^2+(delta+1)q=10`, and `F_x=P_x=2`. All 2835 original M19 rows
and twenty-four direct `dG` line coefficients pass exactly over Q.
The same jet has `G=0` through reliable bulk degree twelve and
`F=f(p)` through degree thirteen. Complete evidence:
`model_audit.md`, Section 7; `runs/RQ_L14_counterexample.json`.
This supports keeping the field-level alternative `G=0` and does not
justify restricting all pressure survivors to cylinders.

## 1. Exact differential identity

In the full one-system with `C!=0`, put `F=B.B`, `G=B(F)`. Then

```
grad p cross grad F = G u.                              (I)
```

Proof. The cross product is perpendicular to `grad p` and `grad F`.
Where these gradients are independent, `u` is perpendicular to both
because `u(p)=u(F)=0`, so the left side is a multiple of `u`.
Taking its scalar product with `B`, the QS identity

```
0=F*u(F)=C*G+(grad p cross B).grad F
```

gives `(grad p cross grad F).B=C*G`, and `u.B=C!=0` gives the
multiple `G`. Where the gradients are dependent, the left side is
zero; the same displayed identity gives `G=0`. Thus (I) holds
pointwise without a rank-two assumption. QED.

Equivalently, (I) follows directly by the vector triple-product
identity applied to `B cross u=grad p`, using `u(F)=0`:
`(B cross u) cross grad F=u*B(F)-B*u(F)=G*u`.

## 2. The local isodynamic defect

Let an analytic solution be stellarator symmetric about the line
`ell={(x,0,0)}`. On an interval `J` assume `p0'(x)!=0`, where
`p0(x)=p(x,0,0)`, and write `F0(x)=F(x,0,0)`. Define the unique
analytic function `f` on `p0(J)` by

```
f(p0(x))=F0(x),
E=F-f(p).
```

Thus `E=0` on the line. For every integer `m>=1`,

```
G=O(rho^m) along J  <=>  E=O(rho^(m+1)) along J,          (D)
rho=sqrt(y^2+z^2).
```

Proof. Identity (I) gives `grad p cross grad E=G u`.
Since `u.B=C!=0`, `u` does not vanish. If `E=O(rho^(m+1))`, its
gradient is `O(rho^m)`, so `G=O(rho^m)`.

Conversely take analytic pressure-adapted coordinates
`X=p0^(-1)(p(x,y,z)),Y=y,Z=z`. Their Jacobian is invertible near
`J`. Since `p` is even in `(y,z)`, `X=x+O(rho^2)`, so normal
vanishing orders are preserved. At fixed `X`, the two transverse
coordinate vector fields are tangent to `p=const`. The identity
`grad p cross grad E=O(rho^m)` and `grad p!=0` imply that each such
vector field differentiates `E` to `O(rho^m)`: one may write the
tangential gradient as
`-grad p cross (grad p cross grad E)/|grad p|^2`.
Integrating along the straight `(Y,Z)` segment at fixed `X`, from
`(0,0)` where `E=0`, gives `E=O(rho^(m+1))`. QED.

Consequently the desired conclusion `G=0` is exactly `F=f(p)`
locally. Its field-level interpretation is isodynamic pressure
surfaces; no cylindrical classification is needed.

## 3. Only one possible leading normal coefficient

On a line point rotate the fixed normal plane so `B0=b e_z`, `b>0`,
and write `s=p_x`, `c=C(p0)`. Then

```
u0=(0,-s/b,c/b).
```

Assume `G=O(rho^m)`. Because `[u,B]=0` and `u(F)=0`, one has
`u(G)=0`. Its normal degree `m-1` equation is

```
(-s partial_y+c partial_z) G_m=0.
```

Hence the real homogeneous polynomial of degree m is

```
G_m=A(x)*(z+(c/s)*y)^m.                                 (L)
```

Here `s!=0`, and the formula at each line point is independent of
how its normal frame is chosen. The homogeneous part of E is then

```
E_(m+1)=A(x)/(b*(m+1))*(z+(c/s)*y)^(m+1).              (E)
```

Proof. The kernel of the nonzero constant directional derivative
on homogeneous polynomials consists of powers of a linear coordinate
annihilated by that derivative, proving (L). Identity (I) at normal
degree m gives
`E_z=G_m/b`, `E_y=c*G_m/(b*s)`; integration and homogeneity give (E).
QED.

Stellarator parity makes G odd and E even in the normal variables.
On an actual line segment with `dG=0`, the constant and linear normal
parts of G vanish, so `G=O(rho^3)` automatically. Its first possible
part is `G_3=A(z+(c/s)y)^3`. At the X32 normalization `s=b=1`,
`G_3=A(c*y+z)^3`, and A is exactly the coefficient of `z^3`.
If that coefficient is forced to vanish at every line point, the
actual field satisfies `G=O(rho^5)` and `E=O(rho^6)` along the line.

Neither (L) nor analyticity makes A vanish. The example
`A(x)*(z+(c/s)y)^m` satisfies the displayed leading transport equation
for any coefficient A. It is not claimed to be a full MHS solution;
it identifies the scalar coefficient that a further compatibility
condition must remove.

## 4. Precise replacement for the cylindrical finite target

For a chosen integer `m>=5` (odd values are natural), a universal
finite target can be stated without any assumed model family:

**`R_iso[L,m]` (candidate).** Every real invariant stage-L X32 jet
with `C0!=0`, nonzero normalized strain at the point, `p_x F_x P_x!=0`,
and the direct line constraints

```
[x^j]partial_y G(x,0,0)=[x^j]partial_z G(x,0,0)=0,
0<=j<=L-4,
```

has `D_perp^alpha G(0)=0` for every `|alpha|<m`.
For a compatible-final model it suffices to choose `m<=L-2`, so
all these targets are visible before the last extension. Under
parity, tangency and the line constraints the first nontrivial
choice `m=5` asks only for the cubic normal coefficient A to vanish
(the other cubic coefficients are linked to it as in Section 3).
The precise finite truncation identities should be audited in the
chosen implementation, rather than assumed from an infinite field.

Its missing analytic counterpart is:

**`PC_iso[m]` (open).** An actual real-analytic one-system solution
under the above line guards, with `G=O(rho^m)` on a line interval,
has `G=0` on a neighborhood of that interval.

If both assertions hold (for fixed finite L,m, over every required
real second jet), then apply `R_iso` at each point of an actual line
interval on which the guards hold. It supplies `G=O(rho^m)` there.
Apply `PC_iso[m]`, and then analytic continuation. This proves the
field-level `(R_line,p)` needed by Theorem P2 in
`pressure_global.md`. The conditional global proof needs no change.

No proof of `PC_iso[5]`, or of such a universal finite m, is supplied
here. In particular it does not follow from the cubic finite target:
vanishing of one normal coefficient, even everywhere on a line, is
not vanishing to all normal orders.

## 5. Current evidence for the cubic finite target

At the fixed off-cylinder second jet `(1,2,1,1,2,1,3)`, the retained
stage-ten line model has seventeen equations in fourteen active
coordinates. The cubic scalar is

```
A=[z^3]G=-32*k3v1/15+120.
```

The root lane reports that saturation by A is a unit ideal over both
`F_32003` and `F_65521` (approximately 0.04 seconds each), with all
higher jet coefficients free subject to the complete stage-ten
compatibility conditions and the direct dG-line conditions through
`x^6`. This is exact modular CLAIM evidence on one second-jet slice.
It is neither a universal real finite assertion nor an analytic
propagation proof. The bounded sixty-second exact-Q Singular lift
timed out without producing a basis or certificate, as recorded in
`model_audit.md`; no characteristic-zero conclusion follows from
the modular calculation or that timeout.

## 6. Why the existing uniqueness theorem does not close this gap

Theorem U_p in `pressure_uniqueness.md` compares **two actual analytic
solutions** of the same one-system profiles, provided their magnetic
and pressure normal two-jets agree on an interval. A general exact
isodynamic model realizing prescribed line data has not been
constructed here. Setting `F=f(p)` in a finite jet does not construct
such a model, and the uniqueness theorem does not prove existence.

For orientation, if an exact isodynamic model exists and
`F=f(p)>0`, its unit field `t=B/sqrt(f(p))` satisfies

```
div t=0,
curl t=-(C/f+D)t-((1+f'/2)/f) grad p cross t.
```

Writing `phi'(p)=(1+f'/2)/f`, the rescaled field `w=exp(phi)t` obeys

```
curl w=-(C/f+D)w,   div w=0,   |w|=exp(phi(p)),   w(p)=0.
```

These identities follow by direct differentiation and exhibit the
additional norm-and-pressure constraints of the isodynamic reduction.
They are not a Cauchy--Kowalevskaya existence theorem for arbitrary
line data. The freedom of the exact cylindrical subclass is too
small to supply such models for the off-cone jet above.

A complete alternative route would therefore prove an isodynamic
realization theorem for the line data forced by `R_iso`, with the
same C,D profiles and matching normal two-jets. U_p would then
establish the desired conclusion. That realization theorem and the
direct `PC_iso` propagation theorem are both open here.
