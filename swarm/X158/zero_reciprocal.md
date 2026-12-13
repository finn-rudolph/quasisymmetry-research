# Reciprocal charts for both bounded shifts

This note verifies the changes needed in
[the finite-angle](first_reciprocal.md) and
[infinite-angle](first_horizon.md) arguments of I after the
[projection](zero_chart.md). On the incoming curves
$B=V=U=0,\ X=s_0$ and $F$ has a pole. Work on the transformed
image closures. Each coordinate change is first applied on the
incoming algebraic curve at finite nonzero $F$ and then extended
by a limit. We divide by $F$ only where that rational change
makes sense. We never divide by $\Lambda$ on the section. In
particular this also works when $s_0\ne-In$. All limits at the
fast point use [the surface clock argument](first_surface.md)
with the extended coordinate $h=0$.

## Finite angle

Use $H=1/F$, $L=U/F$, keeping $B$. Then
$$
 \ell=j\Lambda BH,\quad h=j\Lambda A_+ rYH,\quad
 V=-BL,\quad
 \delta\log H=-2+rX+2a+\lambda-(2t-jnr\ell)BH,\quad
 \delta\log L=-2\lambda+Inr .
$$
Set $L=0$ for an absent quadratic. The last rate follows
from $L=-jJ_{2,+}/C_+$ on the dense open. The $B$ rate is
unchanged. The field and $H R$ are regular, using for the
first-pair terms the grading with weights
$-1,1,1$ on $F,\ell,h$ in [shift_full.py](shift_full.py).
At $r=H=B=L=0$ the row is $\Omega=0$.
The changes to the two angular equations vanish there.

