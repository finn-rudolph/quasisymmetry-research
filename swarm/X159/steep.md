# Torsion faster than both tilt and curvature rate

**Lemma T (CLAIM).** In the remaining situation of [Theorem B](bounded.md),
use a place above $\xi=\infty$ over generic $k$, so that $X$ has a pole.
Take a positive rational power $\rho$ of $\xi$ of the larger growth of
$X,p$. Then $T=O(\rho)$.

## Differentiation conventions for the rest of the proof

Use [the lower variables](chart.md). Our field is finite over
$\mathbb C(k,\xi)$. Coefficients of Puiseux expansions in the inverse
clock are algebraic over $\mathbb C(k)$, and
$$
 D=(p-X)E+In\,\xi\partial_\xi,\qquad E=k\partial_k .
$$
This holds on the algebraic extension by uniqueness. Thus
$\partial=D/\rho$ preserves orders and on coefficients at any one
order induces $(P-Z)E$, where $P=\lim p/\rho,Z=\lim X/\rho$.
In particular $\partial\log \rho=O(1/\rho)$ has zero residue.
The logarithmic derivatives of $p\pm iT$ give
$\alpha,\beta=O(\rho)$ even when the norm cancels.
Here and throughout a logarithmic derivative is just the indicated
quotient.

## Leading comparison

Suppose $T\gg\rho$ in valuation size. Use these variables just in
this lemma, writing $u$ for the normalized velocity.
$$
 u=p/\rho,\quad x=X/\rho,\quad t=\rho/T,\quad
 z=nT/(K\rho^2),\quad a=\alpha/\rho,\quad
 B=\beta T/\rho^2,\quad S=(D\beta)T/\rho^3,\quad
 F=d/(T^3\rho^2),\quad H=Fxu/z .
$$
Riccati gives $z=O(x)$, with $1/\rho=Ktz/n$.
The equation for $Dp$ bounds $B$, hence $S$ is bounded too.
The rows $C_{32},Q_3$ on the polar flow bound $F,H$ in that order.
Indeed the first has the sole degree-two addition $-d/2$ and
the second, scaled as $t^2 K Q_3/(G\rho^4)$, has just the extra
potentially unbounded term $2H/(1+t^2u^2)$ once $F$ is bounded.
The cosine has the size of the sine.

Use the same letters for residues when taking leading equations.
The flow and quartic give
$$
\begin{aligned}
 \partial x&=x^2+2z,& \partial u&=au-B,&
 \partial a&=x(u+a)/2+2ua-2a^2+3z/2,\\
 \partial z&=(a-2u+2x)z,&
 \partial F&=-3aF,& F&=-10z-5x^2-13xa,\\
 B&=-4u^2+7ua-8a^2+5ux/2+21x^2/8+13xa/4+F-H/4,\qquad
 &&Hz=Fxu .
\end{aligned}                                                     \tag{1}
$$
In fact the $D\alpha/\rho^2$ formula has error $O(t^2)$.
For $D^2\beta/(T\rho^2)$ the constant term is
$-5z-5x^2/2-13xa/2-F/2$, with error $O(t^2)$, whereas the
left side is itself $O(t^2)$. Here the statements about errors
use the actual normalized variables before taking residues.

