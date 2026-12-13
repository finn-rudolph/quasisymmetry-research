# A moving angle with nonzero projected first source

On the [projected section](zero_chart.md) suppose a nonconstant
algebraic curve at $\ell=h=0,\ X=-In$ has nonconstant $t$ and
$B$ not identically zero. We show this is impossible. This argument
does not require enumerating series at the starting fixed point.
In particular no parameter value is discarded on a generic rank
test. By the common clock, $U=V=N=0$.

## An Euler variable on the curve

We use the following observation also for a constant angle. The
curve in the algebraic image surface is a divisor. Choose a place
above its generic point on the normalization. The derivation
$\delta$ lifts to the normalization in characteristic zero and
preserves this divisor. For the latter assertion, $\ell$ vanishes
to positive order with regular logarithmic derivative, so the
logarithmic derivative of a local uniformizer is regular.
Equivalently, work at a generic smooth point with a transverse
Puiseux parameter $\ell^{1/d}$. A separating coordinate on the
curve with regular derivative stays bounded under $\delta$.
Termwise differentiation in that coordinate and in $\ell$ then
preserves every order and induces the given derivation in residue.

For any regular function $f\ne0$ with regular logarithmic derivative
and order ratio $\alpha=\operatorname{ord}(f)/\operatorname{ord}(\ell)$,
the residue of $f/\ell^\alpha$, in an algebraic extension if
necessary, has logarithmic derivative $(\delta\log f)_0+2\alpha$.
Use $h$ with positive ratio and zero limiting logarithmic
derivative to obtain, by a rational power, a nonconstant $K$
with $\delta K=2K$. This is a **new** coordinate on the curve.
Write $K=k^2,\ E=\delta=k\partial_k$ there. Similarly, from $r$
and powers of $K$ recover a nonzero algebraic $P$ with
$E\log P=v=\lambda$. All functions are algebraic over $\mathbb C(k)$.

Define $g=1/(BP)$, so $E\log g=2a$, and $H_0=gY$ is either
zero or a constant multiple of $K$. Rescale $K$ to make $H_0=K$
in the latter case. The functions
$$
 A=1/P,\quad D_0=-F/B,\quad
 W=g(2a+Y/2-B/4)
$$
satisfy, directly from the field,
$$
 E(g+H_0/4)= W+A/4,\qquad W=w_* K/P,\qquad
 E D_0=2(D_0-t).                                             \tag{1}
$$
Indeed the rates of $a+Y/4-B/8$ and $W$ are $2-2a-v$ and
$2-v$ respectively. The angle equation gives
$$
        g=\mathrm{const}\cdot P^2(1-t^2)
$$
with a nonzero constant since the logarithmic derivatives agree.

## The place at infinity

Take any place over $k=\infty$ on this coefficient curve.
Write $P\sim c_0 k^M,\ g\sim c_1 k^{2a_0}$. Thus $v\to M$,
$a\to a_0$, both rational. Put $q=bt=a-v,\ l=st$. For $t$
finite, $b$ is bounded by the angle equation or by $bt$,
and $s=Eb+vb$ is bounded. If $t$ has a pole then $b,s=O(1/t)$.
If $t$ has a zero with leading power $k^d$ then
$b/t\to-d,\ s/t\to-d(d+M)$. A leading power $d=2$ of $t$ is
impossible by $(E-2)D_0=-2t$. In general $D_0=O(K)+O(t)$
by the same equation. In particular at any finite nonzero $t$
limit, a bounded $D_0$ has that same limit. In all comparisons
with $x=1/t^2$ bounded we use
$$
 r_t=E\log t=q(1-x),\qquad l=Eq+(v-r_t)q .
$$
In particular at a pole of degree $d$ one has
$l\to(M-d)(a_0-M)$.

Here are the comparisons when the top terms in (1) do not
cancel. For the elementary polynomial evaluations see
[shift_limits.py](shift_limits.py), [output](shift_limits.txt).
For a pole of $t$ divide $R,N$ by $t^2$ and the $s$ equation
by $t$. Write $x=1/t^2,\ c=D_0/t$ in those substitutions.

