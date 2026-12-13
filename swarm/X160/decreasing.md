# Classification at a decreasing speed

**Proposition 2. CLAIM, with exact polynomial certificates.**
Use the leading equations of [scales.md](scales.md) with (3).
At a place $R=0$ suppose
$$
 P\sim B_0 R^{-b},\qquad Q\sim \frac{G_0}{2 B_0}R^{s+b},
 \qquad B_0 G_0\ne0 ,
$$
so $G\sim G_0 R^s$ and $T\sim P$. Take the following inputs.

|$(b,s)$|condition on $H$|
|---|---|
|$(1,0)$|$H=0$ or $H=hR$|
|$(1,1), (1/2,1)$|$H=4G_0 R$|
|$(1,2)$|$H=0$|

Write $h=H/R$ and $A_*=A/R$, also with zero values permitted.
Then $F=L=0$ and one of the following is exact on the coefficient
curve. In each case $B\ne0$ and all integration constants are
algebraic over $\mathbb C(S)$.

1. $G=C+H/4,\ T=B/R+D_0,\ P^2=T^2+\kappa G$, with
   $$ A_* B=8 C D_0^2-2h B D_0+4\kappa C^2 . $$
2. $\kappa=0,\ P=B/R,\ G=C+H/4+A/(48P)$.
3. $\kappa=0,\ A=0,\ G=C+H/4,\ P=B\sqrt{G}/R$.

In the first two cases $b=1$. For $(1/2,1)$ only case 3 with
$C=0$ is possible. For $(1,2)$ only case 2 with $C=0$, $A\ne0$
is possible. In cases with $s=1$, necessarily $C=0$.
With $H\ne0$, (3) forces the second and cubic columns strictly
below threshold, since then $\delta\le m$ and $g=\beta>0$.

## 1. Series and resonances

Rescale $R$ by a constant factor and $P,Q,T$ by another, carrying
$G,H,A,F,L$ with degrees $2,2,3,5,7$ respectively in the latter
scaling. The equations are homogeneous for these scalings, including
the effect on the derivative $\partial$. We normalize $B_0=G_0=1$
since $2b+s>0$. In detail, for $R_{\rm old}=\lambda R$ use speed
unit $B_0\lambda^{-b}$ and take $\lambda^{2b+s}=B_0^2/G_0$.
The conditions on $B,C,D_0$ above are covariant under restoring
the two units.

Write $R=z^\alpha$, $b=1/\alpha$, $\nu=\alpha s$ and
$$
      P=z^{-1}p(z),\quad Q=z^{1+\nu}q(z),\qquad
      p(0)=1,\quad q(0)=1/2 .
$$
The expansions a priori are Puiseux. Put $h=4$ for $s=1$ in the
normalized units. In the jets $P_i,Q_i$ of [scales.md](scales.md)
extract powers $z^{-1-i}$ and $z^{1+\nu-i}$ respectively. If the
current slot has extracted exponent $v$, the next stripped slot is
obtained by applying
$$
                  p(z)\,(2/\alpha)(z\partial_z+v).
$$
After stripping $z^{-d_0+\nu}$ from a row of index $d_0$, the
projection table of [scale.py](scale.py) has a further factor
$z^{(2+\nu)k}$ for the block with $\kappa$-power $k$. In it use
$$
 H\longmapsto h z^{\alpha-\nu},\quad
 A\longmapsto A_* z^{\alpha+1-\nu},\quad
 F\longmapsto (F/R) z^{\alpha+3-\nu},\quad
 L\longmapsto L z^{5-\nu},
$$
omitting zero terms. Indeed in that block each term has weight
$d_0-2k$ for the weights of [scales.md](scales.md) with $H$
of weight zero, and has $1+k$ factors counted among
$Q_i,H,A,F,L$. These two gradings are checked symbolically by
[structure.py](structure.py). In particular no negative explicit
powers remain.

At a relative order $z^w$, put $x=2w/\alpha$. The determinant on
the two new coefficients from $\mathcal Q,\mathcal C$ is $-8/3$
times the following polynomial. To compute it, vary $p,q$ at
the constants by $\epsilon z^w$ in turn, use the jet recurrence,
and take order $\epsilon z^w$ after stripping.

|$(b,s)$|polynomial|possible positive rational $w$|
|---|---|---|
|$(1,0)$|$x^2(x-2)(x-4)^2$|$1,2$|
|$(1,1)$|$x(x+2)(x-2)^3$|$1$|
|$(1/2,1)$|$x(x-1)(x+2)(x^2-2)$|$1$|
|$(1,2)$|$x^2(x+4)(x^2+2x-16)$|none|

