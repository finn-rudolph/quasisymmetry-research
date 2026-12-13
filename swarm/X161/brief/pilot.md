# A necessary condition when the tilt dominates $p$

**Pilot claim, internally checked.** At the [place in the brief](../BRIEF.md),
$p=o(x)$ implies $Y=o(x)$. This test uses the tilt and the forced
$Q_2,C_{32},Q_3$ with their derivatives. Later harmonics are unrestricted.

Put $\rho=\xi^\nu$ so $x\sim \rho X(k)$, and $\delta=1/\nu>0$.
Suppose $p=o(x)$ and $Y\sim\rho^r T(k)$ for $r\ge1$, with $X,T$ nonzero. Then
$D/x$ preserves orders and acts on residues by $v=-k\partial_k$,
also after dividing by any power of $\rho$ since $D\log\rho$ is
constant. Riccati
$$
 Dx=x^2+n^2(1-k^{-4})+2nY/k^2
$$
forces $r\le2$. Write $a,b_1$ for the first cosine and sine and $d$
for the second sine. The first cosine satisfies $a\sim a_*\rho^\delta$
with $a_*\in\mathbb C^*$, and $b_1=O(a)$.
If the second pair occurs then $d\sim d_*\rho^{2\delta}$ with
$d_*\in\mathbb C^*$. Both statements use reality of the pairs.

## Terms used from the forced equations

Use $Q,C,M$ of [X152's reduction](../../X152/transfer.py).
For $1\le r\le2$ write $U=DY$, $V=D^2Y$. The necessary terms are
$$
\begin{aligned}
 Q={}&\tfrac43(-xYU+2YV+2U^2-3nY^3/k^2)
       +o(\rho^{2r+2})+\tfrac23(ap+b_1 n),\\
 C={}&-\tfrac52 x^2Y^3-\tfrac{17}2 xY^2U+4Y^2V+4YU^2-11nY^4/k^2
       +o(\rho^{3r+2})\\
     &+a(pY-\tfrac34 U)+O(a\rho^r)-d/2 .
\end{aligned}
$$
When the second pair vanishes,
$$
 M=O(\rho^{4r+2})+\frac{a}{n}
   (x^2pY+\tfrac12 x^2U+2xpU-xV)
   +O(a\rho^{2r+1})+\frac{a^2}{2k^2}.
$$
[Code](pilot.py) and [transcript](pilot.txt) check the displayed
bounds. Assign $x,D^ip,D^iY$ respective weights $1,i+1,i+r$ and
check each affine inequality at $r=1,2$. Terms containing a $p$
jet are strictly smaller than their nominal weights. For $Q,C$
the script checks the bound before discarding these terms and the
strict bound for the remaining terms after subtraction. Oscillator
terms are checked separately, with both phases free.

## First amplitude of growth $\delta\le 2r+1$

Put $h=\lim nY/(k^2x^2)$, $b=vT/T$. Riccati gives $vX/X=1+2h$,
so $vh=h(b-4h)$ and $V/(x^2Y)$ tends to $vb+(1+2h)b+b^2$.
The first pair contributes nothing to $Q/(x^2Y^2)$ at the limit
since $p=o(x)$. Thus $3Q/(4x^2Y^2)$ gives
$$
 2vb=3h-(1+4h)b-4b^2.
$$
The $C$ equation bounds $d/(x^2Y^3)$. With
$$
 A=\lim\frac{3a}{2xY^2},\qquad F=\lim\frac{d}{x^2Y^3},
$$
the limit of $2C/(x^2Y^3)-3Q/(x^2Y^2)$ gives
$$
 f+F+Ab=0,\qquad f=5+13b+10h.
$$
Here $vF=-(2+4h+3b)F$ and $vA=-(1+2h+2b)A$. If $A\ne0$ then
$\delta=2r+1$ and the second pair must vanish, since $2\delta>3r+2$.

When $A=0$ set $H=vf+(2+4h+3b)f$. Otherwise set
$H=b(vf)-(vb)f+(1+2h+2b)bf$. Then $H=vH=0$ in either case.
The [two resultants](pilot.txt) in $b$ are nonzero polynomials
in $h$ and both leading coefficients of $H$ in $b$ are nonzero
constants. Therefore $h,b$ are constant. Solving $vh=vb=0$ gives
$$
 (b,h)=(0,0),\ (-1/4,0),\ (-1/20,-1/80).
$$
At each point $f$ and both rate factors are nonzero. Since $F=-f$
or $Ab=-f$ would be a nonzero constant, this is impossible.

## Larger first amplitude

Suppose $\delta>2r+1$. Now $2\delta$ exceeds both $3r+2$ and
$\delta+r+1$, so $C$ first excludes the second pair. Dividing
$C$ by $axY$ gives $vT=0$, so $T$ is a nonzero constant,
$U=o(\rho^{r+1})$ and $V=o(\rho^{r+2})$. In $M$ the linear part
is $o(\rho^{\delta+r+3})$ and $2\delta>4r+2$. Hence
$\delta<r+3$, or the square term alone would dominate. It follows
that $r<2$, $h=0$, $X=B/k$ with $B\in\mathbb C^*$, and
$\delta<2r+2$.

The displayed $Q$ now yields $ap=o(\rho^{2r+2})$. Consequently
$apY=o(\rho^{3r+2})$ and $C$ gives
$$
 aU\sim-\tfrac{10}3 x^2Y^3,\qquad V\sim 2xU .
$$
Indeed $D/x$ on the leading coefficient of $U$ acts by $v$ on
a constant multiple of $X^2$. In $M$ the terms involving $ap$
are $o(\rho^{3r+4})$, as is the contribution without oscillators
since $r<2$. The remaining comparison is
$$
 0=\frac{a^2}{2k^2}+\frac5n x^4Y^3+o(a^2)+o(\rho^{3r+4}).
$$
The growth exponents must tie. At a tie the leading terms are
nonzero constants times $k^{-2}$ and $k^{-4}$, impossible at
generic $k$. This proves the pilot claim.

Reproduce from the repository root with

    PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=3 swarm/sw run X161 -u swarm/X161/brief/pilot.py
