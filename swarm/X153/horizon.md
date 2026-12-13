# A compactification at large tilt

**Lemma H.** Fix complex profile constants, $n=\nu\ne0$. Let $S$ be the
irreducible orbit closure of a germ on the regular chart $kG\ne0$
in [the brief](BRIEF.md), through at least level four.
Use $x=-n\sigma$, $p=P$, $T=T_q$, $G=p^2+T^2$. On the open set $x\ne0$
let
$$
 \alpha=DG/(2G),\qquad \beta=(pDT-TDp)/G,\qquad
 (u,v,a,b,s,c)=(p/x,T/x,\alpha/x,\beta/x,D\beta/x^2,1/x).
$$
Here $s$ is a scaled jet. Suppose at some place of the function field
of $S$ the residue of $k$ is transcendental over $\mathbb C$,
$1/G\to0$ and $u,v,a,b,s,c\to0$. Then $\dim S\le2$.
If equality holds, the compactification below contains at least one
of the four explicit curves (H1) and (H2). These boundary curves need
not lift to solutions on the regular chart.

The argument uses no assumption of transverse flow at a divisor, no
real sign, and no genericity of the profiles. The evidence is a written
argument and exact rational calculations, internally checked.

## Chart and boundary

Let $D$ denote arclength differentiation. Use the [polar
flow](../X151/polar.py) from the equations in the brief. Indeed
$Dp=\alpha p-\beta T$, $DT=\alpha T+\beta p$, and $Q_2$ solves for
$D\alpha$ with coefficient $8G/3$. After total differentiation with
this substitution $C_{32}$ solves for $D^2\beta$ with coefficient $-G$.
We impose $Q_3$ on this flow. Equivalently before the last substitution
one can add $2x(DC_{32}-2p C_{32})/n$ to avoid higher derivatives.
This realizes a rational vector field of dimension seven including $k$.
The original jets are recovered by differentiating $p,T$ on the flow.

Set
$$
 d=2-4b_{20}+2b_{02}-\mathrm{pp},\qquad
 \Pi=(12b_{02}-12b_{20}+2-d)b_{11}+4(c_{21}-c_{03}),
$$
$$
 \ell=k^{-2},\quad y=k^2/G,\quad w=\Pi c k^4/(nG),\qquad
 \delta=D/x,\quad \lambda=Dx/x^2=1+2ncv\ell+n^2c^2(1-\ell^2).
$$
In $(u,v,a,b,s,c,y,\ell,w)$ the necessary equations become polynomial.
The image closure $Z$ is irreducible of the same dimension, since only
a square root to recover $k$ is needed. It is invariant under $\delta$
by differentiating identities of the germ. In particular
$$
 c^2=\ell y(u^2+v^2),\qquad n\ell w=\Pi c y,\qquad
 n^2\ell w^2=\Pi^2 y^3(u^2+v^2),
$$
$$
 \delta c=-\lambda c,\quad \delta\ell=2(1-u)\ell,\quad
 \delta y=2(u-1-a)y,\quad \delta w=(4u-4-2a-\lambda)w.
$$
[compact.py](compact.py) and [horizon.py](horizon.py) give the other
components and the residual $R=k^2 Q_3/(Gx^4)$ exactly. To check
polynomiality, retain $m=1/G$, $z=nc/k^2$ and $k^2$ first, and replace
positive powers $G/x^2$ by $u^2+v^2$. Next set $m=\ell y,z=nc\ell$.
Replace any $c^2/\ell$ by $y(u^2+v^2)$. The one remaining term with
negative exponent of $\ell$ is $-3w/4$. No division by a new
profile or velocity occurs.

The place in the lemma puts the full $\ell$ axis in $Z$, as the
residue is transcendental. Thus $Z$ passes through the origin.
The hyperplane $\ell=0$ cuts it properly there, with local
dimension $\dim Z-1$. On the reduced intersection $c=0$, and
$w y (u^2+v^2)=0$ by the relations above (for $\Pi=0$ one has $w=0$).
It suffices to classify invariant germs through the origin of the
boundary system at $\ell=c=0$ satisfying this product and $R=0$.
The reduced intersection is invariant. For instance the local analytic
flow preserves $Z$ and the hyperplane, hence their intersection with
its reduced structure.

Here are all possible positive-dimensional irreducible germs. In
each formula $j=\pm i$.
$$
 \begin{split}
 &y=w=0,\quad v=-ju,\quad a=-u/(1+4u),\quad
 b=j(a+2u),\quad s=j(\delta a+a-4u^2),\quad
 \delta u=-u-2u^2 . \tag{H1}
 \end{split}
$$
$$
 u=v=w=0,\quad a=dy/12,\quad b=j a,\quad
 s=-j a(1+2a),\quad \delta y=-2(1+a)y . \tag{H2}
$$
For $d=0$ the two signs in (H2) coincide.

## Why a series test suffices in arbitrary dimension

On the boundary, $\delta$ has the first components
$$
 \delta u=(a-1)u-bv,\quad \delta v=bu+(a-1)v,\quad
 \delta a=\tfrac12(u-a)+2ua-2a^2+
             y(3u/4-ua/4+vb/4-d/8),\quad \delta b=s-b.
