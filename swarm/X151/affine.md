# Periodic rigidity for bounded rational torsion

**Theorem I.** For smooth real periodic data satisfying the ten rows
of [the brief](BRIEF.md), suppose the torsion is a rational function of
curvature with a finite limit at complex infinity. Then $k,\tau,\sigma$
are constant. Spatial closure forces a circle. In particular this covers
all constant torsion, all planar axes, and
$$
 \tau=\alpha+\beta/k^2
$$
with **arbitrary real** $\alpha,\beta$ and no restriction on the tilt
besides the original equations. It suffices that the prescribed rational
relation hold on a moving subarc when the data are analytic on the
whole period. Evidence is a written proof with internal exact checks.

There is also a consequence without prescribing torsion.
On a moving algebraic germ through level 6, if the limits of $T$
at **all** curvature poles coincide and are finite, then $T$ is affine
in $1/k^2$. This applies in particular if all curvature poles are fast,
or if all have linear tilt and bounded spin. Hence such germs cannot
lie on an analytic periodic orbit. If the limits are prescribed by
the same constant but some fast and some linear-tilt poles coexist,
the contradiction is even local.

The proof uses the degree-seven residual $N$ of
[Theorem H](infinity.md) and the bounded-pole exclusion
of [X87](../X87/result.md). All other calculations below use only
levels through 5.

## First corrections at infinity

Use $K=k^2$, $h=1/K$, $x=-n\sigma$, $L=Dk/k$, $p=x+L$,
$T=\tau-I+n h$, $G=p^2+T^2$, $D=d/ds$, $I=I_2$, $n=\nu$,
$B=b_{11}$, $\Delta=b_{02}-b_{20}$ and $d=2-4b_{20}+2b_{02}-\mathrm{pp}$.
For bounded $T$ the two surviving types of pole in Theorem H have
$L\sim Y k$. Put
$$
 z=1/(Y k),\quad x=X/z,\quad L=V/z,\quad T=U/z,\quad D=-V\,d/dz.
