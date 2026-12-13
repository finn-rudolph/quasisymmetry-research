# A regular signed chart including the exceptional tilt

Use the real formal disk of [the brief](BRIEF.md) with quadratic
transport and no first transport. The symbols for the lower state are
those of [X153](../X153/theorem.md). Thus $D=d/dl$, $K=k^2$,
$X=-n\sigma$, $p=D\log k+X$, $T=\tau-I_2+n/K$, $G=p^2+T^2$.
We assume $G,p\ne0$ in the field. The polar velocities
$\alpha=DG/(2G)$ and $\beta=(pDT-TDp)/G$ below are rates. The
physical radial covariant component is kept through its transported
cosine and sine coefficients. Let $c,d$ be those of degree two.
Use either sign $I^2=-1$ by choosing the clock $\xi$ with
$D\log\xi=In$ and put
$$
 d=d_++d_-,\qquad c=I(d_+-d_-),\qquad
 d_\epsilon=D_\epsilon\xi^{2\epsilon},\qquad
 4D_+D_-=c^2+d^2\ne0 .
$$
Here $D_\epsilon$ are constants. The clock is taken to grow at the
chosen place and $h=1/\xi$ tends to zero.

## Removing the separate direction

Use $j^2=-1$ independently. Take the [signed chart](../X153/boundary.md)
with
$$
 \ell=1/K,\quad r=1/p,\quad x=rX,\quad t=jrT,\quad
 a=r\alpha,\quad b=-jr\beta,\quad s=-jr^2D\beta,\quad Y=K/G,
 \quad \lambda=a-bt,\quad \delta=r D.
$$
Thus $r^2=\ell Y(1-t^2)$, $\delta r=-\lambda r$,
$\delta\ell=2(x-1)\ell$, $\delta Y=2(1-x-a)Y$ and
$\delta t=b(t^2-1)$. In the bounded-tilt proof keep $X$ itself and
$h$ in the chart, with
$$
 \delta X=r(X^2+n^2(1-\ell^2))-2jn\ell t,\qquad
 \delta h=-Inrh .
$$
Here $W=\Pi x^3 rY/(n\ell)=\Pi X^3r^2Y^2(1-t^2)/n$ is already regular.

For the oscillator keep only
$$
 U_\epsilon=(X/n+\epsilon I)r^3Y d_\epsilon,\qquad
 V_\epsilon=j\ell r^3Y d_\epsilon.                              \tag{1}
$$
This amounts to projecting away $J_*$ of [X152 W](../X152/quadratic.md)
but retaining its product with $j\ell$, separately for each sign.
It works even at $X=-In$, where the two leading terms in the
quartic can cancel. The field on (1) is
$$
\begin{aligned}
 \delta U_\epsilon&=(2-x-2a-3\lambda+\epsilon Inr)U_\epsilon
                    +(-2t+jnr\ell)V_\epsilon,\\
 \delta V_\epsilon&=(-2a-3\lambda+2\epsilon Inr)V_\epsilon .
\end{aligned}                                                    \tag{2}
$$
Indeed $X^2+n^2=(X-In)(X+In)$. By X152 W, the only change to the
original components is $\delta s$ increased by
$\sum_\epsilon V_\epsilon/2$. The change in the scaled quartic
$\mathcal R=KQ_3/(Gp^4)$ on the flow is the sum over signs of
$$
 2(1-\epsilon Inr)U_\epsilon+
   (8t-2b-j(7n\ell-2I_2)r)V_\epsilon .                         \tag{3}
$$
All these identities are before restriction. In particular (2) and
the field in $x,t,a,b,s,Y,r,\ell$ close even if $X,h$ are projected
away. This property is used in [Lemma F](fast.md).

## The second boundary row

Use the degree-lowered $N$ of [X152](../X152/global.md#1-transfer-at-ordinary-places)
with its actual first three differential subtractions. Write $N_2$ for
the expression omitting just the direct cubic term. On the germ
$N_2$ equals a fixed Laurent polynomial in $\xi$, from both index
one and index three at degree three, with opposite nonzero extreme
coefficients if nonconstant. Put $\mathcal N=N_2/(Gp^5)$.
It is regular near $1+t\ne0$. For the original terms this follows
by the signed monomial bounds of [X153 S](../X153/boundary.md#a-regular-chart-and-a-second-row)
with the *changed* regular field. For the direct change in
[transfer.txt](../X152/transfer.txt), the terms carrying a factor $K$
give exactly
$$
 \sum_{\epsilon}
 \left[\tfrac4{15}(\lambda-2)+\tfrac45\epsilon Inr+
                       \tfrac4{15} n^2 r^2\right]U_\epsilon .
$$
For example $x\epsilon I-nr=\epsilon Inr(X/n+\epsilon I)$.
All other terms have a factor $V_\epsilon$ after scaling, with regular
multiplier, by $r^2 DT=-j(at-b)$.

On $r=0$ we have
$$
 \mathcal H=(\delta+2a+5\lambda)\mathcal N=0 .                  \tag{4}
$$
Indeed the left side before restriction equals $r\,DN_2/(Gp^5)$.
The Laurent form gives $|DN_2|\le C(1+|N_2|)$ everywhere on the
parameter curve, by its two extremes. This also covers a constant or
zero source. Since $1/(Gp^5)=\ell Y r^5$, use the bound on the
dense open set and take a limit, as in
[X152 V](../X152/cubic.md#1-what-changes-in-the-proof-of-x153).
In particular (4) permits simultaneous cubic harmonics. Setting
$\mathcal N=0$ without this argument would impose an extra condition.

## The system at bounded tilt

Take the irreducible algebraic image closure in these coordinates.
It is invariant wherever the field is regular since identities of the
germ can be differentiated. On the reduced section $\ell=0$ also $r=0$,
so $x=W=0$ and $X,h$ are constant along the field. On $h=0$ the
decaying $U_-,V_-$ vanish by their definitions. Use $U=U_+,V=V_+$.
The remaining variables are $(Y,t,a,b,s,U,V)$. Relative to the
seven-variable polynomials of X153 S evaluated at $x=W=0$ the additions
are
$$
\begin{aligned}
 \delta s &\text{ gains } V/2,\\
 \delta U&=(2-2a-3\lambda)U-2tV,\qquad
 \delta V=(-2a-3\lambda)V,\\
 \mathcal R &\text{ gains } 2U+(8t-2b)V,\\
 \mathcal N &\text{ gains } \tfrac4{15}(\lambda-2)U+
 \tfrac1{15}(3taY+76ta-8tY-136t+3bY-44b-36s)V .
\end{aligned}                                                    \tag{5}
$$
The last multiplier includes the change from evaluating all higher
jets with $\delta s$ changed. To check it, [tilt.py](tilt.py) uses
[X153's signed lift](../X153/n_end.py) with the additional field
components, subtracts the stored original polynomial and adds
$(-112t+32(at-b))V/15$ from the terms containing $pT,DT$ in the
direct change. The derivative in (4) can now use the restricted
field since the section is invariant. The required residuals are
$\mathcal R=\mathcal H=0$.

The linear tests and their use are given in [the section proof](section.md).
Throughout the polynomial programs, the variables y, v, a, b, s, u, z
are $Y,t,a,b,s,U,V$. The original X153 chart uses c, m, K for
$r,\ell,W$. The variables a, b, c, d of X152's raw jet code are
instead the first and second cosine-sine pairs.
