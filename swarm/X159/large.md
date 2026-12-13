# When p has full growth

**Lemma P (CLAIM, exact internal checks).** Under the hypotheses and
notation of [Lemma T](steep.md), $p=o(X)$. In fact $T=o(X)$ too.

Suppose $P\ne0$, so $p\sim \rho P$. Write $Z=\lim X/\rho$ and
$V=\lim T/\rho$, finite by Lemma T. We can then write
$$
 x=Z/P,\quad t=jV/P,\quad
 \delta=D/p\ \leadsto\ (1-x)E,\qquad
 \lambda=\lim Dp/p^2=(1-x)E\log P .
$$
Here $x,t,\lambda$ now denote residue functions over generic $k$.
The leading coefficient $X_*$ of $X$ at its actual order has
$\delta\log X_*=x$ by Riccati, since $X$ has a pole. Thus
$$
 (1-x)Ex=x(x-\lambda).
$$
In particular $x$ cannot be identically 1. On the coefficient curve
take any place above $k=\infty$. Euler logarithmic derivatives of
nonzero algebraic functions tend to rational numbers, the growth
exponents. All positive Euler derivatives of a function with a finite
limit tend to zero. If $x$ has a finite nonzero limit, that limit
cannot be 1 and $\lambda$ has the same limit. If $x$ tends to
infinity then $E\log X_*\to-1$, and $w=\lim\lambda/x$ is one plus
the strictly positive growth exponent of $x$.

## Diverging norm

