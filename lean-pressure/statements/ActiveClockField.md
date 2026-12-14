# 24. The clock and the curvature field

**Exact source.** [Companion 24](../../rounds/R24/formalization/companions.md#the-definite-disk),
[2831fc81](../../knowledge/graph/2831fc81.md),
[X152, Theorem D, parts 1–2](../../swarm/X152/algebraic.md#theorem-d),
[rate lemma](../../swarm/X152/rates.md#implication-for-curvature),
[review of D](../../swarm/X152/REVIEW.md#L35) and the finite extension
argument of [X162, fields §1](../../swarm/X162/fields.md#1-a-finite-common-field).

> At L>=4 k is nonconstant, tau and sigma are algebraic over C<k>_D(u) and u over C(k,...,D^4 k).

## Real Taylor data for 24 and 25

Use [19's equations](PressureRows.md) and
[20's normalized arclength conventions](ParticularAlgebraicity.md#arclength-data-for-2023).
Write $D=d/dl$. At any real center $s$ take smooth real data on an
open neighborhood, with $k>0$ and one set of real profiles. The length
scale is $g>0$, the signed frequency is $n\ne0$ and $B_{03}=0$.
The pressure jets are arbitrary, including all zero. Use 19's selection
rule. If there is any transport through degree four, then
$$
 w=gn=p_*/h,\qquad p_*\in\mathbb Z\setminus\{0\},\quad
 h\in\mathbb N_{>0},\quad \gcd(|p_*|,h)=1,\qquad j_2=j_4=0 .
$$
Here $h$ denotes the denominator. In disk coordinates $(u_d,v_d)$
write $q=u_d^2+v_d^2=2\psi$. At degree $j$ the centered transported
addition is a sum of
$$
 q^{(j-m)/2}\left(a_{jm}\Re(u_d+i v_d)^m+
                        b_{jm}\Im(u_d+i v_d)^m\right).
$$
The slots through degree four are $(1,1),(2,2),(3,1),(3,3),(4,2),(4,4)$.
Only $h\mid m$ may occur on a plateau. Both phases are real and smooth,
with $Da_{jm}=-mn b_{jm}$ and $Db_{jm}=mn a_{jm}$.
Call a pair **active at $s$** if $a_{jm}(s)^2+b_{jm}(s)^2>0$.

For a smooth real function $f$ use its entire formal Taylor series
$$
 \widehat f=\sum_{i\ge0}\frac{D^i f(s)}{i!}z^i,\qquad z=l-s .
$$
View these series in $\mathbb C((z))$ with ordinary formal derivative.
Below, function names in fields stand for their Taylor series. In
particular the **clock** is $u=\exp(i(s+z)/g)$, with $Du=iu/g$.
Complex conjugation of coefficients fixes the real series and sends
$u$ to $u^{-1}$. For each permitted pair
$a_{jm}+i b_{jm}=A_{jm}u^{mp_*/h}$ with $A_{jm}\in\mathbb C$, and
$a_{jm}-i b_{jm}=\overline{A_{jm}}u^{-mp_*/h}$. This convention
includes negative $w$ and arbitrary origins of arclength.

For $r=2,3,4$, require the Taylor series of the Riccati residual
$$
 2\tau+k^2D\sigma+n\big(k^{-2}+k^2(1+\sigma^2)\big)-2I_2
$$
and of the indicated rows of 19 to vanish at $s$.

| Highest tested degree $r$ | Level | Rows, cumulative |
|---|---|---|
| 2 | P4 | $Q_2,C_{32},Q_3$ |
| 3 | P5 | also $C_{42},C_{43},Q_4$ |
| 4 | P6 | also $C_{52},C_{53},C_{54},Q_5$ |

Use the full reconstructed rows with all earlier pairs retained.
This requires all arclength derivatives of each indicated equation
at one center. Smooth identities on a neighborhood suffice. There is
no assumption of convergence, spatial return or an analytic disk.

## Theorem

At any of these three levels suppose some pair of degree at most
$r$ is active at $s$. Put
$$
 F_k=\mathbb C(D^a k:a\ge0),\qquad
 F_{k,b}=\mathbb C(D^a k:0\le a\le b).
$$
Then $D^a k(s)\ne0$ for some $a>0$. The clock $u$ is algebraic over
$F_k$, already over $F_{k,4}$, and over $F_{k,3}$ if neither of the
first two pairs is active. Both $\sigma$ and $\tau$ are algebraic
over $F_k(u)$.

If in addition $k$ is algebraic over $\mathbb C(u)$, the single field
$$
 E=\mathbb C(u,k,\sigma,\tau)
$$
is finite over $\mathbb C(u)$. It contains the series of every
derivative, including order zero, of $k,\sigma,\tau$,
$x=-n\sigma$, $p_d=Dk/k+x$, $Y=\tau-I_2+n/k^2$ and both phases
of every tested pair.

## Witness

There are analytic P4 data on the whole line, with all pressure
jets zero, $n<0$, $n^2=8$, $gn=-1/2$, and $p_d^2+Y^2=0$ throughout.
At $s=0$ curvature has $Dk(0)=0$, $D^2k(0)\ne0$ and its Taylor
series is algebraic over the clock.
The quadratic pair has squared amplitude $1/54$ throughout, even
though its cosine coefficient vanishes at the turn.
Use the [X164 control](../../swarm/X164/controls.md#the-two-tests-on-one-conic)
with $A=2$, $I_2=n/6$ and the negative frequency. In detail,
$$
 K=k^2=2+\sqrt3\cos(2nl),\quad \sigma=\frac{Dk}{nk},\quad
 \tau=I_2-\frac nK,\qquad
 (a_{22},b_{22})=\frac n{36}(K\sigma,K-2).
$$
Here $K=2+\sqrt3(u+u^{-1})/2$. This example tests the finite field
alternative at the first level of the theorem.