1. Suppose $W\ne0$ and either $M<0$ or $H_0=0$.
   The case $M=2$ would give a nonzero constant term in an Euler
   derivative. Otherwise $g\sim W/(2-M)$ except for a possible
   dominant constant if $M>2$. Such a constant gives $t\to\pm1$,
   $a_0=0,\ q\to-M,\ B,Y\to0$, contradicting the $s$ equation
   which requires $2M^2(M+2)=0$. With the indicated $W$ leading,
   $B$ has order $k^{-2}$, $Y\to0$ and $a_0=1-M/2$.
   If $M<2/3$, $t$ has a pole, $F/t\to0$, and
   $R/t^2\to-16(M^2-3M+3)$. If $M>2/3$, $t\to\pm1$ and the
   stationary $s$ equation requires $(M+2)(3M-2)=0$. At
   $M=2/3$, $t$ is finite with limit different from $\pm1$,
   $b,s\to0$, and $F$ is bounded. Direct substitution gives
   $N\to-4096/243$ independently of that limit, including zero.
   See [shift_angle.txt](shift_angle.txt).

2. Suppose $W=0$ and either $H_0=0$ or $M<-2$.
   For $M=0$ the Euler derivative has a nonzero constant.
   A dominant constant in $g$ for $M>0$ is excluded as above.
   Thus $g\sim-A/(4M)$, $Y\to0,\ B\to-4M,\ a_0=-M/2$.
   If $M<0$ then $t$ has a pole and $\delta s/t$ has limit
   $3a_0(-4M)/4\ne0$, impossible. If $M>0$ then $H_0=0$ and
   $t\to\pm1$. For bounded $D_0$, $c\to1$ and $R$ has limit
   $-8(M-2)^2(M+1)(M+2)$. At $M=2$ the limiting $N$ is nonzero.
   For unbounded $D_0$, $c$ has order $K$. Its multiplier in
   $R/t^2$ tends to $8M^2(M-1)$, hence $M=1$. Then
   $1-t^2=O(k^{-3})$ and $a=B/8$ exactly. For a first deviation
   $w=v-1$ of order $k^{-z}$, $0<z\le2$, the first deviation
   of $a$ is $-w/(2(z+1))$ by $Ea=(-2a-v)a$.
   Substitution of $q=a-v,\ l=Eq+vq+O(k^{-3})$
   gives the first change $-4(z-2)w$ in the multiplier of $c$.
   Hence $z<2$ is impossible, and at $z=2$ the change is zero.
   Without any such deviation the multiplier is also $o(k^{-2})$.
   The remaining limit of $R/t^2$ is $-48$.