Suppose $G$ has a pole at the clock place. Use the chart of [W'](wide.md).
The inverse norm gives $Y=0$ in the residue, with $r=\ell Y=0$.
The normalized rates $a,b,s$ are bounded in the clock valuation
by the logarithmic derivative argument of Lemma T. The scaled
quartic bounds $U$ there. Indeed $\ell$ is a unit, $V_\pm$ of
the chart are multiples of $q_X U_\pm$ up to units, $U_-=o(U_+)$
and the coefficient on $U_+$ tends to 2. Thus in the residue
$W=h=q_X=V_+=V_-=U_-=0$. The field on $x,t,a,b,s,U$ is that of
(1) of W' with $W=Y=0$. For the original terms this is also
the principal field of [X153 P](../X153/directions.md#compact-chart),
normalized in the $p$ chart and with the signed change of variables.
The $\ell$ terms of the full field vanish at $r=Y=0$, as does the
correction to the $W$ field.

We first show that at $k=\infty$ neither $x$ nor $t$ can diverge.

* If $x$ diverges, change the scale to $X$, writing
  $u=P/Z,\ v=V/Z$, $\hat a=\lim\alpha/X,\ \hat b=\lim\beta/X$,
  $\hat s=\lim D\beta/X^2$. The limits defining the rates here
  are at the clock place. The field is now
  $\hat\delta=(u-1)E$ and $\lim DX/X^2=1$. At $k=\infty$,
  $u\to0$, and the three rates have finite limits by using
  the leading coefficients of $p\pm iT$ separately. The normalized
  radial equation gives $\hat a\to0$ or $-1/4$, from
  $\hat\delta\hat a=(u-\hat a)/2+2u\hat a-2\hat a^2$.
  A finite nonzero limit of $v$ would require $\hat a\to1$
  by $\hat\delta v=(\hat a-1)v+\hat b u$. An infinite limit
  would force $\hat b\to0$ by $\hat\delta u=(\hat a-1)u-\hat b v$,
  then $5+13\hat a\to0$ by dividing the angular acceleration
  equation of X153 P by $v$. Thus $v\to0$.
  Now $\hat s\to\hat b$ in limit notation and the angular
  equation gives $(14+20\hat a)\hat b\to0$. In particular
  $\hat b\to0$. If $V/P$ stays bounded, $w=\lim(\hat a-\hat b V/P)$
  cannot exceed 1. Otherwise the leading coefficient of $G$
  is $P^2+V^2\sim V^2$ at infinity, with growth exponent strictly
  below $-2$ since $v\to0$. That would give $\hat a>1$ in the
  limit, also impossible.
* Suppose $x$ is bounded and $t$ diverges. The limits of $a,b,s$
  are finite by logarithmic differentiation. In the following
  algebra use the same letters for limits. If $P,V$ have growth
  exponents $m_P,m_V$ at infinity then $m_V>m_P$,
  $\lambda=(1-x)m_P,\ a=(1-x)m_V$. Also $bt\to a-\lambda$,
  so $b\to0$ and $s=\delta b+\lambda b=O(1/t)$.
  Put $H=\lim U/(V/P)^2$, finite by dividing the quartic by
  $(V/P)^2$. The angular and radial equations and the resulting
  quartic reduce to
  $$
    x(5x+13a)=0,\qquad
    \lambda a=x(1+a)/2+2a-2a^2,\qquad
    a-\lambda=-4+7a-8a^2+5x/2+21x^2/8+13xa/4-H/4 .
  $$
  For the last formula one can use [the expansion in Lemma T](steep.py)
  with normalized $u=1,z=F=0$, retaining $H$. Equivalently it
  is the quadratic-in-slope part of the principal quartic.
  If $H\ne0$, its logarithmic derivative gives
  $2-x-4a-\lambda=0$. At $x\ne0$, $\lambda=x$ and the first
  two equations require $x=-13/5,\ a=1$. Thus $H=0$ and the
  last equation fails by $1161/200$. At $x=0$, $a=0$ or
  $\lambda=2-2a$, and $\lambda<a$. A nonzero $H$ would give
  $a=0,\lambda=2$. For $H=0$ the quartic gives
  $\lambda=4-6a+8a^2$, incompatible with either option.

Consequently $x,t,a,b,s$ have finite limits. The quartic gives one
for $U$. As $\ell\to0$ these limits give a point in the closed
section of W'. Every field component there is zero by Euler
differentiation. Use the sign $j$ giving $t=1$ if $t^2=1$ at the
limit. At a stationary point either $b=0$ and $\lambda=a$, or
$t=1$ and $b=a-\lambda$. In both cases $s=\lambda b$.
[station.py](station.py), [transcript](station.txt) imposes the
field and $\mathcal R,\mathcal H$ at $Y=W=0$. The rational bases
imply respectively
$$
 U=x=a=0,\quad t^2=-1,\qquad\text{or}\qquad
 U=0,\quad x=-2a,\quad a(a-1)=0,\quad \lambda=-2.
$$
These are $D_*,P,J_*$, excluded by W'. Use of $\mathcal H$
allows both cubic harmonics regardless of their clock orders.

## Bounded norm, including vanishing norm

Now $G=O(1)$. Necessarily $V=-jP$ for some $j^2=-1$. Let
$g=\lim G/K$ at the clock place, possibly identically zero.
Apply [X153 G's signed row bounds](../X153/G_algebraic.md)
to $Q,C,M,N$ with the changes in [X152's transfer](../X152/transfer.txt).
Indeed the large and small signed components $p\pm jT$ have
orders at most $1,-1$ in $\rho$, with each derivative adding at
most one. The particular rows have orders at most $2,3,4,5$.
The $M$ change is dominated by $2dXp/n$ since $X,p$ both grow.
Thus $dX=O(\rho^3)$ and $d=o(\rho^3)$. This leaves $C$ unchanged
at the top. Every direct cubic term is $o(\rho^{9/2})$ by the two
powers of $\xi$ in $d$. With
$$
 A=\lim dX/(np^3)
$$
the only additions to the normalized leading rows of X153 G are
$$
 M:\ 2A,\qquad N:\ \tfrac4{15}(\lambda-2)A .                     \tag{2}
$$
Here $M$ is divided by $p^4$, $N$ by $Kp^5$. The lower-row
subtractions are already included. For $A\ne0$ we have
$\delta\log A=x-3\lambda$.

For clarity the following is the second valuation test for (2).
Use the four signed polynomials [Gscaled.txt](../X153/Gscaled.txt),
with $h_g$ the limiting exponent of $Kg$ if $g\ne0$. Leading
residue jets start at $2,g/2$ and iterate by
$\delta+(1+i)\lambda$ and $\delta+2(1-x)+(i-1)\lambda$ at step $i$.
The table records the substitutions at infinity, including the
multipliers after pulling the factor $g$ out of the small jets.
For type III pull out $x^i$ from each jet as in X153 G, dividing
the rows by $x^{2,3,4,5}$ first. The symbol $w$ at type II
denotes $\lim\lambda$.

|type|$x$|large multiplier|small multiplier|added amplitude $A_*$|$\lim E\log A_*$ if present|
|---|---|---|---|---|---|
|I|finite nonzero|$(i+1)x$|$(1-x)h_g+(i-1)x$|$A$|$-2x/(1-x)$|
|II|zero|$(i+1)w$|$h_g+(i-1)w$|$A$|$-3w$|
|III|infinite|$w+i$|$-h_g-w+i$|$A/x^4$|$3-w$|

The normalized additions are $2A_*$ and $4A_*/15$ times
$x-2,w-2,w$ respectively for the second addition. For $g$ diverging
divide the rows further by $g$, replacing $A_*$ by $A_*/g$ and
subtracting $h_g-2$ from the last column. In each test the normalized
amplitude is bounded by the $M$ row. Multiply its limit by the
indicated logarithmic derivative limit to obtain an extra zero.
All coefficient terms involving $(I_2^2-3j b_{11})/K$ disappear.

[indicial.py](indicial.py) verifies the following necessary
conditions by rational bases ([transcript](indicial.txt)).
Every displayed surviving case also gives zero limit of the normalized
amplitude.

|type|$g\to0$|finite nonzero $g$|$g\to\infty$|
|---|---|---|---|
|I|impossible|$x=0$|$h_g=2/3$|
|II|impossible|$4g+1=0,\ w(w+1)(w+2)=0$|$h_g=0$|
|III|below|$w(w+2)=0$|$w=0$|

In type III at $g\to0$, the leading $Q$ enforces
$d_{\rm prof}=0$. In each row of degree $m$, every term of
$x$ weight $m$ now contains a small jet and has no coefficient
$(I_2^2-3j b_{11})/K$. For $gx$ diverging the previous divided
test at type III therefore applies, again giving $w=0$.
For $gx$ bounded, divide by $x^{m-1}$ and keep both the terms
of weight $m$ with $g$ replaced by the limit of $gx$ and those
of weight $m-1$ with $g=0$. The $M$ equation requires $A/x^3$
bounded. This is impossible for nonzero $A$ since its quotient
by $x^3$ has growth exponent 2. With $A=0$ the four rows give
the unit ideal, checked in the same script.

Divergent $g$ would require $h_g>2$, and type III requires $w>1$.
Only type II with $g\to-1/4$ remains. Now the signed chart applies
at the clock residue since $g\ne0$. Its $Y=1/g$ tends to $-4$,
$U=A/g\to0$, $a=(1-x)E\log(Kg)/2\to1$, $b=a-\lambda\to1-w$,
$s=\delta b+\lambda b\to(1-w)w$. This gives one of $B_1,B_2,B_3$
at $q_X=h=\ell=0$ and contradicts W' again. This proves $P=0$.

## The case of T comparable to X alone

We now have $X\sim \rho Z$ with $Z$ a nonzero constant times
$1/k$, and $p=o(X)$. Suppose $v=\lim T/X$ is nonzero. Use
$\widehat\delta=D/X\leadsto -E$, $a=\lim\alpha/X$.
The angular rate divided by $X$ tends to zero since the limiting
direction is constant. Let $F=\lim d/(G X^3)$, bounded by the
angular equation. The principal field of [X153 P](../X153/directions.md)
with change $-F/2$ in the angular acceleration gives
$$
 \widehat\delta a=-a/2-2a^2,\quad
 \widehat\delta v=(a-1)v,\quad F=-(5+13a)v,\quad
 \widehat\delta F=(-2a-3)F.
$$
Thus $13(-a/2-2a^2)+(3a+2)(5+13a)=0$.
This makes $a$ constant and neither equilibrium $0,-1/4$ works.
It follows that $T=o(X)$.

Reproduce from the root.

~~~sh
export PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2
swarm/sw run X159 -u swarm/X159/station.py
swarm/sw run X159 -u swarm/X159/indicial.py
~~~

