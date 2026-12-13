# Periodic rigidity on the quadrupole cone

**Theorem F.** Suppose smooth real periodic data on the branch of
[the brief](BRIEF.md) satisfy the identities through level 5. Suppose
on some moving subarc the state is algebraic over $k$, that $k^2T$ vanishes at every place over $k=0$, and that
$$
 p^2+T^2=g k^2
$$
with $g$ constant. Then $g=0$. At level 6 even this case is impossible
on a moving arc by [X31](../X31/fifth_theorem.md).

In particular on the same periodic problem, if curvature and torsion
satisfy a polynomial relation on a moving arc and on its algebraic
continuation $k^2 T\to0$ at every zero of $k$, then the moving arc
is impossible at level 6. This includes every polynomial prescription
$\tau=I-n/k^2+f(k)$ with $f$ regular at zero. More generally, $f$
can be algebraic of pole order strictly less than two at every place
above zero. [Theorem A](algebraicity.md) and [Theorem D](zero_places.md)
give the two hypotheses. The conclusion applies to any number of
repeats of an intrinsic period, in particular to spatially closed axes.

## Reduction to a scalar equation

Use the notation of [Lemma E](pole_edges.md) and put
$e=1+4g$, $f=-1+2b_{20}-4b_{02}-\mathrm{pp}$, $B=b_{11}$.
By reality, $g\ge0$. Assume $g>0$. Write
$$
 Dp=Lp-WT,\qquad DT=LT+Wp,\qquad L=p-x.
$$
This defines a meromorphic angular velocity, since $G=g k^2$.
In these variables the exact $Q_2$ equation is
$$
\begin{aligned}
 0={}&k^2\{2e(Dp-3xp)+(d+12g)x^2+6n B x+n^2(f-6g)\}\\
    &+4x(I^2 p+3B T)-4ngW-4n(7g+d+1)T\\
    &+h\{n^2(16g+d)+4n I^2 T-12nB p\}
       -2n^2I^2-8ng I+4nI-2\mathrm{pp}.
\end{aligned} \tag{F1}
$$
Here $D=d/ds$, $h=k^{-2}$. The idea is to cancel the poles of $Dp$
with a single real quadratic in $p$ on the compact algebraic curve.

### The finite places

At finite nonzero curvature, Lemma E gives regular $x,p,T,Dp$ since
$G/k^2=g$ cannot be $-10/57$. At $k=0$ use the hypothesis
$$
 \lim_{k\to0}k^2 T=0\quad\text{at every such place}. \tag{F2}
$$
Then by Theorem D, $x=Jnh+O(1)$ and $p,T$ are regular, $p-JT=o(1)$.
In fact the two limits of $p,T$ are nonzero. If both were zero the
bilinear test of Theorem D at $v=2$ would apply since the independent
part has weight at most $w-8$ there. It forces the exponent of $R=p+JT$
to be zero, a contradiction. Thus $p-JT=G/R=O(k^2)$.
In (F1) substitute $Dp=Lp-WT$. The coefficient of $W$ tends to $-4ng$,
and the remainder is $4n^2g h+O(1)$ by the bounds just obtained.
Hence $W=nh+O(1)$, giving $Dp=O(1)$ as required.

### The places at infinity

At a place with bounded $x$, [X87](../X87/poles.md) gives bounded
$L,p$ as well. The other possibility $L\sim Y k$, $Y^2=-1/4$,
$T=O(1)$ contradicts $g>0$. Hence $Dp$ is bounded there by
$D=L k\,d/dk$. If **every** place at infinity were of this type, $p$
would be a constant. Put $\lim x=Jn$, $\lim L=Jn r$. Since
$T^2/k^2\to g$, X87 gives $r=-1$ or $r=(2g-4)/9$, both real.
A constant real $p$ must equal $Jn(1+r)$, so $p=0$, which contradicts
the nonzero limit at $k=0$. Also, existence of even one bounded-$x$
place implies $B=0$ by the imaginary part of X87's equation
$$
 2J^2 r+2b_{02}-2J B-2b_{20}-1+(8J^2r-2)g=0 .
