# The last surface at the isotropic direction

**Proposition S (CLAIM, internally checked).** Under the hypotheses
of [the brief](BRIEF.md) on the real regular branch $kG\ne0$ through
level five, $G$ cannot be transcendental over $\mathbb C(k)$.

Suppose it is. By [Proposition P](directions.md) the complex orbit
closure is a surface. At a place with $G$ infinite over generic $k$
we have the direction (P). We follow the curvature axis in that
direction to $k=\infty$, then study a curve in the invariant section
there. This does not assume that any particular arclength solution
reaches a pole.

## A regular chart and a second row

Take $j=\pm i$ from (P). In the chart of [Lemma F](fast.md) use the
following sign changes in the angular variables, with the new $b,s$
used in the rest of this proof:
$$
 \begin{gathered}
 x=X/p,\quad t=jT/p,\quad a=\alpha/p,\quad b=-j\beta/p,\quad
 s=-j D\beta/p^2,\quad c=1/p,\quad Y=k^2/G,\quad\ell=1/k^2,\\
 W=\Pi x^3 cY/(n\ell),\qquad
 \delta=D/p,\quad \lambda=Dp/p^2=a-bt .
 \end{gathered}
$$
Here $X=-n\sigma$ and $d,\Pi$ are as in [Lemma H](horizon.md).
This is the $p$ version of that chart, using $x^3$ times the old
auxiliary coordinate. In particular
$$
 c^2=\ell Y(1-t^2),\quad n\ell W=\Pi x^3cY,\quad
 n^2\ell W^2=\Pi^2 x^6Y^3(1-t^2).
$$
The vector field is polynomial. The first formulas include
$$
\begin{aligned}
 \delta x&=x(x-\lambda)-2jntc\ell+n^2c^2(1-\ell^2),&
 \delta t&=b(t^2-1),\\
 \delta b&=s-\lambda b,&
 \delta Y&=2(1-x-a)Y,\\
 \delta c&=-\lambda c,&
 \delta\ell&=2(x-1)\ell,\\
 \delta W&=(4-x-2a-4\lambda)W+
 3\Pi x^2Y[-2jtc^2+ncY(1-t^2)(1-\ell^2)] .
\end{aligned}
$$
The other components and $\mathcal R=k^2 Q_3/(Gp^4)$ are computed
in [horizon.py](horizon.py) and [end2.py](end2.py). Only $\mathcal R$
among those formulas involves $W$, by the term $-3W/4$. So $W$
is regular also on the image without it. As before the image closure
$Z$ is invariant and has dimension two. The place puts in $Z$ the
entire $\ell$ axis
$$
 x=a=c=Y=W=0,\quad t=1,\quad b=2,\quad s=-4 .
$$
Consequently through its endpoint $\ell=0$ there must be a branch
of the proper curve section $\ell=0$, where $c=0$ as well. Call this
point $P_*$.

We also use the signed form of X151's row $N$ from $C_{43}$,
[pole7.py](../X151/pole7.py). The following check of the lift is
important in an isotropic direction. In $N/(Gp^5)$ let a monomial of
the original $N$ involve $k^{2L}X^i$, $r$ factors $D^{a_l}(p+jT)$
and $s_0$ factors $D^{b_l}(p-jT)$. Extract from a jet of order $m$
the factor $p^m(p\pm jT)$. Its remaining polynomial starts at 1
and at step $m$ is acted on by
$$
 \delta + a\mp b + m\lambda .
$$
Use $p+jT=p(1+t)$, $p-jT=G/(p(1+t))$. The total extracted
factor, apart from $x^i(1+t)^{r-s_0}$, is
$$
 c^e\ell^{1-s_0-L} Y^{1-s_0},\quad
 e=5-i-\sum_l(1+a_l)-\sum_l(b_l-1).
