# The algebraic cubic case reduces to two conics

**Lemma L (CLAIM, internally checked).** Suppose the real moving
arc of [Theorem T](theorem.md) satisfies the forced equations through
**level five**, the lower state is algebraic over $\mathbb C(k)$
and a cubic pair is active. Then with $K=k^2$, $I=I_2$ the arc has
$$
 K=a+\sqrt{a^2-1}\cos(2\omega(s-s_0)),\qquad
 \sigma=L/\omega,\qquad
 \tau=I+(\omega-n)a-\omega/K,\qquad a>1.
 \tag{1}
$$
The only possibilities for $n/\omega$ and the active harmonic
are $(4/3,3)$ and $(2,1)$ respectively. We do not assume a spatial
period. In particular simultaneous activation cannot survive P5.

This proof uses the accepted [X151 local calculations and spin argument](../X151/REVIEW.md).
The polynomial checks here are from the same underlying Cartesian
rows as X151. The approach of distinguishing zeros and poles of the
exponential and using regular complex normals at curvature zeros is
also used by X152. No unreviewed pole or algebraicity result of X152
is required here.

## 1. Ordinary places

Use $X,p,T,L,G$ and $N,A,B$ from [T](theorem.md), writing $x=X$
as in X151. Put
$$
 E=b_{02}-b_{20},\qquad d=2-4b_{20}+2b_{02}-\mathrm{pp},\qquad
 C_*=c_{30}-c_{12},\qquad D=d/ds .
$$
The lower rows $Q,C,M$ of [X151 Lemma E](../X151/pole_edges.md)
vanish. The reduced $N,A,B$ of [X151](../X151/row_lifts.txt)
are formed by subtracting multiples of derivatives of just these
three equations, so their values are exactly those of the
particular residuals. They are given by minus (1) of T.

Use the compact complex normalization of the curve of the real arc,
adjoining $u=e^{ins}$ by (2) of T. The germ and all identities extend
algebraically in this function field. Differentiation $D$ is
meromorphic. In particular $D=Lk\,d/dk=in u\,d/du$. Reality is on
the profiles and the initial arc, never a sign condition at an
arbitrary place. All orders below allow Puiseux denominators.

Call a place ordinary if $u$ is finite and nonzero there, even when
the map to $u$ is ramified. Then the cubic changes to $N,A$ are
bounded, and that to $B$ is $O(1+|p|)$. Here is the full transfer
needed at these places.

* At $k=0$ the [endpoint estimates](../X151/endpoints.md) use
  $Q,C,M$ alone. [Theorem D](../X151/zero_places.md) uses in addition
  $C_{42}$ at weight nine in $1/k$ in one subcase of $b=0$.
  Its change is bounded. Hence at each such place for a local sign
  $J^2=-1$,
  $x=Jn/K+O(1)$, $p,T=O(1/K)$, $p-JT=o(1)$ and $G=O(1)$.
  We also retain the refinements of D when $KT$ has zero or
  nonzero limit.
* Over finite nonzero $k$, [Lemma C](../X151/finite_poles.md)
  uses $Q_4$ only at weight ten in $x$ with $p\sim x$, against
  the change of weight at most one. Its reductions there use $Q_2$
  and derivatives, unchanged. [Lemma E](../X151/pole_edges.md)
  and [Theorem H](../X151/infinity.md) then only need the first
  three rows and $N$ at weight five. Thus $x,p,T$ are regular.
