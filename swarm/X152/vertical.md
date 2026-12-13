# Vertical poles over generic curvature and tilt

**Theorem T. CLAIM with exact internal checks.** Use the hypotheses of
[Theorem G](directions.md) with transcendence degree three. At **every**
place over $u=\infty$ above generic $k,x$, the two components $p,Y$ both
have poles, with $Y/p\to i$ or $-i$. This excludes the vertical option
in G with the first two oscillators allowed simultaneously. It does not
assert that either signed direction lifts.

We adapt the isolated-direction analysis of
[X153 Proposition P](../X153/directions.md) to include both forcing
columns. In particular the phase of either pair is arbitrary. The
new comparison at a smaller scale needs the relation between their
actual sizes. [vertical.py](vertical.py) recomputes the faces from
the disk and checks the identities and ranks below over the rationals.
[Transcript](vertical.txt). Reproduce from the repository root by

    SW_THREADS=1 SW_MEM_GB=2 swarm/sw run X152 swarm/X152/vertical.py

## A vertical direction must be stationary to leading order

By G it suffices to exclude $Y$ divergent with $p=o(Y)$. Use Puiseux
expansions at $u=\infty$ over $\overline{\mathbb C(k,x)}$. Put
$N=n/k^2$, $G=p^2+Y^2$, and use $(a,b),(c,d)$ for the degree-one
and degree-two cosine and sine pairs. Write $\xi=u^{|w|}$, so the
two pairs when present have orders $\xi,\xi^2$ of growth. In each
nonzero pair both growing coefficients are nonzero by reality.

Let $\rho$ be a positive power of $\xi$ such that $Y\sim\rho y$.
The derivation $D/\rho$ preserves orders since
$Dk=k(p-x)$, $Dx=x^2+n^2-N^2+2NY$, and $D\xi/\xi$ is constant.
Its residue derivation $\partial$ acts by
$\partial k=0,\ \partial x=2Ny$ and we put $y_i=\partial^i y$.
Hence $D^i Y/\rho^{1+i}\to y_i$ and $D^i p/\rho^{1+i}\to0$.

Use $Q,C,M$ from [transfer.py](transfer.py). With the oscillators
assigned weights $3,5$ the bounds are $4,5,6$ respectively, giving
$D$ weight one and both components weight one. Thus $a=O(\rho^3)$
and $d=O(\rho^5)$. Indeed $C$ contains just $-d/2$ from the second
pair, so $d=O(\rho^5+a\rho^2)$, and above that first-pair bound
$a^2/(2k^2)$ would dominate $M$. There are no other quadratic terms
in that row. Let $a_*,d_*$ be the two leading values at those bounds.
At most one is nonzero. The leading $Q,C$ give
$$
 yy_2+y_1^2=0,\qquad 3a_*y_1/4+d_*/2=0.
$$
If $y_1\ne0$ both oscillators are now lower. Then the top of $k^2 M$
is
$$
 124y^3y_2+188y^2y_1^2+4y_1y_3+4y_2^2
        =64y^2y_1^2+16y_1^4/y^2 .
$$
It forces $y_1^2=-4y^4$, incompatible with $\partial(yy_1)=0$.
Thus $y_1=0$, $d_*=0$, and $M$ forces $a_*=0$ too.

## Two implicit pivots

Use the polar rates $A=DG/(2G), W=(pDY-YDp)/G, H=DW$ from
[rates.py](rates.py). The preceding calculation gives
$A,W=o(Y)$ and $H=o(Y^2)$. Take a small constant scaling parameter
$t$ of the largest size among
$$
 p/Y,\quad A/Y,\quad \sqrt{W/Y},\quad (H/Y^2)^{1/3},\quad
 \sqrt{N/Y},\quad a/Y^3,\quad \sqrt{d/Y^5}.
$$
Only valuation sizes are meant. As in X153, differentiate with $t$
held fixed before evaluating it at a Puiseux power of this size.
Introduce
$$
 U=\frac{p}{tY},\quad V=\frac{A}{tY},\quad B=\frac{W}{t^2Y},
 \quad S=\frac{H}{t^3Y^2},\quad Z=\frac{N}{t^2Y},\quad
 R=\frac{tx}{N},\quad J=\frac{a}{tY^3},\quad F=\frac{d}{t^2Y^5}.
$$
They are bounded, $R\to0$, and at least one of the others has
nonzero limit. Include $J_b=b/(tY^3)$, $F_c=c/(t^2Y^5)$,
of the same sizes as $J,F$. The derivation in these coordinates
is $\mathcal D=D/(tY)$. Put $L=V+t^2 BU$. Then
$$
\begin{aligned}
 \mathcal D k&=k(U-RZ),& \mathcal D Y/Y&=L,\\
 \mathcal D U&=-(1+t^2 U^2)B,&
 \mathcal D V&=DA/(t^2Y^2)-LV,\\
 \mathcal D R&=2+2UR-R^2Z+t^2Z(k^4-1),&
 \mathcal D Z&=(2RZ-2U-L)Z,\\
 \mathcal D J&=-3LJ-t Zk^2 J_b,&
 \mathcal D F&=-5LF+2t Zk^2 F_c,\\
 \mathcal D B&=S-LB,&
 t^2\mathcal D S&=DH/(t^2 Y^3)-2t^2 L S .
\end{aligned}
$$
Companion equations for $J_b,F_c$ have reversed rotation signs.
The $DA,DH$ substitutions are the exact rate equations.
In particular the right sides are regular as $t\to0$ with
$k$ a unit. Write $q=Q_3$ on the flow. Both
$$
 \frac{k^2q}{GY^4t^2},\qquad
 \frac{k^2(Dq+6Aq)}{GY^5t^3}