Consequently all exponents are integral in $z$. At the first
nonintegral exponent the inhomogeneous part would be zero and the
matrix invertible. Also, once coefficients through the listed
resonances are specified, all higher coefficients are unique.
The argument is valid on the common Puiseux lattice of the two
algebraic functions.

## 2. Finite constraints

Here $D_0=[z]p$, $y=[z]q$, $v=[z^2]p$ and $w_2=[z^2]q$.
The following computations refer to stripped coefficients.
Constant nonzero rational pivots in the first two equations are
used whenever available. At a singular matrix retain every
remaining equation and the unpivoted variables, then impose
$\mathcal M,\mathcal N$ too.

* For $(1,0)$, $y=h/8-D_0/2$ and
  $$ G_2=[z^2]G=2w_2+2D_0 y+v-\kappa/4 . $$
  The second coefficient of $\mathcal M$ divided by $12$ is
  $A_*-10hD_0-96w_2+40D_0^2-32v$.
  With $h=0$ use all four equations through power eight, allowing
  $A_*,F/R,L$. They force $F=L=0$. With $h$ free and $F=L=0$ use
  power nine. In both computations the consequences are
  $$
  \begin{array}{ll}
    \kappa=1:& v=1/2,\quad G_2=0,\\
    \kappa=0:& v(v+h^2/128)=v(D_0-h/8)=vA_*=D_0 G_2=0 .
  \end{array}
  $$
  If $\kappa=1$ these slots agree with case 1 by expanding
  $P\sim T$ in $P^2=T^2+G$. If $\kappa=0,v=0$ they agree with
  case 1 when $G_2=0$ or case 2 when $D_0=0$. Here $B=C=1$
  for these two cases. If $v\ne0$ with $\kappa=0$, then $h\ne0$,
  $D_0=h/8$, $A_*=G_2=0$ and the coefficients are those of
  $\sqrt{1+hR/4}/R$ in case 3.
* For $(1,1)$, the first coefficient of $\mathcal M$ divided
  by $12$ is $A_*-96y-40D_0$. Through power six we get
  $2y+D_0=0$ if $\kappa=1$ and $D_0(2y+D_0)=0$ otherwise.
  Thus we have the slots of case 1 with $A_*=-8D_0$, or of
  case 2 with $y=A_*/96$. In both cases $C=0$, $B=1$.
* For $(1/2,1)$, through power six the equations give the unit
  ideal for $\kappa=1$. For $\kappa=0$ they give
  $A_*=D_0=y=0$. These are the slots of case 3 with $B=1,C=0$.
* For $(1,2)$ no free slots occur. The coefficients at powers
  $0,2$ in $\mathcal M$ and power $3$ in $\mathcal N$ are
  $12A_*-576,2F/R,3L/5$, requiring $A_*=48,F=L=0$.
  For $\kappa=1$ the fourth coefficient of $\mathcal M$ is
  $3A_*/2-168$, impossible. For $\kappa=0$ this gives exactly
  the slots of case 2 with $B=1,C=0$.

The slot comparisons suffice because each listed formula solves
the four equations identically. [structure.py](structure.py)
checks case 1 directly with $U=B/R$, $\dot U=-2PU$ and
$\dot P=-2TU+H/4$ for $\kappa=1$, and $\dot P=-2PU$ for $\kappa=0$.
It also checks case 2 with $Q=G/(2P)$ and case 3 with
$I=H/(4G)$, $\dot I=2PI(1-I)$ and $\dot P=P^2(I-2)$.
By the uniqueness at all further orders this gives the exact
algebraic functions, since expansion at a place is injective.

## 3. Certificates

The verifiers rebuild the signed equations from the disk. Run

    SW_THREADS=1 swarm/sw run X160 -u swarm/X160/structure.py
    SW_THREADS=1 swarm/sw run X160 -u swarm/X160/classify.py

[structure.txt](structure.txt) records the weights, indicial
determinants, identities and the last input. For each of the first
three inputs [ends.py](ends.py) forms the coefficient equations
by convolution and [classify.py](classify.py) checks every asserted
polynomial consequence. It asks Singular through the fail-closed
runner for polynomial multipliers expressing a positive power of
the target as a combination of the equations. It then multiplies
this identity out in FLINT over the rationals. The
[transcript](classify.txt) records the powers and multiplier
sizes. A separate pass in [ends.py](ends.py) replays the residuals
by polynomial products using the original Laurent powers of the jets.
The code letters H,A,F,T in this calculation are the
normalized $h,A_*,F/R,L$ and l1,y1,l2,y2 are $D_0,y,v,w_2$.
No division by an unknown parameter is used in these ideal tests.
