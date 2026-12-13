# The constant exceptional shift with a first pair

See [bounded.md](bounded.md) for the joint review path, including
the repaired [degree-three pole](zero_angle.md#a-pole-of-degree-three).

**Proposition Z, CLAIM with exact internal checks.** Under
the [surface hypotheses](first_surface.md) with nonzero first
transport, a bounded tilt is impossible even at the exceptional
shift. Together with [the nonexceptional proof](first_surface.md)
this forces a pole of the tilt at every place over either clock
endpoint with $k$ generic, in dimension two. This is an
additional result, independent of [the cubic task](theorem.md).
It takes [X152 S](../X152/transcendental.md) as input and uses
the coefficient equations of [U](../X152/signed.md) and the
matching argument of [X160](../X160/continuation.md). The
bounded-tilt argument of X159 suggested keeping both products
of an oscillator, and the proof below reuses its elementary
Euler comparisons and a polynomial target. It does not require
its global classification.

Work at a
bounded-tilt place over generic $k$ and a growing clock $\xi$.
Write $D\log \xi=In$, $I^2=-1$. Here the shifted residue is
$s_0=-In$. Use [X152 S](../X152/transcendental.md). Thus
$p=D\log k+X$ has a pole and $X\to-In+jn/K$,
$jT/p\to1$ for some $j^2=-1$, $K=k^2$. We allow both signs
of $I/j$, and all later pairs.

## Classification over the clock endpoint

Use the weights and rows of [X152 U §1](../X152/signed.md).
Write $p\sim \rho P$ for a positive power $\rho$ of $\xi$,
$\gamma$ for the maximum of zero and the growth exponent of
$G=p^2+T^2$ in $\rho$, and $g=\lim G/\rho^\gamma$.
Thus $0\le\gamma<2$. Put $H=K$ at $\gamma=0$ and $H=0$
otherwise. At this stage $g=0$ is possible when $H=K$.
Use $E=k\partial_k$ on the algebraic residue curve. Set
$$
 v=E\log P,\qquad L=g+H/4,\qquad A=a_*/P,\quad
 F_2=d_*/(jP^3),\qquad W=w_*K/P ,
$$
where $a_*,d_*$ are the limiting first cosine and second sine
after division by $\rho^{1+\gamma},\rho^{3+\gamma}$ respectively.
The monomial bounds and pivots in U apply unchanged, as do its
coefficient equations with $Z=0$. These include
$$
 EL=W+A/4
$$
for some constant $w_*$. Constants are complex throughout this
calculation. We obtain the following necessary alternatives,
with $B_0\ne0$ and $C_0$ constants.

|case|$P$|$g$|
|---|---|---|
|$a_*=0,\ H=0$|$B_0/K$|$C_0\ne0$|
|$a_*=0,\ H=K$|$B_0(K-4C_0)^{q/2}/K,\ q=0,1,2$|$C_0-K/4$|
|$a_*\ne0$|$\sim B_0/k$|$L\sim A/4$|
|$a_*\ne0$|$B_0/K$|$C_0+A/8-H/4$|

Here $\sim$ is at a place above $k=\infty$ and the last two
rows are alternatives. In each case $d_*=0$. Suppose first
$a_*=0$. If $d_*=0$, the comparisons in U involving $ZA,ZF_2$
are unnecessary, giving the first two alternatives. Otherwise
write $\xi=\rho^\eta$. Then $\eta<1+\gamma$ and
$2\eta=3+\gamma$, so $\gamma>1$ and $H=0$.
For convenience here is the short argument of
[X159 B](../X159/bounded.md#including-the-exceptional-shifted-tilt)
in this case. Put $m=\deg_k P$ at infinity.
For $m>0$ a nonzero constant $L$ alone would dominate
$\mathcal C$ and $L=0$ is impossible since $g\ne0$.
Thus $W\ne0$ and as in U the leading $\mathcal C$ forces
$m=2/3$, where $\mathcal N/L\to-4096/243$.
At $m=0$, $P^2 F_2/2$ would be an Euler derivative with
nonzero constant term by the integrated $\mathcal C$ in U.
For $m<0$, $W$ must be nonzero or $F_2$ dominates.
Compare $L\sim W/(2-m)$ of degree $2-m$ with $F_2$ of
degree $-3m$. Below $m=-1$ the latter dominates. Above
$-1$ the former would require $m=-2$ or $2/3$ from
$\mathcal C$. At $-1$ one has $F_2\sim-20L$ and
$\mathcal M/L\to-112$.

Now suppose $a_*\ne0$, so $\eta=1+\gamma$ and $d_*\ne0$
requires $\gamma=1$. Take a place of the coefficient curve over
$k=\infty$, with $P\sim c k^m$, $c\ne0$. Then $v\to m\in\mathbb Q$
and all positive Euler derivatives tend to zero.

* For $m>0$, the $H$ coefficient in $\mathcal C$ excludes $H=K$.
  As in U, $W\ne0$ forces $m=2/3$ and
  $\mathcal N/L\to-4096/243$. The $A$ terms are lower.
  If $W=0$, a nonzero constant of integration in $L$ would
  dominate $\mathcal C$. Hence $L\sim-A/(4m)$. With
  $(A,L)$ normalized to $(4m,-1)$ the limiting $\mathcal M$
  is $8(m+1)(m+2)(m-2)^2$. At $m=2$ the corresponding
  $\mathcal N$ is nonzero. The direct cubic divided by $P^5$
  is lower, as is $F_2$.
* At $m=0$, $\mathcal C$ first gives $W=0$. This leaves a
  nonzero constant term on the right of $EL=A/4$.
* For $m<0$, if $W\ne0$ then $L\sim W/(2-m)$ and the
  $A$ terms are lower. When $d_*\ne0$ the comparisons are those
  of X159 B. The only possible tie is $m=-1$, giving
  $\mathcal M/L\to-112$. Otherwise $\mathcal C$ requires
  $m=-2$, where $\mathcal M/L\to-576$. If $W=0$, a nonzero
  $d_*$ requires $H=0$ and $F_2$ alone dominates $\mathcal C$.
  Thus $W=F_2=0$, $L\sim-A/(4m)$. Where $L$ dominates $H$
  the same value of $\mathcal M$ as above forces $m=-1,-2$.
  Where $H$ dominates, its coefficient $-m(m+1)(m+2)/2$
  in $\mathcal C$ forces $m=-1$. Equality of orders requires
  $m=-2$.

At $m=-1$ only the limits are needed. At $m=-2$ in fact
$v=-2$ identically. Consider a first difference $v+2$ of
order $k^{-h}$, $h>0$. The coefficients
of $L,H,A$ in both rows vanish separately at this constant $v$,
so their variations do not enter at the first difference. The
two multipliers, up to nonzero constants, are
$$
 \begin{aligned}
 &(h+2)(hA/2-(h+2)H),\\
 &(3h^2+10h+32)A-(6h^2+28h+56)H .
 \end{aligned}
$$
The letters $A,H$ here denote their leading parts at order $K$.
For $H=0$ the first is nonzero. Otherwise the first forces
$A/H=2+4/h$, making the second divided by $H$ equal to
$4(h+4)(h+8)/h$. This excludes every $h>0$.

The substitutions and multipliers at fixed $L,H,A$ are in
[shift_rate.py](shift_rate.py), [transcript](shift_rate.txt).
In the third row of the table the direct cubic term divided
by $P^5$ would dominate all other terms of $\mathcal N$ at
infinity. In the fourth row the undriven $\mathcal N$ vanishes
identically. Thus the cubic bound of U is strict as well.

## Passage to the section

Use the [chart projecting both pairs](zero_chart.md).
Except when $g=0$, specialize on the residue curve over the
clock pole. We have
$$
\begin{gathered}
 r=h=0,\quad t=1,\quad X=-In+jn/K,\quad
 Y=H/g,\quad a=Eg/(2g),\quad b=a-v,\quad s=Eb+vb,\\
 B=A/g,\qquad F=-B,\qquad U=V=0 .
\end{gathered}
$$
These follow from the definitions by logarithmic
differentiation and the strict second-source bound.
If $g=C_0$ in the last row of the table with $H=K$ because
$A=2K$, instead go directly to entry 1 of
[the comparison scale](zero_scale.md), including $C_0=0$.
This covers every possible $g=0$.

Otherwise specialize next at $K=\infty$ on this residue curve.
All the projected coordinates now have finite limits with
$r=\ell=h=0$ and $X=-In$. Write $P_*$ for the point denoted
$P$ in [the section proof](zero_chart.md), to distinguish
it from the coefficient function.

|initial case|point in the section|
|---|---|
|$a_*=0,\ H=0$|$P_*=(0,1,0,2,-4,0,0,0,0)$|
|$a_*=0,\ H=K$|$B_{3-q}=(-4,1,1,3-q,(3-q)(q-2),0,0,0,0)$|
|$a_*\ne0,\ m=-1,\ H=K$|$B_2$|
|$a_*\ne0,\ m=-1,\ H=0$|$D_4=(0,1,1/2,3/2,-3/2,0,0,-4,4)$|
|$a_*\ne0,\ m=-2$|$D_8(y)=(y,1,1,3,-6,0,0,-8-2y,8+2y)$|

The order is $(Y,t,a,b,s,U,V,F,B)$ and $8+2y\ne0$ in the
last row. Each point is stationary for the full field but
must have a positive departure.

## How the exclusion closes

1. [The projected chart](zero_chart.md) and
   [its reciprocal coordinates](zero_reciprocal.md) rule
   out the $B=0$ departures. This already excludes every
   $B_\nu$, along with auxiliary points $E_*,D_*,Q_*$.
2. At $B\ne0$ a moving angle forces both the quadratic
   and the third harmonic to be absent by their powers of the
   same clock. [The moving-angle argument](zero_angle.md)
   then rules out every such curve, without fixing profiles.
3. [The constant-angle argument](zero_stationary.md) reduces
   the remaining curves to a second copy of the U equations.
   It excludes $D_4,D_8(y)$ and leaves only $B=2Y$ with $Y$
   varying as a possible departure from $P_*$.
4. [The comparison at $K\asymp h^{-2/3}$](zero_scale.md)
   treats both this departure and the original $g=C_0$
   cancellation. Algebraic matching first forces the quadratic
   and third harmonic to vanish, then two incompatible
   first-order conditions on the velocity.

This proves Z. No statement here excludes a pole of the tilt.

## Replay

From the repository root, with the scripts for
[I](early.md#proof-organization-and-replay) as prerequisites,
run the following checks. Several programs use the **form**
lines of the checked [shift.txt](shift.txt) for their polynomials,
so that the original disk only has to be lifted once.

~~~sh
export SW_MEM_GB=2 SW_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for f in shift_rate shift shift_full shift_p0 shift_v shift_angle shift_limits shift_pole shift_cancel shift_euler shift_scale shift_linear shift_audit
do
    swarm/sw run X158 swarm/X158/$f.py || exit 3
done
~~~
