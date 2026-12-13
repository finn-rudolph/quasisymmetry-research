# More restrictions at poles of algebraic orbits

**Lemma E, written proof with internally checked exact identities.**
Take a moving algebraic orbit through level 5 as in
[Theorem D](zero_places.md), without prescribing the torsion. Write
$h=k^{-2}$, $L=p-x$, $D=L k\,d/dk$, $n=\nu$, $I=I_2$, and put
$$
 d=2-4b_{20}+2b_{02}-\mathrm{pp},\qquad
 B=b_{11},\qquad
 \Pi=(12b_{02}-12b_{20}-d+2)B+4(c_{21}-c_{03}).
$$

1. At $k_0$ finite and nonzero, any component pole among $p,T,x$
requires simultaneous poles of all three with $p\sim x$, $T\sim-Jx$,
$J^2=-1$, and
$$
 d=1/19,\qquad G(k_0)/k_0^2=-10/57,\qquad
 (I^2-3JB)/k_0^2=185/228 .
$$
If the components are regular and $G(k_0)\ne0$, then $Dp,DT$ are regular.
2. At $k=\infty$ with $x$ unbounded use the notation
$x\sim aY k^a$, $L\sim Y k^a$, $g=\lim G/k^2$. Then
$$
 d=4+4g+\frac{4(1+4g)}a,\qquad
 a\in(0,1]\cup\{2\}.
$$
For $a\le1$, $\Pi=0$. For $a=2$ one has
$g=5/16$, $d=39/4$, $144 nY=\Pi\ne0$.
Thus real profiles fix the same real $Y$ at all such double growth
poles. The two kinds cannot coexist.
3. For $0<a<1$, either $T$ stays bounded and $g=0$, or
$T\sim t k$ with $g=t^2=(6a^2+14a+9)/(6a^2+10a)$.
At $a=1$, if $\lim T/k\ne0$ then $g=29/16$.
If $T\sim t k^c$ with $0<c<1$, one needs
$$
 g(2c^3+21c^2+42c-49)+c^2-2c-28=0 .
$$

## The reduced rows

Use [speed.py](speed.py) with free arclength jets and write $Q=Q_2$,
$C_*=C_{32}$, $H_*=Q_3+2x(DC_*-2pC_*)/n$. The exact implementation
is [reduced.py](reduced.py). Set
$$
 C=C_*-\frac{k^2}{8n}\{D^2Q+xDQ-5(x^2+n^2)Q\}.
$$
Let $\mathcal R_j$ eliminate positive $p$-jet indices at powers of $k$
from the largest through $j$, counting down in steps of two. Specifically
replace one occurrence of $D^i p$ in those terms by
$D^{i-1}(Dp-3hQ/2)$, starting at the largest index $i$. Its top
power in $k$ is zero and at that power only lower $p$ jets occur.
Iterate until eliminated at the indicated powers, keeping all lower
terms. This operation needs no guard apart from $k\ne0$.
Use
$$
\begin{aligned}
 H={}&\mathcal R_4\left(H_*-
 \left\{\tfrac14h+\tfrac{3 k^2x^2}{4n^2}-\tfrac{7T+3I}{2n}
       +\tfrac12 k^2\right\}D^2Q\right),\\
 U={}&14h^2n-16hT-4hI-2n,\\
 V={}&h(-10x-16p/3)+x(4b_{02}+2\mathrm{pp})/n^2\\
 &+(80xT/3+8xI+16pT+8pI-16DT+2B)/n,\\
 M={}&\mathcal R_2(H-\tfrac38 V DQ-U C).
\end{aligned}
$$
The subtraction leaves $4h(Dp\,D^3p+DT\,D^3T)$ as the only third
derivatives before the last reduction. This form removes high powers
which otherwise just repeat the lower equations. Both $C$ and $M$ are
necessary already through level 4. In the code $M$ is called J and
the specialization $\Pi=0$ is called J0.

