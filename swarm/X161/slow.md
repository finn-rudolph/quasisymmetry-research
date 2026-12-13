# Bounded logarithmic speed

**Lemma 2, CLAIM.** At a curvature pole over generic clock, if
$P=D\log k$ is bounded, then $x=O(1)$ and $Y=O(k)$.
One can orient the clock by $t=\xi$ or $t=1/\xi$ with $Dt=jn t$,
$j^2=-1$, so that the following *successive* limits exist. First
take residues over $H=1/k=0$ with $t$ generic. Then take a place of
the coefficient field over $t=0$. Put
$$
 X=x/(jn),\qquad U=p/(jn),\qquad T=HY,\qquad \partial=D/(jn).
$$
The successive limits of $(X,U,T)$ are $(1,1-R,T_*)$. With
$g=T_*^2$, the possibilities are
$$
 R=1,\quad (R,g)=(1/2,0),\quad (2/3,-1),\quad (7/16,1/32).
$$

Use $Q,C,M,N$ from the [direct combinations](rows.md) of the forced
rows. These are necessary differential
consequences with arbitrary first, second and both third pairs.
In particular $Q=Q_2$, and the first-pair correction is
$2(ap+bn)/3$. The [checks](slow.py) take the original oscillator
variables as independent when bounding orders. The four scaled
rows used below are
$$
 \mathcal Q=\frac{H^2 Q}{(jn)^2},\qquad
 \mathcal C=\frac{H^3 C}{(jn)^2},\qquad
 \mathcal M=\frac{H^2 M}{(jn)^2},\qquad
 \mathcal N=\frac{H^4 N}{(jn)^3}.
$$
Keep $E=b_{02}-b_{20},\ d_0=2-4b_{20}+2b_{02}-\mathrm{pp}$,
$B_*=j b_{11}$, $F_*=j c_{21}$ and $C_0=c_{30}-c_{12}$.
In the [transcript](slow.txt) these are written E, d, B, F, C0.

## Bounding the two components

Initially either orientation is allowed. Here
$$
 \partial=t\partial_t+(X-U)H\partial_H,\qquad
 \partial X=X^2-1+H^4-2HT/n .
$$
Since $P$ is bounded, $D$ preserves Puiseux orders in $H$. If $x$
diverged, we would have $p\sim x$ and $Y\sim-k^2x^2/(2n)$.
In $3Q$ the simultaneous maximum in the powers of $k$ and $x$
is $(4,6)$, counting $D^i p=O(x)$ and $D^iY=O(k^2 x^2)$.
The terms are $(-4xp-12nY/k^2)Y^2$, asymptotic to $2x^2Y^2$.
This is impossible. Hence $x,p$ are bounded and $Y=O(k^2)$.

Suppose $Y$ has growth $k^b$ with $1<b\le2$. Write $h,z$ for
the residues of $\partial Y/Y,-Y/(n k^2)$ and use $X,U$ also for
their residues. On residues use prime for $t\partial_t$.
The weights of $Q,C,M$ in $k$ are at most $2b,3b,4b-2$.
Divide them by $(jn)^2$ times $Y^2,Y^3,Y^4/k^2$ respectively.
For example normalized $Y$ jets are obtained by iterating
$\partial+h$ on 1 at the limit. The $Q,M$ equations solve for $h',U'$,
and $C$ then gives $f=0$ in
$$
\begin{aligned}
 X'&=X^2-1+2z,&z'&=(h-2U+2X)z,\\
 h'&=UX/2+2Uh+Xh/2-2h^2+3z/2+1/4,\\
 U'&=4U^2-5UX/2-6Uh-21X^2/8-13Xh/4+8h^2+1/4,\\
 f&=13hX+5X^2+10z-1 .
\end{aligned}
$$
These formulas cover $z=0$. Indeed [the calculation](slow.py)
checks the monomial bounds at $b=1,2$, and compares the top terms
at $b=3/2$ with the $z=0$ specialization from $b=2$. Equality at
one interior point of an affine bound implies equality throughout.
No oscillator term is on the open face or the $b=2$ face.

Here is an elementary endpoint argument for this high system.
Take any place over $t=0$ in the residue field. If
$Y\sim k^b Y_b(t)$ before taking this place, then
$$
 h=b(U-X)+Y_b'/Y_b=b(U-X)+O(1).
