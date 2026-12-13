# Algebraic curvature and the degree of the first defect

**Theorem J. CLAIM.** Work with the smooth disk and normalization of
[Theorem A](axis.md), arbitrary real profiles, zero shear and
$w\in\mathbb Q\setminus\{0\}$. Suppose at one real axial point the
curvature Taylor series is algebraic over $\mathbb C(u)$,
$u=\exp(i l/g)$. Assume the equations through level $L\ge6$. If
**the degree-one pair is absent and at least one of the degree-two
pair and the degree-three index-three pair is absent**, no
defect jet up to degree $L-2$ can occur. In fact the curvature series
is constant there, conditional also on [X151 Theorem L](../X151/algebraic_rigidity.md). In particular this covers **all**
oscillators for denominator $q\ge2$. The same jet exclusion holds when
$k$ and $Dk$ are algebraically dependent, since in the presence of
a tested jet [Theorem D](algebraic.md) then puts $k$ algebraic over $u$.

Here and below $D=d/dl$, $K=k^2$, $P=Dk/k$, $x=-n\sigma$,
$p=P+x$, $T=\tau-I_2$, $Y=T+n/K$, $G=p^2+Y^2$, $n=w/g$.
These correspond to $L,x,p,T,G$ in [X151](../X151/infinity.md)
with their $L$ meaning our $P$ and their $T$ meaning our $Y$.
The local and global results cited there and here are **internally
checked**, pending review. The comparison below uses the proofs at
the specified orders. It does not assume unforced equations at
higher orders when the oscillators change them.

## 1. Transfer at ordinary places

We will also record the transfer with a **nonzero second pair**.
Assume here that the first pair is zero, and that $k$ is nonconstant
algebraic over $u$. Then $p,Y,x$ are algebraic by Theorem D.
Use the compact complex normalization, adjoining also a $q$th root of
$u$. Reality holds on an arc since algebraic formal series in one
complex variable converge, and the real Taylor data here select a
real such arc. Every identity we use holds in its function field.
Write $\Delta=b_{02}-b_{20}$, $B=b_{11}$,
$C_0=c_{30}-c_{12}$ and $d_0=2-4b_{20}+2b_{02}-\mathrm{pp}$.
A place over $0<|u|<\infty$ will be called ordinary, even if ramified.
Every oscillator and every one of its arclength derivatives is bounded
there. At ordinary places the following assertions hold.

1. At $k=0$ the conclusions of [X151 Theorem D](../X151/zero_places.md)
   hold, in particular $G=O(1)$, $x=J_*n/K+O(1)$ for a local sign
   $J_*^2=-1$, and $p,Y=O(1/K)$.
