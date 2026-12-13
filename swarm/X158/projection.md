# Proper isotropic projections at the shifted tilt

This finishes the proof of [Proposition W+](quadratic.md) for
$J\ne0$ generically and projection to one of the three curves
(I) of [X153 S](../X153/boundary.md#surviving-slots). The
argument uses the chart idea of [X159](../X159/chart.md) and
the positive-weight construction there. We need just the three
secondary points, and **only the quartic row** for the projected
series calculations there. The computation below is separate
from [X159's checks of two rows](../X159/section.md).

## Dropping the extra direction

On the component the sign $I=C/J$ is constant, $I^2=-1$, and
$X=nE/J=-In$. Write the original second harmonic as
$$
 d_2=d_++d_-,\qquad c_2=I(d_+-d_-),\qquad
 d_\epsilon=D_\epsilon\xi^{2\epsilon},\qquad D\log\xi=In,
$$
for constants $D_\epsilon$, with $4D_+D_-=A_2\ne0$.
Put $J_\epsilon=r^3Yd_\epsilon$. Thus $J_\pm=(J\pm C/I)/2$.
Near a generic point of the component
$$
 X=nE/J,\qquad h=\xi^{-2}=D_+ r^3Y/J_+
$$
are regular and restrict to $-In,0$. Form a new image closure
on the original open set retaining the signed coordinates of S
and $X,h$, but replacing the individual $J_\epsilon$ by
$$
        U_\epsilon=(X/n+\epsilon I)J_\epsilon,\qquad
        Z_\epsilon=j\ell J_\epsilon .
$$
These four functions all vanish on the indicated component.
The new closure therefore contains its whole projected isotropic
curve with these four zeros and fixed $X,h$, even at points where
the original ratios used in the map might become singular.

Here are the field and row changes in this chart. One has
$x=rX$ and $W=\Pi X^3r^2Y^2(1-t^2)/n$. From Riccati and transport,
$$
\begin{aligned}
 \delta X&=r(X^2+n^2(1-\ell^2))-2jn\ell t,\quad
 \delta h=-2Inrh ,\\
 \delta U_\epsilon&=(2-x-2a-3\lambda+\epsilon Inr)U_\epsilon
                   +(-2t+jnr\ell)Z_\epsilon ,\\
 \delta Z_\epsilon&=(-2a-3\lambda+2\epsilon Inr)Z_\epsilon .
\end{aligned}
$$
For the middle equation factor $X^2+n^2$ in $\delta X$. By W the
only field change in S is $\delta s_*$ increased by
$(Z_++Z_-)/2$. The increment to the scaled quartic $R$ is
$$
 \sum_{\epsilon}
 2(1-\epsilon Inr)U_\epsilon+
 (8t-2b-j(7n\ell-2I_2)r)Z_\epsilon
$$
where the sum includes both terms. This follows using
$nrJ-xC=-\sum_\epsilon \epsilon Inr U_\epsilon$.
Thus all these equations are regular.

At $Y=-4$ the three projected curves reach
$$
 B_\gamma:\quad t=1,\quad a=1,\quad b=\gamma,\quad
 s_*=\gamma(1-\gamma),\qquad \gamma=1,2,3 ,
$$
each a fixed point of the field at $r=\ell=0$. We show that
none can belong to this closure over $X=-In,h=0$ with all
$U_\epsilon,Z_\epsilon$ zero.

## A necessary positive series

At such a point $t-1$ is nonzero in the local domain since
$1-t^2=G/p^2$ on the original open set. Its logarithmic derivative
$b(t+1)$ has value $2\gamma>0$. By the argument of
[X153 S](../X153/boundary.md#why-another-branch-must-exist)
and its [extension to larger sections in X159](../X159/section.md#why-a-positive-formal-curve-must-exist),
one gets a nonconstant positive-weight formal series on
$r=\ell=0$ with $X,h$ fixed to their displayed values.

In detail, in the completion lift a generalized eigenbasis of the
cotangent space compatibly through the finite maximal-ideal power
quotients and kill lifts with eigenvalues of nonpositive real
part. The ideal is invariant since products add eigenvalues,
so every monomial of positive degree and nonpositive real weight
contains a killed generator. This works in each finite quotient
and ideals are closed. The remaining quotient has positive
dimension. Otherwise a finite set of monomials would span it.
Multiplying these by products of killed generators would span
every finite quotient by successive lifting, bounding the real
parts of all eigenvalues above. But the first nonzero graded
parts of $(t-1)^k$ have eigenvalues $2k\gamma$ for every $k$.
Pass to the reduction, still invariant. Now $\ell=0$ by its
negative logarithmic rate, hence $r=x=W=0$, and $X,h$ are
constants by their field equations and positivity. Also $U_-,Z_-$
are zero by $d_-=D_-h$.

Set $U=U_+,Z=Z_+$. The field on $Y,t,a,b,s_*,U,Z$ is S's
section field at $x=W=0$ with the following changes,
$$
 \delta s_* \text{ gains } Z/2,\quad
 \delta U=(2-2a-3\lambda)U-2tZ,\quad
 \delta Z=(-2a-3\lambda)Z,\qquad
 \mathcal R+2U+(8t-2b)Z=0.                         \tag{1}
$$
Write $M$ for the Jacobian and $L$ for the derivative of the row.
The tangent space is contained in $\bigcap_{i=0}^6\ker(LM^i)$.
The [exact check](positive_r.py) gives the following
[characteristic polynomials](positive_r.txt) of $M$ on this
invariant space.

| $\gamma$ | polynomial in $\mu$ | series rate | free entries |
|---|---|---|---|
| 1 | $\mu(\mu-2)(\mu+2)$ | 2 | $[z]t$ |
| 2 | $(\mu-1)(\mu+2)$ | 1 | $[z]Z$ |
| 3 | $(\mu-6)(\mu-4)(\mu-2)(\mu+2)$ | 2 | $[z]Y,[z^2]Z,[z^3]t$ |

In particular the remaining cotangent space has distinct positive
integer eigenvalues. Generalized eigenspaces stabilize at each
weight in the finite quotients, so we have the completion of a
positive graded ring as in [X153 F](../X153/fast.md).
On the graded ring the derivation minus Euler is locally nilpotent.
To obtain a positive series, choose a nonzero complex point of the
graded cone. Its orbit under the exponential of this nilpotent
part has polynomial coordinates in any finite homogeneous generating
set. Let $m$ be the largest ratio of polynomial degree to weight
among the nonzero polynomials. At parameter $w\to+\infty$ rescale
the orbit by $w^{-m}$ in the grading. This has a nonzero finite
limit fixed by the nilpotent part since replacing $w$ by $w+c$
has the same limit. Scale this point by the grading, dividing all
weights by the rate in the table. This gives a nonconstant series
with $\delta z$ equal to that rate times $z$. It obeys (1) and
all algebraic relations of the projected closure.

## Only the two angular lines can leave

At order $k$ augment the linear equations from the field and row
by the indicated free entries. They have full column rank, checked
at the resonances and automatic at later orders by the table.
[positive_r.py](positive_r.py) uses X153's series convolution,
replacing its second row by zero. Solve on independent rows and
retain all unused equations.

* For $\gamma=2$, $W_1=[z]Z$ is the only slot. Order six gives
  $-857000641 W_1^6/110698168320=0$, impossible.
* For $\gamma=3$, write $Y_1=[z]Y$, $W_2=[z^2]Z$ and $V_3=[z^3]t$.
  At $Y_1=1$ the rational ideal through order seven is the unit
  ideal in $W_2,V_3$. At $Y_1=0,W_2=1$ it is the unit ideal in
  $V_3$ through six. These normalizations are legitimate by
  homogeneity. Thus only $V_3$ can remain.
* For $\gamma=1$ only $[z]t$ was available. For this and the
  last case of $\gamma=3$ the unique series is on
  $Y=-4,a=1,b=\gamma t,s_*=(3-3\gamma)t,U=Z=0$.
  Indeed these lines satisfy (1) by substitution and
  $\delta t=\gamma t(t^2-1)$ gives the desired slot freely.

The algebraic closure must contain the whole resulting line.
At $t=0$ this gives the fast point with $X=-In$.

## Short fast-point comparison

For clarity we detail the part of [X159's fast argument](../X159/fast.md)
needed here. It uses just the first log tests already checked in
[X153 F](../X153/fast.md#jet-comparison). Drop $X,h,W$ and keep
$x,t,a,b,s_*,Y,r$ and $U_\pm,Z_\pm$ in the image. At the fast
point $a=1,Y=-4$ and the other coordinates are zero. Eliminate
$\ell=r^2/[Y(1-t^2)]$. The field is regular. Put
$$
 z=r\sqrt{-4/[Y(1-t^2)]},\qquad \Delta=-\delta/(1-x).
$$
Take the square root equal to one at the point. Then $\Delta z=z$.
Take an approaching algebraic curve branch from the larger chart,
through the point with $X=-In$ and generically in the original open
set. Such a branch exists by curve selection from a dense Zariski
open. Use a completed irreducible branch of the projection containing
its image arc, so $z\ne0$. This allows us to recover the given
limit of $x/r$ after the calculation.

The linearization of $\Delta$ on the seven original coordinates
has positive weights $1,1,1,1,2,3,4$ by X153 F. The additional
block is diagonal with entries $3,3,5,5$ and zero derivative in
the original variables. Thus weight one is still semisimple.
Use F's positive grading on this branch. On the coefficient of
$z^k$ in the homogeneous fraction expansion $\Delta$ acts by
$k+\mathcal L$, with $\mathcal L$ nilpotent on each finite
weight. Equivalently replace coefficients by their polynomial
$\exp(w\mathcal L)$ expansions and use $k+\partial_w$.

The equations for $Z_\epsilon$ give first weight 5 since
$\Delta Z_\epsilon/Z_\epsilon$ tends to 5. Neither is identically
zero by the amplitude relation. Hence $d_\epsilon=Z_\epsilon/
(j\ell r^3Y)$ starts in degree zero, with coefficient killed by
$\mathcal L$. The Laurent parameter $\xi$ also has order zero
on taking a square root in an algebraic extension. Thus the
cubic contribution to $z^7 N$ starts no earlier than seven.

Use $\mathsf X=zX,V=z(p-X),T_*=zT$ and $A=[z]\mathsf X$.
The changes to the scaled $z^4Q,z^5C,z^5M,z^7N$ from degree
two start at orders $\infty,5,4,3$ by
[the transfer polynomials](../X152/transfer.txt). Here $X,T$ have
order at least zero, $p$ starts at $1/z$ and $k^2=-4/z^2$.
The order-three change in the last row is
$16(c_{2,0}+A d_{2,0}/n)/15$, independent of $w$.
Consequently F's equations $V_1=0$, $V_2=Z_0+P w$,
$P=n^2+2A^2$ and $32AP/3=0$ are unchanged. The last uses
only the $w$ coefficient at order three.
They force $A=0$ or $A^2=-n^2/2$ in the degree-zero field.

Since $A$ is constant, $x$ has degree-one part $Az$.
Modulo $(z)$ its higher terms vanish too. Indeed there
$\Delta x$ is $x$ times a unit of value one, excluding any
higher first degree by comparison in the graded quotient.
Thus $x$ is divisible by $z$ in the completion with $x/z$
of value $A$. The approaching arc has $x/r\to A$, contrary
to $X=-In$. This excludes all three isotropic projections.
