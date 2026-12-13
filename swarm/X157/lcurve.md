# Binormal kernel, excluding algebraic curves when $e\ne0$

**CLAIM, with internal exact checks.** Use the notation and hypotheses
of [lproject.md](lproject.md), in particular $v\ge e^2/8>0$.
For convenience write
$$
 S=xy'-yx'+(E+G)y,\qquad a=S'+(3e/2)(wmy-x).
$$
The needed equations of [lproject (1)](lproject.md) are
$$
 \begin{aligned}
 w'&=2wx,&m'&=1+2y/w,& E'&=-ewm/2,\\
 a'&=w(H_{22}/2+3H_{13}m/2+3vm^2)+3v/w\\
 &\qquad+e\big(2wy+w(2I+P/2-1/2)-I^2+G\big)/4 .
 \end{aligned}                                                     \tag{1}
$$
Here $G=x^2+y^2$, $E=G+w/4$. We will use (1) at $x=0$ too.
These equations need no division by $x$ or $G$. In fact
$Q=R_{21}=4E'+2ewm$ and, denoting the right side for $a'$ by
$\phi$, the identity
$$
 R_{32}+4(a'-\phi)+2I Q'+(2y Q'-(2xy-y')Q)/3=0
$$
holds on free jets. Both are checked by [lpole.py](lpole.py).

## Constant $w$

If $w$ is constant, $x=0$. Suppose $y$ is nonconstant, work on
an interval with $yy'\ne0$ and take $y$ as variable. Then
$$
 y'=-ewm/(4y),\qquad
 m^2=c_0-4y^2/(ew)-16y^3/(3ew^2).
$$
The second identity follows by differentiating both sides. Thus
(1) is an identity of algebraic functions over $y$, with $D$
acting by $y'\,d/dy$. At $y=\infty$ we have $m$ of degree $3/2$,
$y'$ of degree $1/2$ and $D$ lowers degree by at least $1/2$.
Now $S$ has degree three, so $a'$ has degree at most two. The
right side has the unique degree-three term $3vwm^2$, impossible.
Consequently $y$ is constant, $m=0$, $y=-w/2$ and the torsion
is constant. For a closed curve with constant positive curvature
and constant torsion, $\tau\mathbf T+k\mathbf L$ is constant and
its pairing with the displacement over a circuit is $\tau$ times
the length. Hence $\tau=0$, giving a circle.

## A pole of $w$ on a moving arc

If there is an arc with $x\ne0$, [lproject.md](lproject.md) and
[lsurface.md](lsurface.md) give a function field of one variable
over $\mathbb C$ containing $w,m,x,y,T,A$. It also contains $f=f_2$
by $R_{31}=0$. Use a compact smooth complex curve for the field.
$w$ is nonconstant so has a pole. At that pole take the nonzero
meromorphic differential
$$
                         dl=\frac{dw}{2wx}.
$$
All equations still hold with $D$ the derivation relative to $dl$,
by separability. We examine its order. All degrees below are
Puiseux degrees in the stated power coordinate. The branches may
be complex. The real constants $e,v$ retain the sign information
above.

### A simple pole of $dl$

In a uniformizer, $D$ preserves the pole order of a function with
a pole, and the derivative of a regular function tends to zero.
$x$ tends to a nonzero constant. If $w$ has pole order $j>0$
and $y$ pole order $q\ge j$, then $E\sim y^2$ and $m$ has pole
order $2q-j$ by (1). This is impossible by $m'=1+2y/w$. If $y=o(w)$
then $m'\to1$, also impossible.

### Higher pole of $dl$

Take $t$ a constant times a negative integral power of a uniformizer
so $Dt\to1$ as $t\to\infty$. For nonzero degree, $D$ differentiates
the leading power as $d/dt$. It always lowers degree by at least one.
Write $w\sim Wt^j$, $j>0$, so $x\sim j/(2t)$.

* If $y=o(w)$ then $m\sim t$,
  $E\sim-eWt^{j+2}/(2(j+2))$ and $y\sim Y t^{(j+2)/2}$, forcing
  $j>2$. Since $S\sim2y^3$, the top term $3y E'$ of $S'$ cancels
  $(3e/2)wmy$ in $a$. Thus $a'=o(t^{3j/2+1})$, whereas $ewy/2$
  is the unique leading term of this degree on the right.
* If $y\sim Y t^q$ with $q>j$, then $m$ has degree $q-j+1$,
  $E\sim y^2$, and $E'$ gives $q=2$. Now $a'$ has degree at most
  four whereas $3vwm^2$ has degree $6-j>4$, the unique top term.
* It remains that $y\sim Y t^j$. Put $M=1+2Y/W$. Now
  $m\sim-4jY^2 t^{j-1}/(eW)$. If $M=0$ then $m=o(t)$ so $j<2$,
  and $a'$ has degree at most $3j-2$. The right side has leading
  coefficient $e(2WY+Y^2)/4\ne0$ in degree $2j$, impossible.

