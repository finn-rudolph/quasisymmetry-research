# Bounded tilt and dimension three

**Theorem B (CLAIM with exact internal checks).** Assume the finite
disk test in [the brief](BRIEF.md), in particular the first transported
pair vanishes and the second does not. At every real formal germ the
axial differential field has transcendence degree **two**. In that
field above generic $k$ the tilt $X=-n\sigma$ has a pole at **every**
place over either endpoint of $\xi=e^{inl}$. The statement permits
both cubic and both quartic pairs with the actual reconstructed
shapes.

## Proof

Use [X152's accepted reductions](../X152/REVIEW.md). In particular
[J](../X152/global.md), [L](../X152/mixed.md) and the dimension
argument [F](../X152/components.md), [G](../X152/directions.md)
give transcendence degree two or three. The variables $k,\xi$ are
independent and so are $k,X$ by [S](../X152/transcendental.md).
The full state is algebraic over $k,\xi$ in dimension two and over
$k,X,\xi$ in dimension three, and is finitely generated since the
polar flow closes. Here $\xi$ and $u=e^{il/g}$ are algebraic over
each other, using $w$ rational and nonzero. We use a growing choice
of $\xi$, allowing the reciprocal to cover both endpoints. Write
$D\log\xi=In$, $I^2=-1$. Equivalently one direction follows from
the other by reality.

Use $K=k^2,p=D\log k+X,T=\tau-I_2+n/K,G=p^2+T^2$. Take a place
above $\xi=\infty$ over generic $k,X$ in dimension three, or over
generic $k$ with bounded $X$ in dimension two. By X152
[T](../X152/vertical.md) and S respectively, $p$ has a pole,
$T/p\to-j$ for some $j^2=-1$, and
$$
 X\longrightarrow s_0+jn/K.
$$
In dimension three $s_0$ is an independent residue variable. In
dimension two it is a complex constant. The residue derivation for
$\delta=D/p$ acts on $k,s_0$ by $Ek=k,Es_0=0$, using
$E=k\partial_k$. In particular both $G,p$ are nonzero in the field,
$G$ also by reality.

### Including the exceptional shifted tilt

Use [X152 U](../X152/signed.md) with its first pair absent. To avoid
a collision with [our chart](chart.md), denote the leading velocity
there by $P$. Thus for a positive power $\rho$ of $\xi$,
$p\sim \rho P$, and $\gamma\in[0,2)$ is the maximum of zero and the
growth exponent of $G$ in $\rho$. Put $g=\lim G/\rho^\gamma$ and
$H=K$ at $\gamma=0$, zero otherwise. For $s_0\ne-In$ that theorem
gives
$$
 d=o(\rho^{\gamma+3}),\qquad
 \begin{cases}
 g=C\ne0,\quad P=B/K &\gamma>0,\\
 g=C-K/4,\quad P=B(K-4C)^{e/2}/K,\quad e=0,1,2 &\gamma=0,
 \end{cases}                                                     \tag{1}
$$
where $EB=EC=0$, $B\ne0$. The degree-three bound in U is valid
with both harmonics simultaneously.

Here is the extension needed for $s_0=-In$. All monomial bounds,
pivots and the first integral of U §1 remain unchanged. Its variable
$Z$ is now zero. With $d_*=\lim d/\rho^{\gamma+3}$ write
$$
 v=EP/P,\quad F=d_* /(jP^3),\quad L=g+H/4,\quad EL=W=b_* K/P
$$
with $b_*$ constant. If $d_*=0$, U's proof without the first pair
uses no nonzero $Z$ and gives (1). Suppose $d_*\ne0$. At a place
over $k=\infty$ of this coefficient curve put $P\sim B k^m$ so
$v\to m$ and all positive Euler derivatives of $v$ tend to zero.

For $m>0$, $H=K$ is impossible in $\mathcal C$ of U. With $H=0$,
$g=L\ne0$, and $W\ne0$ is necessary because a nonzero constant
$L$ alone dominates $\mathcal C$. The constant term of $EL$ excludes
$m=2$. As in U, $L\sim W/(2-m)$ and $\mathcal C$ forces $m=2/3$.
There $\mathcal N/L$ tends to $-4096/243$ since $F$ and the cubic
term divided by $P^5$ are lower. For $m=0$ the integral of
$\mathcal C$ in U §1 would make $P^2F/2$ an Euler derivative with
nonzero constant term, impossible.

For $m<0$ and $W\ne0$, $L\sim W/(2-m)$ has exponent $2-m$ and
$F$ has exponent $-3m$. Above $m=-1$, $\mathcal C$ forces $m=-2$
or $2/3$ from its $L,W$ terms, and below $-1$ the $F$ term alone
dominates. At $-1$ one has $W\sim3L,\ F\sim-20L$ and
$\mathcal M/L\to-112$. If $W=0$, $L$ is constant. This requires
$H=K$ for balance in $\mathcal C$. If $-3m<2$ its $H$ coefficient
$-m(m+1)(m+2)/2$ is nonzero, and if $-3m>2$ the $F$ term alone
dominates. The only additional possibility is
$$
   \gamma=0,\quad m=-2/3,\quad g=C-K/4,\quad F\sim 8K/27 .          \tag{2}
$$
The two equal-size substitutions are checked by
[exception.py](exception.py), [transcript](exception.txt) using
the original signed formulas. We need only the indicated limits.

### The second place and the section

Take the coordinates of [the chart](chart.md) and its algebraic
image closure. At our place $r=h=x=0$ in the residue, $t=1$,
and the other coordinates are bounded over generic $k$. Specifically
$$
 Y=\begin{cases}0&\gamma>0,\\ K/g&\gamma=0,\end{cases}\qquad
 a=\frac{Eg}{2g},\quad \lambda=v,\quad b=a-v,\quad s=Eb+vb
$$
in residue notation. These follow by logarithmic differentiation
with $\delta$, which preserves orders. The growing oscillator
coordinates $U,V$ have residues zero in (1), and in (2) they are
both $-F/g$ by the exceptional shift. The decaying coordinates
vanish. Now let $k$ go to infinity on this coefficient curve.
The limit point belongs to the image closure, since both residue
steps preserve polynomial identities in these coordinates. All
coordinates have limits, with $\ell=0,X=s_0$. By (1) or (2) this
gives respectively the following points of [Lemma S](section.md).

|case|point|
|---|---|
|$\gamma>0$|$P$|
|$\gamma=0$ in (1)|$B_{3-e}$|
|(2)|$Q_*$|

In dimension three the displayed section point has the free
coordinate $s_0$, so by algebraic closure we may take any complex
value outside the three exceptional values of [Lemma F](fast.md).
In dimension two Lemma S works for every $s_0$. Thus in both cases
Lemma S gives a contradiction. This proves Theorem B. It uses the
accepted X152 results through U but does not depend on a proposed
lift in W or the pilot in this lane.

Reproduce the extra leading-term test from the root.

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X159 -u swarm/X159/exception.py
~~~
