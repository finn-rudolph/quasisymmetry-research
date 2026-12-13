# The new infinity cases in the transverse chart

**CLAIM.** On the compact normalization of a moving algebraic germ
from [disk.md](disk.md), at **any** pole of $k$ with $X,L_0$ bounded,
$$
 X,L_0=O(1/k),\qquad T=O(1),\qquad D_4=0,\qquad c_{30}=b_{20}/3.  \tag{B}
$$
The calculation uses all the rows through degree four, including two
outside the four reduced polynomials (2). This replaces the bounded
and divergent-spin part of the nonzero-frequency argument.

Use $D=L_0 k\,d/dk$. Let $e\le0$ be the larger of the exponents
of $X,L_0$ as powers of $k$. Write $X_*,Y$ for their amplitudes
at that power, allowing zero. For $T$ use its growth exponent $c$
when positive and the weak bound $c=0$ otherwise. Write $Z$ for
the corresponding amplitude. In initial coefficients a jet of order
$i$ of a function of amplitude $F$ and power $z$ at nominal power
$z+ie$ is
$$
 FY^i\prod_{j=0}^{i-1}(z+je).
$$
The same rule with an exact lower exponent for $L_0$ is unnecessary
when $Y=0$. From
$$
 T=1/(2K)+K(DX-X^2)/2
$$
we have $c\le 2+2e$ if $c>0$, with equality requiring
$Z=X_*(eY-X_*)/2\ne0$. When $c<2+2e$, either $X_*=0$
or $X_*=eY$. For $c=0,e\le-1$, (B) follows directly from
$M,C$ at power two. Their only terms there give
$6D_4, (3c_{30}-b_{20})/2$ respectively.

The following leading coefficients come from (2), computed on
free jets by [vbound.py](vbound.py). Give $k$ weight one, $X,p,D$
weight $e$, $T$ weight $c$ unless otherwise stated. For an affine
upper bound on a closed segment or polygon, the script checks each
vertex directly and takes the face at the vertex average for the
relative interior. This works since each monomial weight is affine.
The exceptional equalities are tested on their own faces.

## Spin faster than $k$

Let $1<c\le2$. At equality $c=2+2e$ use the two leading rows
$Q,C$ at powers $2e+2c,2e+3c$. Removing the nonzero factors
$X_*^2(eY-X_*)^2/6$ and $X_*^3(eY-X_*)^3/16$ gives
$$
 X_*^2-(23e+22) X_*Y+(40e^2+56e+16)Y^2,\qquad
 2X_*^2-(77e+70)X_*Y+(80e^2+112e+32)Y^2.
$$
Subtract twice the first from the second to obtain
$-(31e+26)X_*Y=0$, impossible since $e>-1/2$ and $Y=0$
does not solve the first.

For $c<2+2e$, the coefficient of $3Q$ at $2e+2c$ is respectively
$$
 4Y^2Z^2(e+4c)(c-e-1)\quad(X_*=eY),\qquad
 8Y^2Z^2 c(e+2c-2)\quad(X_*=0).
$$
Only $e=2-2c$, $X_*=0$ remains, hence $1<c<6/5$. In Riccati,
$DX$ dominates $X^2$ since $X$ is smaller than $L_0$.
Thus $X\sim 2Z k^{3c-4}/((3c-4)Y)$. With this new weight of $X$
take $R=C-3TQ/2$. The highest power is the larger of $6-3c,4c-2$.
The coefficients in the two open intervals are
$$
 Y^2Z(c-4)^2/4,\qquad -4Z^4(7c-5)/(3c-4)
$$
in that order. Hence they must tie at $c=8/7$.

### The tie

Use $\rho=k^{-1/7}$, so $L_0=\rho^2(Y+\cdots)$,
$T=\rho^{-8}(Z+\cdots)$, $X=\rho^4(X_0+\cdots)$.
The orders of the poles of $Q,M,N,R$ in this weak grading
are bounded by $12,14,26,18$. The nominal coefficients are
$$
 0,\quad 2(1544Y^2Z^4+147D_4)/49,\quad 0,\quad
 Z(100Y^2+1029Z^3)/49
