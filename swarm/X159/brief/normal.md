# A normal test on the angular graph

**Pilot claim, exact internal check.** Use [X152 W](../../X152/quadratic.md)
and the signed chart of [X153 S](../../X153/boundary.md). Let $Z$ be
the irreducible closure of the chart image, retaining the three
quadratic coordinates of W. Assume $\dim Z=3$ and $r\ne0$ on its
original open set. No component of the section $r=\ell=0$ with
$x=U=W=0$ can project densely to [graph (A)](../../X153/boundary.md#the-angular-graph).
Here $W$ denotes S's auxiliary coordinate. The test uses the quartic
and its flow, so cubic transport is irrelevant to the test once such
a section has been obtained.

## Exact calculation

Write $C=C_*$, $J=J_*$, $E=E_*$, $U=C+E$, $r=1/p$, $\lambda=a-bt$.
Let $R$ be S's full scaled quartic. Use as a comparison system S's
full field with
$$
 \delta U=(2-x-2a-3\lambda)U,\qquad R_{\rm test}=R+2U.
$$
The actual system from W differs by
$$
\begin{aligned}
 \Delta\delta s &= j\ell J/2,\\
 \Delta\delta U &= xC-nrJ+(2\ell v-nr\ell^2)J,\\
 \Delta R &= -2(xC-nrJ)+(-8v-2jb+7nr\ell-2I_2r)\ell J,
 \qquad v=-jt,\quad j^2=-1.
\end{aligned}
$$
We use $nrE=xJ$, $C^2+J^2=A r^6Y^2$ for constant squared amplitude
$A$, and $r^2=\ell Y(1-t^2)$.

Take the point
$$
 (Y,t,b,a,s)=(4,3/2,-1/2,-1,-7),\qquad r=\ell=x=U=W=0.
$$
The graph is smooth there with local coordinates $Y,t$ since
$b-2t\ne0$. Hold $Y,t$ fixed. For the eight comparison rows
$F_i=\delta^i R_{\rm test}$, $0\le i\le7$, take derivatives at this
point in the ambient chart **after** applying the vector field.
The [script](normal.py) verifies over the rationals with free profiles

* $F_i=0$. The first six rows on $(a,b,s,x,U,W)$ have determinant
  $2413101118387443750$. The first five on $(a,b,s,x,U)$ have
  determinant $260866972800000$.
* $H F_i=0$ for
  $H=\partial_r+h(\partial_b-\partial_s)$ and
  $h=2j(I_2-\mathrm{pp}/(7n))$, with $\mathrm{pp}=2-4b_{20}+2b_{02}-d$.
* The eight multipliers in the [transcript](normal.txt) annihilate
  the five columns $(a,b,s,x,U)$ and give exactly $n^2$ on
  $(H^2/2-\partial_\ell/5)F_i$.

The script uses [S's full field](../../X153/end2.py) with names
`c,m,K,u,v,J` for $r,\ell,W,U,t,j$. Weight $r$ by one and
$\ell,x,W,U$ by two. The field preserves this filtration, checked
on each generator. Cutting above two therefore retains all needed
derivatives. Reproduce from the root with

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X159 swarm/X159/brief/normal.py
~~~

## Why the point suffices

**Nonzero $J$.** At a point over the displayed graph point with
$J\ne0$, use $C^2+J^2=A r^6Y^2$ to solve for $C$ on either sign,
$x=nr(U-C)/J$ and $\ell=r^2/(Y(1-t^2))$. Thus
$xC-nrJ=nr(UC-A r^6Y^2)/J$ is in $(r,U)^2$. All three changes are
in this square, preserved by the actual flow. Hence the comparison
rows give the correct first derivatives on these coordinates.
The first six actual rows in $(a,b,s,U,W,r)$ have invertible
Jacobian. Indeed the $r$ column, modulo the $b,s$ columns, equals
$-nC/J=\pm in$ times the former $x$ column.

For arbitrary nearby $Y,t,J$, the graph with $r=U=W=0$ solves all
these rows by invariance of (A). The implicit function theorem gives
only this solution locally. Thus this point cannot be in $Z$, where
$r\ne0$ is dense. The same argument works on an open subset of the
graph because the substituted determinant is nonzero there for
either sign. Its nonvanishing is algebraic in the graph variables.
This excludes a dominant projection with generically nonzero $J$.

**Zero $J$.** A dominant component with $J=0$ contains the displayed
point with $C=E=J=0$ by algebraic closure. On the section near it,
$xJ=xC=0$, so the comparison rows and the true rows agree there,
including all iterates by invariance of the reduced section.
With $Y,t$ fixed, the first six rows isolate $(a,b,s,x,U,W)$.
The preceding paragraph precludes any remaining $J\ne0$ on that
fiber. Thus $Z$ cut by these two fixed coordinates has an isolated
intersection with $r=0$ at this point, since $Y(1-t^2)=-5$.
The cut has dimension at least one by the principal ideal theorem.
Take a curve branch through the point with $r\ne0$ generically.

Along the branch $\ell=-r^2/5$. Up to errors little-oh of the largest
of $r$ and the six normal displacements, the comparison rows give
the true rows. Indeed every change is in
$(x,r,\ell)(C,J)$, a flow-invariant ideal, and $C,J\to0$.
The first six pivots give
$$
 (a+1,b+1/2,s+7,x,U,W)=r(0,h,-h,0,0,0)+o(r).
$$
Now $C=U-xJ/(nr)$ and $C^2+J^2=A r^6Y^2$ give $C,J=o(r)$.
Also $W=\Pi x^3Y^2(1-t^2)/(nr)=o(r^2)$. Thus all row errors
from the same ideal are $o(r^2)$. Taylor expand the comparison
rows through second order. The unknown corrections beyond the
linear displacement enter only through the five columns
$(a,b,s,x,U)$ up to $o(r^2)$, even for fractional powers. The
multipliers above give $0=n^2 r^2+o(r^2)$, impossible.

This test leaves projections to proper curves and does not establish
that every orbit closure reaches the section.
