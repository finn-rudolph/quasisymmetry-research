# Constant $T_q$ with $P_q$ free

Use the notation of [Theorem A](algebraicity.md). In particular
$x=-n\sigma$, $p=P_q$, $n=\nu$, $h=k^{-2}$ and $I=I_2$.
Suppose $T_q=\tau-I+nh=t$ is constant. This fixes the coefficient
of $k^{-2}$ in the torsion and leaves $k,\sigma$ free to move.

**Theorem B, periodic part.** On the real particular branch, for smooth
periodic data satisfying the equations through level 5 with $T_q$
constant, either the state is constant or $P_q=T_q=0$. Adding level 6
leaves only the constant state. Spatial closure then forces a circle.
In particular no assumption about the length of a coefficient period
relative to a closing period is needed.

The following local statement is stronger than the periodic conclusion
needs. On a moving real subarc through level 5 the only possibilities
before the final scalar-profile test are
* $p=t=0$, the [M23 class](../M23/theorem.md), or
* $t\ne0$, with
$$
 \begin{aligned}
 g&=\frac{t(t^2-4n^2)}{8n}>0,&
 k^2&=\frac{p^2+t^2}{g},\\
 x&=\frac p2+\frac{ngp}{t(p^2+t^2)},&
 Dp&=\frac{p^2}{2}+\frac{3t^2}{8}+\frac{n^2}{2}>0 .
 \end{aligned} \tag{1}
$$
The proof uses real signs only after treating **all** places of the complex
curve. Evidence is a written proof with exact coefficient checks, internally
checked. [Coefficient program](tconst_faces.py) · [Output](tconst_faces.txt)

## The divisor

By Theorem A we can work on a compact connected algebraic curve with
nonconstant $k$ and meromorphic $p,x$. All the identities hold in the function
field with $D=(p-x)E$, $E=k\,d/dk$. At a zero or pole of $k$, an exact
power $k^a$ has $E$-multiplier $a$ to leading order. We use rational
Puiseux exponents and allow the leading derivative to vanish for a
nonzero finite limit.

Put $G=p^2+t^2$, $w=Dp$, $j=Dw$,
$d=2-4b_{20}+2b_{02}-\mathrm{pp}$ and
$f=-1+2b_{20}-4b_{02}-\mathrm{pp}$. The unsolved equation is
$$
\begin{aligned}
 0=3Q_2={}& 8n^2h^2G
 +h\{n^2d-4n(3t+2I)G+4nt(I^2+w)-12nb_{11}p\}\\
 &+k^2\{n^2 f+6nx b_{11}+dx^2-6xp+2w\}\\
 &+2n^2(G-I^2)-4nt(1+d)+4nI-4xp(G-I^2+w)
 +12xt b_{11}-16p^2w+8pj+8w^2-2\mathrm{pp}.
\end{aligned} \tag{2}
$$
We show that $G/k^2$ has no poles.

**Above $k=k_0\ne0,\infty$.** If $x$ has a pole in $u=k-k_0$,
$Dx=x^2+W$ with $W$ bounded gives $p-x=O(u x)$ by division by $Ex$.
Then $p\sim x$ and $w/p^2\to1$ by the same leading powers in $Ep,Ex$.
The two limits at $(y,v)=(1,1)$ in Theorem A apply
($T_i=0$ for $i>0$, so all coefficients are bounded), contradicting
$n\ne0$. If $x$ is bounded and $p\sim P u^{-m}$ with $m>0$,
then $w\sim-m k_0 p^2/u$, $j\sim m(2m+1)k_0^2p^3/u^2$. The sum
$8pj+8w^2$ alone dominates (2), with nonzero factor $8m(3m+1)$.
Hence neither $p$ nor $x$ has such a pole.

**Above $k=\infty$.** Suppose $x\sim X k^a$, $a>0$. Then
$p-x\sim x/a$ by Riccati, so $x/p\to y=a/(a+1)$,
$w/p^2\to y$, $j/p^3\to 2y^2$. For $a>1$ equation (2) divided by
$p^4$ gives $20y(y-1)=0$, impossible. If $x$ is bounded and
$p\sim P k^b$ for $b>1$, the same quotient instead gives
$8b(3b-2)=0$. This proves $p,x=O(k)$ at infinity.

**Above $k=0$.** The same $20y(y-1)$ test works for $a<-2$,
since $x^2$ would still dominate $W$ and $p\sim(1+1/a)x$.
With $x=O(h)$ an exponent $b<-2$ of $p$ is likewise excluded by
$8b(3b-2)$. It follows that
$$
 A=\lim x/(nh),\qquad B=\lim(p-x)/(nh)