$$
respectively. We can write $Y=\lambda^3 y$, $Z=\lambda^2 y$,
$X_0=-7/(2\lambda)$ with $y=-100/1029$ and $\lambda\ne0$.
This is just $\lambda=Y/Z$. Then $D_4$ has factor $\lambda^{14}$.
Normalize $\lambda=1$ in the next tests. Indeed giving $X,p,D,T,D_4$
the respective weights $-1,3,3,2,14$ and all else weight zero,
the leading groups have weights $10,14,17,8$. No row has
a group at a loss of one in the $\rho$ grading. At loss two the
four weights decrease by four. The Riccati equation obeys the
same rule by inspection. Thus at loss two scale each correction
by the factor of its leading coefficient times $\lambda^{-4}$,
and at earlier losses use its leading factor.

For a first perturbation at relative exponent $j$ write $A,U,V$
for the additive corrections to $X,L_0,T$ in the parentheses.
A jet with amplitude pair $f,g$ at $\rho^{-r},\rho^{-r+j}$
has derivative pair
$$
 (yr f/7,\; (y(r-j)g+Ur f)/7 )
$$
at $r-2$. At loss two include $X_0$ in the correction to $p$.
The Riccati linear part is $(-(4+j)yA-4X_0 U)/7-2V$
and at loss two subtract $X_0^2$.
The five-by-three matrix of linear parts has maximal minors with
gcd one over $\mathbb Q[j]$. Hence there is no first Puiseux
correction below two. At two, $Q,M,N$ after removing nonzero
scalars give
$$
 3200U+5600V-107653=0,\qquad
 215200U+375200V+2322649=0,\qquad
 44000U+72800V+20035463=0 .
$$
The augmented determinant is nonzero. This eliminates the tie
([vtie.py](vtie.py)).

## Spin at most linear

Let $0\le c\le1$ and $2+2e\ge c$, omitting the settled point
$(e,c)=(-1,0)$. If $e=0$ then $X_*=0$, $Y\ne0$. For $c>0$ the
coefficient of $C$ at $2+c$ is $-Y^2Z(c-4)(c+2)/4$. For $c=0$
use $N$ at power four, giving $8Y^3/15$. Thus $e<0$. The $M$
coefficient at power two forces $D_4=0$ throughout this region.

First let $c<2+2e$. For $X_*=0$ the $Q$ coefficient at $2+2e$
is $2eY^2/3$ for $c<1$, multiplied by $1+4Z^2$ for $c=1$.
In the latter case $C$ at $3+2e$ gives
$Y^2 Z(16Z^2e+7e+9)/4$ which does not vanish at $Z^2=-1/4$.

Otherwise $X_*=eY\ne0$. Put $v=1/e<-1$ and divide amplitudes
$X_*,Y$ by $X_*$, leaving $1,v$. For $c<1$, $Q$ at $2+2e$
gives $b_{20}=-v-1/2$. When $c+2e<0$, $C$ at power two fixes
$c_{30}=b_{20}/3$, then $M$ at $2+2e$ divided by $X_*^2$
is $3(v+1)(3v+2)$. When $c+2e\ge0$ the analogous normalized
coefficients of $N,M$ at $4+3e,2+2e$, divided by $X_*^3,X_*^2$,
satisfy
$$
 n_0+2m_0/15=2(v+1)^2(4v+1)/15 .
$$
Both tests give contradictions.

At $c=1$ necessarily $v<-2$. The first two rows at $2+2e,3+2e$
give
$$
 b_{20}=-v-1/2-(1+4v)Z^2,\qquad Z^2=(6+14v+9v^2)/(6+10v).
$$
Now the same normalized combination gives
$$
 -\frac{(v+2)(3v+2)(320v^4+1076v^3+1367v^2+780v+168)}
 {10(5v+3)^2}
$$
which is nonzero. The quartic has positive coefficients in $-2-v$.

### The matched powers $0<c=2+2e\le1$

