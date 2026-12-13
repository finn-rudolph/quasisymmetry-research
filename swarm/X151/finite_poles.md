# Finite curvature places for arbitrary algebraic orbits

**Lemma C.** Let $k,p,T,x$ be a moving algebraic orbit through level 5
on the branch in [the brief](BRIEF.md), in the notation of
[Theorem A](algebraicity.md). At every place over a finite nonzero value
of $k$, $G=p^2+T^2$ is regular. If either $p$ or $T$ has a pole, both do,
and $p/T\to\pm i$. If $x$ has a pole, $p\sim x$ and $Dx/x^2\to1$.

The statement holds for complex profiles with $n\ne0$. No growth or
regularity assumption on the derivatives of torsion is made. It is a
written proof with exact coefficient checks, internally checked.
Only Riccati, $Q_2,C_{32},Q_4$ are needed.

## Dominant terms

Use $D=(p-x)k\,d/dk$, $Dx=x^2+n^2(1-h^2)+2nhT$, $h=k^{-2}$.
Set $d=2-4b_{20}+2b_{02}-\mathrm{pp}$,
$f=-1+2b_{20}-4b_{02}-\mathrm{pp}$, $I=I_2$.
The arclength jet calculation gives
$$
\begin{aligned}
3Q_2={}&4D^2G-(8p+2x)DG-4xp(G-I^2)+8n^2h^2G\\
 &+h\{n^2d-12nTG-8nIG+4n(TI^2+T Dp-p DT)-12nb_{11}p\}\\
 &+k^2\{n^2f+6nx b_{11}+d x^2-6xp+2Dp\}\\
 &+2n^2(G-I^2)-4nT(1+d)+4nI+12xT b_{11}-2\mathrm{pp}.
\end{aligned} \tag{C1}
$$
The part of weight four for $p,T,x,D$ of weight one agrees with the
top of $4(D-2p-x)(D+x/2)G$ because $Dx=x^2+$ lower terms.

At $u=k-k_0$ with $0<|k_0|<\infty$, let $a,b,c$ denote the pole
exponents in $u$ of $p,T,x$, allowing zero or negative values and
$-\infty$ for an identically zero function. Put
$\delta=1-\operatorname{ord}_u(p-x)$, so $D$ raises pole exponent
by at most $\delta$, with equality for any finite nonzero exponent.
The determinant $T Dp-p DT$ is $O(G u^{-\delta})$, even under cancellation,
by factoring $G=(p+iT)(p-iT)$ and taking the difference of the two
logarithmic derivatives. If a factor vanishes identically the determinant
vanishes as well.

If $x$ is bounded and $G$ has a pole, then $\delta>0$ and
$a,b<\delta$. Indeed a pole of $p$ gives $a=\delta-1$, and a pole
of $T$ gives $b<\delta$ by Riccati since $Dx=o(u^{-\delta})$.
Thus $4D^2G$ strictly dominates every other term, which is impossible.

Take $c>0$. If $c<\delta$, Riccati forces $b=c+\delta$.
Then $a\le\max(c,\delta-1)<\delta$, $G\sim T^2$, and $b<2\delta$
again gives strict dominance of $4D^2G$. If $c>\delta$, then
$p\sim x$, $T\sim-x^2/(2nh)$, $G\sim T^2$. Now the leading terms
$(-4xp-12nhT)G\sim2x^2G$ give a contradiction.

It remains that $c=\delta>0$, so $p\sim x$ and $Dx/x^2\to\mu\ne0$.
Then $b\le2c$. If $b=2c$, set $A=\lim T/x^2=(\mu-1)k_0^2/(2n)\ne0$.
In $Q_2,C_{32}$ give $D^jp,D^jT$ weights $j+1,j+2$, respectively,
$x$ weight one, and $k$ weight zero. Their scaled jets tend to
$j!\mu^j,(j+1)!A\mu^j$ after division by the corresponding powers of $x$.
The two highest parts, of weights six and eight, require
$$
 40\mu^2-23\mu+1=0,\qquad
 (1680\mu^4-486\mu^3-767\mu^2+358\mu-11)/2=0 .
$$
The remainder of the second by the first is $(1581\mu+93)/80$,
giving no common root.

Consequently $b<2c$ and $\mu=1$. Suppose $G$ has a pole with
$G\sim C x^\alpha$, $\alpha>0$. Divide (C1) by $x^2 G$ to obtain
$2(2\alpha+1)(\alpha-2)=0$. Here one must check the standalone term
$xT$ if $b>c$, in which case $G\sim T^2$ and $xT=o(x^2G)$.
Thus $\alpha=2$, and $b\le c$.

## Reduced faces

At $p\sim x$ we can use (C1) to solve for $D^2p$ and replace its
derivatives by total differentiation. Assign $x,p,D$ weight one,
$1/p$ weight minus one, $D^jT$ weight $j+q$, and $k$ and all
constants weight zero. For $0<q=b/c\le1$ use $T\sim A x^q$,
$A\ne0$. The leading values of $D^jT$ after scaling are
$A q(q+1)\cdots(q+j-1)$, and $Dp/x^2\to1$. For $b\le0$ take
$q=0$, $A=\lim T$, and the same expression with the empty product
equal to one. The reduced $C_{32}$ has the following highest values.

| $q$ | Weight | Value |
|---|---|---|
| $1$ | $5$ | $-9A(A^2+1)$ |
| $0<q<1$ | $4+q$ | $-A(2q+7)(q^2+5q-4)/2$ |
| $0$ | $4$ | $14A-13I+37n/k_0^2$ |

The first value cannot vanish since $G$ has exact order two in $x$.
The second cannot vanish at rational $q$ in the open interval. This
middle face is the intersection of the two endpoint faces because
weights are affine in $q$.

At $q=0$ the normalized reduced row $5n^3 Q_4/108$ has weight at most
ten with limiting value $98k_0^2 A-91k_0^2 I-61n$ after scaling. Subtract
seven times the last $C_{32}$ value times $k_0^2$ to obtain $-320n\ne0$.
For this bound the weight-twelve part must cancel as a polynomial.
The calculation differentiates the weight-three and weight-one pieces
of the solved $D^2p$ as in [Theorem A](algebraicity.md), now with
**free arclength jets** $D^jT$ of weight $j$. It checks that the full
weight-twelve part reduces to zero and that weight eleven is absent.

This finishes all cases for a pole of $G$. The claims about $p,T,x$
follow from regularity of $G$ and the cases considered above.

## Reproduction

Run  `SW_MEM_GB=2 swarm/sw run X151 swarm/X151/finite.py` from the root.
[Free arclength jets and (C1)](speed.py) · [Faces](finite.py) ·
[Exact transcript](finite.txt). The exporter is [X87](../X87/boozer.py).
The full rows have also been compared against the M23/M141 construction
in [the Euler chart](check_rows.txt).