$$
The three numbers $e,e+2-2s_0,e+2-2s_0-2L$ are nonnegative in
every term. Thus replacing enough pairs $c^2$ by $\ell Y(1-t^2)$
makes all the exponents nonnegative. At $c=\ell=0$ only terms with
$e+2-2s_0-2L=0$ remain, using $Y^L(1-t^2)^{e/2}$. The signed
denominators are harmless where $1+t\ne0$ and in fact cancel
from the resulting boundary expression. We denote it by $\mathcal N$.
[n_end.py](n_end.py) computes the [polynomial](n_form.txt) before
the sign changes. The profile dependence on this section is through
$d$ and a single coefficient $h$ (called H in the code) given by
the substitution in [horizon.py](horizon.py). We allow them arbitrary.

## Series of an invariant curve

All computations in the next two sections can be reproduced by

~~~sh
SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_P.py
~~~

[Driver](verify_P.py) · [transcript](verify_P.txt) ·
[recurrence](P_ideal.py) · [linear solve](end_fast.py).

At $P_*$ the matrix on $x,t-1,a,b-2,s+4,Y,W$ is
$$
 \begin{pmatrix}
 2&0&0&0&0&0&0\\
 0&4&0&0&0&0&0\\
 1/2&0&4&0&0&1/2&0\\
 0&4&-2&4&1&0&0\\
 1&-8&4&0&2&1&0\\
 0&0&0&0&0&2&0\\
 0&0&0&0&0&0&12
 \end{pmatrix}.
$$
Any invariant branch admits a Puiseux expansion in $z$ with
$\delta z=2z$. Indeed on its normalization use a uniformizer $u$.
The induced derivation vanishes at the fixed point. If the first
nonzero coordinate vector is at order $m$, then $m(\delta u/u)(0)$
must be an eigenvalue, hence nonzero here. The one-dimensional field
can be formally linearized by a unit change of $u$, by integrating
the regular part of its inverse differential. Taking a rational
power gives $z$. One can see directly that the derivation on the
parameter vanishes: apply it to any coordinate of least order $m$
and use that all field components vanish to at least order $m$.
The same reasoning will be used at other equilibria with a
positive leading eigenvalue.

At order $q$ the coefficient matrix is the displayed matrix minus
$2q$ times the identity. It is invertible except at $q=1,2,6$,
so there are no noninteger powers by induction. Use the following
letters **locally for free coefficients**, including $\mathsf X$
distinct from the unscaled tilt:
$$
 [z](x,Y,s)=(\mathsf X,\mathsf Y,B),\quad
 [z^2](t,a,b)=(V,A,C),\quad [z^6]W=\mathsf W .
$$
Use $\mathcal R_2$ to solve for $C$, with pivot $-48$:
$$
 C=(-3\mathsf X^2+4\mathsf X\mathsf Y+3\mathsf X B
       -3\mathsf Y^2-\mathsf YB)/8+4V-5A.
$$
The row $\mathcal R_6$ solves for $\mathsf W$ with pivot $-3/4$.
Denote the result by $W_0$. Its $h$ coefficient is
$-8\mathsf X^2\mathsf Y^2V/3$. The recurrence verifies the equations
at all resonances, so the slots determine the whole field series.
For necessity we impose $\mathcal R,\mathcal N$ through order ten
after these two substitutions. The coefficients are weighted
homogeneous, allowing nonzero slots to be set to one by rescaling $z$.

### Exclusion of $\mathsf X\mathsf Y\ne0$

Write $F$ for this list of residual coefficients, zeros included.
Two exact polynomial identities suffice.

* If $V=0$, set $V=0$ in $F$. No $h$ remains. Replace
  $d\mathsf X^2\mathsf Y$ by a new variable $D_*$ of weight three
  everywhere. The ideal in $A,D_*,B,\mathsf Y,\mathsf X$ contains
  $\mathsf X^7\mathsf Y^7$.
* If $V\ne0$, $x,Y,1-t^2$ are generically nonzero on the branch.
  The squared relation for $W$ at $\ell=0$ forces $\Pi=0$, so
  $W=0$ identically and $W_0=0$. Remove $h$ from each $f\in F$
  by subtracting $W_0(\partial_h f)/(\partial_h W_0)$, with exact
  polynomial division in the coefficient. Replace
  $d\mathsf X\mathsf Y$ throughout by $D_*$ of weight two.
  The ideal in $A,V,D_*,B,\mathsf Y,\mathsf X$ contains
  $\mathsf X^{13}\mathsf Y^2$.