$$
Then $V_0=1$, $U_0=0$, and
$$
 V(X-zX')=X^2+n^2 z^2(1-Y^4z^4)+2nY^2 z^3 U .
$$
For either $p$ or $T$, define its $j$th normalized jet $f_j=z^{1+j}D^j f$.
The exact rule is $f_{j+1}=V((j+1)f_j-z f'_j)$.
Evaluate $Q,C,M,N$ at these jets, scaled by $z$ to powers
$4,5,5,7$ in the fast case and $4,5,4,7$ at linear tilt
(where $\Pi=0$). No denominators in $z$ remain.
Thus the coefficient at order $R$ from a perturbation there
is linear in $X_R,V_R,U_R$ with the same matrix at every lift
of a given leading state. The first three equations Riccati, $Q,C$
give the following determinant up to a nonzero factor.

| $Y^2$ | $X_0$ | determinant |
|---|---|---|
| $-1/4$ | 0 | $(R-1)^3(R-2)(R-3)(R-4)$ |
| $-1/9$ | 1 | $(R-5)(R+2)(8R^2-59R+65)(8R^2-11R-40)$ |
| $5/583$ | 1 | $(R+2)(R+3)(40R^2-1243R+5529)(40R^2-683R-200)$ |

There are no nonintegral rational roots. Any first nonintegral Puiseux
power gives a homogeneous equation with this matrix, proving that
the Laurent expansions are integral in $z$. In the fast case
this agrees with [X87's separate proof](../X87/other_poles.md).

**Fast.** At order one $N$ gives $-32V_1=0$. Put $A=X_1$ and $t=U_1$.
Then $X_2=-A^2-n^2$, $U_2=0$, and $Q$ at order two gives
$$
 \Delta=\frac{(d+4)A^2}{6n^2}+\frac{AB}{n}+\frac d6-\frac14.
$$
With this value $N$ at order two gives $-32(2A^2+n^2)/5=0$.
Consequently
$$
 A^2=-n^2/2,\qquad B=0,\qquad \Delta=(d-7)/12 .
$$
Here and below reality is imposed on the profiles, with no reality
assumption on the actual complex place.
At order three $M$ fixes
$$
 c_{30}=\frac{7A}{5n}(c_{03}-c_{21})+c_{12}-\frac{j_2}{5n}
              -\frac{d^2}{120}-\frac d{10}+\frac{13}{40}.
$$
Reality gives $c_{03}=c_{21}$. The order-three $C$ equation now fixes
$$
 nt=3b_{20}+4c_{12}-\frac{17 j_2}{5n}
       -\frac{19d^2}{90}+\frac{649d}{180}+\frac{37}{180}.
$$
In particular $t$ is real and common to all fast poles.

**Linear tilt with bounded spin.** The value of $Y^2$ is fixed
by $d=8+80Y^2$. The constant $M$ coefficient determines $c_{30}$
linearly. After the first three equations determine the order-one
jets, the $M,N$ coefficients at this order are each proportional to
$B$. If $B\ne0$ then $\Delta$ would have to take the two values
$$
 (-17821/20898,-35248/10449)\quad\text{or}\quad
 (19232591/8846442,264760/83457)
$$
respectively for the two values of $Y^2$ in the table.
Neither pair agrees. Thus $B=0$, giving $X_1=V_1=0$ and then $U_2=0$.
The order-one $C$ equation fixes $U_1=t$ uniquely in terms of the
real profiles and $Y^2$, hence in common at these poles.

For both types we have now shown
$$
 L=1/z+O(z),\qquad T=t+O(z^2).
 \tag{I1}
$$

## Why one must separate the two types

Suppose a fast pole and a linear-tilt pole have the same $t$ and
the same profiles. Let $W=In$, $Z=tn$, $A_*=3b_{20}+4c_{12}$,
$R=j_2/n$. We have $B=0$, $\Delta=(d-7)/12$ and $c_{03}=c_{21}$.
Compare the two $c_{30}$ equations, the fast $C$ at orders 3 and 4
and the linear-tilt $C$ at order 1. These are four affine equations
in $W,Z,A_*,R$. The equations are printed in
[the certificate](affine_cert.txt) in that order, with $C=A_*$.
At $Y^2=-1/9$ the ranks are 3 and 4, inconsistent.
At $Y^2=5/583$ the rank is 4 and in particular
$$
 W=785800691143/194965423488,\qquad Z=713955270665/194965423488.
$$
But at linear tilt the order-two $M$ equation solves for $I_4$ and
$N$ at the same order now requires
$$
 14609595W^2+163763850WZ+149154255Z^2+456672997n^4=0,
$$
impossible for real $n\ne0$. All divisions use only units in the
indicated field. Thus the two types cannot coexist with a common
finite $T$ limit.

## From the pole list to the affine family

Work on an open moving arc. [Theorem A](algebraicity.md) gives
algebraicity on a smaller arc. On the compact normalization the
rational prescription is bounded at infinity, so by Theorem H all
poles are of the two types above and have the same $t$. More generally
assume algebraicity and this common limit directly.
Then $K(T-t)$ is regular over all finite nonzero $k$ by Theorem H,
over zeros by [Theorem D](zero_places.md), and at infinity by (I1).
It is a constant. On the real arc write
$$
 T=t+b n h,\qquad b\in\mathbb R .
$$
A rational prescription agreeing with this on an open interval of
curvatures agrees identically. With analytic periodic data an identity
on the arc likewise extends. The case $b=0$ is [Theorem B](constant_T.md).
Assume $b\ne0$ and write
$$
 w=p-bx=L+(1-b)x .
$$

### Regularity of $w$ and $Dw$ at finite curvature

Over $k=0$ choose the sign from Theorem D, put $s_*=x-Jnh$ and
$q=p-JT$. Then $w=q+Jt-bs_*$ is bounded. So is $Dw$, since
$Ds_*=s_*^2+n^2+2Jnhq$ with $q=O(k^2)$ and $D=Lk\,d/dk$
with $L=O(k^{-2})$.

Over a finite nonzero $k$ the components are regular by Theorem H.
To rule out a pole of $Dp$, suppose one exists. As in
[Lemma C](finite_poles.md), $D$ must raise pole exponents by a
positive amount. Integrate its reciprocal locally to obtain a
Puiseux variable $u$ with $D=d/du$ and $u\to0$. Thus
$p=p_0+c u^\alpha+\cdots$ with $c\ne0$, $0<\alpha<1$.
We have $Dx=O(1)$, $DT=-2bn h L=O(1)$ and
$D^2T=O(u^{\alpha-1})$. If $p_0\ne0$, the $pD^2p$ term alone
dominates in (C1). If $p_0=0$ and $T_0\ne0$ apply Lemma E since
$G_0\ne0$. In the remaining case $p_0=T_0=0$ we have $T=O(u)$.
The leading $4D^2G$ in (C1) requires $\alpha=1/2$.
Now $M$ with jet weights $j-1/2,j-1$ for $p,T$ has top weight 3,
equal to $4h(Dp\,D^3p+(D^2p)^2)$. Its coefficient $h(0)c^2$
is nonzero. Thus $Dw$ is regular in all cases.

## Only fast poles

At every pole, $x=A-n^2 z/2+O(z^2)$, $L=1/z+O(z)$,
$Dz=-V$. This gives $DL=z^{-2}+O(z)$, since the constant
terms from $V_2$ cancel. Also $Dx\to n^2/2$ and $z^{-2}=-K/4$.
We obtain two functions regular everywhere on the compact curve,
hence constant,
$$
 Dw+K/4=(1-b)n^2/2,\qquad
 H=L^2+(b-1)x^2+\frac{b-1}{b}T^2+K/4
   =\frac{w^2+(b-1)G}{b}+K/4 .
$$
For $H$, the first expression shows regularity at infinity and
the second at finite curvature. Differentiating and using Riccati
and the $Dw$ equation gives
$$
 0=DH/2=(1-b)\{ L(n^2 h^2-n^2/2-x^2)-x Dx\}.
$$
If $b\ne1$ this says that $K(x^2+n^2/2+n^2 h^2)$ is constant.
Yet at a fast pole it has principal part $-A n^2/(Y^2 z)\ne0$.
If $b=1$, the first equation gives $DL=-K/4<0$.

## Only poles with linear tilt

Let $y=Y^2$ be the common value. We have $w=(2-b)/z+O(z)$.
If $b\ne2$, $Dw-w^2/(2-b)$ is regular at every pole and
at every finite curvature. It is therefore constant.

When $b=2$ the function $w$ is regular everywhere and vanishes
at infinity. Hence $p=2x$, $L=x$. Riccati then integrates to
$$
 x^2=yK-n^2-nt/K-n^2/K^2 .
$$
Indeed $k\,d(x^2)/dk=2Dx$ in this case, and the coefficient of
$K$ is fixed by the leading term. This last case is locally
inconsistent with $Q,C,M$. Here are details of the small exact
elimination. Set $i=I/n$, $u=t/n$. Replace all the arclength jets
using $p=2x,T=t+2n/K$, $DK=2xK$ and Riccati. Reduce $x^2$
as displayed and take the even part in $x$. It must vanish
separately since the right side has a pole of order one as a
rational function at $K=\infty$, and so is not a square in
$\mathbb C(K)$. Put $\Pi=B=0$, $d=8+80y$.
Using coefficients indexed by the power of $k$, solve
$$
 [Q]_2,[Q]_0,[M]_4,[C]_4,[C]_0,[M]_2
$$
for $b_{02},b_{20},c_{30},c_{12},I_4,j_2$, respectively. The
pivots are nonzero rational multiples of powers of $n$ in each
case. Then $[Q]_{-2}$ fixes $n^2$ to
$$
 \frac{\lambda}{i^2u+2iu^2-8i+u^3-4u},
 \qquad
 \lambda=1/3\ \text{or}\ -8179/583
$$
respectively, with nonzero numerator. The remaining numerators of
$[C]_2,[M]_{-2},[M]_0$ have degrees 3, 6, 7. The two resultants
in $i$ pairing the first with each other polynomial have nonzero
constant gcd in $u$ in both cases. This is an exclusion over
characteristic zero with all guards accounted for.

## Smooth periodicity

The arc arguments apply on a dense open subset of $\{k'\ne0\}$,
by applying Theorem A inside each open subinterval. On all these
arcs the rational function is the same, and the joint-profile
incompatibility applies even across different arcs. Thus if the
fast case occurs, $b=1$ and $DL=-K/4$ throughout the moving set
by continuity. On open constant intervals $DL=0$, so $DL\le0$
everywhere and is negative somewhere, impossible for periodic $L$.
In the linear-tilt case the same $b\ne2$ works throughout and
$$
 D\big(Dw-w^2/(2-b)\big)=0
$$
on the moving set by continuity. On the interiors of constant
curvature intervals the state is constant by
[X85](../../knowledge/graph/121e6f10.md), so the identity extends
everywhere by smoothness. Periodic $w$ satisfying a scalar autonomous
quadratic ODE is constant by uniqueness at an extremum, contradicting
its pole on the algebraic continuation of a moving germ.
This argument never divides by the quadrupole norm at a real crossing.
Finally X85 and spatial closure give a circle when curvature is
constant, for any number of repeats of an intrinsic period.

## Verification

Run `SW_MEM_GB=2 swarm/sw run X151 swarm/X151/affine_cert.py` 
from the root. [Exact transcript](affine_cert.txt). This rebuilds
$Q,C,M,N$ using [pole7.py](pole7.py), computes the indicial matrices
and [Laurent lift](infty_series.py), checks the fast and tilt formulas,
tests [coexistence](mix_profile.py) and checks the exceptional
[$b=2$ curve](double.py) by [exact elimination](double_prove.py).
No precomputed orbit or temporary output is required.