One can bypass the reduction procedure entirely. The exact
[multipliers](row_lifts.txt) express $C,M$ in the original free jets by
$$
 C=C_{32}+\sum_{j=0}^2 CQ_j D^j Q_2,\qquad
 M=Q_3+\sum_{j=0}^1 MC_j D^j C_{32}+\sum_{j=0}^2 MQ_j D^j Q_2 .
$$
Here each string like MQ0 denotes a single multiplier, $\mathrm{ki}=1/k$,
$\mathrm{ni}=1/n$, $P_j=D^jp,T_j=D^jT$. [row_lifts.py](row_lifts.py)
checks these identities by multiplication against the reduced rows. It
also reconstructs the three later residuals $N,A_{42},B_{Q4}$ from
$C_{43},C_{42},Q_4$ by **subtracting** the combinations in
[drop43](drop43.txt), [drop42](drop42.txt), [dropQ4](dropQ4.txt)
respectively. Each appended 1 indicates one more $D$ on the indicated
row. A line beginning with "jet $j$" gives a multiplier of $D^jQ$.
The maximum free jet orders in $Q,C,M,N,A_{42},B_{Q4}$
are $2,3,3,5,6,7$ respectively.

## Finite nonzero curvature

By [Lemma C](finite_poles.md) $G$ is regular. Consider a pole of $x$.
We have $p\sim x$, $Dx\sim x^2$. Take the signed jets $R=p+JT$,
$q=p-JT$ with $R\sim2x$. Then $q=(G(k_0)/2+o(1))/x$.
For $D^j R,D^j q$ use weights $1+j,-1+j$ respectively, for $x$
weight one. The limiting scaled jets are $2j!$ and
$G(k_0)(-1)^{\overline j}/2$, where the superscript is the rising
factorial. With $K=I^2-3JB$ the highest parts of $3Q,-4JC,3k^2M$
at respective weights $2,3,4$ give
$$
 -4G+4K+(d-4)k_0^2=76G+8K+(7-3d)k_0^2
 =877G+32K+(130-40d)k_0^2=0 .
$$
This yields exactly part 1.

To treat bounded $x$, use $A=DG/(2G)$ and
$W=(p DT-T Dp)/G$, so $Dp=Ap-WT$, $DT=Wp+AT$.
The case of identically zero $G$ has $p=T=0$ on a real arc.
Otherwise these are meromorphic. [polar.py](polar.py) solves $Q$
for $DA$ and then $C_*$ for $D^2 W=\mathcal B$, with respective
coefficients $8G/3,-G$. The resulting expression uses
$k^{\pm1},n^{\pm1},G^{\pm1},p,T,x,A,W,DW$ and the profiles.
For bounded components and nonvanishing $G$ a pole of $W$ is impossible.
In fact in $u=k-k_0$ let $D$ raise the pole exponent by $\delta$.
A pole of $W$ requires $\delta>0$ and has exponent strictly below
$\delta$, since the components are bounded. The same strict bound
holds for $A$. To see that $D^2 W$ dominates, when $G(k_0)\ne0$
and $x,p,T$ are bounded one can sharpen to the following weights.
Give $A,W$ weight $e$ equal to the largest positive pole exponent
among them, $DW$ weight $e+\delta$. If $A$ has this largest
exponent, (C1) shows that $A$ is bounded unless $W$ or $Dp$ has
larger exponent. Indeed $D A$ with pole exponent $e+\delta$
would strictly dominate $A^2$ and all terms of the first-order equation,
which are at most quadratic in $A$ and at most linear in $W$.
Thus if there is a pole, $W$ has the largest exponent.
The bound on $\mathcal B$ for weights $A,W,DW$ equal to $1,1,2$
is at most three, and it is affine in $DW$. This gives
$\max(3e,2e+\delta)<e+2\delta$.