$$
Throughout, the prime is Euler differentiation, so the derivative
of a function with a pole has at most the same pole order. Combining
$f=0$ with the first equation gives $5X'=-13Xh-4$. If $X$ had a
pole, $h$ would be bounded and $U\sim X$, $z\sim-X^2/2$. But the
equation for $h'$ then gives $h'\sim-X^2/4$, impossible. Thus $X$
is bounded and so is $z$. If $h$ had a pole, then $U\sim h/b$ and
$h'\sim(2/b-2)h^2$, again impossible since $b>1$. Consequently
$U$ is bounded too and the limiting point is fixed.

At any fixed point we have $z=(1-X^2)/2$ and $Xh=-4/13$.
For $z=0$, $X=\pm1$ and the $h'$ equation gives $U=-21X/26$.
But the $U'$ equation then gives $3407/1352$ in place of zero.
For $z\ne0$, $U=X+h/2$. Multiplying the right sides of the
$h',U'$ equations by $-676X^2,1352X^2$ respectively gives
$$
 169X^4-104X^2+64,\qquad -1521X^4+3042X^2+768.
$$
Nine times the first plus the second forces $2106X^2+1344=0$,
which makes the first positive. Hence there is no fixed point.
This proves $Y=O(k)$. A separate check in [slow.py](slow.py)
also gives the rational Gröbner basis $[1]$ for
$f,f',\ldots,f^{(4)}$.

## Taking a clock endpoint in the residue

All scaled rows have nonnegative powers of $H$ under the substitution
$$
 D^i p=(jn)^{i+1}\partial^i U,\qquad
 H D^i Y=(jn)^i (\partial+U-X)^i T.                 \tag{1}
$$
At $H=0$ all explicit oscillator terms disappear.
Write $X_0,U_0,T_0$ for the residues. Then $X_0'=X_0^2-1$.
For the initial orientation $t=\xi$, either $X_0$ is identically
$-1$ or $X_0=1+O(t^2)$ at zero, by the equation for
$(X_0-1)/(X_0+1)$. In the former case reverse the orientation and
$j$. Hence we may assume $X_0=1+O(t^2)$ in either case.

For $T_0\ne0$ write $G=T_0^2$ and $h=U_0-X_0+T_0'/T_0$.
Use the equations $\mathcal Q,\mathcal C/T_0,\mathcal M,\mathcal N$
on the residue. They are polynomials in $X_0,U_0,G,h$ and the
jets of $U_0,h$. For $T_0=0$ identically, $\mathcal Q,\mathcal M,\mathcal N$
have the same formulas at $G=0$ independent of $h$. This follows
directly from (1) by polynomial substitution. The $G$ powers in
the first three polynomials are bounded by $1,1,2$ and their
top coefficients are precisely the three high equations used above
with $z=0$.

At $t=0$ the Euler logarithmic derivative $T_0'/T_0$ is bounded
when defined. Suppose $U_0$ has a pole. If $T_0$ is identically
zero the leading term of $\mathcal M$ is $3U_0^2$. Otherwise
$h=U_0+O(1)$ and all positive Euler jets of $h,U_0$ are $O(U_0)$.
The coefficients of $U_0^2$ in
$\mathcal C/T_0$ and $\mathcal M$ under these bounds are
$9/4$ and $3(G+1)(16G+1)$ respectively. These are the highest
powers in $U_0$, with the $G$ bounds just given. Thus the former
equation excludes bounded $G$, the latter unbounded $G$. Now $U_0$
is bounded. If $G$ had a pole, taking its highest powers in all
three equations gives the high equations at a fixed point with
$z=0$, since the Euler derivatives of the bounded inputs tend to
zero. That was excluded. This proves finiteness of all three limits.

If $g=\lim G\ne0$, use $h\to-R$, since then $T_0'/T_0\to0$.
At $g=0$ omit $\mathcal C$ and all $h$ terms disappear. At both
types of limits $\mathcal Q$ gives
$$
 E=B_*+\tfrac12-R+(1-4R)g .
$$
Eliminate $C_0$ by $\mathcal M$ with constant pivot $-12$.
At $g=0$ the remaining $\mathcal N$ equals
$-4(R-1)^2(2R-1)/15$. For $g\ne0$, $\mathcal C/T_0$ gives
$(R-1)(9R+2g-4)/4$. On $2g=4-9R$, $\mathcal N$ becomes
$-2(R-1)^2(3R-2)(16R-7)/5$. This gives the list of Lemma 2.

Reproduce from the repository root with

    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/slow.py