Here is how to check the identities. [P_reduce.py](P_reduce.py)
tests divisibility for each replacement. In [P_matrix.py](P_matrix.py)
use the order-four residual $u=\mathcal R_4$ as a quadratic in $A$
with nonzero constant leading coefficient. In the indicated variable
order use lexicographic division by $u$. Take all monomial multiples
of each reduced generator at total weight 14 or 15 respectively,
restricting multipliers to $A$ exponent below two, and form columns
of their remainders after clearing numerical denominators and content.
The two matrices have sizes $455\times659$, $1956\times2078$.
Reduction modulo 65521 is used **only to choose** square subsystems
of sizes 420 and 1748. Solve them over the rationals, check every
coefficient over the integers, then multiply the recovered multipliers
into the original generators and check the difference from a nonzero
integer times the target is a polynomial multiple of $u$. This last
product check also bypasses the matrix construction. No rank
assumption, prime specialization or saturation is needed for the
conclusion.

### Surviving slots

The small remaining rational bases are in the transcript. They give
the following alternatives.

1. $\mathsf X=1,\mathsf Y=0$ gives $A=-1/16,V=B=\mathsf W=0$.
   This is precisely (H1) of [Lemma H](horizon.md) in the $p$ chart.
   Indeed $x=z/(1-z/2)$, $a=-x/(4+x)$, $t=1$, $b=2+a$,
   $s=\delta a-2b$ and $Y=W=0$ give these slots. By uniqueness
   the section contains this curve. Change to the tilt chart at
   nonzero $x$ where the old auxiliary coordinate can be recovered
   regularly. The curve reaches $p/X=1$ there, excluded by the
   local test of [Lemma L](lifts.md).
2. $\mathsf X=0,\mathsf Y=1$ gives $(16A+1)^3=0$ and then
   $V(16V-B^2-B)=(2B+1)(16V-B^2-B)=0$. Also $\mathsf W=0$.
   For $V=0$ these are exactly the three curves (5) in
   [Proposition G](G_algebraic.md), written here as
   $$
   x=W=0,\quad t=1,\quad Y=z/(1-z/4),\quad a=-Y/4,\quad
   b=2+\theta Y/4,\quad s=\delta b+(a-b)b,\quad \theta=-1,0,1.
   \tag{I}
   $$
   Their $B$ values are $-(1+\theta)/2$. The case $V\ne0$ is
   on the angular graph below.
3. $\mathsf X=\mathsf Y=0,B=1$ gives $A=\mathsf W=0$, $V=1/16$.
   This too is on the angular graph.
4. $\mathsf X=\mathsf Y=B=0,V=1$ gives $A=1,\mathsf W=-416/3$.
   The explicit curve, with $q=t-1=z^2$, is
   $$
   x=Y=0,\quad a=2q/(q+2),\quad b=4/(q+2),\quad
   s=-8(3q+2)/(q+2)^2,\quad W=-832q^3/[3(q+2)] .
   $$
   [P_extra.py](P_extra.py) verifies it and computes the normal
   derivatives of $\mathcal R,\ldots,\delta^5\mathcal R$ at $t=2$
   in $x,a,b,s,Y,W$ on $\ell=c=0$. Their determinant is
   $-320731811953906810880/81$. Near this point $W$ is a unit and
   $c=\Pi x^3Y^2(1-t^2)/(nW)$, $\ell=\Pi x^3 cY/(nW)$ in $Z$
   by continuation from the open chart. Both have zero first
   derivatives in the normal variables, so the same determinant
   applies after substituting them in the full rows. The implicit
   function theorem gives only the curve itself locally, contradicting
   the surface dimension. [X151 Lemma O](../X151/angular_lift.md)
   obtains the same exclusion and determinant.
5. If all the first-order slots and $V$ vanish, $\mathcal R_4=240A^2$
   forces $A=0$. Then $C=\mathsf W=0$ and the series is constant.

## The angular graph

The remaining computations can be reproduced by

~~~sh
SW_MEM_GB=2 swarm/sw run X153 swarm/X153/verify_unstable.py
~~~

