# Direct growth list for a generic initial clock

**Part of [Lemma 1](growing.md), internally checked.** This supplies
the initial list previously used via [X152 M](../X152/firstplaces.md).
It follows [X151's endpoint analysis](../X151/endpoints.md), [E](../X151/pole_edges.md)
and [H](../X151/infinity.md), with a new steep test at generic clock.
The [check](slopes.py) here uses the **forced** rows throughout. It
uses bounded oscillator jets and the transcendental initial value
of the first cosine, with no hypotheses about other places. The coefficients
may lie in the lifted constant field of Lemma 1.

Write $P=D\log k$, $p=P+x$ and $Y=\tau-I_2+n/k^2$. Use $Q,C,M,N$
from the [four raw rows](rows.md) with both phases of all
pairs through degree three. Suppose $P$ has a pole at $k=\infty$.
After the coefficient lift, $D=P k\,d/dk$. If $P\sim y k^a$,
$a>0$, then the coefficient of $D^i f$ at $k^{c+ia}$ for
$f=(Z+o(1))k^c$ is
$$
             Z y^i\prod_{l=0}^{i-1}(c+la).
$$
This remains true if a factor or the amplitude is zero.

### How the leading identities are checked

The routine for a face takes finitely many weight assignments
$(r,s,a,c,h)$ giving the weights of $k,x,P,Y$ and a bound for the
row. It assigns $\max(s,a)+ia,c+ia$ to the free $p,Y$ jets of
index $i$. The other physical weight is $-r$ for $1/k$.
In the signed chart the last variable in place of $Y$ is $p-jY$.
Every monomial is checked against the bound at **every** listed
vertex, then only the common equalities are retained. These are
exactly the terms on the relative interior by linearity, using
separate cones for the two orderings of $s,a$. Vertices at $r=0$
are directions to infinity. One then substitutes the leading jets
by the displayed rule, with $k$ and its inverse set equal to 1 in
the coefficient. All rows used below are in the [transcript](slopes.txt).
The printed parameter "hot" is 1 for divergent tilt, 0 for bounded.

## Tilt and spin bounds

Initially write $P\sim y k^b$. If $x\sim X k^a$, $a>0$, there are
three comparisons.

* At $a>b$, Riccati forces $Y\sim-k^2x^2/(2n)$, $p\sim x$.
  The leading part of $3Q$ at weight $4+6a$ is
  $(-4xp-12nY/k^2)Y^2\sim2x^2Y^2$.
* At $a<b$, Riccati gives $Y\sim a k^2xP/(2n)=Zk^c$ with
  $c=2+a+b$. The coefficient of $3Q$ at $2b+2c$ is
  $8Z^2cy^2(2c+b-2)$, nonzero.
* At $a=b$ write $X=ty$. If $t\ne a$, then
  $Y\sim t(a-t)y^2 k^{2a+2}/(2n)$. At $6a+4,8a+6$ divide $Q,C$
  by $y^6t^2(t-a)^2/(6n^2),-y^8t^3(t-a)^3/(16n^3)$ respectively.
  The results are
  $$
    40a^2-23at+56a+t^2-22t+16,\quad
    80a^2-77at+112a+2t^2-70t+32 .
  $$
  The second minus twice the first is $-(31a+26)t$, impossible.

Henceforth use $a$ for the exponent of $P$ in both cases.
Either $x\sim ay k^a$ and $Y=o(k^{2a+2})$, or $x$ is bounded
and $Y=o(k^{a+2})$ by Riccati. Suppose $Y\sim Z k^c$ with
$c>\max(1,a)$. At $2a+2c$ the $3Q$ coefficients are respectively
$$
 4y^2Z^2(a+4c)(c-a-1),\qquad 8y^2Z^2 c(2c+a-2).
$$
For example for divergent tilt the weight cone in $(r,a,c)$
has rays $(1,0,1),(1,1,1),(1,0,2),(0,1,1),(0,1,2)$.
For bounded tilt omit the last. Only $c=a+1$ at divergent tilt
could work. Then $C$ at $5a+3$ gives
$-Z^3a y^2(18a+13)/2$, impossible. Thus $Y=O(k^{\max(a,1)})$.

## Steep speed

Suppose $a>1$ and let $Z=\lim Y/k^a$. At $4a$ the coefficient of
$3Q$ is
$$
 -20ay^2\big(Z^2+(a+1)^2y^2\big)
 \quad\text{or}\quad 8a(3a-2)y^2(Z^2+y^2)
$$
for divergent and bounded tilt respectively. Choose $j^2=-1$
so $Y\sim-jp$ and put $q=p-jY=o(k^a)$. Substitute $Y=j(q-p)$
on the entire jet string. If $q\sim Z k^c$ with $2-a<c<a$,
the coefficient of $3Q$ at $3a+c$ becomes respectively
$$
 4Zy^3(a+1)(3a+2c)(c-a-2),\qquad 8Zy^3(a+c)(2a+c-2).
$$
Neither vanishes. Thus $q=O(k^{2-a})$, including $q=0$.

For bounded tilt let $Z=\lim q/k^{2-a}$. At weight $2+2a$,
$Q$ gives $2ay^2(8yZ+1)/3=0$. Substituting this in $C$ at
$2+3a$ gives $-jy^3 a(a+1)(a+2)/2\ne0$.

For divergent tilt write $g=\lim(p^2+Y^2)/k^2$ and
$d=d_0=2-4b_{20}+2b_{02}-\mathrm{pp}$. The amplitudes of
$p,q$ are $(a+1)y,g/(2(a+1)y)$ at weights $a,2-a$ respectively.
Take $Q,C,N$ at weights $2+la$ for $l=2,3,5$, dividing by
$y^l$ in each. This removes all $y$ dependence, even before
determining whether $y$ is scalar. Indeed the face is common to
the vertices $(r,a)=(1,1),(0,1)$ with signed small component
weight $2r-a$. The second vertex gives homogeneity in $y$.
The first equation is $a^2(d-4-4g-4(1+4g)/a)/3=0$.
Substituting for $d$ in the second gives
$$
 -\frac{j(a+1)}4\{5a^2+16a+8-16(4a^2-a-2)g\}=0 .
$$
Thus $g$ is scalar since $4a^2-a-2>0$. The **entire** oscillator
contribution in $N$ at this order is
$$
 -\frac{j a^2(a-2)(a+1)(a+2)}{5n}\,a_{11}(0).
$$
The initial cosine here is a nonconstant Laurent polynomial of
the generic clock value. It is transcendental over the scalars.
This forces $a=2$, hence $g=5/16,d=39/4$. But then the same
normalized $N$ coefficient is $-23328/5$. This excludes all $a>1$.

## Bounded tilt and $0<a\le1$

Let $Z=\lim Y/k$. At $0<a<1$ the coefficients of $Q,C$ at
$2+2a,3+2a$ are $2ay^2(4Z^2+1)/3$ and
$Zy^2(16aZ^2+7a+9)/4$, inconsistent. At $a=1$ they are
$2y^2(4Z^2+4y^2+1)/3$ and $4Zy^2(Z^2+y^2+1)$.
Thus $Z=0$ and $y^2=-1/4$. If $Y\sim Z_* k^c$ for $0<c<1$,
then $C$ at $4+c$ gives $-Z_*c(c+2)(c+3)/16\ne0$.
This leaves just the fast case with $Y$ bounded.

## Divergent tilt and $0<a\le1$

Use $Y\sim Z k^c$ for $0<c\le1$, or $c=0$ with $Z$ possibly zero
for bounded $Y$. Set
$$
 g=\lim (p^2+Y^2)/k^2,\quad E=b_{02}-b_{20},\quad
 \Pi=(12E-d+2)b_{11}+4c_{21}.
$$
Here $g$ includes $4y^2$ if $a=1$ and $Z^2$ if $c=1$.
At $2+2a,2+3a$ respectively, $Q,M$ give
$$
 \frac{ay^2}{3}(ad-4ag-4a-16g-4)=0,\qquad
 -\frac{3a^3y^3}{4n}\Pi=0.
$$
Use these to eliminate $d,c_{21}$. At $2+2a+c$ for $c>0$,
divide $C$ by $Zy^2/4$. The values are

| range | $0<c<1$ | $c=1$ |
|---|---|---|
| $0<a<1$ | $6a^2+14a+8-c^2+2c$ | $6a^2+14a+9-(6a^2+10a)g$ |
| $a=1$ | $-g(2c^3+21c^2+42c-49)-c^2+2c+28$ | $29-16g$ |

Finally let $M_*,N_*$ be the coefficients of $M,N$ at $2+2a,4+3a$
after $\Pi=0$. These bounds hold through the entire square
$0\le a,c\le1$. The top terms for $c<1$ are the same as for $c=0$,
since a term containing a spin jet reaching either bound before
$c=1$ would violate it at $c=1$. Evaluate
$(N_*+2ay M_*/15)/(ay)^3$, using the last column of the table
when $c=1$. All oscillator terms cancel. At $a<1$ put $v=1/a$.
For $c<1$ and $c=1$ respectively the values are
$$
 \frac{2(v+1)^2(4v+1)}{15},\quad
 -\frac{(v+2)(3v+2)(320v^4+1076v^3+1367v^2+780v+168)}
              {10(5v+3)^2}.
$$
Both are nonzero. At $a=1$ the corresponding values are
$$
 -8(9y^2+1)(583y^2-5)/15,\qquad -3(57904y^2+3711)/128.
$$
If $0<c<1$ the two possible values $g=-4/9,20/583$ from the
first expression both give a strictly positive entry in the table.
Indeed at the negative value the entry is increasing from a positive
constant, and at the positive value it is at least $28-16g$.
This proves the list used in Lemma 1.

Reproduce from the root.

    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/slopes.py
