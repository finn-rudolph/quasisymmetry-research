# The cubic pair over an earlier quadratic on the signed section

**Proposition W+ (CLAIM, internal exact checks).** On the regular
chart of X152 W, a dimension-three image closure cannot contain
$P_*$, even with both cubic harmonics allowed. In any dimension
the reduced section at $P_*$ has zero projected quadratic and
cubic residuals. The nonconstant projections with $J$ generically
nonzero, and also the large-tilt curve H1, are excluded individually.
The result concerns a specific chart at a specified point.

This is additional work in response to the
[request for transfer targets](INBOX.md) and the
[follow-up proposed for X152 W](../X152/REVIEW.md#open-questions-and-next-steps).
It is separate from the proof of [Theorem T](theorem.md).
Use [X152 W](../X152/quadratic.md), including its notation and the
precise **regular chart** there. Assume the first harmonic of degree
one absent, the degree-two pair nonzero, and **both** cubic harmonics
allowed with unrestricted phases. The first five levels suffice.
Throughout this note a section means the reduced locus $r=\ell=0$
in this chart. Existence of the chart at the required place is a
separate hypothesis.

This complements the concurrent work of [X159](../X159/NOTES.md).
For the main angular surface I give another implementation of the
second-order obstruction of [the X159 pilot](../X159/brief/normal.md).
For proper projections I use a determinant on the angular graph and
a separate argument at the isotropic curves. The latter uses X159's
idea of dropping the unprojected oscillator. Only the scaled quartic
is needed for its series calculations. The proof uses the accepted
X151, X152 and X153 work. It does not require X159's conclusions.

## Coupling the harmonics

Put $r=1/p$, $Y=k^2/G$, $\ell=1/k^2$, $\lambda=a-bt$ in the
signed variables at [the section in X153 S](../X153/boundary.md).
Write $C,J,E,U=C+E$ here for W's $C_*,J_*,E_*,U$. In particular,
for the degree-two cosine and sine pair $c_2,d_2$ we have
$$
 C=Yr^3 c_2,\qquad J=Yr^3 d_2,\qquad
 nrE=xJ,\qquad C^2+J^2=A_2 Y^2r^6 .
$$
Here $A_2>0$ is the constant squared amplitude, $x=X/p$ and
$X=-n\sigma$. We keep $j^2=-1$ for the chart sign, with $t=jT/p$.
Let $u=e^{ins}$. The normalized $N$ after all changes except the
cubic pair equals
$$
 S=\ell Y r^5 f(u),\qquad
 f(u)=\sum_{d=\pm1,\pm3} h_d u^d.
$$
Indeed the new cubic term first enters this row additively by
[the disk calculation](theorem.md#1-the-change-to-level-five).
The previous subtractions are made from the **forced** lower rows.
The left side $S$ is regular on W's chart near $P_*$ by W's signed
weight check. On the section the field in the original seven
variables is independent of the oscillators, and W gives
$$
 \delta U=(2-x-2a-3\lambda)U,\qquad
 \mathcal R+2U=0,\qquad
 S=\mathcal N+4(\lambda-2)U/15 .
 \tag{1}
$$
The last quantity need not initially vanish. The section satisfies
two further identities,
$$
 (\delta+2a+5\lambda)S=0,\qquad Y S^2=0 .                 \tag{2}
$$
The first follows by differentiating before restriction, using the
bound $|Df|\le C_0(1+|f|)$ of [Theorem A](algebraicity.md).
For the second use the actual common oscillator. With $L=Yr^3$,
both $L u^{\pm2}$ are constant linear combinations of $C,J$, since
neither extreme of the quadratic is zero. As $f^2$ is even Laurent
of degree at most six, $L^3 f^2$ is a cubic polynomial $P(C,J,L)$.
The exact identity
$$ Y S^2=\ell^2 r\,P(C,J,Yr^3) $$
on the full chart proves (2). It also gives
$r S^2=\ell^3(1-t^2)P$ before restriction using
$r^2=\ell Y(1-t^2)$. The common-clock identity saves every new mixed matrix
calculation over $Y\ne0$ in the simultaneous problem.

## The reduced section germ

**Claim.** If the chart image closure contains the point
$$
 P_*:\quad (x,t,a,b,s_*,Y,W)=(0,1,0,2,-4,0,0),\qquad
 r=\ell=C=J=E=0,
$$
then $U=S=0$ on the reduced section germ through it. There is no
dimension assumption in this assertion.

For each irreducible component with $Y$ generically nonzero, $S=0$
there by (2). Thus both equations of
[X152 W](../X152/quadratic.md#at-the-equilibrium) hold. The proof
there forces $U=0$. The formal linearization used there applies in
our case too. Indeed the seven original variables have the same field
and $C,J,U$ obey homogeneous scalar equations with initial rate 8
on the section. The added cubic row is a regular function of these
coordinates. In every component with $Y=0$ it remains to test
series with $\delta z=2z$, $\mathsf Y=[z]Y=0$. The equation for
$Y$ then forces every higher coefficient to vanish.

Here are the extra rational checks for this sector. Use W's slots,
solving at two for the second slot of $b$, at four for
$U_4=-\mathcal R_4/2$ and at six for $[z^6]W$ by
$\mathcal R_6+2U_6=0$. The full test through order eleven is
$$
 \mathcal R_i+2U_i=0,\qquad
 (2i-10)S_i+\sum_{h=1}^i(2a_h+5\lambda_h)S_{i-h}=0 .
$$
In particular no condition on $S_5$ is presumed. At
$\mathsf Y=0$, the remaining variables have weights
$1,1,2,2$ for $\mathsf X,B,V,A$, respectively.
The [calculation](both.py) gives the [bases](both.txt)
listed here up to nonzero scalar multiples.

| normalization | basis | powers in the ideal |
|---|---|---|
| $\mathsf X=1$ | $16A+1,B,V$ | $U_4,S_5$ |
| $\mathsf X=0,B=1$ | $A,16V-1$ | $U_4,S_5$ |
| $\mathsf X=B=0,V=1$ | $A-1$ | $U_4,S_5$ |
| $\mathsf X=B=V=0$ | $A^3$ | $U_4^2,S_5$ |

Thus $U_4=S_5=0$ on all such series. Equations (1),(2) give
$U=S=0$ identically on each. W's homogeneous ideal argument now
proves the claim on the reduced germ, since the free-slot cone
before imposing the residuals is unchanged. This uses the chart
**without** a separate coordinate for the clock. No dimension is
lost since the nonzero quadratic recovers $u^2$ on the open set.

## Geometry of the reduced section

The seven original coordinates now satisfy both original section
equations of [X153 S](../X153/boundary.md#surviving-slots). Their
possible projections are H1, the angular graph (A) or its subcurves,
the three isotropic curves (I), the extra $W$ curve, or the point
itself. The description follows on the whole germ by the homogeneous
argument above. Indeed the slot classification and uniqueness put
each scaling series on this finite union of algebraic loci. Its
equations then vanish in the reduced completion and hence in the
local ring. An irreducible component is contained in one of the loci.

The section through $P_*$ has pure dimension two if the chart
closure has dimension three, since $r^2=\ell Y(1-t^2)$ and
$\ell=0$ cuts properly. If $J=0$ identically on a component then
$C=E=0$ as well. A dimension-two component therefore projects onto
the entire irreducible angular graph. The quadratic defining this
graph is irreducible because its right hand side for $(b-2t)^2$
has two simple roots in $t$ over $\overline{\mathbb C(Y)}$.

If $J\ne0$ generically, $C/J=\pm i$ is constant, $E=-C$ and
$x=W=0$. For $W$ this follows from the formula below. Hence the
projection omits H1 and the extra $W$ curve, apart from their
intersection points with the other loci. A dimension-two
component cannot project to a point because just one further
coordinate $J$ is free. It remains to exclude the cases of a
nonconstant angular projection or a curve (I) with $J\ne0$ and
the full angular projection with $J=0$. [H1](tilt.md) is also
excluded without dimension assumptions.

## A normal calculation when the unprojected oscillator survives

The following setup concerns section components with $J$ a unit
at the generic point, $U=0$ and $x=0$ there. On such a component
$X=nE/J=-nC/J=\pm i n$. In the local ring of the full chart
$x=rX$ with $X$ a unit. Also
$$
 xC-nrJ=nr(UC-A_2Y^2r^6)/J,\qquad
 W=\Pi X^3 r^2Y^2(1-t^2)/n .
$$
In particular $r$ is in the ideal generated by $x$, and
$W=O(x^2)$. Here $W$ is the auxiliary coordinate of S, distinct
from the theorem label. Write $Z=j\ell J$, so $\ell$ lies in
the ideal generated by $Z$.

Use the particular vector field of S, adding the test equation
$\delta U=(2-x-2a-3\lambda)U$ and the test row $R+2U$,
where $R$ is S's full scaled quartic. By the formulas of X152 W,
the changes from this test to the actual field and row have the
following linear parts modulo $(x,U,Z)^2$,
$$
 \Delta\delta s_*=Z/2,\quad
 \Delta\delta U=-2t Z,\quad \Delta(R+2U)=(8t-2b)Z,\quad
 \delta Z=(-2a-3\lambda)Z.
 \tag{3}
$$
The notation $s_*$ here means the signed angular-rate jet called
$s$ in S. Indeed with $v=T/p=-jt$, the exact residual change is
$-2(xC-nrJ)+(-8v-2jb+7nr\ell-2I_2r)\ell J$.
The exact field correction on $U$ is
$xC-nrJ+(2\ell v-nr\ell^2)J$.
The pure seven-component field is otherwise unchanged, evaluating
it at $W=O(x^2)$. Thus (3) uses no cubic or quartic row, only
the degree-two perturbation of the polar field and $Q_3$.

On the angular graph of S put
$$
 \begin{aligned}
 P&=(b-2t)^2-(3Y^2+16Y+32)t^2/16+(Y+4)^2/8,\\
 s_0&=(Y/4-2)b-t(Y^2/16+Y),\\
 H&=-j\{(2b-4t)I_2-Y[(b+t/2)I_2-\mathrm{pp}\, b/(2n)]
           -tY^2(I_2-\mathrm{pp}/(2n))/4\}.
 \end{aligned}
$$
Use the six normal functions
$$
 M=(x,a+Y/4,s_*-s_0,P+Hr,U,Z)^t .
$$
This uses the first-order correction of [X151 N](../X151/angular_lift.md)
in the signed variables. The uncorrected graph has $x=W=0$,
$a=-Y/4$, $s_*=s_0$, $P=0$. Its tangent derivation is
$$
 \partial Y=2(1+Y/4)Y,\quad \partial t=b(t^2-1),\quad
 \partial b=s_0+(Y/4+bt)b .
$$
If $Y(1-t^2)$ is generically nonzero then $Z=O(x^2)$, and we
can simply omit its row and column. The corrected equation is
important because $r$ is of the same order as $x$.

Here and below linear normal identities mean identities modulo
the square of the ideal $\mathfrak a$ generated by the displayed
normal functions. After checking
$\delta M=BM$ and $R_{\rm actual}=L M$ in this sense, form
$L_0=L$ and $L_{i+1}=\partial L_i+L_i B$.
Indeed $\mathfrak a$ is invariant and every actual residual
derivative vanishes. The coefficients reduce to the projected
field on the section. If the first $\dim M$ rows have nonzero
determinant at a point of the component, then
$\mathfrak a=\mathfrak a^2$ in its local ring. Nakayama forces
$\mathfrak a=0$, impossible since $r$ is generically nonzero on
the original irreducible closure. This argument works with any
additional coordinates and makes no transverse smoothness assumption.

### The determinant and the exceptional conic

Use the polynomial ring $\mathbb Q[b,t,Y]/P$. The [calculation](vertical.py)
first works with symbolic profiles in the full field and row of
[X153](../X153/end2.py). To check the coefficient extraction on
$x=U=W=0$, put $a=-Y/4$, $s_*=s_0$ and expand in $r,\ell$.
The constant part of each required expression is $P C_0$ for a
polynomial $C_0$ by monic division in $b$. In the coefficient of
$r$ subtract $H C_0$, checking that it too is a multiple $P C_1$.
The pure $\ell$ coefficient vanishes modulo $P$. The other
linear coefficients come from ordinary partial derivatives
with $a+Y/4,s_*-s_0$ independent. The signed corrections (3)
now give exactly the [profile-free matrix and row](vertical.txt).

Let $D_5,D_6$ be the two leading square minors of sizes 5 and 6
of the iterated rows. Put $\nu(f)=f(b)f(4t-b)$ modulo $P$.
The norm $\nu(D_5)$ is nonzero of bidegree $(30,34)$ in $t,Y$.
If $Y(1-t^2)$ is generically nonzero on the projection, $D_5$
has to vanish identically by the preceding normal argument. Thus
the projection is a curve. On it the squarefree part
$f=\mathrm{rad}(\nu(D_5))$ vanishes, and so does $\partial f$
by invariance. It follows that $\nu(\partial f)=0$ there. A
nonconstant projection in $b,t,Y$ remains nonconstant in $t,Y$
by the monic equation for $b$. The [exact gcd](vertical.txt) in
$\mathbb Q[t,Y]$ is
$$
               \gcd(f,\nu(\partial f))=Y(Y+4)(t^2-1)
$$
up to a unit. The curve cannot have $Y=-4$ identically because
it contains the projection of $P_*$. This proves the exclusion
away from $Y(1-t^2)=0$.

Suppose $Y=0$ identically on the projection and $t$ varies.
The projection is dense in the irreducible conic
$(b-2t)^2=2(t^2-1)$. The following facts in the [same calculation](vertical.txt)
are valid on a nonempty open subset of the conic. Both $D_5,D_6$
are divisible by $Y^2$ in the graph ring, with $D_6/Y^2$ a unit
at the generic point of the conic. The first five rows have a
unit minor on the last five columns. At $(t,b)=(3,10)$ their
values for $D_5/Y^2,D_6/Y^2$ and that minor respectively are
$$
 -98956046499840,\quad 10204436179681164656640,\quad
 -590437744115712000 .
$$

In the local ring of the full closure take $\mathfrak a=(M)$
with all six entries. The last minor and Nakayama give
$\mathfrak a=(x)$. From the six rows by adjugation
$D_6 x\in(x^2)$, therefore $Y^2 x\in(x^2)$. These products are
well defined modulo $(x^2)$ even though the minors were calculated
modulo $P$, since $P\in(x)$. By Cramer's rule in the first five
rows now $Z\in(D_5x,x^2)=(x^2)$. It follows that $\ell\in(r^2)$.
The identity $r^2=\ell Y(1-t^2)$ contradicts that $r\ne0$ in
the local domain and $Y$ vanishes at the point.

The only remaining nonconstant projections with $J\ne0$ are the
three curves (I) with $t=1$. They are excluded in the
[projection argument](projection.md) using the quartic recurrence at
$Y=-4$ and the fast-point comparison. This completes the case of
generically nonzero $J$.

## The whole graph with zero oscillator coordinate

Take the graph point $Q$ with
$$
 (Y,t,b)=(4,3/2,-1/2),\qquad (a,s_*)=(-1,-7),
 \qquad x=W=U=C=J=E=r=\ell=0 .
$$
It lies in the putative component by algebraic closure.
Work where $Y(1-t^2)$ is a unit, so $\ell=r^2/[Y(1-t^2)]$.
Use the test field and row above **without** the increments
in (3), retaining the full $W$ equation. Consider the column of
functions
$$
     M'=(x,a+Y/4,s_*-s_0,P+Hr,U,W,r^2)^t .
$$
Compute coefficients of the first eight iterates of $R+2U$
in this column, restricted to the graph. These are identities
modulo $\mathfrak b(\mathfrak b,r)$ where $\mathfrak b=(M')$.
Indeed in the division above the pure quadratic coefficient for
each expression is its $r^2$ coefficient minus $H C_1$ modulo $P$.
The $\ell$ coefficient contributes zero modulo $P$. All remaining
terms belong to $\mathfrak b(\mathfrak b,r)$, using
$P=(P+Hr)-Hr$ and $\ell\in(r^2)$. This also shows the invariance
of $\mathfrak b$ under the test field, and of the error ideal
since $\delta r=-\lambda r$. Iteration is therefore the same
tangential recurrence as above.

[second.py](second.py) gives the [eight rows at $Q$](second.txt).
The first six rows on the first six columns have determinant
$-344728731198206250$. A rational combination of the eight rows
kills the first five columns and gives exactly $n^2$ in the last
column, with all profiles still symbolic. This independently
recomputes the two pivots needed in the [pilot proof](../X159/brief/normal.md)
in different normal coordinates.

Here is the local application. On the section, $xC=xJ=0$ so
actual and test iterates agree. With $Y,t$ fixed at $Q$, the
first six rows isolate the six coordinates in the first six
columns by the implicit function theorem since $P_b\ne0$.
No residual fiber with $J\ne0$ can remain. Indeed at any such
point with those six coordinates fixed to their graph values,
$D_5=-37266710400000$ by [vertical.txt](vertical.txt), so the
unit-$J$ argument would force $r=0$ identically in the local
domain. Thus $Q$ is an isolated section point of this cut.
The cut of a three-dimensional closure has dimension at least
one by the principal ideal theorem. Take a local algebraic curve
branch in it, with $r\ne0$ generically.

On this branch the difference between each actual iterate and
its test expression belongs to $(x,r,\ell)(C,J)$ by the exact
formulas preceding (3). This ideal is invariant under the actual
field, so the statement holds by induction. Since $C,J\to0$,
the errors are little-oh of the largest of $|r|$ and the first
six normal sizes. The first six pivots thus give $o(r)$ for each
of those six functions. In particular $x,U=o(r)$. The relations
$$
 C=U-xJ/(nr),\qquad C^2+J^2=A_2 r^6 Y^2
$$
then imply $C,J=o(r)$. For example, if $|J|$ is at least
comparable to $|r|$, the first relation forces $C/J\to0$ and
the second forces $(C/J)^2\to-1$.
Also $W=\Pi x^3Y^2(1-t^2)/(nr)=o(r^2)$. All the actual field
errors and the products in $\mathfrak b(\mathfrak b,r)$ are
now $o(r^2)$. The varying coefficients of the normal identities
may be evaluated at $Q$ up to the same error, since $Y,t$ are
fixed, $P_b\ne0$ and $b-b(Q)=O(r)$. Apply the rational combination
above to obtain $0=n^2r^2+o(r^2)$, impossible. This proves W+.

## Scope and reproduction

This applies, for example, to the dimension-three divergent-norm
case discussed at the end of [X152 W](../X152/quadratic.md) when
its indicated leading form and strict bound on the quadratic give
$P_*$. It neither assumes nor proves that all earlier activations
reach that chart point. The argument needs no regularity of the
completion across a coordinate removed in the projection. For the
two-dimensional image the section may have dimension one, where
the constant projection with varying $J$ and proper curves with
$J=0$ require separate consideration.

Run sequentially from the repository root.

~~~sh
export PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1
swarm/sw run X158 swarm/X158/both.py
swarm/sw run X158 swarm/X158/vertical.py
swarm/sw run X158 swarm/X158/second.py
swarm/sw run X158 swarm/X158/positive_r.py
swarm/sw run X158 swarm/X158/tilt.py
~~~

The [short transcript](both_core.txt) suffices for the proof.
The [long one](both.txt) includes the optional extra sector
$\mathsf X=0,\mathsf Y=1$ without the common-clock identity.
There $U_4^2,S_5^2$ belong to the ideal as well. Use
`SW_TIMEOUT=1800 swarm/sw run X158 swarm/X158/both.py --extra`
after the same exports for that check.