[Driver](verify_unstable.py) · [transcript](verify_unstable.txt) ·
[positive mode recurrence](unstable.py).

The following graph is invariant in the section and annihilates
$\mathcal R,\mathcal N$. Put $r=b-2t$.
$$
 \begin{aligned}
 &x=W=0,\qquad a=-Y/4,\qquad
 s=(Y/4-2)b-t(Y^2/16+Y),\\
 &16r^2=(3Y^2+16Y+32)t^2-2(Y+4)^2 .                        \tag{A}
 \end{aligned}
$$
Here $\delta Y=2(1+Y/4)Y$, $\delta t=b(t^2-1)$.
At $P_*$ the graph is smooth in $r,Y$, and $\delta$ has linear
part twice the identity in these coordinates. Thus there are formal
solutions for arbitrary first coefficients $r_1,\mathsf Y$, by
solving successively with no higher resonance. Their slots are
$$
 B=-2r_1-\mathsf Y/2,\qquad A=-\mathsf Y^2/16,\qquad
 64V=16r_1^2-\mathsf Y^2 .
$$
In particular $16V=B(B+\mathsf Y)$. This proves by uniqueness
that the angular cases listed above are indeed on (A). When a
polynomial relation holds on a formal curve branch of the algebraic
section, it holds on the corresponding irreducible algebraic curve:
a nonzero function on that curve cannot vanish as an entire series
in a place of its normalization.

First suppose both $t$ and $Y$ vary on such a curve. Choose a place
over $Y=-4$ on its complete normalization. There
$\delta\log(Y+4)\to-2$, so logarithmic derivatives of all nonzero
functions are bounded there. If $t$ has a pole, (A) gives
$b/t\to1$ or 3. This contradicts $\delta t=b(t^2-1)$.
For finite $t$, the limiting $b$ equals $t$ or $3t$ at that point.
Hence $t$ tends to $0$ or $\pm1$. At $t\to t_0=\pm1$ the logarithmic
derivative of $t-t_0$ would tend to 2 or 6, impossible as that of
$Y+4$ tends to $-2$. Thus $t,b,s$ tend to zero, and all coordinates
are finite, giving (F) of [Lemma F](fast.md). On (A) the linear
part in $t,b$ there is
$$
 \delta t=-b,\qquad \delta b=3t-4b,
$$
with higher terms in $(t,b)$ times the ideal of the point.
Both eigenvectors have nonzero $t$ component, so
$-\delta t/t$ tends to 1 or 3. This contradicts Lemma F.

We will also use this for the lines
$$
 Y=-4,\quad b=\gamma t,\quad s=(3-3\gamma)t,\qquad
 \gamma\in\{1,3\}                                           \tag{A0}
$$
on (A). Each is invariant and reaches (F) at $t=0$ with
$-\delta t/t\to\gamma$, hence neither can be contained in $Z$.

## Why another branch must exist

It remains to consider the angular conic at $Y=0$ and the curves
(I). We use the following local fact at an equilibrium $P_0$ of
$Z$ with $\delta\ell/\ell$ strictly negative there. Suppose
there is a regular function $f$ nonzero in the local domain, zero
at $P_0$, with $\delta f=g f$ and $g(P_0)>0$ real. Then the
section $\ell=0$ has an invariant branch there with leading
eigenvalue of positive real part.

To prove this, complete the local ring. As in Lemma F lift a
generalized eigenbasis of the cotangent space compatibly through
all maximal-ideal power quotients, using the surjectivity for
generalized eigenspaces. Each lift has the prescribed generalized
eigenvalue modulo every power, though the required Jordan block
size may grow. Products have the sum of the respective eigenvalues
in each finite quotient and the monomials in these lifts span it.
Let $J$ be the ideal generated by lifts of nonpositive real part.
This ideal is invariant. Indeed in each finite quotient one can
express the derivative of any such lift by monomials of the same
generalized eigenvalue by projection. Each contributing nonconstant
monomial uses at least one of these generators. Pass to the limit
using closedness of ideals.

