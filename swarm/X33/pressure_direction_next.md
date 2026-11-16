# The remaining n=6 pressure coordinate is a promising direct calculation

**Resolved after this planning note.** The root ran the prepared probe over
Q in 1.308 seconds. The 13-component quotient column is a nonzero constant
vector, with first component 15360. `pressure_fourth_theorem.md` proves the
result and the resulting 24-coordinate/26-equation off-L presentation,
with no extra guard. The discussion below records the route and cautions
that led to that calculation; its alternatives are no longer unresolved.

This note records the local avenue examined after the 25-coordinate
off-L reduction. It is not appropriate to declare the lane exhausted
without testing this remaining column. No job was launched for this note.

## What has to be computed

After the three second-transfer eliminations on L!=0, there are 24 low
coordinates and one higher coordinate: the n=6 pressure tail. The first
14 compatibility equations (through stage nine) are independent of this
tail. The 13 new stage-ten equations are jointly affine in it, so they
have the form `h_i(z)*t+b_i(z)=0`, i=1,...,13, where z denotes the low
coordinates. Computing h does not require computing the large nonlinear
inhomogeneous terms b.

The raw weighted-degree argument permits h to depend on a fifth jet.
X24's explicit pressure pseudofamily gives a substantially cheaper route.
Let f=p^6, a=2f+(1-F)f', and alpha=F*a. For the cleared equations, the
exact off-shell variations are

```
delta A = alpha*u - 3f*A,
delta R = (f'-3f)*R - 2*C*F*f'*E3.
```

The additional background residual terms lie above the relevant orders
on Z5. It is essential to retain this Z5 hypothesis; a Z3 truncation used
as an arbitrary background is not a valid replacement.

Write u=u0+u1+u2+... and alpha=alpha6+alpha7+alpha8+.... At the needed order,

```
D alpha8 = -u1.grad alpha7-u2.grad alpha6,
D = u0.grad.
```

The old degree-eight force residual is
`alpha6*u2+alpha7*u1+alpha8*u0`. Its complete compatibility contains
alpha8 only via D alpha8. The displayed identity removes that dependence.
The remainder uses only u2 and alpha7, hence the third jet. The fixed
level-eight correction has a second coupling depending only on the third
jet, and the level-nine response has only a first coupling into ten.
This is why the coefficient column should be much smaller than the full
stage-ten expansion. `pressure_fourth_audit.md` gives the detailed order
and sign audit.

`pressure_fourth.py` nevertheless keeps all 29 Z5 parameters and uses the
full product-rule cleared linearization. It verifies every linearized row
through stage nine and tests, rather than assumes, cancellation of all
fourth/fifth-chart dependence. It quotients the 28 stage-ten forcing rows
first by the rank-nine T9 image and then by the rank-six M8 image, using a
verified determinant c*L. This leaves 13 determinant-cleared numerators.
An independent full-model finite-difference check at X24's rational Z5
reference is included; there L=166/9 and W=-808/9, and X24's nonzero minor
ensures the resulting pressure column cannot vanish identically there.

If a coefficient is a unit on LW!=0, one can eliminate the remaining tail
globally on that open set, leaving 24 low variables. If the coefficients
have a new common vanishing locus, the nonvanishing coefficient charts and
their common-zero branch must be handled separately. A gcd alone is not
enough to describe that branch: higher-codimension common zeros can remain.
The computation may therefore yield either a smaller core with no new
guard, or a precise extra branch problem. Both outcomes are useful; neither
can be assumed before the coefficient is extracted.

## What the raw profile gauges do and do not guarantee

For each n in {7,8}, on L!=0 the first-transfer junk J_n has constant
pressure kernel span{e_n}. Its raw profile functional
`ell_n=delta c_(n-1)` satisfies `ell_n(e_n)=n*C0!=0`. Therefore
`J_n=ker ell_n + span{e_n}` is a constant direct sum, and restricting the
rank-six second-transfer map to `ker ell_n` is injective everywhere on
L!=0. The affine offset of the gauge can depend on lower coefficients;
its linear part in the leading junk coordinates remains this constant
functional. Thus the c6,c7 gauges do globally trivialize the domain
quotient by the pressure line at these finite levels.

This statement alone does not guarantee that an arbitrary chosen set of
six output rows has a unit determinant. A pointwise full-rank rectangular
matrix can have a particular maximal minor vanish on a proper subset.
Here the additional explicit direct certificates provide a selected
minor c*L and a constant kernel. Projecting its six domain directions
along e_n onto the gauge complement uses an invertible constant change
of basis; the same selected output rows then still have a minor equal to
a nonzero constant times L in that transported basis. This proves that a
globally valid fixed-row choice exists after the gauge. To assert it for
the exporter's actual coordinate choice, one must track that constant
change of basis or check the determinant itself. The executable reducer
does the latter and stops rather than introducing an unreported guard.

On L=0, the gauge removes one of the two constant kernel directions and
leaves the extra one. The direct five-minor certificates similarly justify
constant-pivot elimination on a suitable fixed subspace. They do not
authorize treating a merely sampled five-minor as a constant unit.
