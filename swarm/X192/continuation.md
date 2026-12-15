# A direct radial estimate for smooth arrays

The theorem [`QS.CoreTrace.unique_continuation`](../../lean-pressure/QS/Proofs/CoreTraceContinuation.lean)
supplies the last analytic implication in [X154 §4](../X154/continuation.md#4-from-traces-to-actual-rotation).
It applies to a finite array of real smooth functions on a neighborhood of a point in Euclidean
three-space. It uses the coordinate Laplacian and no MHD hypotheses.

Suppose all derivatives of all components of $Y$ vanish at $x_0$, including their values, and
$$
 \sum_i|\Delta Y_i|\le C\sum_i\bigl(|Y_i|+\sum_j |\partial_jY_i|\bigr).
$$
Then all components vanish on a neighborhood of $x_0$.

## Scalar multiplier

Let $X=y-x_0$, $s=|X|^2$, and let $n\ge2$ be an integer. With $L=X\cdot\nabla f$,
$G=|\nabla f|^2$, and $D=\Delta f$, set
$$
 w=(\exp(s)/s)^n,\qquad h=n(1-s),\qquad u=h-\tfrac12,\qquad
 d=-u-s,\qquad c=2hu-2s(n-1).
$$
All of $c,d,h,u$ here are scalars specific to this multiplier. Define
$$
 F=w\left(2(L+df)\nabla f-XG+\frac{c}{s}X f^2\right).
$$
For $0<s\le1/2$ the pointwise inequality is
$$
 n\operatorname{div} F + 2n s w (G+f^2)\le s w D^2. \tag{A}
$$

To verify it, first take the divergence of the vector $Q=2(L+df)\nabla f-XG$.
The Hessian terms in $2\nabla L\cdot\nabla f$ and $X\cdot\nabla G$ cancel by symmetry.
This gives
$$
 \operatorname{div} Q=2(L+df)D+(2d-1)G+4(n-1)Lf,\qquad
 X\cdot Q=2(L+df)L-sG .
$$
Using $s w'=-h w$, $d'=n-1$, and $c'=-4hn-n+2$, put
$B=s\operatorname{div}F/w$. The product rule gives
$$
 \begin{aligned}
 B={}&2s(L+df)D-2s^2G-4hL^2\\
     &+(-4hd+4s(n-1)+2c)fL+((1-2h)c+2sc')f^2 .
 \end{aligned}
$$
The [square identity](../../lean-pressure/QS/Proofs/CoreTraceSquares.lean) is
$$
 \begin{aligned}
 s^2D^2-nB={}&(sD-n(L+df))^2+n(2h-n)(L+df)^2+2nh(L-uf)^2\\
             &+2ns^2G+ns\bigl(4hns+2h(3-s)+4n-6\bigr)f^2.
 \end{aligned}
$$
Here $2h\ge n$ and the parentheses in the final term are at least $2s$.
Multiplying the resulting bound by $w/s$ proves (A). See
[CoreTraceRellich](../../lean-pressure/QS/Proofs/CoreTraceRellich.lean)
and [CoreTraceCarleman](../../lean-pressure/QS/Proofs/CoreTraceCarleman.lean).

## The center

For a smooth flat function $g$ with values in a real normed space, each integer $m\ge0$
has a neighborhood on which $\|g(y)\|\le\|X\|^m$. The case $m=0$ follows by continuity.
Apply the preceding bound for $m$ to the flat derivative of $g$ on the closed ball of
radius $\|X\|$, and use the mean value inequality for $g$ there to prove the next case.

Consequently $g/s^k$ extends by zero with zero derivative at the center for every fixed
$k\ge0$. For a scalar numerator, its derivative off the center is
$s^{-k} Dg-(g/s^{2k}) D(s^k)$. Both terms extend continuously with value zero by the same
decay bound for $g$ and $Dg$. Thus for smooth compactly supported flat $f$, the two
pieces $wQ$ and $(wc/s) X f^2$ are compactly supported and $C^1$ on the whole space.
The integral of each coordinate derivative is zero by integration by parts against $1$.
See [CoreTraceRemove](../../lean-pressure/QS/Proofs/CoreTraceRemove.lean),
[CoreTraceFlux](../../lean-pressure/QS/Proofs/CoreTraceFlux.lean)
and [CoreTraceIntegral](../../lean-pressure/QS/Proofs/CoreTraceIntegral.lean).

## Absorption and the weight comparison

Cut off $Y$ by a common smooth bump, supported inside the original domain and in
$|X|\le 1/2$, equal to one on $|X|<R$ for some $R>0$. Write $f_i$ for the extended
components and let $E=\sum_i(|\nabla f_i|^2+f_i^2)$, $S=\sum_i (\Delta f_i)^2$.
By Cauchy–Schwarz, on $|X|<R$ we have $S\le C_* E$ with $C_*=4(\#\{i\})C^2$.
Take $n=k+1\ge2$ with $2n\ge C_*+1$. Summing (A) gives
$n\sum_i\operatorname{div}F_i + s w E \le 0$ inside this ball away from the center.

Put $a=\exp(1)/R^2$ and $m(y)=\max(1-2as,0)$. On $s>0$,
$s w=\exp(s)(\exp(s)/s)^k\ge(2a)^k m(y)$. For $|X|\ge R$ on the support we have
$m=0$ and $s w\le \exp(1)a^k$. Hence almost everywhere
$$
 n\sum_i\operatorname{div}F_i+(2a)^k mE \le \exp(1)a^k S.
$$
Both unweighted functions $mE,S$ are continuous and compactly supported. Integrate,
use the zero integral of each divergence and divide by $a^k$ to get
$2^k\int mE\le\exp(1)\int S$. This holds for every sufficiently large integer $k$.
Thus $mE$ vanishes identically by continuity and nonnegativity. The mask $m$ is positive
near $x_0$, so the original array vanishes there. See
[CoreTraceArray](../../lean-pressure/QS/Proofs/CoreTraceArray.lean)
and [CoreTraceAbsorb](../../lean-pressure/QS/Proofs/CoreTraceAbsorb.lean).
