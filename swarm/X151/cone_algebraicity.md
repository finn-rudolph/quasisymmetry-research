# Algebraicity from a cone relation

**Theorem G.** Suppose the real branch through level 5 holds on a
moving subarc with $G=p^2+T^2=g k^2$, $g>0$ constant. Then on a
smaller subarc the whole orbit is algebraic over $k$. For analytic
germs this conclusion holds on the germ. This requires no prior
relation between torsion and curvature. It does not itself give the
zero-residue hypothesis (F2) of [Theorem F](norm_cone.md).

Use the notation of [Lemma E](pole_edges.md), in particular the rows
$C,M$ and profile $d$, and use (F1) of [Theorem F](norm_cone.md).
Analyticity follows from the polar chart since $G>0$.
If $p$ is algebraic over $k$, so is $T$, and [Theorem A](algebraicity.md)
applies. Otherwise we can solve (F1) for $W$. Its coefficient after
using $Dp=(p-x)p-WT$ is $-2e k^2 T-4ng$ with $e=1+4g$.
Identical vanishing would itself imply algebraic $T$.
Thus $Dp,DT$ are rational in $p,T,k,x$ and polynomial in $x$ of
degree at most two. Write
$$
 \Lambda=(d+12g)/(2e),\qquad \epsilon=1/p,\quad y=x/p,\quad
 \partial=\epsilon D.
$$
For $\Lambda=0$ the degree in $x$ of $Dp,DT$ is at most one.

## Expansion at a generic curvature

Take $p$ to infinity over $\mathbb C(k)$ and choose the square-root
branch $T/p\to-J$ with $J^2=-1$. Put
$z=(I^2-3JB)/(e k^2)$. For formal bounded $y$ the limiting values are
$$
 \frac{Dp}{p^2}\to w=3y-\Lambda y^2-2zy,\quad
 \partial y\to y(y-w),\quad
 \partial z=-2(1-y)z,\quad
 \partial\epsilon/\epsilon\to-w .
$$
For the leading $Dp$ equation use (F1) and $W=O(p)$.
Here these are evaluations of rational functions in the formal
variable $y$. In particular $\partial$ on coefficients is
$(1-y)E$, $E=k\,d/dk$.

The scaled rows $p^{-3}C/(J k^2),p^{-4} M$ have regular coefficients
in $\epsilon$ and are polynomials in $y$. Indeed $R=p+JT$ and
$q=p-JT$ have leading terms $2p$ and $g k^2/(2p)$, respectively.
The pole weight bounds $3,4$ in [Lemma E](pole_edges.md) apply
formally to the signed jets, since $D$ raises the $p$ weight by
at most one. The degrees in $y$ are at most $6,8$ respectively,
or $3,4$ if $\Lambda=0$. For these bounds give $x$ weight one
and $D^jp,D^jT$ weight $2j$ (or $j$ if $\Lambda=0$) in the full
rows. The total derivative raises the degree by at most two (or one).
Thus this computation also bounds powers at unbounded $y$.

Call the constant coefficients in $\epsilon$ of the scaled rows
$C_0,M_0$. [cone_lead.py](cone_lead.py) computes them using
the leading jets only. For example, for $D^jR/p^{j+1}$ start with
$2$ and apply, successively,
$$
 y(y-w)\partial_y-2(1-y)z\partial_z+(j+1)w .
$$
For $D^jq/(g k^2 p^{j-1})$ start with $1/2$ and replace the last
term by $(j-1)w+2(1-y)$. The full polynomials are in
[the exact transcript](cone_alg.txt). We need
$$
 [y^6]C_0=-2\Lambda^3g,\quad
 [y^4]M_0\big|_{z=\Lambda=0}=-45g,\quad C_0(0)=-2e .
$$
The first two leading coefficients show that at least one row gives
a nonzero polynomial over $\mathbb C(k,p,T)$ for $y$. They also show
that on passing to a Puiseux extension at $\epsilon=0$, the
corresponding leading coefficient is a unit. Here if $\Lambda=0$
use $M_0$ since $z\to0$ as $k\to\infty$. Therefore $y$ is algebraic
over $\mathbb C(k,p,T)$ and its Puiseux expansion is bounded.
This argument includes the case $I=B=0$.

## A stationary limit with the wrong sign

Let $y_*$ be the residue at $\epsilon=0$, algebraic over $k$.
As in [Theorem A](algebraicity.md), uniqueness of the extension of
derivations to separable algebraic fields justifies the coefficient
equation
$$
 (1-y_*) E y_*=y_*^2(-2+\Lambda y_*+2z).
$$
It holds since $\partial\epsilon/\epsilon$ is regular. Also
$C_0(y_*)=M_0(y_*)=0$. Take any place over $k=\infty$ in the
residue field. The same leading coefficients make $y_*$ bounded,
so $E y_*\to0$. Thus $y_*$ tends either to zero or to $2/\Lambda$.
The former is impossible by $C_0(0)=-2e$ at $z=0$. This also excludes
$\Lambda=0$. At $y=2/\Lambda$, $z=0$, the two equations after
multiplication by $-\Lambda^2,-\Lambda^4/4$ read
$$
\begin{aligned}
 0&=(8\Lambda^2-24\Lambda-48)g+2\Lambda^2-3,\\
 0&=(32\Lambda^4-128\Lambda^3-108\Lambda^2-24\Lambda+36)g
      +8\Lambda^4-8\Lambda^3-9\Lambda^2+6\Lambda .
\end{aligned}
$$
Their resultant in $g$ is
$12(\Lambda-1)(4\Lambda^3+30\Lambda^2+21\Lambda-9)$.
The three cubic roots lie in $(-7,-6),(-1.14,-1.13),(0,1)$
by strict sign changes. On each interval and at $1$, the first
equation gives $g<0$, impossible. This finishes the proof.

Run  `SW_MEM_GB=2 swarm/sw run X151 swarm/X151/cone_alg.py`
from the root. [Checks](cone_alg.py) · [Output](cone_alg.txt).
Evidence is a written proof and exact arithmetic, internally checked.