Work from the original disk recurrence. It is legitimate from the
start to put $d_3=H_{31}=0$. In fact $H_{yy}(0)=1$ gives a smooth
curve of minima $y=\phi(x)=O(x^2)$ by solving $H_y=0$. Translate
$y$ by this function, preserving area, then restore the radial
covector gauge by the longitudinal translation of
[S6](../../rounds/R22/strategy/strategy.tex#L926). This preserves
the linear frame, the disk potential on the new section, and all
hypotheses. This choice can be used in all the transverse calculations.
In this gauge $H_{40}=D_4=0$ also gives $H_{50}=0$ by the extremum.
It is here that the sign of the minimum beyond the Hessian enters.

Set $u=Y/X_*$, $W=X_*^4$ and $Z=X_*^2(eu-1)/2$. In the
notation $R_{mj}=[x^{m-1-j}z^j]R_m$ compute the following nominal
coefficients by the jet rule at the start of this note. The last
column is the power of $X_*$ removed, after which the expressions
depend on the amplitude only through $W$.

| Rows | Power of $k$ | Power of $X_*$ |
|---|---|---|
| $R_{20},R_{30},R_{40}$ | $c$ | 2 |
| $R_{32},R_{42}$ | 2 | 0 |
| $R_{43}$ only at $c=1$ | $5/2$ | 3 |

For $c<1$, take $R_{32}$ first, which gives $c_{30}=b_{20}/3$.
Then $R_{42}$ gives $H_{32}=0$. The first three rows of the
table now involve only $u,b_{20},c$. Lexicographic elimination in
that order gives as its last polynomial, up to a scalar,
$$
 c(81c^5-11c^4+301c^3+225c^2+52c+4).
$$
This is strictly positive for $0<c<1$. For $c=1$ keep $c_{30}$
free. $R_{42}$ solves linearly for $H_{32}$ with coefficient six.
Eliminate it and add $1-j W(u+2)$ with fresh variable $j$, since
$X_*Z\ne0$. The five remaining equations with this inverse equation
have Gröbner basis $[1]$ over the rationals. All these computations
are from [disk.py](disk.py) alone for the actual equations, with the
specified gauges. [vmatched.py](vmatched.py) checks the bounds
at the two endpoints for the open interval (calculation at the
midpoint), and computes the endpoint separately. This proves (B).

## Global use of (B)

Suppose the finite-place conclusions of [X151 D](../X151/zero_places.md)
hold with $n=1$, and all other poles are of the types in
[fast.md](fast.md) and [linear.md](linear.md).
A linear pole has $d$ different from a fast pole and $c_{30}$
different from $b_{20}/3$ at its value of $d$. Hence if a linear
pole occurs all poles are linear. That case is settled in
[linear.md](linear.md). Otherwise put
$$
 W_0=KX,\qquad r_0=KX^2+1/K,\qquad Z_0=KXp+T .
$$
At a zero of $k$, $X=J/K+O(1)$, $p-JT=o(1)$, $Kp=O(1)$
give regularity of all three. The functions $r_0,Z_0$ are regular
at every pole of $k$ by (B) and (F1), hence globally constant.
A fast pole alone would give $r_0=0$, impossible on the real germ.
In general $r_0>0$ and
$$
 DW_0=2Z_0-r_0,\qquad W_0^2=r_0 K-1,\qquad
 (DK)^2=4(2Z_0-r_0)^2(r_0K-1)/r_0^2 .                 \tag{3}
$$
This last identity excludes two distinct turning values.

The same reasoning tolerates one weakness in the finite-place input.
If only at $d=2$, $I=B_*=0$ one allows the extra $a=1,u=-1$
case in [X151 D §3](../X151/zero_places.md), it still has
$G\to0$ and the weak residues needed in [linear.md](linear.md).
This $d$ rules out fast and linear poles. At all remaining poles
(B) bounds $G$, hence $G$ is globally regular and its zero forces
$G=0$. This cannot occur on the real $G>0$ germ.

## Reproduction

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vsmall.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vmatched.py
~~~

[Bounds and the tie](vsmall.txt) · [matched powers](vmatched.txt).
All certificates in this note are exact internal checks.