$$
The linear part of $\delta s$ is $-5(v+b)/2-9s/2$.
The linear part of $R$ is $-45(u+a)/2+15dy/8-3w/4$.
The exact other terms are obtained in [horizon.py](horizon.py).
Only $d$ and one further profile polynomial $h$ occur in the boundary
equations. The latter occurs as $h y^2(u^2+v^2)$ in $R$.

Use the formal flow variable $t$ with $\delta t=-t$. There is a
six-parameter series solution of the boundary vector field before
imposing $R$, with no $t^{1/2}$ mode. The free coefficients are
$$
 [t](u,v)=(A,B),\quad [t^2](b,y)=(W,Y),\quad
 [t^{7/2}]b=J,\quad [t^5]w=C .
$$
Here $J$ is a variable of the recurrence, unrelated to the sign $j$.
The $t^r$ equation uses $r$ plus the linearization at zero. Solve
$u,v,y,w$ first, then $a$, then $b,s$, whose determinant is
$(r-2)(r-7/2)$. The resonant equations match identically, checked
by substitution through $r=12$ in [hseries.py](hseries.py).
There are no later resonances. Each coefficient is homogeneous in
$(A,B,W,Y,J,C)$ of weight $r$ for weights $(1,1,2,2,7/2,5)$.
Thus setting $t=1$ defines a formal map $F$ of these six variables.
Its linear projection to $(u,v,b,s,y,w)$ is invertible, with
$b=-B+W+J$, $s=-W-5J/2$, the other four given by $A,B,Y,C$.
The map intertwines the negative weighted Euler field with $\delta$.

Adjoin the coordinate $q=a-F_a$ above the six projected coordinates.
Since the graph is invariant, $\delta q=(-1/2+O(1)_{+})q$, where
$O(1)_{+}$ has zero constant term. This follows also from the
linearization, since the projected equations have no linear $a$ term.
In the completed local ring of any invariant germ satisfying $R=0$,
the maximal ideal is generated by the six projected coordinates.
Indeed the derivative of $R$ in $a$ at zero is $-45/2$.
On each positive-degree graded part for that ideal the eigenvalues
of $\delta$ are among the negatives of sums of the six weights, since
the projected linearization acts that way on the generators.
If $q$ had a first nonzero graded part it would have eigenvalue
$-1/2$, impossible. So $q=0$ in this completion.

The remaining ideal is now invariant under the weighted Euler field.
Consequently every homogeneous part of $R\circ F$ vanishes in the
quotient. To see this, truncate modulo an arbitrary power of the
maximal ideal and project onto the desired eigenspace by a
polynomial in the Euler field. Then pass to the limit. The same
argument imposes $CY(A^2+B^2)=0$. This proves necessity of the
series conditions without assuming the starting object a curve.
All dimension and support statements descend from completion by
faithful flatness.

## Exact finite classification

Run the following from the repository root.
```sh
SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_horizon.py
```
[Check](verify_horizon.py) · [transcript](verify_horizon.txt) ·
[series](hseries.py) · [systems](testhor.py) · [last chart](noniso.py).

Write $r_i=[t^{i/2}]R$, $g=A^2+B^2$. Use $i\le24$.
The first terms include $r_9=123BJ/8$, $r_{11}|_{B=0}=20WJ$.
The coefficient of $C$ in $r_{10}$ is $-3/4$. Solve it and call
the substitution $C_0$. After this, remove from each row the
multiple of $r_{12}$ given by its $h$ coefficient divided by $Y^2g$.
This is an exact polynomial division and $[h]r_{12}=Y^2g$.
Call the resulting rows $S_i$. They are necessary even if $Y^2g=0$.
On that locus retain $r_{12}$ as well.

* For $Y=0$, scale $A=1$ if nonzero. The basis is
  $(J,6B+W,W^2+36)$. At $A=0,B=1$ the ideal is the unit ideal.
  At $A=B=0$ the basis is $(J^2,WJ,W^2)$.
* For $Y\ne0,g=0$, if $A\ne0$ scale $A=1$, so $J=0$ and the
  equations with an inverse for $Y$ generate the unit ideal.
  If $A=B=0$ scale $Y=1$. The basis gives $J^2=0$, $144W^2+d^2=0$.
* For $Yg\ne0$, require $C_0=0$. If $J\ne0$, set $B=W=0$
  and $Y=1$ with an inverse for $A$. The basis is $1$.
  Otherwise put $J=0$ and replace $Yd$ by $D$ in the rows and
  $C_0$. All occurrences of $d$ are covered. Use $i\le22$.
  If $A=0,B=1$ this gives $1$. Otherwise take $A=1$.
  Reduce all rows except $r_8$ by that monic quadratic in $W$.
  Multiply $r_8$ by $B^2$. The resulting equations are polynomial in
  $X=B^2$, $V=BW$, $Y$, $D$. The exact basis contains $(X+1)^2$,
  contradicting $g\ne0$. The last computation uses names
  $B,W,d$ for $X,V,D$.

The normalizations are by weighted homogeneity over $\mathbb C$.
The calculations use ordinary rational Gröbner bases and no inference
from modular points. Both surviving families have $C_0=0$.
Substitution verifies (H1) and (H2) are invariant and satisfy $R$.
Their series have precisely the surviving free coefficients, since on
(H1) $u=At/(1-2At)$, $B=-jA$, $W=6jA^2$, and on (H2)
$W=jdY/12$. Thus uniqueness of the recurrence identifies the
support in the completion with a subset of the stated curves. This
proves the lemma.
