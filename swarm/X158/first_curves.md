# Positive curves for Proposition I

Use the field and rows (1), (2) of [the signed section](early.md).
All points here are over a generic value of the unscaled tilt
$X$ and have $r=\ell=h=0$. Thus $\Lambda=X/n+I\ne0$ and
the [fast restriction (3)](early.md#the-fast-restriction-extends-to-degree-one)
is impossible. We suppress these fixed coordinates.

## Why a nonconstant algebraic curve is required

We give some details because several successive points will be
used. The full image closure is irreducible of dimension three.
Use a field of definition containing the parameters and the
finitely many coefficients defining the closure, and choose $X$
generic over it. Equivalently take any complex $X$ outside the
exceptional closed subsets of the parameter line. Whenever a
later point is obtained over this value by closure or by a rational
change of coordinates, the same generic choice can be made. All
charts below are defined by rational functions of the same data.

At a fixed point of the full field use the positive-weight
construction of [projection.md](projection.md#a-necessary-positive-series).
At $P$ use the regular function $Y$, with logarithmic rate 2.
At $E_*,B_\nu$ use $t-1$, with rate $2b>0$ since
$\delta t=b(t^2-1)$. Neither function vanishes identically on the
original open set. Hence after killing lifts of nonpositive
weights in the completed local ring and taking the reduction,
the positive quotient has positive dimension. This is the
bounded-spectrum contradiction using all powers of the specified
function. On this quotient $\ell$ vanishes by its negative rate,
then $r=0$ by $r^2=\ell Y(1-t^2)$. Thus $h$ and $X$ are constant.
The first and second pairs reduce to $F,U$ as in (1).

Now $\ell$ is nonzero on the original open set. The algebraic
section $\ell=0$ has dimension at most two. The fiber at generic
$X$ has dimension at most one. Thus the positive quotient is
supported on a curve, and every nonconstant formal series in it
is Zariski dense in an algebraic curve of the section. In
particular any nonconstant coordinate gives a finite function
field extension of the rational field in that coordinate.
The same dimension argument works in subsequent charts whenever
the positive quotient has $\ell=0$ and fixes $X$. In this argument
one can take $X$ transcendental over a countable field of definition
of the original data and all the finitely many charts, so that
no specialization to an exceptional fiber is involved.

For clarity, to get a series use the positive grading on the
quotient and the commuting nilpotent part of the derivation as
in [the proof for W+](projection.md#only-the-two-angular-lines-can-leave)
and the paragraph immediately above that heading. If $M$ is
the linearized field and $L$ the linearized rows, any allowed
tangent vector lies in $\bigcap_i\ker(LM^i)$. The positive
weights on this space will all be integer multiples of a common
positive rational number $d$. Consequently a nonconstant series
exists with $\delta z=dz$. Its only free coefficients occur at
resonances, where the stacked operator $(M-di,L)$ at order $i$
has a kernel. At every other order there is at most one solution.
This applies also to a first difference of two series once the
resonant entries are fixed.

## Exact coefficient tests

Use coordinates in the order $(Y,t,a,b,s,U,F)$. The second row
is $H=(\delta+2a+5\lambda)S$ at $P,E_*$ and $S$ at $B_\nu$.
At the latter points $Y$ is a unit. The characteristic
polynomials on the allowed tangent spaces, in a variable $m$,
are as follows.

| point | polynomial | $d$ | free coefficients |
|---|---|---|---|
| $E_*$ | $(m+2)(m+4)$ | none | none |
| $P$ | $(m-2)^2(m-4)^3$ | 2 | $[z]Y,[z]s,[z^2]t,[z^2]a,[z^2]b$ |
| $B_1$ | $m^2(m-2)(m+2)$ | 2 | $[z]t$ |
| $B_2$ | $(m-1)(m+2)$ | 1 | $[z]F$ |
| $B_3$ | $(m-6)(m-2)^2(m+2)$ | 2 | $[z]Y,[z]F,[z^3]t$ |

The [matrix and residual code](first_p.py) uses
[X153's recurrence](../X153/unstable.py). Form the column equations
at each order, append the listed entries as coordinate equations
and solve on independent rows. Retain *all* unused row defects.
[first_cert.py](first_cert.py) computes the following rational
memberships and spectra. See [full output](first_cert.txt).
The first line of the table excludes $E_*$ immediately.

At $P$ write $(y,x,v,w,d_2)$ for the five entries in order.
These are $Y,X,V,W,d$ in the script, independent of the unscaled
tilt. Change $d_2$ to $f=[z^2]F$ by the invertible equation
$$
 f=xy/2+3y^2/2-16v+20w+4d_2 .
$$
The other needed starts are
$$
\begin{aligned}
 Y&=yz+y^2z^2/4+\cdots,\qquad a=-yz/4+wz^2+\cdots,\\
 b&=2-(x/2+y/4)z+d_2z^2+\cdots,\\
 s&=-4+xz+(-x^2/4-xy/8-4v+2w)z^2+\cdots .
\end{aligned}
$$
By (1), $U$ has only the possible initial order four, with
coefficient $u_4$. Through order 12 the following polynomials
belong to the indicated residual ideals. Set any nonzero slot
to one only in the patches shown, using homogeneity. For $y=1$
take $S$ in place of $H$ and add $u_4$ since $Y U=Y^2S=0$.
On those patches put $z_0=16w+1,\ l=2f-x^2-x$.

| patch | members |
|---|---|
| $y=0,\ x=1$ | $w^2,(2f+16v-1)^2,u_4^2$ |
| $y=x=0,\ v=1$ | $w,f+8,u_4$ |
| $y=x=v=0,\ w=1$ | $f-24,u_4$ |
| $y=x=v=w=0,\ f=1$ | $-3/128$ |
| $y=1$ | $v^2z_0,v^2(l+16v)$ |
| $y=1,\ v=0$ | $(xz_0)^3,[z_0(2f-3z_0)]^3$ |
| $y=1,\ v=0,\ w=-1/16$ | $(lf)^2,[l(2x+1)]^2$ |

Thus $U=0$ in every nonconstant case. The surviving slots lie
in the union
$$
\begin{array}{lll}
 G:& w=-y^2/16,& f=x(x+y)/2-8v,\\
 E:& x=v=0,& f=24(w+y^2/16),\\
 L:& x=-y/2,\ v=0,\ w=-y^2/16,& f=0 .
\end{array}                                                     \tag{4}
$$
If all five entries vanish the constant solution is unique.

At $B_2$ the order-three defect is $5([z]F)^3/2688$, excluding
that point. At $B_3$ take $y=[z]Y,\ f=[z]F,\ v=[z^3]t$.
If $y\ne0$, normalize it to 1. The rational basis through order
nine is $f-12,v$. If $y=0$ we will allow all $f,v$.

## From the slots to graphs

[first_graph.py](first_graph.py) checks the polynomial substitutions
in this section, including both rows. See [transcript](first_graph.txt).
In case G let
$$
\begin{aligned}
 s_0&=(Y/4-2)b-t(Y^2/16+Y),\\
 P_0&=(b-2t)^2-(3Y^2+16Y+32)t^2/16+(Y+4)^2/8 .
\end{aligned}
$$
Then the entire curve satisfies
$$
 a=-Y/4,\qquad s=s_0,\qquad (4b+tY)F=16P_0.                \tag{5}
$$
Indeed $\delta(a+Y/4)=(2-3a+bt)(a+Y/4)$ has initial rate 4.
Its slot vanishes. With $a=-Y/4$, the difference $s-s_0$ has
rate $2bt+Y$ and the same initial rate 4. Its order-two
coefficient is $2d_2-x^2/4-4v+y^2/8=0$ by (4). The quartic
then equals $(4tb+Y+16)((4b+tY)F-16P_0)/16$ and the first
factor is a unit. The factors $P_0,4b+tY$ have respective rates
$2bt+Y,bt+Y/4-2$ on the graph. The reduced system is
$$
\delta Y=Y(Y+4)/2,\quad \delta t=b(t^2-1),\quad
\delta b=(bt+Y/2-2)b-t(Y^2/16+Y).                           \tag{6}
$$

Case E has the invariant graph
$$
 t=1,\quad b=2+a,\quad s=\delta a-2b,\quad F=24(a+Y/4),
\qquad \delta a=4a-2a^2+Y/2,\quad\delta Y=2(1-a)Y .
$$
For $c=w+y^2/16$ it realizes all those slots by
$$
 D_0=1-yz/4+cz^2/2,\quad Y=yz/D_0,\quad a=(-yz/4+cz^2)/D_0 .
$$
Uniqueness gives the required curve. For $c\ne0$ its limit
at $z=\infty$ is $E_*$, excluded. For $c=0$ a nonconstant
curve has $y\ne0$ and reaches $B_3$ instead.
Case L is $t=1,b=2,a=-Y/4,s=-4-Y/2,F=0$, realizing the slots
with $\delta Y=Y(Y+4)/2$. It reaches $B_2$, already excluded.

At $B_3$ the case $y\ne0$ is realized on the E graph with
$a=2+Y/4$, an invariant line since $\delta a=\delta Y/4$ there.
It gives $f=12y,v=0$ and reaches $E_*$ at $Y=0$.
For $y=0$ take the invariant graph
$$
 Y=-4,\ a=1,\quad s=3(t-b),\quad F=4(b-3t),\quad U=0,
\qquad
 \delta t=b(t^2-1),\quad \delta b=(bt-4)b+3t .
$$
Here the rate of $b-3t$ is $bt-1$. The two scalar equations
allow arbitrary $[z](b-3t)=f/4$ and $[z^3]t=v$ by the
nonresonant recurrence above these entries, with $t-1$ having
the factor $t-1$ in its equation. Thus uniqueness applies.
If $t=1$ and $b$ varies, reach $b=1$ with $F=-8$. Otherwise
$t$ varies. If $b=3t$ reach the fast point at $t=0$. If not,
adjoin $\sqrt{t^2-1}$ and put
$$
 Z_0=(b-3t)/\sqrt{t^2-1},\qquad Z_1=t/\sqrt{t^2-1}.
$$
Then $\delta Z_0=-Z_0,\ \delta Z_1=-3Z_1-Z_0$.
Consequently $Z_1=c_0 Z_0^3-Z_0/2$ with a constant $c_0$
since constants on the algebraic curve are scalars. At a zero
of $Z_0$, both $t,b$ tend to zero, again giving the fast point.

We also need $B_1$ with **any** value $F=f_0$ and $U=0$.
Even without rows, on the five base variables the spectrum is
$2,0,-2,-2,-2$ by the displayed field. Both extra rates are
zero. The only positive direction is realized on
$Y=-4,a=1,b=t,s=0,U=0,F=f_0t$. This reaches the fast point.
The same base-variable argument will apply with a reciprocal
coordinate equal to zero in place of $F$.

## What remains on G

If $Y$ varies, go to any place of the algebraic curve over
$Y=-4$. The rate of $Y+4$ tends to $-2$, so every nonzero
function has bounded logarithmic rate there. For functions
vanishing at the place the limiting rate is strictly negative.
If $t$ has a pole, then $b=O(1/t)$ by $\delta t/t$, impossible
since the last equation in (6) then has leading term $3t$.
For finite $t$, a pole of $b$ is impossible by $\delta t$ away
from $\pm1$, and by $\delta b/b$ at $\pm1$. Thus $t,b$ have
finite stationary limits. These are $t=b=0$ or $t=\pm1$
with $b=t,3t$. In the first case $F$ has limiting rate $-1$
if nonzero and tends to zero. This gives the fast point.
If $t$ varies, the last two alternatives contradict the positive
rate of $t\mp1$. For constant $t=1$ one gets $B_1$ with $F$
finite (rate zero) or $B_3$ with $F=0$ (rate two), both excluded.

It remains to have $Y=0$. By (5), (6)
$$
 a=0,\quad s=-2b,\quad bF=4((b-2t)^2-2(t^2-1)),\quad
 \delta b=b(bt-2).                                         \tag{7}
$$
If $t=1$, $b$ must vary and $F$ has a pole at $b=0$.
If $t$ varies then
$$
 (b-2t)^2=\kappa^2(t^2-1),\qquad bF=4(\kappa^2-2)(t^2-1)
$$
for a constant $\kappa^2$, since $b-2t$ has rate $bt$.
For $\kappa^2\ne4$ there is a point with $b=0$,
$t=t_0,\ t_0^2=\kappa^2/(\kappa^2-4)$. The conic is irreducible
when $\kappa\ne0$, and the line $b=2t$ suffices when $\kappa=0$.
Thus $F$ has a pole at such a point unless $\kappa^2=2$.
The case $\kappa^2=4$ is treated in [the chart at infinity](first_horizon.md).

For $\kappa^2=2$ choose $t_0=i$. Here $F=0$ on the curve.
At this new finite point $Y$ has rate 2. The
[last matrix in the transcript](first_graph.txt) uses $R,H$
and gives only positive weight 2, with
$$
 ([z]Y,[z]t,[z]a,[z]b,[z]s,[z]U,[z]F)
 =(y,iy/4,-y/4,-iy/4,-iy/2,0,f).
$$
In particular $U=0$. Since $a+Y/4$ has rate 2 there, it
vanishes. Now $s-s_0$ has rate zero, so it also vanishes.
If $y\ne0$ both $Y,t$ vary on (6), already excluded. If $y=0$
then only $F$ varies, with $\delta F=2F$, and the line leads
to $F=\infty$ with the same $t_0$.

In every remaining finite-angle case we can therefore take a
limit with $U=0$, $F$ divergent and
$Y=a=b=s=0,\ t=t_0$ finite. The next argument uses
[the reciprocal of the growing amplitude](first_reciprocal.md).