3. Now $H_0=K$. If $M>0$, or if $W=0,-2<M<0$, then
   $g\sim-K/4$, $a_0=1,Y\to-4,B\to0$. For $M<1$ a pole of
   $t$ gives the impossible limit $3(M+3)$ for $\delta s/t$.
   For $M>1$ one has $t\to\pm1$ and $q\to1-M<0$ whereas the
   stationary $s$ equation requires $q\in\{1,2,3\}$. At $M=1$
   the angle is finite with $b,s\to0$, and stationarity requires
   $t\to0$. Here $F\to0$ since $B=O(k^{-3})$. This is the
   [forbidden fast point](early.md#the-fast-restriction-extends-to-degree-one)
   at $X=-In$.

4. In the remaining cases $M=0$ or $M=-2,W=0$, first suppose
   $g$ has order $K$. Then $a_0=1$ and $t$ has a pole. At $M=0$
   one has $B\to0$ and $\delta s/t\to-9Y_0/4\ne0$. At $M=-2$
   one has $B=2Y+8a,\ q\to3,\ t$ of order $k^3$,
   $D_0/t\to-2$ and $l\to-15$. The $s$ equation forces
   $Y_0=-8$. The two limits of $R/t^2,N/t^2$ are then
   $16(4\Gamma-1),-128(4\Gamma-1)/15$ respectively. Thus
   $\Gamma=1/4$, requiring the following additional test.

### A pole of degree three

In the last case the coordinates $(a,q,Y,c,x,l)$ approach
$(1,3,-8,-2,0,-15)$ and $B=2Y+8a$ identically. Let $S$
denote the expression for $\delta s/t$ given by the field.
Use in order the equations of $E$ on the first five coordinates
and then the three rows
$$
 S+x r_t l-x El=0,\qquad R/t^2=0,\qquad N/t^2=0.
$$
These are polynomial after substitution. In particular
$Eq=l-(a-q)q+q r_t,\ Ec=2c-2-cr_t,\ Ex=-2r_t x$.
There is a first difference from the limiting tuple of order
$k^{-h}$ with $h>0$, since $x$ varies. Its nonzero coefficient
vector is killed by the matrix
$$
\begin{pmatrix}
h-1&-1&0&0&0&0\\
-3&h+11&0&0&-9&1\\
16&0&h&0&0&0\\
0&2&0&h-1&-6&0\\
0&0&0&0&h-6&0\\
12&-4&3/4&0&-45&0\\
168&40&33&-24&-108&0\\
-448/15&32/3&-14&16&1224/5&16/3
\end{pmatrix}.
$$
Here $x El$ contributes nothing to first order. The first six
rows have determinant $4(h-6)(h-3)(h-1)^2$. The determinant
of the first four and last two rows times $-5/192$ has values
$112,-3600,-36288$ at $1,3,6$. Thus no first difference is
possible. [Matrix calculation](shift_pole.py),
[exact transcript](shift_pole.txt).

For another check [angle_audit.py](angle_audit.py) replaces
the powers of $t,b,s,F$ directly in each monomial of the
projected field and rows. At this point it computes the first
variation by translation. It checks the first determinant at
six integer arguments, sufficient by its degree bound five,
and the other at the three roots. It also verifies the
stationary points and the large-$Y$ comparisons below.
See [results](angle_audit.txt).

## The cancellations with $g=o(K)$

These require $H_0=K$, $|Y|\to\infty$, and either $M=0,W\ne0$
or $M=-2,W=0$. In these cases $B/Y=A/K$ tends respectively to
$d_0=0,2$. From the field one has the *exact* identity
$$
          vY+B=4\{a(2-v)-Ea-2a^2\}.
$$
Use this to collect the terms quadratic in $Y,B$ in the $s$
equation. Divide by $tY/4$ and take limits. All omitted lower
terms tend to zero, also at $t=0$ since then $b,s=O(t)$.
In fact for $S=\delta s/t$ and
$S_0=2b^2+2bs-(10ab+6as+2s)/t$ the exact identity is
$$
 4(S-S_0)=Y\{a^2+(v-2)a+Ea-4v-8-b^2+(2b-s)/t\}
                +B(3a-b/t).
$$
The result, with symbols on the right denoting limits, is
$$
 0=a_0^2+(M-2)a_0-4M-8-b^2+(2b-s)/t+(3a_0-b/t)d_0 .           \tag{2}
$$

For $M=0$, a pole of $t$ would have $0<a_0<1$ and require
$a_0^2-2a_0-8=0$. A finite nonzero limit gives $-8=0$ in (2),
whether $t\to\pm1$ or $b\to0$. At a zero of $t$ the degree $d<0$
must solve $d^2-2d-8=0$, so $d=-2$. Here $Y$ has order $K$,
$B=O(1)$ and $F=O(K)$. The term $3Y^2$ alone leads in $R$.

For $M=-2$, a pole of $t$ would have $-2<a_0<1$ and
$a_0(a_0+2)=0$, requiring $a_0=0$. But then $t$ has forbidden
degree two. At a zero of $t$ one gets $d(d-2)=0$, impossible.
Hence $t$ has a finite nonzero limit, $a_0\le-2$ and
$x=1/t^2$ is a unit. Now
$$
 B=2Y+8a,\qquad e=Y(v+2)=O(1),\qquad q=a+2-e/Y.
$$
In $R/t^2$ the quadratic coefficient of $Y$ after this substitution
is $-(4\Gamma-7)(x-1)/2$, and the rest is $O(Y(1+|c|))$ with
$c=O(K)$. But $Y(x-1)$ has order $k^6$ by the norm identity.
Therefore $\Gamma=7/4$.

For the last comparisons [shift_cancel.py](shift_cancel.py)
uses the field on the section, [output](shift_cancel.txt).
The coefficient of $Y$ in $\delta s/t$ gives
$$
 e=-4a^2x-4a^2-16ax+16a-4lx-16x+O(1/Y).
$$
With this substitution $R/(t^2 Y)$ is linear in $c$ with bounded
coefficients. If $x\to1$ then $l\to-2(a_0+2)$ and the limiting
polynomial is $-24(c-1)$. Otherwise $a_0=-2,\ l\to0$ and it is
$24(-c+2x_0-1)$. Thus $c$ is bounded and tends to one by (1).
In the second case this forces $x_0=1$ too. Consequently
$t\to\pm1$, hence $a_0<-2$ strictly. At this precision
$$
 \frac{N}{t^2Y^2}
  =(x-1)\frac{(2a^2+8a+l+8)(6ax+2c+x-3)}{30}+O(1/Y).
$$
Divide by $x-1$ since $Y(x-1)$ diverges. The remaining limit
$2a_0(a_0+1)(a_0+2)/5$ is nonzero. This completes the exclusion
of all curves with $B\ne0$ and moving angle.