* An ordinary pole of $k$ has $L$ divergent. Indeed in a uniformizer
  $y$, $u-u_0$ has some positive order $b$ and $Dy$ has order $1-b$,
  so $D\log k$ has order $-b$. The endpoint estimates and E use
  $Q,C,M$ only. For divergent tilt H uses $N$ at powers 12 or
  $4+3\alpha$ in $k$, $0<\alpha\le1$. Thus only the fast and
  linear-tilt poles of H remain. At a fast pole
  [Theorem I](../X151/affine.md#first-corrections-at-infinity)
  uses $N$ at orders one and two after multiplying by $z^7$ with
  $z=1/(Yk)$, also unchanged. At linear tilt we later use only
  the leading $M$ equation once $b_{11}=0$ is known.

In particular, with $b_{11}=0$ and $j_2=0$, the necessary $C_*$
values at an ordinary pole are the following
[profile table](../X151/spin.md#why-every-infinity-now-has-the-same-type).
The first entry uses $d=12E+7$.
$$
 \begin{array}{c|c}
 \text{type}& C_*\\ \hline
 \text{fast}& -d^2/120-d/10+13/40\\
 \text{linear, }Y^2=-1/9 &(324E^2+234E+79)/162\\
 \text{linear, }Y^2=5/583 &(4078668E^2-6817602E+7244253)/2039334\\
 \text{linear, }Y^2=-3711/57904 &(173712E^2-1834833E+10436082)/86856 .
 \end{array}                                                   \tag{2}
$$

## 2. Every zero or pole of $u$ has $k=\infty$

Call these places logarithmic. There is at least one since $u$
is nonconstant. At them $D$ preserves orders in the sense of not
lowering them, and the derivative of a finite function tends to
zero. Indeed $u$ has nonzero order in a uniformizer so $D$ is a
unit times its Euler derivative. The extreme harmonic
$m=\max\{j\in\{1,3\}:(a_j,b_j)\ne(0,0)\}$ gives a pole of
$N$ at **every** logarithmic place, by reality of the pairs.
Here $L$ is always bounded.

At finite nonzero $k$ the argument with $c>\delta$ of
[X151 C](../X151/finite_poles.md#dominant-terms) excludes a pole
of $x$ by Riccati and $Q_2$ alone. In fact such a pole would have
$p\sim x$, $T\sim-k^2 x^2/(2n)$ and the leading part of $3Q_2$
would be $2x^2G$. With $x$ bounded Riccati also bounds $T$, so all
jets are bounded, contrary to the pole of $N$.

At $k=0$ the endpoint estimates give the case $b=1$ of X151 D
since $L$ is bounded. In that case only $Q,C,M$ are needed,
so for $s_*=x-Jn/K$ we have $s_*=O(1)$ and $p-JT=O(K)$.
It follows that $T-n/K$ and $\tau$ are bounded.

To see directly why the particular $N$ must now be regular,
replace the Frenet normal $\mathbf n$ and binormal $\mathbf b$
by $U=(\mathbf n-J\mathbf b)/k$, $V=k\mathbf b$. With tangent
$\mathbf t$ their oriented determinant is one and the normal
Gram entries are $0,-J,K$. Also
$$
 DU=-\mathbf t+(J\tau-L)U,\quad
 DV=-K\tau U+(L-J\tau)V,\quad
 D\mathbf t=K U+J V .
$$
All entries are regular. The degree-one map in disk variables $a,b$
is $a U+(b-s_* a/n)V$. At shape degree $j\ge2$ the radial equation,
longitudinal equation and Jacobian determine respectively the tangent
component, the $U$ component and the $b$ derivative of the $V$
component with pivots $j,-2,1$. Indeed the longitudinal projection
of $D U$ is $-1$, and the linear normal map has unit diagonal.
They give regular provisional coefficients by induction. The
remaining term $f a^j V$ contributes
$$
 \frac{j K}{j+1}\big((Df+2n\sigma f)a^{j-1}
                 -(j-1)n f a^{j-2}b\big)
$$
to the compatibility polynomial by the disk recurrence.
For $j=2,3$ its constant-in-$b$ equation forbids a pole of $f$,
since $K Df$ has strictly higher order than $f$ and
$Kn\sigma\to-Jn$. Thus both lower shapes are regular.
At $j=4$ the coefficient of $b^3$ is independent of $f$ and
regular, contradicting the pole of $N$. All sources used here
are particular through degree three with constant profiles.

## 3. Leading logarithmic test

Now $k\to\infty$ at such a place. By the unchanged endpoint
bounds, $x\to Jn$ and $T=O(k)$. Write
$$
 r=\lim L/(Jn)\in\mathbb Q\setminus\{0\},\qquad
 t=\lim T/k,\qquad g=t^2 .
$$
The relation for $r$ follows from the integer orders of $k,u$
and $D\log u=in$. The pole exponent of $N$ in powers of $k$ is
$e=m/|r|$.

Take weights $1,-1$ on $k,1/k$, weight one on all $T$ jets,
and zero on $x,p$ and all $p$ jets. Use the following additional
subtraction from X151's reduced $A=A_{42}$,
$$
 A'=A+2n^3k^4 Q-n^2 k^2(16C/5+77TQ/10).
$$
It does not change its value on the arc. The bounds on
$Q,C,M,N,A'$ are $2,3,2,4,4$. Write hats for the limits after
dividing by these powers of $k$. In particular $e\le4$.
After
$$
 E=1/2+r+J b_{11}+(1+4r)g
$$
from $\widehat Q=0$, the remaining leading equations include
$$
 \widehat C=-n^2t(r+1)(9r-2g+4)/4,\qquad
 \widehat A'+3J\widehat N=2nt(21r^2+48r-44)\widehat C/5
 \quad\text{modulo }\widehat M=0 .                            \tag{3}
$$
These are polynomial identities evaluated at $x=Jn,p=Jn(1+r)$,
$D^jp=0$ for $j\ge1$ and $D^jT/k=t(Jnr)^j$. The
[exact check](logarithmic.py) and [transcript](logarithmic.txt)
also verify
$$
 \widehat N=
 \begin{cases}
 -4Jn^3(r+1)^2(2r+1)/15 & t=0,\\
 2Jn^3(r+1)^2(3r+2)(16r+7)/5 & 2g=9r+4,\\
 0 & r=-1 .
 \end{cases}                                                 \tag{4}
$$

If $e=4$, the leading term in $DN=nA'$ now gives
$4Jr\widehat N=-3J\widehat N$, so $r=-3/4$ and $m=3$.
Otherwise $\widehat N=0$ and (4) applies. When $t=0$ these
alternatives give only $r=-1,-1/2,-3/4$. The open range
$T\sim c_0 k^c$, $0<c<1$, is impossible in each. Indeed
[X151's intermediate equation](../X151/endpoints.md#bounded-tilt-at-infinity-and-bounded-relative-speed)
is
$$ c^2r^2-2cr^2-cr-8r^2-12r-4=0. $$
The three left sides respectively reduce to $c(c-1)$, $c^2/4$,
$(9c^2-6c+8)/16$. Thus $t=0$ means bounded $T$.

## 4. Divergent spin

Here $t\ne0$. We use X151's [spin chart](../X151/spin.md)
with $z=t/(nk)$ and
$$
 x=Jn\mathcal X,\quad p=Jn\mathcal V,\quad T=tk\mathcal U,\quad
 (\mathcal X_0,\mathcal V_0,\mathcal U_0)=(1,1+r,1).
$$
Then $D=-Jn(\mathcal V-\mathcal X)z\,d/dz$, and Riccati reads
$$
 -(\mathcal V-\mathcal X)z\mathcal X'
   =\mathcal X^2-1+n^4 z^4/g^2-2z\mathcal U .
$$
Subscripts on the rows in this section mean coefficients in $z$
**after** dividing by $k$ to their respective weights in Section 3.

**New leading ratio $r=-3/4$.** Equation (3) forces $g=-11/8$.
The $E$ equation and $\widehat M=0$ give $b_{11}=0$,
$c_{03}=c_{21}$ by reality, and $C_*=277/32$.
At a first exponent $0<R<1$ the Riccati multiplier $2+rR$
is nonzero, forcing $\mathcal X_R=0$. The other two columns of
$Q,C$ then have determinant, up to sign,
$$
 -9n^4 t(R-4)(21R^2-28R-33)/128 .
$$
It has no such root. Thus $\mathcal X_1=2/(2+r)$. The pivots in
$Q_1,C_1,M_1$ for $\mathcal V_1,\mathcal U_1,b_{20}$ are
$-27n^2/4,-5n^2t/4,-65n^2/4$ in that order. They give
$$
                 A'_1+3J N_1=93 n^3/320.                    \tag{5}
$$
For this [calculation](logarithmic.py) a leading jet $a k^w$
with variation $b k^w z^R$ is differentiated by replacing the pair
$(a,b)$ by $Jn(rwa,r(w-R)b+w(\mathcal V_R-\mathcal X_R)a)$.
At order one include the weight-one-lower part with factor $n/t$.
The transcript uses $J=i$ with symbolic coefficients over the
rationals, hence covers both signs by conjugation, and both roots
of $t^2=-11/8$ by polynomial reduction.

But the dominant exponential in $N$ has exact logarithmic
derivative $-3Jn$. Thus it cancels identically in $A'+3JN$,
and every remaining term grows at most as $k^{4/3}$ even if both
pairs are present. This contradicts (5).

**Ratios $-2/3,-7/16$.** The two other nonunit divergent ratios
have $g=-1,1/32$ respectively, and $m=1$ by the exponent bound.
Then $N/k^4$ must start at $z^{5/2},z^{12/7}$ respectively.
This contradicts the first two indicial minors of
[X151 J](../X151/spin.md#local-restrictions), using $Q,C,M$
only. Their gcd roots are $9/2,48/7$ respectively and Riccati
first resonates at $3,32/7$ respectively. Hence no noninteger
exponent up to the indicated required order can occur in the state,
or in $N/k^4$.

**Ratio $-1$, possible third harmonic.** If $m=3$, $N/k^4$ starts
at order one. All the indicial comparisons **below** one in J
are unchanged. In particular the only possible first noninteger is
$3/5$ at $g=-1$. The quadratic obstruction at $6/5$ still works.
Indeed between $3/5$ and 1 the same linear test applies, and if
$3/5$ is present then $\mathcal X_{3/5}=0$. The order-$6/5$
comparison itself uses only $Q,C,M$ with the first variation
and its square. Any intervening exponent above one cannot enter
at $6/5$ by a product with a positive exponent since the smallest
is $3/5$. This excludes that variation by the nonzero $M$ value
224 in J. Thus there are no positive exponents below one.

Riccati gives $\mathcal X_1=2$. At order two it gives
$\mathcal V_1=\mathcal U_1=P$, regardless of intermediate
exponents above one. No two positive exponents other than $1,1$
can sum to two. After solving $Q_1,M_1$ for $d,b_{20}$, the
[direct calculation](logarithmic.txt) gives
$$
 C_1=\frac{n^2}{8t}(2g+1)(2Pg-P-g+1),\qquad
 N_1=\frac{12Jnt}{5}C_1 .                                    \tag{6}
$$
This uses $j_2=0$ and the leading $E,c_{30}$ equations without
assuming $g$ real. The two pivots are $-8n^2/3,-18n^2$. Hence a
third harmonic is impossible.

**Ratio $-1$, first harmonic only.** Now the first affected
coefficient of $N/k^4$ is at order **three**. All the necessary
conditions of X151 J for this ratio, including its global
contradiction once the places are of a single type, use $N$ only
strictly below that order. Here is the transfer in detail.

1. The local indicial tests, the obstruction to $3/5$ and the
   order-one equations give $b_{11}=0$, $g$ real,
   $c_{03}=c_{21}$ and
   $$ E=-1/2-3g,\qquad C_*=(58g^2+8g+1)/6 . $$
   In particular $C_*\ge 7/58$. For $g\ne-1/2$ we have
   $(2g-1)P=g-1$ and $d=-9g-1/2-1/(2(2g-1))$.
   At $g=-1/2$ the common $P$ is fixed by the $b_{20}$ equation
   and $d=17/4$. J's exclusion of the other fractional power
   $3/2$ uses $N$ through $5/2$ only. For a first fractional
   power between 2 and 3 the same minors still apply.
2. No ordinary curvature pole is compatible, by the
   [comparison to (2)](../X151/spin.md#why-every-infinity-now-has-the-same-type).
   No other divergent type remains. For a bounded $T$ pole
   the pairs $(E,C_*)$ from the leading equations are
   $(-1/2,1/6),(0,1/12),(-1/4,1/16)$ for $r=-1,-1/2,-3/4$.
   The first would require $g=0$ and both others violate the
   lower bound on $C_*$. Hence all poles share the divergent
   $r=-1$ data.
3. J's [compact-curve argument](../X151/spin.md#global-pole-comparison-fixes-even-the-resonant-jet)
   uses the finite regularity above, common first corrections,
   the integer coefficients through order two and the gap up
   to order three. Its order-two comparison is by $Q,C$ alone.
   In particular the regularity of $Df$ at $k=0$ there uses just
   D, the bilinear test from D and (J1). Therefore (J1)–(J4)
   still hold, with the same real parameters and signs. The
   [sinusoid rejection](../X151/spin.md#rejection-on-the-sinusoid)
   uses the original $Q,C,M$ and the order-one profile formulas
   only. This gives the same contradiction.

This finishes all divergent cases.

## 5. Regular functions and the conic

At every logarithmic pole we now have bounded $T$. The three
$(E,C_*)$ pairs just listed follow from $\widehat Q=\widehat M=0$
at $t=0$, including $b_{11}=0,c_{03}=c_{21}$ by reality.
Consequently all such poles have the same $r$. No ordinary pole
can occur by (2). Indeed each of its three linear-tilt quadratics
is strictly greater than $1/6$ on $\mathbb R$ by completing the
square. For the fast row the three values of $d=12E+7$ are
$1,7,4$, none giving the required $C_*$.

At an infinity $x-Jn=O(k^{-2})$. For a smaller positive correction
exponent $R$ Riccati would require $2+rR=0$, impossible for
$-1\le r<0$ and $R<2$. Thus both
$$
              G,\qquad f=K(1+x^2/n^2)+1/K
$$
are regular at infinity. They are regular over every finite $k$
by Section 1, including the cancellation of $1/K$ at zero.
Hence they are constant. On the real arc write $f=2a$ with
$a>1$ by positivity and motion. Set $b=Kx/n$ and $v=KL/b$ in the
function field. Then
$$
 b^2=2aK-K^2-1,\quad p=b(v+n)/K,\quad
 T=(1-aK)(v+n)/K,\quad G=(a^2-1)(v+n)^2 .
$$
Indeed differentiate $b^2$ using $DK=2bv$ and apply Riccati.
Since $K$ moves, $b$ is not identically zero. Thus $v$ is constant
and equals $rn$ at infinity. The equations $DK=2vb$,
$Db=2v(a-K)$ give (1) with $\omega=-rn$.

Finally $N$ computed on (1) is analytic with period $\pi/|\omega|$.
By continuation that period is also a period of its finite Fourier
expression. Every active index $j$ must have $j n/(2\omega)$
integral. This excludes $r=-1$ altogether and at $r=-3/4$
removes the first harmonic. At $r=-1/2$ the third harmonic was
already excluded by $e\le4$. This proves Lemma L.

To reproduce the new comparisons run
`PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 swarm/X158/logarithmic.py`.