$$
are regular and vanish. At $t=0$ their Jacobian in $(B,S)$ is lower
triangular with diagonal $8,8$. This holds identically in the other
variables. Thus $B,S$ are regular implicit functions there. Their
specializations are the solutions of these two triangular equations,
denoted $B_0,S_0$. Explicitly
$$
\begin{aligned}
 -8B_0={}&32U^2-56UV+64V^2-20URZ-21R^2Z^2-26RVZ\\
   &+J^2/2-8F-10UJ-17VJ+3RZJ/2\\
   &+RUJ^2/4+R^2ZUJ/2+2RUF+RV^2J .
\end{aligned}
$$

Use the reduced field on the other coordinates with $B,S$ substituted.
The scalar defect
$$
 f=DH/(t^2Y^3)-2t^2L S-t^2 \mathcal D S
$$
vanishes, together with all its reduced derivatives. In the last
term take the derivative of the implicit function. This reasoning
also works formally. The Jacobian is a unit, so implicit derivatives
are rational at each order. For an independent parameter $t$,
differentiating the two identities gives these derivatives on the
original flow. Only afterwards is $t$ evaluated. This avoids assuming
that $\mathcal D$ acts on the residue field of the initial place.

## First comparison

At $t=0$ the defect and reduced derivation become
$$
 f_0=-5Z-5R^2Z^2/2-13RVZ/2-3VJ/4-F/2 ,
$$
$$
\begin{aligned}
 \mathcal D_0 U&=-B_0,&
 \mathcal D_0 V&=2UV-3V^2+RZ(U+V)/2+3Z/2-JU/4,\\
 \mathcal D_0 R&=2+2UR-R^2Z,&
 \mathcal D_0 Z&=(2RZ-2U-V)Z,\\
 \mathcal D_0 J&=-3VJ,&
 \mathcal D_0 F&=-5VF.
\end{aligned}
$$
If both pairs occur, $F/J^2=Y d/a^2$ diverges, so the two leading
amplitudes cannot both be nonzero. For $Z$ with nonzero limit use
the constant scale freedom to normalize the limiting value to one.
The equations $\mathcal D_0^i f_0$ for $0\le i\le3$, specialized
**after** differentiation to $R=0,Z=1$, have rational Gröbner
basis $[1]$ for either $J=0$ or $F=0$. Thus $Z\to0$. Then a
nonzero limit of $F$ is impossible, and a nonzero limit of $J$
would give successively $V=0,\ U=0,\ \mathcal D_0 U=0$ on the
leading solution. The last value at $R=Z=U=V=F=0$ is $J^2/16$.
So $J,F$ both tend to zero. Now at least one of $U,V$ has nonzero
limit because $B_0,S_0$ vanish at the origin in these variables.

## Second comparison

Compare the sizes of $Z,J,F,m=t^2$. Modulo their products with
vanishing terms, the defect becomes
$$
  -(5+13RV/2)Z-3VJ/4-F/2 + m Q(U,V),
$$
$$
 Q=480U^4-1680U^3V+3548U^2V^2-3529UV^3+1688V^4.
$$
Indeed the coefficient of $t$ in $DH/(t^2Y^3)$ before expanding
$(1+t^2 U^2)^{-1}$ is $ZJ_b k^2/(4(1+t^2 U^2))$.
At $Z=J=J_b=F=F_c=0$, the coefficient of $t^2$ in the defect uses
$B_0=-4U^2+7UV-8V^2$ and $S_0=\mathcal D_0 B_0+VB_0$.
The calculation gives exactly the displayed quartic, the one also
used in X153's second comparison.

For derivatives of this comparison use
$$
 \mathcal D_0 U=4U^2-7UV+8V^2,\quad
 \mathcal D_0 V=2UV-3V^2,\quad \mathcal D_0 R=2+2UR,
$$
and the linear evolution
$$
 \mathcal D_0 Z=-(2U+V)Z,\quad \mathcal D_0 J=-3VJ,\quad
 \mathcal D_0 F=-5VF,\quad \mathcal D_0 m=0.
$$
The ideal $(Z,J,J_b,F,F_c,t)$ is preserved, as is the comparison
ideal with $t$ replaced by $m$ (and both companions retained).
The unused companion terms have vanishing multipliers. Thus all
errors stay below the largest comparison size for each fixed number
of derivatives, even though $R\to0$ has a nonzero limiting derivative.

If $V$ has nonzero limit set it to one by scaling. Use rows zero,
one, two and either three or four from this comparison at $R=0$.
The two determinants on $Z,J,F,m$ have degrees ten and eleven in $U$
with constant gcd. This contradicts the nonzero vector obtained by
dividing the four sizes by the largest.

If $V\to0$, normalize $U$ to one. Replace $J$ in the comparison
by two entries $E=VJ,C_*=J^2$, now using
$$
 \mathcal D_0 E=2UE-UC_*/4,\qquad \mathcal D_0 C_*=0
$$
to first order. These follow by retaining the term $-JU/4$ in
$\mathcal D_0 V$. For precision the error ideal is the product of
$(V,Z,J,J_b,F,F_c,t)$ with
$(Z,VJ,VJ_b,J^2,JJ_b,J_b^2,F,F_c,t^2)$.
Both factors are preserved by the reduced field. In particular
there is no term of order $t J_b$ alone in $\mathcal D V$, as seen
also from the $ZJ_b$ factor in the scaled $DA$ equation.
If the second pair occurs, $J^2=o(F)$, and otherwise $F=0$.
The determinants of the first four rows on $Z,E,C_*,F,m$ omitting
$C_*$ or $F$ are respectively $58060800$ and $10886400$.
The companion sizes do not exceed the entries retained. This is
again a contradiction, and proves T.