At $Y=a=b=s=0,\ t=t_0$ the rates of $H,B,L$ are $-2,0,0$,
so these three coordinates vanish on a positive departure.
The norm then gives $r=0$, and $X$ stays fixed.
Thus [the same order-two through order-four tests](first_reciprocal.md#regular-equations-and-the-first-departures)
hold, including $t_0=\pm1$. In the case $t=1,\ Y=-4$ at
$B_1$ the three rates are $0,-2,0$ and the same argument
applies again. At the rest point $a=2/3$ used for
[the zero angle](first_reciprocal.md#the-zero-angle) the
three rates are $0,-2,-4/3$. Thus that proof works up to its
last divisor. Projection to the fast coordinates only uses
the products $B,V$ and their decaying counterparts, regular
and zero on these curves.

## The line at zero angle

At a generic point of the remaining line with
$a=t=b=s=H=B=L=r=0$ and moving $Y$, take Puiseux series
in $h$ over $\overline{\mathbb C(Y)}$. The leading derivation
on coefficients is $E=2Y\partial_Y$ since $\delta\log h$
vanishes in residue. Write
$$
 r\sim r_0 h^\rho,\qquad \Lambda\sim\Lambda_0 h^\alpha .
$$
Here $\rho>0$ and $\alpha\ge0$, with $\alpha=0$ exactly for
$s_0\ne-In$. Both functions are nonzero in the original field.
Then $r_0$ is a nonzero scalar from
$\delta\log r=-\lambda$. Also
$$
 \operatorname{ord}_h\ell=2\rho,\quad
 \operatorname{ord}_h B=3\rho-1>0,\quad
 \operatorname{ord}_h H=1-\rho-\alpha>0 .
$$
Hence $\alpha<1-\rho<2\rho$. By
$\delta\Lambda=r(X-In)\Lambda-rn\ell^2-2j\ell t$
the leading $\Lambda_0$ is also a nonzero scalar. The
leading coefficients of $B,H$ are respectively
$A_+r_0^3,\ 1/(j\Lambda_0 A_+ r_0Y)$. If present, $L$ has
order $2\rho-1>0$ and leading coefficient $-jD_+r_0^2/A_+$.

Put $\nu=\min(\operatorname{ord}_h H,\operatorname{ord}_h L)$
omitting $L$ if absent, and $\mu=\min(\rho,\nu)$.
The [argument before (9)](first_reciprocal.md#a-divisor-with-y-moving-and-a0)
shows $t,b,s$ have order at least $\mu$. Indeed the new
divided row has the same linear term $2b-s$. On $r=0$ the
part from $F$ is exactly $\Omega-tB/4$ even before
specializing $\Lambda$, and $\delta s$ has the same first
change with a factor $B$ and a multiple of $BL$.

If $\nu>\rho$ then $\rho<1/2$, and the positive order
$3\rho-1<\rho$ in $\delta a$ gives the same impossible
equation $(E-2+Y/4)A=-A_+r_0^3/4$ as in I.
If $\nu\le\rho$ then at order $\nu$ we have
$$
 Et=-b,\qquad
 (E-2)b=(3Y^2+4Y-32)[h^\nu]H+2[h^\nu]L .
$$
Here the term linear in $r$ in the coefficient multiplying
$F$ vanishes at $t=b=0$ by [the explicit test](shift_full.txt).
This is needed also at $\nu=\rho$. The other terms in the
undivided first change have a vanishing factor after removing
$F$ as checked there. If $H$ occurs, the right side has a
nonzero coefficient of $Y$ which is impossible on the left.
If only $L$ occurs then $b$ has a nonzero constant coefficient,
impossible in $Et=-b$. These comparisons use Puiseux expansions
at $Y=0$ over $\mathbb C$. This finishes the finite angle.

## Infinite angle

For $\kappa^2=4$ in (7) of I take the same end with $bt\to1$.
Keep the first line of variables of
[the infinite-angle proof](first_horizon.md), namely
$$
 \zeta=1/t,\quad q=tb,\quad l=ts,\quad A=ta,\quad
 Z=t^2Y,\quad c=t^2r .
$$
Replace its second line by
$$
  \Phi=\zeta^3 F,\qquad \bar B=B/\zeta^2,\qquad D=\zeta^2 U .
$$
At the first point $\Phi=8$ is a unit, $q=1,l=-2$ and
all other listed coordinates are zero. The identities are
$$
\begin{aligned}
 \ell&=j\Lambda\zeta^5\bar B/\Phi,\qquad
 h=j\Lambda A_+\zeta^7 c Z/\Phi,\\
 c^2&=j\Lambda\zeta(\zeta^2-1)Z\bar B/\Phi,\qquad
 V=-\zeta^3\bar B D/\Phi.
\end{aligned}
$$
At $\zeta=0$ this gives $c=0$. If $D_+\ne0$, cancel on
the original dense open in $rV=j(D_+/A_+^2)(1-t^2)B^2$ to
get
$$
 \bar B=-\zeta^3 cD A_+^2/(jD_+(\zeta^2-1)\Phi) .
$$
Thus $\bar B=0$ there, while for $D_+=0$ one has $D=0$.

[shift_full.py](shift_full.py) checks the grading
$$
\begin{array}{c|rrrrrrrrrr}
 &t&b&s&a&r&\ell&Y&F&B&h\\\hline
 \operatorname{ord}_\zeta&-1&1&1&1&2&5&2&-3&2&7
\end{array}
$$
keeping $\Lambda$ free. The three initial polynomials at
weights $1,1,-2$ agree with I, including $-\Phi cX/2$
before setting $c=0$. The field and $\zeta^2R$ are regular.
The extra terms in the rates of $\Phi,D$ contain positive
powers of $\zeta$ from $B,V$, and hence vanish at zero.
Consequently (11) of I holds exactly with $\bar B$ for its
$B$. The same [defects](first_infinity.txt) and integration
give the two possible poles of $\Phi$.

There take $H=1/\Phi,\ J=D/\Phi=L/\zeta$.
Both gradings used in this note apply simultaneously to
each monomial, giving regularity of the field and
$\zeta^2 H R$. On $\zeta=0$, the rate of $H$ in the old
notation is unchanged. At the last point of the proof with
$\zeta$ departing positively, $H,\bar B,J$ still have negative
rates and vanish. The term added to the $H$ rate contains
$\zeta^4 H\bar B$, so the same equations apply there as
well. Thus the [second chart](first_horizon.md#the-second-chart)
and its final rational curve to the fast point apply. This
excludes all reciprocal departures.