The following small exact checks and the polynomial expansions use
[steep.py](steep.py), [transcript](steep.txt), which starts with
[X152's disk flow](../X152/rates.py). It uses p for $u$ and W,W1
for $B,S$.

* If $z\ne0$, then $x\ne0$. Normalize $x=1$ by dividing $u,a$ by
  $x$ and $z,F,H$ by $x^2$. Divide the field by $x$ and subtract
  $(1+2z)$ times the weight Euler field from the derivatives of
  these ratios. Eliminate $F,H$ from (1). The consistency of
  $\partial F$ is a linear equation $A u+B_*=0$ with coprime
  $A,B_*$ in $a,z$. On $A=0$ those two ratios are therefore constant.
  Otherwise differentiate that equation and substitute $u=-B_*/A$.
  The resulting numerator and its derivative along the projected
  field have no common factor off $zA=0$. Again $a,z$ are constant.
  The $z$ equation now gives $u=(a-4z)/2$. The three remaining
  equations for constant ratios have no solution with $z\ne0$.
* Suppose $z=0,x\ne0$. At $u=0$ the first two derivatives of the
  $F$ equation using $\partial u=0$ give coprime polynomials
  in $a/x$. For $u\ne0$, $F=0$ gives $a=-5x/13$, and the $a,u$
  equations determine constant $u/x$ and nonzero constant $H/x^2$.
  They fail $2u-4a=2x$, required by taking the logarithmic derivative
  of the actual $H$ in its definition.

## The remaining comparison

Now $Z=0$, $P\ne0$, $x,z,F$ have zero residue and $\partial=P E$
on coefficients. Write $m=E\log P$, $l=a/P$ in residue notation.
Then $l=E\log T_0$ for the leading coefficient $T_0$ of $T$ and
$$
 m=4-6l+8l^2+H/(4P^2),\qquad El=(2-2l-m)l .
$$
If the residue of $H$ is nonzero, $z/x$ tends to zero by $F\to0$.
Consequently $\partial\log x$ has zero residue by Riccati, giving
$E\log(H/P^2)=2-4l-m$. At $k=0$ the functions $m,l$ have rational
limits. If $l$ has nonzero limit then $m$ tends to $2-2l$ in
limit notation. Thus $H/P^2$ has finite nonzero limit, since
$2-4l+8l^2$ has no rational root. But this would require $2-4l-m$
to tend to zero. Hence $l$ tends to zero, and $m$ tends to 4 or 2.
If $l$ were nonzero as a function its positive order at zero
would equal the limit of $2-2l-m$, impossible. So $l=0$.
It follows that $T_0$ is constant, $H/(KP)$ is constant and
$$
 P=P_4 k^4+P_2 k^2,\qquad H=-8P_2 k^2 P
$$
for constants $P_2,P_4$. This includes zero residue of $H$.

Return to the actual small quantities. The coefficient of $t^2$
in the $D^2\beta$ equation at $x=z=F=a=0$ gives
$$
 0=-5z-5x^2/2-13xa/2-F/2+t^2 C+o(t^2),
\quad C=-2P S_0+2B_0^2-P E S_0,                            \tag{2}
$$
with $B_0=-P E P$ and $S_0=P E B_0$. Indeed the full left side
$D^2\beta/(T\rho^2)$ divided by $t^2$ tends to $P E S_0$.
At $k=\infty$, $C\sim 6m_*^2(1+m_*)P^4$ for $m_*=2$ or $4$,
the degree of $P$.

Divide $z,x^2,xa,F,t^2$ by a common power of $\rho$ of the largest
size in this list. Use brackets for the resulting coefficients.
At least one is nonzero. The equations give
$$
 E[z]=-2[z],\qquad E[x^2]=E[F]=E[t^2]=0,\qquad
 E[xa]=2[xa]+[x^2]/2 .
$$
For example $x\partial a$ uses (1) with errors $O(xt^2)+O(xa/\rho)$,
and $a\partial x$ is negligible. Thus $[xa]=A_2 k^2-[x^2]/4$.
In (2) the degree of $C$ forces $[t^2]=0$, then $[z]=A_2=0$.
Consequently $[x^2]\ne0$, $a\sim-x/4$, $F\sim-7x^2/4$ and
$z,t^2=o(x^2)$.

Next put $a'=a+x/4,\ F'=F+7x^2/4$. Repeat the comparison for
$z,x^3,xa',F',t^2$. Now
$$
 E[z]=-2[z],\qquad E[x^3]=E[t^2]=0,\qquad
 E[xa']=2[xa'],\qquad P E[F']=35[x^3]/16 .
$$
Indeed in $\partial a'$ the pure quadratic terms at $a=-x/4$
cancel, and in $\partial F'$ they give
$-3aF+7x^3/2\sim35x^3/16$. Here
$\partial\log T=a+O(t^2)$, and $1/\rho=O(tz)$ suffices for all
clock errors, including $\partial\log d$. Apply $E$ to (2) at
the comparison size, where its first four terms combine as
$-5[z]-13[xa']/2-[F']/2$. This gives
$$
 0=10[z]-13[xa']-35[x^3]/(32P)+[t^2] E C .
$$
The two growing powers at infinity force $[t^2]=[xa']=0$.
Then $[x^3]$ and $[z]$ must both be nonzero or all entries vanish.
Since $[z]$ is proportional to $k^{-2}$, $P=P_2 k^2$.
But $[z]=7[x^3]/(64P)$ forces the residue of $H=Fxu/z$ to be
$-16P^2$, whereas it must be $-8P^2$. This proves the lemma.

Reproduce from the root with

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X159 -u swarm/X159/steep.py
~~~

