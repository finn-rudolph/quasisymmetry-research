# Four bilinear equations at a dominant tilt

**Lemma M (CLAIM, exact internal checks).** Use a clock pole over
generic $k$ in [Lemma P](large.md). Let $\gamma$ be the growth
exponent of $G$ in $\rho$, where $X\sim\rho B/k$ for $B\ne0$.
Suppose $\gamma\ge0$. Write $g=\lim G/\rho^\gamma$, nonzero, and
let $r_\pm$ be the leading coefficients of $p\pm iT$ at their
own orders. Then
$$
 g=C+M k^2,\qquad
 M=0\ \ (\gamma>0),\quad M=-d_{\rm prof}/12\ \ (\gamma=0).
$$
One of $r_\pm$ is constant and the other is $g$ divided by that
constant. In addition
$$
 d=o(G X^3),\qquad (p-In)d=o(G X^3).
$$
This lemma concerns the normalized lower quantities and permits all
later transport in the brief.

## Extracting the bilinear rows

Write $v=-E=-k\partial_k$. Now $D/X$ preserves growth and induces
$v$ on coefficients. For a jet of either signed component its leading
coefficient after division by $X^m$ and its own growth scale is
$(v+m-1)\cdots(v+1)v$ on its initial coefficient, at jet order $m$.
This follows by $\lim DX/X^2=1$ and $(D/X)\log\rho\to0$.

Take $Q,C,KM,N$ in the row convention of [X152 J](../X152/global.md),
where in this paragraph $M$ denotes the reduced quartic. Divide by
$\rho^\gamma$ and by $X^2,X^3,X^4,X^5$ respectively. For the
particular terms only the highest weights with each jet of order
$m$ assigned weight $m$ and $X$ weight 1 can contribute. Indeed
let $L\ge l$ be the two growth exponents of the signed components,
so $L+l=\gamma$ and $L<1$. For a monomial of weight $e$ in a row
of bound $b$, containing $r,s$ jets of the bigger and smaller signed
variables respectively, [X153 G's two bounds](../X153/G_algebraic.md)
give $e\le b$ and $e+r-s\le b$. Also use the ordinary jet degree bound
$e+r+s\le b+2$, from the fixed-curvature bounds of the same rows
(degrees $4,5,6,7$). The growth in excess of $b+\gamma$ is
$$
 \tfrac{L+l}2(e+r+s-b-2)
 +\tfrac{L-l}2(e+r-s-b)+(1-L)(e-b).
$$
Thus it is negative for $e<b$. At $e=b$ the top rows have only paired
bilinear terms and profile constants.

Put $U' = d/(X^3\rho^\gamma)$. In these weights $C$ bounds $U'$.
In $KM$ the [explicit change](../X152/transfer.txt) after scaling
is $2K(p/n-I)U'+o(1)$, using $c/d\to I$ and $p,T=o(X)$.
This bounds $pU'$ as well. In the last row even $p^2U'/X$ now
tends to zero. The terms with $Dp,DT$ obey the same estimates
because $D/X$ preserves order. Only $4K U'Dp/(15nX)$ survives
from degree two. We retain the direct cubic in this row.

Define
$$
 U=\lim d/(\rho^\gamma X^3),\qquad
 A=\lim K (p/n-I)d/(\rho^\gamma X^3).
$$
Then $U$ is a constant times $k^3$. The addition in the last row
from the second pair is $4(v+5)A/15$, since differentiating the
factor $K/X^3$ gives $-5$ in the limit. This statement still holds
when $p-In$ has a zero, by order preservation and the bound on $U$.
Use
$$
 \mathbf r=((r_++r_-)/2,(r_+-r_-)/(2i)),\quad
 W=\det(\mathbf r,v\mathbf r),\qquad J=v\mathbf r\cdot v\mathbf r .
$$
The two components of $\mathbf r$ in this formula combine the
separately normalized signed factors. This works because all the
bilinear terms pair opposite signs. In particular
$\mathbf r\cdot\mathbf r=g$,
$$
 gJ=(vg/2)^2+W^2,\qquad W/g
   =(v\log r_+-v\log r_-)/(2i) .
$$

Use $D_0=d_{\rm prof}$ when $\gamma=0$ and zero otherwise.
The four equations are
$$
\begin{aligned}
 0&=2v(2v+1)g+D_0 k^2,\\
 0&=(v+2)(v+7/2)W+U/2,\\
 0&=(v+3)(2v+7)J-15v(v+2)g/2+2A,\\
 0&=\tfrac2{15}(v+5)(2v+7)(3v+16)J
      -v P(v)g/180+11D_0 k^2/12+\tfrac4{15}(v+5)A+B_5 ,
\end{aligned}                                                      \tag{1}
$$
where $P(v)=26v^4+277v^3+1276v^2+3782v+5250$ and $B_5$ is
the possible direct cubic. If that source has strictly higher
growth there is an immediate contradiction. Otherwise $B_5$ is
a constant times $k^5$, killed by $v+5$.

[dominant.py](dominant.py) extracts the top terms from the raw
jets in X152's disk engine. [balances.py](balances.py) converts to
ordinary powers of $v$ and groups the dot products by the product
rule, giving (1) ([transcript](balances.txt)).

## Comparing powers on the coefficient curve

The first two equations integrate to
$$
 g=C+L_0 k^{1/2}+M k^2,\quad M=-D_0/12,\qquad
 W=W_2 k^2+U+W_7 k^{7/2}.
$$
Subtract $2(v+5)/15$ times the third row from the fourth.
The coefficient operator on $J$ is
$2(v+5)(2v+7)(2v+13)/15$. The remaining terms from $g,D_0$ sum
to $27L_0 k^{1/2}/4$. In particular $B_5=0$ since the Euler
operator on $J$ cannot produce a nonzero term of degree 5 in a
Puiseux expansion. Therefore
$$
 J=-5L_0 k^{1/2}/32 + J_7 k^{7/2}+J_{10} k^5+J_{13} k^{13/2}.
$$
These integrations can all be done term by term on a Puiseux
expansion at zero. They give identities on the coefficient curve.

Compare the coefficient of $k$ in $gJ=(vg/2)^2+W^2$.
It gives $-5L_0^2/32=L_0^2/16$, so $L_0=0$. The coefficient
of $k^4$ gives $M^2+W_2^2=0$. The logarithmic derivatives defining
$W/g$ stay bounded at infinity, hence $W_7=U=0$. Now $J=0$,
and (1) forces $A=0$. As $(v r_+)(v r_-)=J$ one of the two
leading signed coefficients is constant. This proves the lemma.

Reproduce from the root with

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X159 -u swarm/X159/balances.py
~~~