Suppose instead $p\sim P u^{-a}$ with $a>0$. Then $T\sim-Jp$,
$D$ raises pole exponents by $a+1$ and $D\log u\sim k_0 p/u$.
From (C1) the first correction of $G$ has exponent at least one,
since a smaller exponent makes $D^2G$ dominate even $Dp$.
If $G(k_0)=0$ its first term is exactly $-k_0 u/2$, by balancing
$4D^2G$ and $2k^2 Dp$. All determinant terms are
$O(G u^{-a-1})$ by the signed factorization.

For nonzero $G(k_0)$ give $p,T,A$ weight $a$, $W$ weight $a+1$
and $DW$ weight $2a+2$. The bound on $\mathcal B$ is $3a+2$.
But $A+JW=D\log(p+JT)$ gives $W\sim Ja k_0 p/u$,
so $D^2 W$ has pole exponent $3a+3$, impossible.

For $G(k_0)=0$, $A\sim k_0 p/(2u)$ and
$W\sim J(a+1/2) k_0 p/u$. Give $A$ the same weight as $W$ and
$G$ weight minus one. Now $\mathcal B$ has bound $3a+3$.
The coefficient of $(p/u)^3$ in $\mathcal B-D^2 W$ is
$-J a k_0^3(a+1)(2a+1)\ne0$. These weight bounds are certified
at $a=0$ and on the recession ray by [cancel_cert.py](cancel_cert.py).

## Unbounded tilt at infinity

Use the [endpoint bounds](endpoints.md), also obtained by
[X87](../X87/poles.md). For $0<a\le1$ take $D^jp$
of weight $(1+j)a$, $D^j T$ of weight $c+ja$ with $0\le c\le1$,
and $x$ of weight $a$. If $T$ is bounded use $c=0$ with possibly
zero amplitude. The normalized arclength jets tend to
$(a+1)Y(aY)^j j!$ and $tY^j\prod_{i=0}^{j-1}(c+ia)$.
The bounds for $Q,C,M$ are respectively $2+2a,2+2a+c,2+3a$,
checked at all four corners. The highest value of $M$ is
$-3Y^3a^3\Pi/(4n)$ and that of $Q$ is
$Y^2 a\{ad-4ag-4a-16g-4\}/3$.
After using $Q$, for $0<a<1$, $0<c<1$, the $C$ value is
$Y^2t(6a^2+14a+8-c^2+2c)/4\ne0$. The other $C$ edges give part 3.

For $1<a\le2$, take $R=p+JT\sim2(a+1)Y k^a$ and
$q=p-JT=(g/(2(a+1)Y)+o(1)) k^{2-a}$ by those bounds.
Take derivative weights
$a+ja,2-a+ja$ and the same product rule for the jet multipliers.
The $Q,C,M$ bounds are $2+2a,2+3a,2+3a$. The same expression
for $Q$ holds, and the same for $M$ when $a<2$. Hence in the open
interval one can impose $\Pi=0$ in the full row. This lowers the
$M$ bound to $4a$. The three resulting equations in $g,d$ have
augmented determinant, after nonzero scalings,
$$
 9a^3(a+2)(185a^3+378a^2+216a+32)\ne0 .
$$
For $a=2$ instead use $Q,C$ to obtain $g=5/16,d=39/4$.
The full $M$ value is now $6Y^3(144nY-\Pi)/n$. This proves part 2.

## Reproduction
```sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/cancel_cert.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/edges_cert.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/row_lifts.py
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/chart_check.py
```

[Finite transcript](cancel_cert.txt) · [Infinity transcript](edges_cert.txt).
The infinity script uses [fast_faces.py](fast_faces.py),
[middle_faces.py](middle_faces.py) and [pole.py](pole.py).

[chart_check.py](chart_check.py) rebuilds all six raw rows through
level five via the M23/M141 recurrence with symbolic profiles. It
compares the free jets to X87 and separately pulls them back to
the signed charts in [Lemma D](zero_places.md) and the polar system
above. In particular it checks the two polar pivots $8G/3,-G$, the
three reduced right sides and the identically vanishing equations.
[Transcript](chart_check.txt). This is an internal cross-check.