In the remaining case $M\ne0$ and $m\sim Mt$, so $j=2$,
$Y^2=-eWM/8$. As in the first case the leading terms in $a$
cancel, and comparing degree four gives
$$
               3vWM^2+e(2WY+Y^2)/4=0.                          \tag{2}
$$
The equation prescribing $f'$ from $R_{20}$ bounds its degree
by two, so $f=F t^3+o(t^3)$ with $F$ possibly zero. The
degree-two coefficient for $f'$ and the degree-five coefficient
of $R_{31}/8$ respectively give
$$
 3F=8Y^3/W^2-3eM^2/2,\qquad
 -3WeF/4+3vWM^3+4eMY^2+36Y^4/W=0 .
$$
Put $u=Y/W$. Using (2) together with $Y=-eM/(8u)$ and $M=1+2u$ gives
$$
 \frac{v}{e^2}=\frac{u+2}{96u(2u+1)},\qquad
                        38u^2+19u+2=0 .
$$
Both roots are real and strictly between $-1/2$ and $0$. This
contradicts $v>0$.

### Regular $dl$, possibly vanishing

Use $t=\int dl$ vanishing at the pole. This gives a Puiseux
coordinate with $Dt=1$. Write $w\sim W t^{-j}$, $j>0$, so
$x\sim-j/(2t)$. Here order will mean **pole** order in $t$.
If $y$ has order $q>\max(1,j/2)$ then $E\sim y^2$ and $m$
has order $2q+1-j>1$, contradicting the bound $\max(0,q-j)$
on the order of $m'$. Thus $y=O(t^{-\max(1,j/2)})$,
$m$ is bounded by $m'$, and $E'=O(t^{-j})$. In particular
$E=o(w)$, $G\sim-w/4$.

If $j>2$, $y^2\sim-w/4$ and $S\sim-wy/4$ has order $3j/2$.
Then $S''$ has strictly larger order than any other term of the
last equation in (1). If $j<2$, choose $i^2=-1$ so $y\sim i x$.
In terms of $J=-ewm/4$ we have
$$
 T=2y+\frac{y'}x-\frac{Jy}{Gx}\sim i(2+2/j)x,\qquad
 S=G T+wy/2\sim-\frac{i w x}{2j}.
$$
Again $S''$ dominates, with order $j+3$, against at most $j+2$
from $(wmy)'$, two from $x'$, and $j+1$ on the right.

Suppose $j=2$. If $y$ has order one the order-three terms in
$xy'-yx'$ cancel so $S\sim-wy/4$, with $S''$ again too large.
Hence $w\sim-4t^{-2}$ and $y=o(t^{-1})$. If $y\sim Yt^{-q}$
for $0<q<1$, the leading part of $S$ is $qYt^{-q-2}$, again
impossible. Thus $y$ is bounded. Write $m=M+t+o(t)$ by $m'$.
We have $E=O(t^{-1})$, so
$$
 w=-4t^{-2}(1+c t+o(t)),\qquad x=-t^{-1}+c/2+o(1).
$$
Indeed a first relative term $b t^p$ of $w$ with $0<p<1$
would give $-(p+1)b$ at $t^{p-2}$ in $x^2+w/4$.
Now $E=-2c/t+o(t^{-1})$. Comparing $t^{-2}$ in $E'$ gives
$c=eM$, and the absence of a residue term $t^{-1}$ gives
$1+cM=0$. In particular $c\ne0$.

The prescribed $f'$ is bounded here, so $f$ is bounded. The
two raw equations $R_{31}$ and $R_{43}$ have orders at most
three and seven, respectively, and their leading coefficients
at those orders vanish. At the very next order, however,
$$
 [t^{-6}]R_{43}+2[t^{-2}]R_{31}
                 =\frac{32}{3}(c-16eM)=-160c .
$$
This last contradiction rules out every possible pole of $w$.
There can be no moving arc, completing the claim.

## Exact checks

[lpole.py](lpole.py) takes both coefficient tests directly from
[disk.py](disk.py) without the moving-arc parametrization. For
the infinite-time test use weights $2,-2,1,3,-1-i,2-i$ on
$w,1/w,s,f,p_i,t_i$ respectively and weight zero on constants.
For the finite-time test these are $2,-2,0,0,1+i,i$ respectively.
The script checks upper bounds on **each monomial**, so accidental
vanishing of a top jet can only lower the order. In the finite-time
test only $w,1/w,P$ and the $p_i$ occur at the top weight in
the two rows. Their first corrections are known with error $o(t)$
relative to their nominal weights. For terms of weight one less,
only limits are used, in particular $t^i D^i y\to0$ for $i>0$.
Thus fractional corrections in $y$ and $f$ do not enter. Reproduce
[lpole.txt](lpole.txt) with

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/lpole.py
~~~

