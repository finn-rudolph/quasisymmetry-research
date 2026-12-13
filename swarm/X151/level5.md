# The two moving geometries through level five

**Theorem P (CLAIM, written argument with exact internal checks).**
Use the hypotheses of [the brief](BRIEF.md), but initially only the
Riccati equation and $Q_2,C_{32},Q_3,C_{42},C_{43},Q_4$.
On a moving real algebraic germ exactly two geometric types need to
be tested. With $K=k^2$, $n=\nu\ne0$, $I=I_2$ they both have
$$
 K=A+\sqrt{A^2-1}\cos(2\omega(s-s_0)),\qquad
 \sigma=\frac{k'}{\omega k},\qquad
 \tau=J_0-\frac{\omega}{K},\qquad A>1 .
$$

| Type | $\omega$ | $J_0$ | Additional profile test |
|---|---|---|---|
| Zero quadrupole | $n$ | $I$ | [M23, Theorems 6–7](../M23/theorem.md), including $F_4=D_4=0$ |
| Nonzero quadrupole | $n/2$ | $I-\omega A$ | [X31, Theorem C](../X31/fourth_complete_theorem.md), one triple up to reflection |

These are necessary conditions. The linked results give the scalar
completion tests and the permitted coefficients within the two families.
This is the level called P5 here, fourth physical order. With the
[algebraicity result of X153](../X153/boundary.md) as explained below
the classification holds for **all smooth real moving arcs**.
In particular the only possible spatially closed moving data at this
level are in the first row. Neither row survives the ten identities of
the brief, even locally.

The new ingredient relative to [Theorem L](algebraic_rigidity.md)
is that the level-six exclusion of all-bounded poles can be removed
entirely from the algebraic classification. The restrictions at a
bounded pole and one additional pole use comparatively few series
coefficients. We never impose reality on a complex place.

## Reduction to bounded poles

As throughout, write
$$
 L=Dk/k,\quad D=d/ds,\quad x=-n\sigma,\quad p=L+x,\quad
 T=\tau-I+n/K,\quad G=p^2+T^2 .
$$
If $G=0$ identically, real data give $p=T=0$, hence $x=-L$.
Riccati gives $k''=-n^2 k+n^2/k^3$ and
$(k')^2=n^2(2A-K-1/K)$ with a constant $A>1$ on a moving germ.
This gives the first row.

Suppose $G$ is not identically zero, and use the connected compact
complex normalization of the algebraic orbit. If no pole of $k$ has
$x,L,T$ all bounded, the proof of Theorem L already excludes a
moving solution through level five. For specificity, the use of level
six in [Theorem I](affine.md), [Theorem J](spin.md) and
[Theorem K](mixed.md) is to remove those all-bounded poles.
The $b=0$ step of Theorem L is included in the pure-tilt elimination
by the $C_1$ identity there. These moving-germ exclusions use level
five. This argument needs no
periodicity assumption.

Suppose now that at least one pole is all-bounded. At any such place
use $h=1/K$, $\iota=\pm\mathrm i$ and the variables
$$
 x=\iota n X,\quad p=\iota n V,\quad T=U/n,\qquad
 X_0=1,\ V_0=1+r,\ U_0=Z .
$$
Here $r=L(\infty)/(\iota n)$ and $Z$ may depend on the place.
We give a direct derivation of just the part of
[X87's bounded analysis](../X87/bounded.md) needed here. Write
$$
 E=b_{02}-b_{20},\quad d=2-4b_{20}+2b_{02}-\mathrm{pp},\quad
 H=j_2/n,\quad W=nI,\quad C_*=3b_{20}+4c_{12}.
$$
Riccati gives $X_0=1$ for a suitable $\iota$, since $Dx$ tends to
zero. The leading $hQ$ gives $E=1/2+r+\iota b_{11}$. With this value
the constant term of $h^2 N+2\iota n h M/5$ is
$-4\iota n^3(r+1)^2(2r+1)/15$ by the same calculation as in
[Theorem H](infinity.md). Thus $r=-1,-1/2$ and $b_{11}=0$.

At a first noninteger power $h^R$, $R>0$, the perturbations of
$X,V,U$ must solve the homogeneous linear system from Riccati,
$hQ,hC$. Indeed $D=-2\iota n(V-X)h\,d/dh$ preserves order and
the scaled polynomials have no negative powers of $h$. The
Riccati row involves only $X_R$, with coefficient $-2(1+rR)$.
For the other two columns put $X_R=0$, vary $p,T$ by
$\iota n V_R h^R,U_R h^R/n$, and multiply by $-2\iota nr R$
for each $D$. The determinant is
$$
 -\tfrac23 n^3 (1+rR)(3+2rR)
 (2R^2r^2+2Rr^2+Rr-4r^2-6r-2).
$$
At $r=-1/2$ all positive roots are integers, so both the series
recursions below and the use of their order-one coefficients are
valid. At $r=-1$ the only positive roots are $1,3/2$. The order-one
Riccati equation therefore forces $Z=0$, which is all we need for
that ratio. [Exact check](bounded_ind.txt).

The leading $C,M$ of [Lemma E](pole_edges.md) give
$c_{30}-c_{12}=\iota(c_{03}-c_{21})$ plus a real constant,
so $c_{03}=c_{21}$. The resulting restrictions are
$$
\begin{array}{c|ccc}
 r&E& c_{30}-c_{12}&H\\ \hline
 -1&-1/2&1/6&-d/2\\
 -1/2&0&1/12&(2W+d-1)/4 .
\end{array} \tag{P1}
$$
In particular all bounded poles have the same $r$.

## Excluding mixtures

Compare (P1) to [Theorem H](infinity.md) and the local lifts cited
above. The simultaneous linear tilt and spin pole is already
impossible locally by Theorem K. For a bounded-tilt divergent-spin
pole, the $-7/16$ case is impossible locally and the $-2/3$ case has
$E=3/2$ by Theorem J. A divergent-spin pole of ratio $-1$ has
$E=-1/2-3g$ with $g\ne0$. This leaves only $E=0$, $g=-1/6$,
where $(58g^2+8g+1)/6$ differs from $1/12$ by $7/54$.
These comparisons use only the local part of Theorem J.

A fast pole needs $d=12E+7$. Linear tilt with bounded spin needs
$d=-8/9$ or $5064/583$. For the first row of (P1), the differences
of the corresponding $c_{30}-c_{12}$ formulas from $1/6$ are
$3/20,20/81,4190260/1019667$ respectively. Here one must include
the terms $-H/5$ for fast and $H/3$ for linear tilt in the shifts
of Theorem J (which had specialized to $H=0$). See
[the unabridged coefficients](affine_cert.txt).

For the second row of (P1) there are three remaining comparisons.
Use $\lambda=n\lim T$ at the other pole and $\mathcal N=n^4\ne0$.
The $c_{30}$ equations, the fast $C$ at orders three and four or
the linear $C$ at order one in the chart of Theorem I give
$$
\begin{array}{c|rrr}
 d&H&W&C_*\\ \hline
 7&-13/3&-35/3&-25/2\\
 -8/9&-131/108&-40/27&22205/972-56\lambda/9\\
 5064/583&-14148617/1359556&-8380520/339889&
 -123744457415/792621148-17304\lambda/583 .
\end{array}
$$
At fast $\lambda=52/3$. At linear tilt keep also the two order-two
equations of $M,N$ from the other pole, denoted by $J_0^*,J_1^*$.
They are printed as 'extra' in [the transcript](fifth_cert.txt).
They contain $F=nI_4,b_{20},\lambda,\mathcal N$ only.

Use **only** the following recursions at the bounded pole.
$$
 D=-2\iota n(V-X)h\,d/dh,\qquad
 -2(V-X)hX'=X^2-1+h^2-2hU/n^2 .
$$
Generate the jets of $p,T$ with this $D$, evaluate $hQ,hC,hM$,
and denote coefficients by subscripts. These three rows have
$k$ power at most two, so truncation to the required order is exact.
At each order solve Riccati, $Q,C$ for $X_i,V_i,U_i$ respectively.
The only resonances are $X_2=\mathcal A$ and $V_3=\mathcal P/n^2$.
Retain those two equations as $R_2,Q_3^*$ respectively. Thus $Q_3^*$
here denotes a coefficient of $hQ$, distinct from the original $Q_3$.
In particular
$$
 X_1=2Z/n^2,\qquad
 V_1=n^2/4+(2dZ-d/2+W^2-W-Z^2-Z/2-b_{20}+1)/n^2 . \tag{P2}
$$
After removing one common Laurent power of $n$ from each residual
all remaining powers are multiples of four. Replace $n^4$ by
$\mathcal N$. The checker verifies every pivot and allows removal
of only nonzero constants and powers of $\mathcal N$.

* At fast, solve $M_1,M_2,M_3$ for $F,\mathcal A,\mathcal P$.
  Replace $b_{20}$ by $(B-\mathcal N)/2$. Now $R_2$ has coefficient
  1617 on $\mathcal N$ after taking the primitive numerator, and
  fixes it. The remaining $Q_3^*,M_4,M_5$ are polynomials in $B,Z$
  of $B$ degrees $3,4,5$. Pair the first with each other by
  resultant in $B$. The two polynomials in $Z$ have degrees $32,45$
  and constant gcd.
* At either linear pole solve $J_0^*,M_2,M_3,J_1^*$ for
  $F,\mathcal A,\mathcal P,\mathcal N$ in this order. The remaining
  polynomials are $m=M_1,r_*=R_2,q=Q_3^*,v=M_4$ in
  $b_{20},\lambda,Z$. Put $[a,b]=\mathrm{Res}_{b_{20}}(a,b)$.
  For each $f=m,r_*$ pair $[m,r_*]$ with $[f,q]$ and $[f,v]$
  by resultant in $\lambda$. The four polynomials in $Z$
  have degrees $29,42,32,46$ and constant gcd in both cases.
  Taking only the first pair leaves a spurious degree-six factor.

The resultants give necessary vanishing even at a drop in leading
degree. This proves that no unbounded type can coexist with a bounded
pole. The checks are over the rationals with no genericity assumption.

## The compact curve when all poles are bounded

By [Theorems D](zero_places.md) and [H](infinity.md), $G$ is regular
at every finite $k$, so now it is constant. At $r=-1$ the limits of
$p,T$ are both zero, giving the first family already treated.
For $r=-1/2$, assume this constant is positive. Then
$$
 Z^2=n^2(G+n^2/4)
$$
is positive, so every $Z$ is real, with neither sign prescribed.
The meromorphic function $K(p-x/2)$ is regular over finite curvature
by Theorems D,H. It is also regular at infinity by (P2), with value
$\iota n(V_1-X_1/2)$ purely imaginary. Thus it is constant, and its
reality on the initial arc forces it to vanish. We obtain $p=x/2$.

Now at each zero of $k$, Theorem D gives $p-\iota T=o(1)$ and
$x=\iota n/K+O(1)$ with the local sign. Thus $T-n/(2K)$ is regular
there. It has no other poles and equals a real constant $t$.
The constant $G$ equals $t^2-n^2/4$ by evaluation at infinity.
Consequently
$$
 x=-K'/K,\qquad (K')^2=n^2(-K^2-4tK/n-1).
$$
Since $K>0$ varies, $A=-2t/n>1$. Integration gives precisely
the second row of the theorem.

For $n<0$, spatial reflection negates $\tau$. The reduced equations
through level five are preserved by simultaneously negating
$n,I_2,I_4,j_2,b_{11},c_{21},c_{03},e_{13},e_{31},\sigma$.
Indeed $x,p$ stay fixed, all $T$ jets change sign, and the six rows
acquire signs $(+,-,+,-,+,+)$ as checked from their raw polynomials.
Thus X31's positive-frequency result covers both signs.
The local formula continues analytically through all turns with
$K>0$, and the profile identities hold along the continuation by
analyticity. [The moment bound](BRIEF_NOTES.md) excludes spatial
closure of the second family at any multiple of the intrinsic period.

## General smooth arcs and level six

For $G>0$ use the analytic polar system in Lemma E. On a moving
subarc [X153 Proposition S](../X153/boundary.md), including
[Proposition P](../X153/directions.md), precludes transcendental
$G$ through level five. Then [Theorem M](norm_algebraicity.md)
or [X153 Proposition G](../X153/G_algebraic.md) makes the whole
germ algebraic on a smaller arc. Hence $DG=0$ on a dense subset
of the open moving set with $G>0$. At $G=0$ it vanishes by the
sum of squares, and in interiors of constant-curvature intervals
it vanishes by [X85](../../knowledge/graph/121e6f10.md). Smoothness
therefore gives $DG=0$ on the whole connected arc. When $G>0$ the
analytic polar system propagates the displayed second family.
When $G=0$ the equation for $k''$ propagates the first.
In particular one cannot patch different moving germs at turns.

At level six, [Proposition Q](ellipses.md) rules out both families
directly from the ten equations. Alternatively,
[X31 Theorem F](../X31/fifth_theorem.md) rules out
the first family. The second is impossible by the local half-speed
identity $12[k^4]C_{52}+18\iota[k^4]C_{53}=n^3$ of
[X87](../X87/bounded.md). Equivalently use the unrestricted
bounded-pole result of X87 and Theorem L directly, with X153.
For the spatially closed problem the half-speed identity is optional
since spatial closure already ruled out this second family.

## Reproduction and evidence

Run from the repository root
```sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/fifth_cert.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/bounded_ind.py
```
[Driver](fifth_cert.py) · [output](fifth_cert.txt) ·
[series](bounded5.py) · [partner constraints](bmix.py) ·
[jet recurrence](slowjet.py) · [pivots](slow_elim.py) ·
[resultants](slow_res.py). The driver regenerates the six polynomials
from the X87 exporter and makes no use of scratch files.
These are exact checks of the new identities. The algebraicity step
for general real data uses X153's argument, now
[ACCEPTED for analytic moving germs](../X153/REVIEW.md).
The passage from smooth data and the classification here await
independent review.