2. At a finite nonzero $k$, all of $x,p,Y$ are regular.
3. At $k=\infty$ only the fast and linear-tilt rows of
   [X151 Theorem H](../X151/infinity.md) can occur. Their $P$ has
   growth $P\sim y k$ and $y\ne0$. The fast row requires
   $B=c_{21}=0$, $d_0=12\Delta+7$ and
   $C_0=-d_0^2/120-d_0/10+13/40$. For linear tilt with $B=0$
   use exactly the table in [X151 Theorem J](../X151/spin.md#why-every-infinity-now-has-the-same-type)
   with $E=\Delta$ and $j_2=0$.

Here is a weight audit of this transfer. Denote the degree-two cosine
and sine by $c,d$ and the third-degree pairs by $a_3,b_3,c_3,d_3$
in order of increasing index. The [jet comparison](transfer.py)
uses the reduced equations $Q,C,M,N$ of X151
[Lemma E](../X151/pole_edges.md) and [Theorem H](../X151/infinity.md),
with exactly the given [multipliers](../X151/drop43.txt).
The changes are
$$
 \delta Q=0,\quad \delta C=\delta C_{32}=-d/2,\quad
 \delta Q_3=2cp+3dn,\quad
 \delta M=2cP+2dxp/n-8dY/K+7dn/K^2-2dI_2/K+2dn .
$$
In this section $\delta$ means the change compared to the particular
equations. [Full output](transfer.txt) includes $\delta N$ and the
degree bounds. With just the third pairs $\delta N=\delta C_{43}=
(-a_3+3c_3)/5$, $\delta C_{42}=(b_3-9d_3)/5$ and
$\delta Q_4=2(a_3+9c_3)p/5+4(b_3+9d_3)n/5$.

* In [X87's zero test](../X87/zeros.md) $Q_2$ and all its reductions
  are unchanged. In the signed chart the reduced $C_{32}$ changes by
  a bounded term, $\Xi$ by $O(1+|p|+|x|)$, and $W$ by this plus
  $O(|sR|)$ in X87 notation. In the equal fast case $a=b<-2$ the
  last test with small component $O(k^{2-a})$ takes orders
  $2+2a,2+3a,2+4a$ in $Q_2,C_{32},W$. The changes are of orders at
  least $+\infty,0,2a$, all strictly greater. All earlier $C_{32}$
  tests have order at most $2+3a$ or, in the faster-speed case,
  $2+3b$ with $b<-2$. At the final weak bound the three raw tests
  have weights $8,10,14$ in $1/k$ and the two changes have weights
  at most $0,2$.
* In X151 Theorem D the same two changes are below the weights
  $w-6$ for $b\notin\{0,1\}$. For $b=1$ the $V$ substitution
  depends only on $Q_2$ and $p=x+P$ contains no $V$ jet. The
  lowest required weights for $C_{32},Q_3$ are $2e,2+3e$, strictly
  larger than $0,2$ since $e>0$. Even a vanishing $e$ would not affect
  the boundedness conclusion, and $P$ diverges at every ordinary
  zero. For $b=0$ the last component tests have weights at least
  $w-8$ for the two changed rows, namely $2,6$. The extra $C_{42}$
  at the exceptional exponent one has change of weight at most four
  against nine. Thus all required lower terms are retained.
* For finite nonzero $k$, [X151 Lemma C](../X151/finite_poles.md)
  uses $Q_2$, positive weights of $C_{32}$ and a reduced $Q_4$ at
  weight ten. At the latter weights the extra $Q_4$ has weight at
  most five before solving $D^2p$, and the solve with $p\sim x$
  preserves this bound. In Lemma E with $x$ bounded and $p$ divergent,
  $\delta(D^2 W)=-d/(2G)$ has weight zero for nonzero limiting $G$,
  one for vanishing $G$ by (C1), below $3a+3$. With $x$ divergent,
  the extra $M,N$ have weights at most two and three even with both
  components assigned weight one, below four and five.
* At an ordinary pole the speed $P$ diverges since $D$ is a nonzero
  multiple of differentiation in a local logarithm of $u$. In
  [X87's pole test](../X87/poles.md) the change to the converted
  $C_{32}$ is a bounded coefficient times the cube of the signed
  component. The converted faces used at $c=a+1$, at bounded tilt
  with $0<b<1,c=1$, and at $b=1,0<c\le1$ have weights
  $8a+6,2b+4,5+c$ or higher respectively, above
  $3(a+1),3,3$. The signed $C_{32}$ at small quadrupole uses
  weights $2+3a$ or $2+3b$, and $W_p$ at $a>2$ uses $2+4a$ against
  an extra weight at most $2a$. We do not need X87's $H$ test at
  $1<a<2$, as Lemma E supplies the profile relation.
  For $0<a\le1$ with $Y$ of weight at most one, or $1<a\le2$
  with $Y$ of weight $a$, the extra $M,N$ have weights at most
  $2a,2+3a$ by the vertex tests in transfer.py. These are below
  every weight used in Lemma E and Theorem H, including $4a$ for
  $M$ at $1<a<2$. For fast poles with bounded $x,Y$ they have
  weights at most one and four respectively. Hence
  [X151 Theorem I](../X151/affine.md) applies through the orders
  giving the fast $C_0$ formula (weights two and five in $M,N$).
  At linear tilt $M$ of weight four is unchanged. This suffices
  for the leading $C_0$ formula with $B=0$.

This establishes the claims without requiring all places to be
ordinary. A pole order in any of these charts may be rational.

## 2. A local identity for all oscillators at full speed

This section **allows the first pair as well**. Suppose $R=1$,
$T\sim t k$, $\alpha=t^2\ne0$ at a logarithmic place in
[Theorem I](poles.md). Use $H=1/k$ and the coefficients
$$
 P=Jn(1+p_1H+o(H)),\qquad HT=t+t_1H+o(H).
$$
Define $A,B_2,F$ by the leading *cosine* coefficients of the
$(1,1),(2,2),(3,3)$ pairs divided by $k,k^2,k^3$ respectively,
in units $Jn,Jn^2,Jn^3$. Let $D_0=JB+2b_{02}+\mathrm{pp}$ and
$W=n I_2$. Then
$$
\begin{aligned}
 t_1 &= 2\alpha/n-tp_1,\\
 A &= 2(2\alpha+1)p_1-2t(2D_0+9\alpha+1)/n,\\
 2n B_2 &= -(2\alpha-1)D_0-6\alpha^2+4\alpha,\qquad F=2t B_2/3,\\
 0&=6(2\alpha-1)(\alpha+1)n p_1+
 t\{(45\alpha+9)D_0+106\alpha^2-34\alpha+4
       -36(\alpha+1)W+18\mathrm{pp}\}.
\end{aligned} \tag{1}
$$

To verify that these are legitimate integer coefficients, use the
rows $Q,C,M,N$ above in the same order, scaled by $H^2,H^3,H^2,H^4$.
Assign $x,p$ and their jets weight zero, $Y$ and its jets one.
The first three active cosine weights are $1,2,3$ and the degree-three
index-one weight is one. The [exact substitution](full.py) checks
each monomial bound with these weights. The weight-zero **changes**
in all four scaled rows vanish identically at $x=-Jn$ with sine
$-J$ times cosine. The true opposite phases are relatively $O(H^2)$
or smaller and Riccati gives $x+Jn=O(H)$. Thus the indicial tests of
[X151 Theorem J](../X151/spin.md#local-restrictions) for the particular
equations transfer at every first fractional exponent below one.
In their notation $r=-1$, with the sign of $J$ reversed. Only
$3/5$ at $\alpha=-1$ could occur. Its quadratic test at $6/5$ is
also unchanged. Indeed there is no correction before $3/5$, and an
extra term starting at order one cannot contribute to $6/5$ as
there is no $1/5$ term. The same holds for $(x+Jn)/H$ by Riccati
whose homogeneous exponent for $x$ is two. X151's nonzero $224$
in that test excludes the fractional term.

So the displayed $p_1,t_1$ exist. We have
$\sigma=J(1+2tH/n+O(H^2))$ by Riccati, whose resonant order two gives
$t_1$. Retain the coefficient of $H$ in all four rows above, using
$D=-PH\partial_H$. For a matching mode of exponent $m$ use
$D(H^m a_m)=m(Jn-P)H^m a_m$ for its growing part.
The speed equation solves for $A$, $C$ for $B_2$, $N$ for $F$,
and $M$ gives the last line of (1). The check of $F=2t B_2/3$
uses that last line. See [pivots](full.txt).

If $B_2=0$, then $\alpha\ne1/2$ and
$D_0=-3\alpha+1/2+1/(4\alpha-2)$.
From $\Delta=-1/2-3\alpha-JB$ and reality,
$\operatorname{Im}(D_0+3\alpha)=0$, forcing $\alpha$ real.
This gives $B=c_{21}=0$ and
$$
                 d_0=-9\alpha-1/2-1/(4\alpha-2).
 \tag{2}
$$
Also the $(3,3)$ pair is absent by (1). Conversely a nonzero
second pair requires a nonzero $(3,3)$ pair. In particular this
last alternative is possible only at denominator one.

## 3. Pole comparison and proof

Assume the first pair is absent. If $k$ is constant as a series,
Theorem D gives the required vanishing. Suppose $k$ is nonconstant
algebraic and some defect jet in scope is nonzero. By
[Theorem H](vanish.md) all places over $u=0,\infty$ are curvature
poles, with types given by Theorem I. Compare $\Delta,C_0$ across
these poles and with the ordinary poles of Section 1.

* At ratios $1/2,2/3$ and at bounded ratio one the respective
  $(\Delta,C_0)$ are $(0,1/12),(3/2,7/2),(-1/2,1/6)$, with
  $B=c_{21}=0$. They cannot coexist with a different logarithmic
  type. In particular matching $\Delta$ with divergent ratio one
  forces $\alpha=-1/6,-2/3,0$, of which the first two miss
  $C_0$ by $7/54,2/27$. Nor can an ordinary pole occur, since all
  twelve differences of $C_0$ are nonzero in [the comparison](partners.txt).
* At divergent ratio one with the second pair absent, all logarithmic
  poles have the same real $\alpha$ by $\Delta$. For each possible
  ordinary partner the numerator of the $C_0$ difference and the
  numerator of the $d_0$ difference using (2) have constant gcd.
  This includes $\alpha=-1/2$. No such partner exists.

Consider first the bounded types. This argument still permits the
second pair. The functions
$$
 f=K(1+x^2/n^2)+1/K,\qquad G=p^2+Y^2
$$
are regular everywhere by Section 1, Lemma B1 and Riccati. At a zero
of $k$, $x=J_* n/K+O(1)$ cancels the apparent $1/K$ in $f$.
Consequently $f=2a$ and $G$ are constants, $a>1$ by nonconstant
real $K>0$. Put $b=Kx/n$ and $v=KP/b$. Differentiation of
$b^2=2aK-K^2-1$ and Riccati give
$$
 p=b(v+n)/K,\qquad Y=(1-aK)(v+n)/K,\qquad
 G=(a^2-1)(v+n)^2 .
$$
To interpret $v$, $b$ is not identically zero, as otherwise $K$
would be constant. Thus $v$ is constant by the last equation, with
$v=-nR$ by evaluation at a logarithmic pole. Write $\Omega=nR$.
We get $D(K-a)=-2\Omega b$, $Db=2\Omega(K-a)$ and
$$
  \sigma=P/\Omega,\qquad
  \tau=I_2+(\Omega-n)a-\Omega/K .
$$
This is exactly the normalized conic input to
[Section 4 of Theorem A](axis.md#4-the-forced-harmonic-filters).
The identities there apply on this arc because these explicit
sinusoids, all oscillators and $k=\sqrt K$ continue along the entire
real line, with $K>0$ everywhere and commensurable frequencies.
The level-six obstruction in that proof excludes both types,
including the second pair at $R=1$ and the forced fourth-degree
pair at $R=1/2$.

At $R=2/3$ there are no pairs through degree three by Theorem I.
At divergent $R=1$, (1) makes the absence of the $(2,2)$ and
$(3,3)$ pairs equivalent by reality. Thus both are absent under
the hypothesis of Theorem J, so the second profile comparison applies. The $(3,1)$ pair adds $O(k)$ to $N$ on these
logarithmic poles. It first enters the scaled row at order three.
Thus [X151 Theorem J](../X151/spin.md) applies as follows.
The ordinary finite places have the regularity conclusions of its
Theorems D,H. The pole comparison above has already removed the
need for any appeal to level six in that argument. For the remaining
poles its local equations use only $Q,C,M$ and the terms of $N$
**strictly below** order three. This includes the $3/2,5/2$
fractional test. The higher test involving $C_{42}$ in that proof
is solely at the already excluded $7/16$. Hence the global identities
(J1) through (J4) there follow unchanged, including the regularity
argument at $K=0$ since in these cases the first two pairs are absent.
The contradiction uses only the unaltered $Q_2$. This proves that
neither divergent type survives without the first two pairs.

We have now excluded all tested jets under the hypothesis of
Theorem J. With these jets zero through degree four the ten rows
coincide with X151's branch. If $k$ were nonconstant, the algebraic
Taylor series of $k,\tau,\sigma$ would give a real moving arc,
contradicting [X151 Theorem L](../X151/algebraic_rigidity.md).
This proves the final constant-curvature assertion.

## Reproduction

From the root

```sh
SW_THREADS=1 swarm/sw run X152 swarm/X152/transfer.py
SW_THREADS=1 swarm/sw run X152 swarm/X152/full.py
SW_THREADS=1 swarm/sw run X152 swarm/X152/partners.py
```