$$

Thus there is at least one pole of $x$ at infinity. By Lemma E every
one has the same exponent $a$, since
$$
 d+12g=4e(1+1/a),\qquad a\in(0,1]\cup\{2\}.
$$
Set $\lambda=1+1/a$, $z=p-\lambda x$, $c=3nB/e$.
Then $z=o(x)$ at all these poles. At any such place
$W=O(k^a)$ by taking a logarithmic derivative of the nonzero
meromorphic function $p+JT$, for which $D\log(p+JT)=L+JW$.
Also $Dx=x^2+O(1)$ since $T=O(k^2)$.

For $a\le1$, equation (F1) divided by $2e k^2$ gives
$$
 Dp=3xp-2\lambda x^2-cx+O(1),\quad
 Dz=3xz-cx+O(1).
$$
A pole of $z$ with exponent $b<a$ would require $b=3a$ since
$L\sim x/a$. Thus $z$ is bounded, with limit $c/3$.
Applying the same argument to a correction $k^{-b}$ with $0<b<a$
gives $-b=3a$, impossible. Consequently $z=c/3+O(1/x)$.

For $a=2$ the potentially large extra term requires separate treatment.
Lemma E gives $x\sim2Y k^2$ and $p\sim3Y k^2$ with $144nY=\Pi$
common, real and nonzero. Also $T=-Jp+O(1)$ by X87, with sign
possibly depending on the place. With $K=I^2-3JB$ one has
$$
 Dz=3xz-cx-\frac{2}{e} K x p/k^2+O(1).
$$
The same pole comparison first gives bounded $z$, with
$z\to c/3+2 K Y/e$. Now $L=x/2+O(1)$ and $Dx=x^2+O(1)$ give
$E x=2x+O(1)$ for $E=k\,d/dk$. Hence $x=2Y k^2+O(1)$
and $p=3Y k^2+O(1)$ by comparison of Puiseux powers.

If $B\ne0$, there can be no bounded-$x$ place at infinity. In that
case $p-3Y k^2$ is regular everywhere and therefore a constant $p_0$,
real on the real arc. Write $x=2Y k^2+x_0+o(1)$. Comparing the
$k^2$ coefficients in $Dx=x^2+O(1)$ gives $p_0=2x_0$. Thus $z$
has real limit $p_0/4$, contradicting the nonzero imaginary part of
$c/3+2KY/e$. It follows that $B=0$. With
$c_*=c+6I^2Y/e$ we now get $Dz=3xz-c_*x+O(1)$,
$z=c_*/3+O(1/x)$ at every such pole. Take $c_*=c$ for $a\le1$.

### Periodicity

In all cases we have $Dp=3xp-2\lambda x^2-c_*x+O(1)$. Thus
$$
 Dp-\frac{p^2}{\lambda}+\frac{2c_* p}{3\lambda}=O(1)
$$
at the poles, by substituting $p=\lambda x+z$. This function is regular
everywhere and so is constant. We have proved on the moving subarc
that $p$ obeys a scalar autonomous equation $Dp=F(p)$ with a fixed
real quadratic $F$.

Wherever $p^2+T^2>0$, the polar equations used in Lemma E determine
$DA,D^2 W$ as analytic functions of the state, with
$A=DG/(2G)$. Thus smooth solutions are analytic there even at
turning points of $k$. Both the cone identity and $Dp=F(p)$ propagate
along the connected positive-norm interval. It cannot end since $k>0$
and $g>0$. Hence $p$ is periodic and must be constant by uniqueness
at a maximum. This contradicts the pole of $p$ at infinity.

## Evidence

[F1 check](cone_identity.py) from [the angular chart](cone.py) and
[output](cone_identity.txt). The remaining exact polynomial checks are
in Lemmas C, E and Theorem D. These are internal checks.
