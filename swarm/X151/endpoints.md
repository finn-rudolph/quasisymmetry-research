# Initial bounds at zeros and poles of curvature

This is a separate derivation of the parts of [X87's zero](../X87/zeros.md)
and [pole](../X87/poles.md) tables used here. It uses the first three
rows only. Throughout $k$ varies, the state is algebraic over
$\mathbb C(k)$ and the **profile constants** are real, with $n\ne0$.
Use $x=-n\sigma$, $L=Dk/k=p-x$, $T=\tau-I+n/k^2$, $G=p^2+T^2$,
$h=k^{-2}$, and $J^2=-1$. The compact curve is complex.
All exponents refer to powers of $k$ at the place. So $k^a$ grows
when $a<0$ at zero and when $a>0$ at infinity.

The two inputs are
$$
 D=L k\,d/dk,\qquad Dx=x^2+n^2(1-h^2)+2nhT
$$
and the three necessary rows $Q,C,M$ in [Lemma E](pole_edges.md).
Use the explicit [identity for $3Q$](finite_poles.md) and the
[differential multipliers](row_lifts.txt). In a signed chart
$R=p+JT,\ q=p-JT,\ s=x-Jnh$, so $G=Rq$ and
$Ds=s^2+n^2+2Jnhq$.
If $L\sim Y k^b$, the nominal coefficient of $D^j f$ for
$f\sim F k^z$ at power $z+jb$ is
$$
 F Y^j\prod_{i=0}^{j-1}(z+i b).
$$
This includes cases in which the coefficient vanishes. A weak
bound allows a zero amplitude. In particular, if $L$ is bounded
we can use $b=0$, $Y=\lim L$.

## Tilt larger than both $1$ and $h$

Write $x\sim X k^a$, so $a>0$ at infinity or $a<-2$ at zero.
If $L=o(x)$, then $p\sim x$ and $T\sim-k^2x^2/(2n)$.
Now $(-4xp-12nhT)G\sim2x^2G$ dominates $3Q$, impossible.
If $x=o(L)$, write $L\sim Y k^b$. Then
$T\sim a k^2 L x/(2n)$ dominates $p$, and $3Q$ at $L^2G$
has coefficient $8c(2c+b-2)$ with $c=a+b+2$, also impossible.
Indeed $D^2G\sim2c(2c+b)L^2G$ and $p\sim L$.

Thus $L\sim Yk^a$. Put $t=X/Y$. If $t\ne a$, then
$T\sim t(a-t)Y^2 k^{2a+2}/(2n)$.
After removing $Y^6t^2(t-a)^2/(6n^2)$ and
$-Y^8t^3(t-a)^3/(16n^3)$ from the respective coefficients of
$Q,C$ at powers $6a+4,8a+6$, one obtains
$$
 40a^2-23at+56a+t^2-22t+16,\qquad
 80a^2-77at+112a+2t^2-70t+32.
$$
Subtract twice the first from the second. This gives $-(31a+26)t$,
impossible. Consequently $X=aY$ and $T=o(k^{2a+2})$.

Suppose $T\sim Z k^c$ grows faster than both $k^a$ and $k$.
The coefficient of $3Q$ at power $2a+2c$ is
$4Y^2 Z^2(a+4c)(c-a-1)$. At zero $c<a<-2$ so this cannot vanish.
At infinity $c=a+1$ is possible, but the coefficient of $C$ at
$5a+3$ is $-Y^2 Z^3a(18a+13)/2\ne0$. This proves the bound
$T=O(k^a)$ at zero and $T=O(k^{\max(a,1)})$ at infinity.

### When the two leading squares cancel

For $a>1$ at infinity, or $a<-2$ at zero, $3Q$ at $4a$ gives
$$
 -20aY^2\big((a+1)^2Y^2+(\lim T/k^a)^2\big)=0.
$$
Choose the sign so $R\sim2(a+1)Yk^a$, $q=o(k^a)$. In what
follows $c$ is the exponent of **$q$**, with coefficient $Z$.
If it vanishes identically use all applicable weak bounds directly.
In these two open ranges
$$
 2-a<c<a\quad\text{at infinity},\qquad
 a<c<-a\quad\text{at zero},
$$
the coefficient of $3Q$ at $3a+c$ is
$$
 4(a+1)Y^3Z(3a+2c)(c-a-2). \tag{1}
$$
At infinity this is impossible, so $q=O(k^{2-a})$ there.
At zero the only possible exponent is $a+2$.
Here $C$ at $5a+2$ gives
$2JY^4Z(a+1)(3a+2)(3a^2-8a-4)$, impossible.

Continue at zero with $q=O(k^{-a})$, $Z=\lim q/k^{-a}$.
Let $K_*=I^2-3Jb_{11}$. The coefficients of $Q,C$ at $2a,3a$
after removal of nonzero scalars are
$$
 -K_*+2(a+1)YZ,\qquad (a-1)K_*+(19a^2+14a+2)YZ .
$$
Hence $7a(3a+2)YZ=0$, so $Z=K_*=0$. Reality gives
$I=b_{11}=0$. Substitute this in the rows. Formula (1) now holds
also at $-a<c<2-a$. The only possible exponent is $-3a/2$,
requiring $-4<a<-2$. Here $C$ at $5a/2$ gives
$9JY^4Za^2(a+1)(13a+8)/4\ne0$. Thus $q=O(k^{2-a})$ at zero too.

### Common determinant

At either end put $g=\lim G/k^2$, allowing zero, and
$d=2-4b_{20}+2b_{02}-\mathrm{pp}$. Suppose $a>2$ at infinity
or $a<-2$ at zero. Insert
$$
 x\sim aY k^a,\quad R\sim 2(a+1)Yk^a,\quad
 \lim q/k^{2-a}=g/(2(a+1)Y).
$$
At zero retain $I=b_{11}=0$. Take coefficients of $Q,C,M$
at $2+2a,2+3a,4a$ respectively, divide by
$aY^2/3,-JY^3(a+1)/4,-Y^4/3$ respectively, and write the three
equations as $A(g,d)^\mathsf{T}=b_*$. The augmented determinant
in both cases is
$$
 9a^3(a+2)(185a^3+378a^2+216a+32).
$$
This cannot vanish. At $a=-2-z$, $z>0$, all coefficients of the cubic
in $z$ are negative. Thus the tilt is $O(h)$ at zero and $O(k^2)$
at infinity. For $1<a\le2$ at infinity we already have
$q=O(k^{2-a})$. This weak estimate suffices in [Lemma E](pole_edges.md).
The leading equations there also imply $g\ne0$ in that range.

## Bounded tilt at infinity and bounded relative speed

Let $X,Y$ be the limits of $x,L$ respectively. Riccati gives
$\lim T/k^2=-(X^2+n^2)/(2n)$. If this is nonzero, the $Q,C,M$
coefficients at $4,6,6$ divided by
$(X^2+n^2)^2/(6n^2),-(X^2+n^2)^3/(8n^3),(X^2+n^2)^4/(8n^4)$
are $u,v,w$ with
$$
 \begin{aligned}
 u&=X^2-22XY+16Y^2+4n^2,\\
 v-u&=-13XY+2n^2,\\
 w-11u&=-151XY+168Y^2+17n^2.
 \end{aligned}
$$
These cannot all vanish. They would give $XY=2n^2/13$,
$Y^2=27n^2/728$, $X^2=-110n^2/91$, violating
$X^2Y^2=(XY)^2$. Hence $X=Jn$ for one sign.

If $T\sim Z k^c$ with $1<c<2$, let $u,v$ be the coefficients
of $3Q/(2Z^2),2C/Z^3$ at $2c,3c$ respectively. Their difference
$v-2u$ is $-13JYcn+4n^2$. With this value of $Y$,
$u=n^2(24-141c)/(169c)$ is nonzero. Thus $T=O(k)$.

Putting $r=Y/(Jn)$ and $g=\lim T^2/k^2$, the equation $Q$ at
power two gives $b_{02}-b_{20}=1/2+r+Jb_{11}+(1+4r)g$.
When $T\sim Z k^c$ with $0<c\le1$, use this value in $C$ at
power $2+c$ and remove $Zn^2/4$. We obtain
$$
 \begin{cases}
 (r+1)(2g-9r-4)=0,&c=1,\\
 c^2r^2-2cr^2-cr-8r^2-12r-4=0,&0<c<1.
 \end{cases}
$$
[Theorem H](infinity.md) then uses $N$ to complete this part.

## Speed larger than the tilt scale

Take $L\sim Y k^b$. Here $x=O(1),b>0$ at infinity or
$x=O(h),b<-2$ at zero, so $p\sim L$.

At infinity Riccati gives $T=o(k^{b+2})$. At $T\sim Z k^c$,
$\max(b,1)<c<b+2$, the $3Q$ coefficient at $2b+2c$ is
$8Y^2Z^2 c(2c+b-2)$, impossible. Put $Z=\lim T/k$
when $0<b\le1$. For $0<b<1$ the $Q,C$ coefficients at
$2b+2,2b+3$ are
$$
 \frac23Y^2 b(4Z^2+1),\qquad \frac14Y^2 Z(16bZ^2+7b+9),
$$
inconsistent. At $b=1$ the two coefficients at $4,5$ are
$$
 \frac23Y^2(4Y^2+4Z^2+1),\qquad 4Y^2 Z(Y^2+Z^2+1).
$$
Thus $Z=0,\ Y^2=-1/4$. If $T$ still has a positive exponent
$c<1$ with nonzero amplitude $Z_*$, the coefficient of $C$ at
$4+c$ is $-Z_*c(c+2)(c+3)/16$, impossible. This proves the
fast entry of [Theorem H](infinity.md).

### Excluding $b>1$ at infinity and $b<-2$ at zero

At zero Riccati gives $T=O(k^b)$ with
$\lim T/k^b=-(\lim x/h)Y/n$. At infinity the same bound follows
from the preceding paragraph. At either end $3Q$ at $4b$ gives
$$
 8b(3b-2)Y^2\left(Y^2+(\lim T/k^b)^2\right)=0 .
$$
Thus $R\sim2Y k^b$ and $q=o(k^b)$ for a choice of sign. With
this sign $x/h\to Jn$ at zero. Use $s=x-Jnh$. It is bounded
at infinity. If it has a pole at zero, say $s\sim S k^e$ with
$-2<e<0$, then $Ds\sim eY S k^{e+b}$ and $s^2=o(Ds)$.
Consequently $q$ has exponent $c=b+2+e$ between $b$ and $b+2$.

In this last case, and also for bounded $s$ with
$2-b<c<b$ at infinity or $b<c<2-b$ at zero, if $q\sim Z k^c$
then $3Q$ at $3b+c$ gives
$$
 8Y^3 Z (b+c)(2b+c-2)=0.
$$
This excludes the pole of $s$. With bounded $s$ it leaves only
$c=-b$ at zero. But $C$ at $3b$ gives $4JY^4 Z b^2(b+2)$
there, impossible. Now $q=O(k^{2-b})$ at either end.
Putting $Z=\lim q/k^{2-b}$ the coefficient of $Q$ at $2+2b$
is $2Y^2b(8YZ+1)/3$. With $8YZ=-1$ the coefficient of $C$ at
$2+3b$ is $-JY^3 b(b+1)(b+2)/2\ne0$. This proves both exclusions.

## The weak bounds at zero

We have $x,L=O(h)$, hence $T=O(h)$ by Riccati. Write
$X=\lim x/(nh)$, $Y=\lim L/(nh)$. Now
$\lim T/(nh)=(1-X^2-2XY)/2$. Put
$$
 H_*=(X^2+1)((X+2Y)^2+1).
$$
At $k$ powers $-8,-10,-14$ in $Q,C,M$ respectively the initial
coefficients are $n^4H_* f/6,-n^5H_* g/48,n^6H_* m/24$
for polynomials $f,g,m$ in $X,Y$ printed in the transcript.
Here $f=X^2+24XY+64Y^2+1$. The two resultants of $f$ with
$g,m$ in $Y$ have monic gcd $(X^2+1)^3$. In particular
$H_*=0$ in every case, giving the alternatives used in
[Theorem D](zero_places.md).

## Reproduction

Run both commands from the repository root
```sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/dominance.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/endpoint_cert.py
```
[Common code](endpoint.py) · [leading $Q$ terms](dominance.txt) ·
[exceptional cases](endpoint_cert.txt). Evidence is exact internal
verification, pending independent review.

In the code each exponent vector gives the powers of $x,D,p,T$,
or $x,D,R,q$ in signed mode 1. In mode 2 the first entry stands
for $s$, and in mode 3 we specialize $I=b_{11}=0$ before forming
the faces. A vertex uses $k$ weight 1 and a recession ray weight 0.
For each full polynomial the code intersects the monomials of
maximal weight at every vertex and along every ray, taking minimal
weight for the end $k=0$. It requires a nonempty intersection.
Since monomial weights are affine in the exponents, this gives
exactly the active monomials in the relative interior, including on
separately checked lower-dimensional regions. The displayed formulas
are evaluations of these monomials with the nominal jet rule.
No genericity of amplitudes is needed to use a weak bound.