The quotient by $J$ has positive dimension. If it were Artinian,
finitely many monomials would span it. Multiplying those monomials
by arbitrary products of the generators of $J$ then spans each
finite maximal-ideal power quotient, by induction in the $J$-adic
filtration. This would bound the real parts of all eigenvalues
above. But $f^k$ has nonzero first maximal-ideal graded part with
eigenvalue $kg(P_0)$ for every positive $k$, impossible.
On the quotient by $J$ every eigenvalue on positive maximal-ideal
degrees has strictly positive real part, by generation. Therefore
$\ell$ vanishes there by its negative logarithmic derivative, looking
at its first nonzero graded part if any. Take a one-dimensional
reduced branch of this quotient. It is a branch of the proper section
and is invariant, by characteristic zero. Its leading eigenvalue
has positive real part by the same generation argument, or by the
surjection of cotangent spaces. This proves the fact.

## Following the positive branches

At the points below let $M$ be the seven-dimensional linearization
in $x,t,a,b,s,Y,W$, and $L$ the two linear rows of
$\mathcal R,\mathcal N$. At any first nonzero order the leading
vector must lie in $\ker(M-\mu)\cap\ker L$. The same restriction
holds for a first difference of series at that order. The exact
positive eigenvalues and dimensions of these intersections are

|point on the section|positive eigenvalue (kernel dimension)|
|---|---|
|$Y=0,\ t=i,\ b=0$ on (A)|$2$ (1)|
|$Y=-4,\ t=1,\ b=1$ on (I)|$2$ (1)|
|$Y=-4,\ t=1,\ b=2$ on (I)|$1$ (1)|
|$Y=-4,\ t=1,\ b=3$ on (I)|$2$ (2), $6$ (1)|

All the ambient eigenvalues here are real. As at $P_*$, normalize
the parameter $z$ so $\delta z$ is the smallest listed positive
eigenvalue times $z$. There are only integer powers by induction,
since the other positive possibilities are integer multiples.
This argument uses the two equations as well as the field at
resonances.

* At $Y=0$, the nonconstant angular branch fills the irreducible
  conic $16(b-2t)^2=32(t^2-1)$ and thus gives the first point
  in the table. Apply the local fact with $f=Y$, whose logarithmic
  derivative is 2 there. The positive vector is
  $(0,i/4,-1/4,-i/4,-i/2,1,0)$.
  The graph (A) is smooth in $t,Y$ there since $b-2t\ne0$.
  Its linearization has eigenvalues $-2,2$ (the conic direction
  and the $Y$ direction). Thus the positive solution is on (A):
  a formal curve with this leading vector exists within the graph
  by the nonresonant recurrence above first order, and is unique
  by the table. Both $t$ and $Y$ vary, already impossible.
  [X151 Lemma N](../X151/angular_lift.md) gives a separate normal
  rank exclusion of this same conic.
* Each curve (I) reaches one of the last three points at $Y=-4$,
  where $b=\gamma=2-\theta$ and $s=\gamma(1-\gamma)$.
  Use $f=t-1$, nonzero on the original open set since $G\ne0$.
  Its logarithmic derivative is $2\gamma$. In all four applications
  $\delta\ell/\ell=-2$ at the point.
* For $\gamma=1$ uniqueness from the table gives precisely the
  line (A0) with $\gamma=1$, impossible.
* For $\gamma=2$ the leading vector has nonzero $x$ coefficient
  $X_1$. The augmented recurrence at order three requires
  $X_1^3(6784d+5809)=X_1^3(197504d+239499)=0$, impossible.
* For $\gamma=3$, take free slots $X_1=[z]x$, $Y_1=[z]Y$ and
  $V_3=[z^3]t$. At each order solve the field together with both
  rows, using a full rank subsystem and imposing the unused equations.
  The rational basis of these unused equations through order eight
  at $X_1=1$ is the unit ideal in $Y_1,V_3,d,h$. At $X_1=0$ the
  order-three residual $51Y_1^3$ gives $Y_1=0$. Thus the free
  slot $V_3$ must be nonzero and uniqueness gives (A0) with
  $\gamma=3$, again impossible.

All branches through $P_*$ are now excluded. This contradicts the
positive dimension of the proper section of the surface, proving
Proposition S.
