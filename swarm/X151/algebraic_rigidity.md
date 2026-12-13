# Real local rigidity for every algebraic pressure-axis germ

**Theorem L (CLAIM, written proof and exact internal checks).**
On the branch, through the ten rows and with the profiles specified
in [the brief](BRIEF.md), no moving real germ can have curvature and
torsion related by a nonzero polynomial. For a smooth arc on which
such a relation holds, $k,\tau,\sigma$ must be constant. In particular
the real spatially closed problem has only circles under the
hypothesis of a polynomial relation on the whole period. For
analytic data a relation on one open arc suffices.

The result does not assume any particular ratio of the period to
arclength frequency. It is a local obstruction. The
[subsequent combined argument](closed.md) uses X153 to drop the
algebraicity hypothesis. The assumptions concern the finite
reduction in the brief. Coverage by those equations is a separate
condition for an actual tube.

## How the proof fits together

On a moving smooth arc with the relation, [Theorem A](algebraicity.md)
gives a smaller moving arc with the entire state algebraic over $k$.
Use its compact complex normalization. The main steps are

1. [Theorem D](zero_places.md) controls all zeros of curvature,
   [Theorem H](infinity.md) all finite nonzero places and the
   leading possibilities at infinity. These use
   [Lemma C](finite_poles.md), [Lemma E](pole_edges.md) and
   the [endpoint estimates](endpoints.md). The latter rederive the
   required parts of [X87's leading pole analysis](../X87/poles.md).
2. [X87's bounded-pole theorem](../X87/result.md) excludes the
   case in which tilt, speed and spin are all bounded.
   [Theorem J](spin.md) excludes bounded tilt with divergent spin.
3. [Theorem K](mixed.md) excludes simultaneous linear growth of
   tilt and spin, then excludes mixtures of fast poles and poles
   with linear tilt. It uses the next coefficients found in
   [Theorem I](affine.md). Thus every pole has the same type
   and spin limit, and globally
   $T=t_0+bn/K$ for $K=k^2$ and $b,t_0$ real.

Here $n=\nu\ne0$, $T=\tau-I_2+n/K$, $p=x+L$, $x=-n\sigma$,
$L=Dk/k$, $D=d/ds$. The calculation below includes $b=0$.
Theorem I already excludes periodic analytic continuations.
We finish **locally** to avoid any propagation or gluing assumption.

## Fast poles

If $b=0$, Theorem D gives $G=O(K)$ at each zero of $k$. Thus $G/K$
is regular at all finite curvature by Theorem H and has limit $-1/4$
at every infinity. It would be constant negative, impossible on a
real arc. Hence $b\ne0$.

The fast-pole calculation of Theorem I forces $b=1$,
$DL=-K/4$ and $K=4(c-L^2)$ for a constant $c>0$. We may now
take $L$ as the variable, with $L^2<c$ on the real germ.
The first-order equation
$$
 \frac{dx}{dL}=\frac{x^2+n^2+n^2/K^2+2nt_0/K}{L^2-c}
$$
is regular on $(-\sqrt c,\sqrt c)$ at all finite $x$. The solution
continues as a real analytic function throughout this interval.
Indeed the algebraic relation continues by the identity theorem
and $x$ stays bounded on compact subintervals by Theorem H.
Equivalently the image curve in $(L,x)$ is the image of the
compact normalization under its two meromorphic functions, and
over such subintervals it has no point with $x=\infty$.
Thus finite-time escape in this variable is impossible.
As $L\to\sqrt c$ from below, $K\to0$. The only possible limiting
values of $Kx$ are $\pm\mathrm{i} n$ by Theorem D, impossible
on the real path.

## Linear tilt forces a rational curve

All remaining poles have the same $y=Y^2=-1/9$ or $5/583$ and
$d=2-4b_{20}+2b_{02}-\mathrm{pp}=8+80y$. The case $b=2$
is excluded locally by Theorem I. Put
$$
 z=\frac{p-bx}{2-b},\qquad Dz=z^2+a .
$$
Here $z$ is regular over finite nonzero $k$ by Theorem H and over
zeros by $p-JT=o(1)$ and $x-Jn/K=O(1)$ from Theorem D. This
includes $b=0$. We will deduce the displayed differential equation
directly below, so no assumption on $Dz$ at finite places is needed.
At each infinity use the coordinate of Theorem I,
$\xi=1/(Yk)$. Then
$$
 z=1/\xi+z_2\xi+O(\xi^2),\qquad
 x=1/\xi+x_2\xi+O(\xi^2).
$$
The order-two corrections $z_2,x_2$ are common by the order-one
and order-two pivots of Theorem I. A possible order-five resonance
is immaterial. By compactness $K-z^2/y$ is constant. Also $Kx$ is
regular over all finite $k$, and
$Kx-(z^3+(x_2-3z_2)z)/y$ is regular at infinity. Therefore
$$
 K=(z^2+c)/y,\qquad x=z+\frac{e z+f}{z^2+c}
 \tag{L1}
$$
for real constants. Both roots of $z^2+c$ are attained on the
normalization since $z$ has a pole. Neither root can be real, as
then $Kx$ would have a real value there, contradicting Theorem D.
Hence $c>0$ and $y=5/583$ by positivity of $K$ on the real arc.
The values of $Kx$ at $z=\pm\mathrm{i}\sqrt c$ give
$f=0$, $e^2 c=n^2 y^2$. In particular $e\ne0$.

Differentiate $K$ in (L1) using $DK=2KL$ and $L=(2-b)z+(b-1)x$.
This yields $Dz=z^2+a$ with $a=c+(b-1)e$. Substitution of (L1) in Riccati
$$
 Dx=x^2+n^2+(2b-1)n^2/K^2+2nt_0/K
$$
at powers $z^0,z^{-2}$ gives
$$
 a=3e+n^2,\qquad 2nt_0y=4ec-be^2.
$$
Let $\lambda=\sqrt c$, $U=e/c$, $\epsilon=ny/(e\lambda)=\pm1$,
$t=2-bU/2$ and $i=I_2/(\epsilon\lambda)$, where $i$ is real.
Write $S=1+(b-4)U=5-2t-4U=n^2/c>0$.
In terms of $w=z/\lambda$, $h=1/(1+w^2)$ the full substitution is
$$
\begin{aligned}
 n&=\epsilon U\lambda^3/y,&\quad\lambda^4&=y^2 S/U^2,\\
 K&=\lambda^2/(yh),& Dw&=\lambda(h^{-1}+(b-1)U),\\
 x&=\lambda w(1+U h),& p&=\lambda w(2+bU h),\\
 T&=\epsilon\lambda(t+bU h),& b&=(4-2t)/U .
\end{aligned} \tag{L2}
$$

## Exact rejection of (L2)

Use $E=b_{02}-b_{20}$, $B=b_{20}$, $C_*=c_{12}$, $H=j_2/n$,
$F_*=I_4/(\epsilon\lambda)$. By the linear-tilt equations in
Theorems I and K, $b_{11}=0$, $c_{03}=c_{21}$,
$$
 c_{30}=C_*+2E^2-\frac{6817602}{2039334}E+\frac H3+
             \frac{7244253}{2039334}.
$$
The order-two equation from the residual $N$ after the $M$ pivot is
$$
 4869865i^2+54587950 it+49718085t^2+(168973014-119200180 E)S=0.
$$

Pull $Q,C,M$ from Lemma E back by (L2), use $w^2=h^{-1}-1$,
and take the even part in $w$. This is necessary since $w$ varies.
Each Laurent coefficient in $h$ must vanish. Powers of $\epsilon$
and the residual power of $\lambda$ multiply entire equations
by units. Write subscripts for these powers of $h$. Remove numerical
units and nonzero factors $U,S$ throughout.

* $Q_{-1},Q_0$ solve for $E,B$ with pivots $3498 S,-679778 U^2$.
  The order-two equation above now gives
  $1025856 U=14965i^2+232950it+217985t^2-1330768t+2509080$.
* In the four equations $C_{-2},C_{-1},C_0,M_0$ the entries
  multiplying $C_*,H$ have ratio $4:3$ and $F_*$ does not occur
  in the first two. Take the augmented two-row determinant on the
  first two using $C_*$ and the augmented three-row determinant
  on the first, third and fourth using $C_*,F_*$. These determinants
  vanish even on rank-drop loci.
* $Q_1$ gives $(t-2)P=0$ with
  $$
  P=10U^2+(5(i+t)^2-60i-10t-10911)U-10i^2+10t^2-2732t+5424.
  $$
  At $t=2$, equivalently $b=0$, use $C_1$ after the $E,B$ pivots.
  It gives precisely $P|_{t=2}=0$ after removal of units. Thus
  $P=0$ in all cases.
* Use $P$ and those two determinants. Substitute $E,B$, reduce
  the last two numerators modulo $P$ as polynomials in $U$
  with constant leading coefficient, then substitute the displayed
  $U$. The three numerators in $(i,t)$ have degrees 4, 3, 7.
  Pair the first with each other by resultant in $i$. The degrees
  in $t$ are 10 and 18 and the monic gcd is one.

Thus the remaining tilt branch has no real moving germ. If a
smooth arc satisfying the polynomial relation had nonconstant $k$,
some smaller moving subarc would contradict this proof. Once $k$
is constant, [X85](../../knowledge/graph/121e6f10.md) forces constant
torsion and tilt. Spatial closure then forces a circle by the Frenet
equations. The argument also works for immersions and any number of
repetitions of an intrinsic period.

## Reproduction

Run `SW_MEM_GB=2 swarm/sw run X151 swarm/X151/tilt_cert.py`.
[Exact transcript](tilt_cert.txt) with the three final numerators.
[Verifier](tilt_cert.py) and [polynomial jet substitution](tilt_pure.py).
This reconstructs the rows from X87 and checks the two linear-tilt
formulas before eliminating. Each earlier theorem above links its
own proof and replay instructions. The conclusion depends on the
quoted level-six bounded-pole exclusion. A separate proof at
$b=0$ is [Theorem B](constant_T.md).

