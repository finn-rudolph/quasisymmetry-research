# The tilt residue and the norm at every curvature zero

**Theorem D.** On a moving algebraic orbit of [the brief](BRIEF.md)
with real profiles through level 5, every place over $k=0$ has a sign
$J^2=-1$ for which
$$
 x=Jn/k^2+O(1),\qquad p-JT=o(1),\qquad G=p^2+T^2=O(1).
$$
In fact, writing $b=\lim k^2T/n$, we have
* for $b\ne0$, $p-JT=O(k^2)$,
* for $b=0$, both $p,T$ are bounded and $G=O(k^2)$.

Here $x=-n\sigma$, $p=k'/k+x$, $T=\tau-I_2+n/k^2$, $n=\nu$.
The sign can vary with the place. In particular the second factor in
[X87's zero theorem](../X87/zeros.md) cannot be the only vanishing
factor. The result uses the real profile condition even at a **complex**
place. Evidence is a written proof with exact polynomial identities,
internally checked.

## Setup and the two residues

Let $h=k^{-2}$, $L=p-x$, $D=L E$, $E=k\,d/dk$,
$I=I_2$, $K=I^2-3J b_{11}$ and $A=2b_{02}-4b_{20}-\mathrm{pp}$.
With $s=x-Jnh$, $q=p-JT$, $R=p+JT$ we have
$$
 Ds=s^2+n^2+2Jnh q,\qquad G=Rq .
$$
Here $s$ denotes a shifted tilt, leaving $D$ for arclength differentiation.
By the [endpoint estimates](endpoints.md), also obtained by X87,
$x,L,T$ are $O(h)$. Riccati and the two factors there give, after
choosing a sign, exactly the possibilities
$$
 \lim \frac p{Jnh}=b,\qquad
 \lim \frac x{Jnh}=1\ \text{or}\ 2b-1 .
$$
In fact on the first factor $x/(nh)\to J$, while on the second factor
$(x+2L)/(nh)\to J$. Substitution in Riccati gives the assertion in
each case. For $b=0$ we can always choose the first sign.
In either case $q=o(h)$. All powers below are rational Puiseux powers.

Use the three rows $Q_2,C_{32},Q_3$ with respective weights
$w=8,10,14$. Give $k^{-1}$ weight one, $k$ minus one, $s$ two,
and $D^jp,D^jq$ weight $2+2j$. [The signed exporter](signed.py)
uses $T=J(q-p)$, the displayed equation for $Ds$ and free arclength jets.
Each row has maximal weight $w$, with steps of two. At weights $w,w-2$
every monomial contains some $q$ jet. In $(R,q)$ jets every such
monomial also contains an $R$ jet, by changing $J$ to $-J$ and $s$ to
$s+2Jnh$. This identity is checked in [zero_norm.py](zero_norm.py).
At weight $w-4$ the part independent of $q$ jets contains a $p$ jet
in every monomial and vanishes identically for $I=b_{11}=0$.

## 1. Two nonzero leading speeds, $b\notin\{0,1\}$

Put $m=b-1$. The two alternatives have $L/(Jnh)\to\ell=m,-m$
respectively. For $q\sim JnZ k^{d-2}$, $Z\ne0$, $0<d<4$,
only the terms of weight $w$ linear in $q$ jets can contribute
at weight $w-d$. Evaluate with
$$
 k=1,\quad s=0\ \text{or}\ 2mJn,\qquad
 D^jp=Jn b(-2Jn\ell)^j j!,\qquad
 D^jq=Jn Z(Jn\ell)^j\prod_{i=1}^j(d-2i).
$$
These are normalized jet values, with the power loss $d$ for $q$.
The product formula also allows a vanishing jet value.
Remove $Z$ and the powers of $n$ from each row. The three remaining
polynomials have the following gcds. After removing that gcd, take
the two resultants of the first with the second and third, respectively,
and then their gcd. All entries are up to numerical units.

| $\ell$ | Common factor | Resultant gcd eliminating $d$ | Eliminating $m$ |
|---|---|---|---|
| $m$ | $mb(d-4)$ | $m^3(2m+3)$ | $(d-6)(d-8)$ |
| $-m$ | $mb$ | $m^5$ | not needed |

Therefore $q=O(k^2)$ and $G=O(1)$. In the first case $s=o(h)$
is bounded, since a pole would make $Ds$ dominate $s^2+O(1)$.

In the second case apply the same evaluation with $d=4$, allowing
$Z=0$, and include the part of weight $w-4$ independent of $q$.
The first two equations are homogeneous linear in $K,Z$ with determinant
$1792m^4n^7 b^2/3$. Hence $K=Z=0$ and reality gives $I=b_{11}=0$.
Now the entire independent part of weight $w-4$ is gone. The second
line of the table excludes $4<d<6$ as well. At $d=6$ allow $Z=0$
and include the independent part of weight $w-6$. The three equations
in $A,Z$ have augmented determinant $-11776m^6n^{11}b^3/3$, which
does not vanish. This excludes the second alternative.

## 2. Vanishing leading speed, $b=1$

Here $s,L=o(h)$. Set $V=Ds-s^2-n^2=2Jnh q$. Then
$$
 G=V\left(1+\frac{s+L}{Jnh}+\frac{V}{4n^2h^2}\right),\qquad
 \tau=I-J(s+L)+\frac{V}{2nh}.
$$
Use free $L,V$ arclength jets. To reduce a row at high powers of $k^{-1}$,
replace $DV$ by $DV-Jk^2 Q_2/(4n)$, and $D^jV$ by the $(j-1)$st
derivative of the latter. Its largest $k^{-1}$ power is zero, at
which only jets of $V$ of order less than $j$ occur. Thus descending
first in the $k^{-1}$ power and then in jet order is triangular.
Use this operation on $C_{32}$ through power zero, keeping the entire
polynomial, including terms of negative power. Denote the result by $C$.

Suppose $V$ has pole exponent $\gamma>0$. Let $e$ be the larger pole
exponent of $s,L$, so $0<e<2$ and $\gamma\le2e$ by $V=Ds-s^2-n^2$.
Give $s,L,D$ weight $e$ and $V$ weight $\gamma$. The bounds for
$Q_2,C$ are $2+e+\gamma,3e+\gamma$ respectively, checked at the
three vertices $(0,0),(2,0),(2,4)$. For positive $\gamma$ the top
parts in the open triangle and on $\gamma=2e$ are
$$
 \frac{4Jnh}{3}(sV-3DV),\qquad
 \frac{46J}{3}s^3 V+
 \mathbf 1_{\gamma=2e}\frac{31J}{2}s V^2 .
$$
The first forces both $s,L$ to have pole exponent $e$ and
$s/L\to t=-3\gamma$, since $DV\sim-\gamma L V$.
Thus the second requires $\gamma=2e$, where $V/L^2\to-t(t+e)$.
After division by $J L^3 V$ the second becomes $-522e^3$, impossible.

So $V$ is bounded. If $s$ has a pole, then $L$ has that same exponent
$e$ and $s/L\to-e$. At $\gamma=0$ the two top parts give
$V(0)+K=46V(0)+4K=0$. Hence $V(0)=K=0$, $I=b_{11}=0$.
Then $V=O(k^e)$, since for $V\sim C_* k^\delta$ with $0<\delta<e$
the first top part still requires $s/L\to3\delta$. This last weight
bound follows between $(0,0),(2,0),(2,-2)$ after the substitution
$I=b_{11}=0$. Use $\gamma=-e$ and set $Y=\lim JsV/n$. Now
$DV=-sV+o(1)$. The three rows $Q_2,C,Q_3$ at weights $2,2e,2+3e$
have coefficient matrix in $(Y,A,1)$, after nonzero scalings,
$$
 \begin{pmatrix}8&-2&-3\\184&-16&-45\\572&-62&-129\end{pmatrix}.
$$
For $Q_3$ use the same triangular reduction through power two.
The determinant is $4968$. This contradiction proves $s=O(1)$.
Thus $G$ is regular and $q=O(k^2)$ in this case.

## 3. Vanishing quadrupole residue, $b=0$

Choose initially $x/(Jnh)\to1$, so $L/(Jnh)\to-1$.
Write $R\sim Jn R_0 k^\alpha$, $q\sim Jn Z k^\beta$ when both are
nonzero, with $\alpha,\beta>-2$, and $v=\alpha+\beta$. If $v<0$ the
top weight $w$ bilinear terms in $R,q$ dominate. Indeed their power is
$w-4-v$, both jet families occur in weights $w,w-2$, and $s=o(h)$.
Dropping nonzero factors, $Q_2$ gives $v^2-2\alpha-\beta-2=0$.
Substitution of $\alpha=v^2-v-2$, $\beta=-v^2+2v+2$ in the next
two equations gives
$$
 v(v-2)(2v^2-9v+16),\qquad
 -12v(v-2)(2v-7)(v^2-2v+4).
$$
Their gcd is $v(v-2)$, impossible. Hence $G$ is regular.
We use this same bilinear test whenever lower terms are strictly smaller.

### Excluding a pole smaller than $h$

Suppose either component has such a pole. Choose $J$ afresh so
$R\sim Jn R_0 k^{-a}$ is the large signed component, $0<a<2$,
$u=\lim x/(Jnh)=\pm1$. Then $q=O(k^a)$, $L/(Jnh)\to-u$.
Allow $q\equiv0$ in all weak bounds. For $u=1$ the shift $s$ is
bounded by the $Ds$ equation. For $u=-1$ use $t=x+Jnh=s+2Jnh$,
which satisfies $Dt=t^2+n^2-2Jnh R$. Since $t=o(h)$, comparison
of powers gives $t\sim 2R/a$.

For $u=-1$ first obtain $q=O(k^2)$. At exact exponent $\beta<2$
the bilinear test applies with the signs interchanged. The independent
part has weight at most $w-6+a$ by the $p$ jet property, below
$w-4+a-\beta$. The test requires $v=\beta-a$ equal to zero or two.
The former would require one exponent $-2$ and the latter is too large.
At $q=O(k^2)$ put $Z=\lim q/(Jn k^2)$. The $Q_2,C_{32}$ rows at
$w-6+a$ are homogeneous linear in $K,Z$ with determinant
$$
 -4R_0^2 n^7(a+2)(a^2-10a-12)/3 .
$$
Thus $I=b_{11}=0$ and $q=o(k^2)$ for $u=-1$.

For both signs the next bound is $q=O(k^4)$. In fact, at $q=0$
the three rows have weights at most $w-8+a$ with $R$ of weight $a$,
$D$ of weight two, and $s$ of weight zero if $u=1$, or $t$ of weight
$a$ if $u=-1$ after setting $I=b_{11}=0$. These bounds follow at
the two endpoints $a=0,2$ from [zero_b0.py](zero_b0.py). Thus for
$\beta<4$ the bilinear test again applies. The only new possible value
$v=2$ would require the two exponents $0,2$, excluding a pole.

Put $Z=\lim q/(Jn k^4)$, $W=n^2 Z$. At weight $w-8+a$ the three
rows are linear in $W$ and $A_*=A-JK s(0)/n$ for $u=1$, or $W,A$
for $u=-1$. In this evaluation a $D^j$ jet of a leading power $k^z$
contributes the multiplier $(-uJn)^j\prod_{i=0}^{j-1}(z-2i)$.
After division by $R_0 n^2,R_0 n^3,R_0 n^4$, the respective augmented
determinants are
$$
 -4a(a-2)^2(a^2+6a+4)/3,\qquad
 -4(a-4)(a-1)(a+2)(a^3+15a^2+21a-18)/(3a).
$$
The only rational root in the open interval is $a=1$ for $u=-1$.
It requires $A=0,W=-1/84$. [A separate specialized exporter](b0_special.py)
then gives $C_{42}$ of weight nine with coefficient $-72R_0 n^5\ne0$.
Thus $p,T$ have no poles.

Finally return to $x/(Jnh)\to1$. Bounded $p,T$ imply bounded $s$
by $Ds=s^2+n^2+2Jnh q$, and then $q\to0$ since $Ds=o(h)$.
The independent bound $w-8$ at $a=0,u=1$ shows the bilinear
test still applies if $0<v<2$. Thus $G=O(k^2)$ as asserted.

## Consequence for the compact curve

Combine this theorem with [Lemma C](finite_poles.md) and
the [infinity estimates](endpoints.md). The only possible poles
of $G$ are over $k=\infty$, with order at most twice the pole order of
$k$ there. In particular, if $k^2 T$ vanishes at all curvature zeros,
then $G/k^2$ is constant. On a real moving germ it equals $g\ge0$.
For $g=0$ this is precisely the M23 case. If $g>0$ the quadrupole
lies on $p^2+T^2=g k^2$. This conclusion is conditional on algebraicity.
[Theorem A](algebraicity.md) supplies it as soon as curvature and torsion
satisfy any polynomial relation, on a smaller moving subarc if necessary.

## Reproduction

Run the following scripts from the repository root.
```sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/zero_norm.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/slow_cert.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/zero_b0.py
```

[Signed calculations](zero_norm.txt) · [Zero speed](slow_cert.txt) ·
[Small residues and final rejection](zero_b0.txt). The zero-speed
calculation uses [slow.py](slow.py) and [slow_red.py](slow_red.py).
The rows come from [X87's exporter](../X87/boozer.py).