$$
are finite and $A(A+2B)=1$ by Riccati.
The leading $Q_2,C_{32},Q_3$ equations then force $A^2+1=0$.
For the coefficient check take $k=1$, $x=An$, $p=(A+B)n$,
$D^ip=(-2Bn)^i i!\,(A+B)n$ in each highest part for
weights $-1,2,2,2(i+1)$ respectively. Substituting
$B=(1-A^2)/(2A)$ leaves a gcd supported on $A^2+1=0$.
This is also the bounded face of [X87's zero theorem](../X87/zeros.md).
Thus $A=J$ with $J^2=-1$, $B=-J$ and $p=o(h)$.

If $p\sim P k^a$ with $-2<a<0$, then $w\sim-a x p$ and
$j\sim a(a-2)x^2p$. Dividing (2) by $n^2 h^2p^2$ gives
$8+12a-16a^2=0$. Both roots are irrational. Thus $p$ is bounded.
In fact $x-Jnh$ is bounded and $p\to Jt$. Indeed $s=x-Jnh$ obeys
$$
 Ds=s^2+n^2+2Jnh(p-Jt).
$$
A pole of $s=o(h)$ gives a term of size $hs$ on the left, strictly
larger than either term on the right. Bounded $s$ gives $Ds=o(h)$,
so $p\to Jt$.

For $t\ne0$, suppose $p-Jt\sim C k^a$ with $0<a<2$.
Then $w\sim-a x C k^a$ and $j=a(a-2)x^2 C k^a(1+o(1))$.
Dividing (2) by $Jt n^2h^2 C k^a$ gives
$16+8a-8a^2=0$, impossible. Thus $G=O(k^2)$.
For $t=0$, an exponent $0<a<1$ of $p$ instead gives the same
irrational quadratic as above, since $h^2p^2$ still dominates $h$.
So $p=O(k)$ and again $G=O(k^2)$.

We have proved on the compact curve that $G/k^2$ is regular, hence
$$
 p^2+t^2=g k^2
$$
for a constant $g$. On the real arc $g\ge0$, with equality exactly in
the first case of Theorem B.

## Positive norm and the arclength sign

Suppose $g>0$. Then $p$ varies. At each pole of $k$, $p\sim P k$
with $P^2=g$. If $x$ were bounded, (2) divided by $p^4$ would
give $8+2/g=0$, impossible. Hence $x$ has exponent one and
$x/p\to1/2$. All poles of $p$ lie above $k=\infty$.
View $x$ as an algebraic function of $p$. Riccati becomes
$$
 \frac{dx}{dp}=\frac{p(x^2+W)}{(p^2+t^2)(p-x)},\qquad
 W=n^2+\frac{2ntg}{p^2+t^2}-\frac{n^2g^2}{(p^2+t^2)^2}.
$$
There is at most one Puiseux branch at infinity subject to $x/p\to1/2$.
For $y=x/p$ the equation $p\,dy/dp=F(y,1/p)$ has
$F(y,0)=y(2y-1)/(1-y)$, whose derivative at $1/2$ is $2$.
The first difference of two solutions, of order $p^{-a}$ with $a>0$,
would require $-a=2$. All conjugates over $\mathbb C(p)$ satisfy
the same equation and the same limit, since every place at infinity
extends to the original curve. Separability thus implies $x\in\mathbb C(p)$.
The symmetry $(p,x)\mapsto(-p,-x)$ and uniqueness make $x$ odd.

For $t=0$ the pole at $p=0$ has exact order two by $x\sim Jnh$,
contradicting oddness. For $t\ne0$ the only possible finite poles are
$p=\pm it$. At each, $x-nhp/t$ is regular by $x-Jnh=O(1)$ and
$p-Jt=O(k^2)$ with the corresponding $J$. Subtracting this term leaves
the odd polynomial $p/2$. Substitution into Riccati gives
$8gn=t(t^2-4n^2)$, and $Dp=(p^2+t^2)(1-x/p)$ now gives (1).

## Smooth periodic consequence

On every open interval of varying curvature one can take a smaller
arc to which the argument applies. On every constant-curvature interval
the [X85 theorem](../X85/constant_curvature.md) makes the state constant.
On either type of subarc $Dp\ge0$, hence $Dp\ge0$ everywhere by
continuity. Periodicity forces $p$ constant. A moving arc then needs
$p=t=0$ and therefore the entire state is on the M23 branch.
At level 6 [X31's exact exclusion](../X31/fifth_theorem.md)
disallows the moving branch. Constant $k,\tau,\sigma$ give a helix.
A nonzero constant torsion makes $\tau\,\mathbf T+k\,\mathbf B$
a fixed vector with nonzero tangential projection, so a closed curve
is circular. This last step permits multiple traversals and does not
interpret a shorter coefficient period as a spatial period.

## Local strengthening and a new real level-four arc

**Theorem B, local part.** In fact alternative (1) fails already at level 5
for every real profile. Thus on $T_q$ constant a moving germ through
level 5 must have $P_q=T_q=0$. Through level 6 **even an arc** with
constant $T_q$ has constant $k,\tau,\sigma$. This conclusion includes
smooth germs. Any nonconstant curvature would have a smaller regular
moving arc, to which the proof applies. For constant curvature invoke
[X85](../X85/constant_curvature.md).

There is a real level-4 example of (1). Up to the sign choice below, it
has a unique parameter triple among the real solutions of (1) through
level 4. This supplies a new check at the $a=1$ unbounded-tilt pole of
[X87's table](../X87/poles.md), with bounded spin. It is an **open**
arc. $Dp>0$ prevents even periodic intrinsic data, and the pole of the
real tangent solution occurs at finite arclength. Thus it cannot act as
a spatially closed counterexample.

### Exact certificate

Use [cone_cert.py](cone_cert.py) and [its transcript](cone_cert.txt).
For (1) set $Z=p^2+t^2$, $k^2=Z/g$, $x=p/2+p(t^2-4n^2)/(8Z)$. Take
$D=(p^2/2+3t^2/8+n^2/2)d/dp$ in the free-jet rows of
[jet.py](jet.py). For each raw row multiply by $g^m$, where $2m$ is
its largest nonnegative exponent of $k$. The exponent is even in
every monomial. Use Laurent powers of $Z$ and reduce $p^2=Z-t^2$.
Index $2j$ denotes the coefficient of $Z^j$, and $2j+1$ that of
$p Z^j$. These are independent on the arc since the even and odd
rational functions of the varying $p$ separate. The script groups by
this index and solves the lower conditions. In its printed symbols
$D=d$, $E=f$, $B=b_{11}$, $u=\mathrm{pp}$, $(c,d)=(c_{30},c_{12})$,
$J=I_4$, $j=j_2$.

| Scaled row | Indices used for the triangular solve | Unknowns in order |
|---|---|---|
| $Q_2$ | $4,3,2,0$ | $d,b_{11},f,\mathrm{pp}$ |
| $C_{32}$ | $4,3,2,0$ | $c_{12},c_{21},c_{30},I_4$ |
| $Q_3$ | $2$ | $j_2$ |

All pivots are products of nonzero rationals and powers of
$n,t,t-2n,t+2n$, which are nonzero by (1). $c_{21}=c_{03}$
and the common coefficient is free. Set it to zero for the example.
The script checks the remaining rows, obtaining exactly the three
residual polynomials printed at $C_{32}[-2],Q_3[4],Q_3[0]$ up to
nonzero factors and multiples. Substitute
$$
 r=I/t,\quad b=n/t^3,\quad z=n^2/t^2,\quad
 g=(1-4z)/(8b),
$$
dividing these three polynomials by $t^4,t^6,t^8$ respectively.
The first solves for $b$ with constant coefficient $1088$.
In the other two polynomials substitute that value, clear numerical
denominators and take the resultant in $r$. Up to a nonzero scalar it is
$(4z-1)^2(4z+7)^2 F(z)$, with $F$ squarefree of degree 21.
For real parameters in (1) both exceptional factors are nonzero.

The penultimate polynomial subresultant is linear in $r$ with leading
coefficient invertible modulo $F$. Hence every qualifying common zero
has $r=R(z)$ for the polynomial found by inversion modulo $F$.
Conversely substitution into both equations and reduction modulo $F$
give zero, so all roots of $F$ do give common zeros. The definition
$b=n/t^3$ is enforced by taking $t=\pm(z/b^2)^{1/4}$ and $n=bt^3$.
Exact real-root intervals of width at most $10^{-115}$ and Arb signs
leave one of the five positive $z$ roots with $g>0$.
It is in $(24,25)$ and has
$$
 (r,b,g)\simeq(10.020675844,-4.705782134,2.556113288).
$$
One sign gives $(n,t,I)\simeq(5.046414745,-1.023568804,-10.256851193)$,
$\mathrm{pp}\simeq-1374.933041$. The other negates all three of
$n,t,I$. These approximations are for identification. Formula (1),
the isolated root, the triangular solve and the Frenet equations give
the arcs without any rounded input. They have genuine nonzero pressure
derivative. No sufficiency for a convergent field is asserted.

Finally the scaled $C_{42}[8]$ coefficient sees neither any new level-5
constant nor $c_{21},c_{03}$. With the triangular values above one has
the exact identity
$$
 (g^3 C_{42})[8]-\frac{7}{10n}(g^2 Q_3)[4]
   =\frac{g}{160n}\left(5247g^2+2152g-80\right).
$$
Here the brackets apply to the indicated scaled rows. The right hand
quadratic, multiplied by $(8b)^2$ and pulled back via $r=R(z)$, has
gcd one with $F$ over $\mathbb Q$. Thus it cannot vanish there.
Also $125<|(g^3 C_{42})[8]|<126$ directly on both physical boxes.
This excludes (1) locally.

### Reproduction

Run from the repository root.

```sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/tconst_faces.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/cone_cert.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/check_rows.py
```

[check_rows.py](check_rows.py) uses the [M23 engine](../M23/engine_p.py)
with [M141's level-five sources](../M141/lane/level5.py) and
[a homogeneous evaluation of its determinant](m23_local.py). It checks
all six **full symbolic rows** in the $T_i=E^i T$ chart before specializing
to constant $T$, including all scalar parameters. The [comparison](check_rows.txt)
has zero differences from X87's exporter in [jet.py](jet.py).
All these checks are internal.
