# A signed obstruction at every higher pressure crossing

**CLAIM, exact argument.** This is the radial lemma needed in
[pressure.md](pressure.md). The forced second problem cannot have
its two trace zeros even though the first problem can have arbitrarily
many. Primes here denote $d/dx$ with $x=\log r\le0$.
Suppose $\rho>0$ is smooth in $r^2$ through zero and
$0\le\lambda=\rho'/\rho\le1/2$. Put
$$
 W=h'+3h,\quad h''-h=-\lambda W,\qquad
 Y=g'+3g,\quad
 g''-4g+\lambda Y=e^{-2x}
 \left[-\tfrac\lambda2((h')^2-h^2)-(\lambda'-2\lambda)hW\right].
                                                                    \tag{1}
$$
Take the regular first mode $h$ real nonzero with $h\sim c e^x$ at
$-\infty$, and any regular second mode $g,g'=O(e^{2x})$.
A complex first mode with a fixed phase can be made real by also
removing the doubled phase from $g$. Then take real parts of $g$.

**Lemma.** There cannot be two distinct $x_1<x_2$ at which
$$
              W=0,\qquad Y+12 e^{-2x}h^2=0.                          \tag{2}
$$
Only the range of $\lambda$ is used. No sign or size constraint on
$\lambda'$ or spacing of the zeros is required.

## 1. Removing the derivative of the profile

Set $d=W-4h=h'-h$. We have
$$
     d'=-d-\lambda W,\qquad W'=(1-\lambda)W+2d.                      \tag{3}
$$
Set
$$
 P=\tfrac1{10}(4h-W)(46h-9W),\qquad
 Q=\tfrac12(4h-W)(6h-W)+\lambda h W,\qquad
 X=g+e^{-2x}P,\quad Z=Y+e^{-2x}Q .
$$
Thus $Z=0$ at every point of (2). Substitution in (1) gives
$$
 \begin{split}
 X'&=Z-3X+e^{-2x} F,\qquad
 F=-\tfrac35 d(3\lambda W+4d)
      =\tfrac9{10}(d^2)'-\tfrac35 d^2,\\
 Z'&=(3-\lambda)Z-5X.
 \end{split}                                                        \tag{4}
$$
For an algebra check the additional source in $X'$ is
$P'+P-Q$. In $Z'$ it is the square bracket of (1) plus
$Q'-(5-\lambda)Q+5P$. See [qa_check.py](qa_check.py).

Let $G$ be the real regular homogeneous second solution
$G''-4G+\lambda(G'+3G)=0$, $G\sim e^{2x}$, and $E=G'+3G$.
These regular solutions exist and are unique up to normalization:
for $H''-j^2 H=-\lambda(H'+3H)$ at $j=1,2$ start with $e^{jx}$ and
integrate the right side against $\sinh(j(x-t))/j$ from $-\infty$
to $x$. In the norm $\sup e^{-jx}(|H|+|H'|)$ on a sufficiently negative
half-line the integral operator is a contraction by $\lambda=O(e^{2x})$.
It gives an error $O(e^{(j+2)x})$ also in the derivative, and ordinary
continuation suffices on finite intervals. The Wronskian of two
regular solutions vanishes as it is constant after weighting by $\rho$.

The ratio $v=G'/G$ obeys $v'=4-v^2-\lambda(v+3)$, hence
$$
               4/3\le v\le 2 .
$$
Indeed the derivative at the lower barrier is strictly positive.
The upper barrier follows from
$(v-2)'=-(v+2)(v-2)-\lambda(v+3)$ with zero limiting difference at
$-\infty$. These bounds also keep $G$ positive. Consequently
$$
 \begin{split}
 E'/E&=3-\lambda-5/(v+3)\ge4/3,\\
 m&=\rho E e^{-2x},\qquad m'/m=1-5/(v+3)\le0,\\
 w&=1/(\rho E^2),\qquad w'/w=-6+\lambda+10/(v+3)\ge-4 .
 \end{split}                                                        \tag{5}
$$

Use the determinant in (4) against $(G,E)$. Direct differentiation
gives $[\rho(EX-GZ)]'=m F$, and the determinant vanishes at $-\infty$
since $d=O(e^{3x})$ and $P,Q=O(e^{4x})$. Thus
$$
 (Z/E)'=-5w I,\qquad
 I=\int_{-\infty}^x m F=\tfrac9{10}m d^2-J,\qquad
 J(x)=\int_{-\infty}^x m\,\frac{3v}{2(v+3)}d^2.                     \tag{6}
$$
The last identity is integration by parts using (5).
The function $J$ is nondecreasing. At two points of (2) the integral
of $w I$ between them would be zero.

## 2. A uniform bound at each zero of the first trace

At $x_1$ with $W=0$, $d_1=d(x_1)\ne0$ by uniqueness.
We claim
$$
                J(x_1)>\frac{36}{13}m(x_1)d_1^2 .                  \tag{7}
$$
In backward time $s=x_1-x$ let $D=d/d_1$ (ratio of values) and
$V=-W/d$ until the first zero of $d$. By (3),
$$
    D_s=(1-\lambda V)D,\qquad
    V_s=2-(2-\lambda)V+\lambda V^2,\qquad (D,V)|_{s=0}=(1,0).
$$
Here $V\ge0$ and its right side is increasing in $\lambda$. It is
bounded above by its value in the constant-$1/2$ system, up to any
blowup of that upper solution, by scalar comparison. Thus $D$ is
bounded below by the corresponding constant-profile solution
$$
 D_*(s)=e^{s/4}\left(\cos(\sqrt7 s/4)
                    +\frac3{\sqrt7}\sin(\sqrt7 s/4)\right).
$$
This remains positive on $[0,2]$, hence the comparison holds throughout
there. On that interval
$$
 D_*^2\ge(1+s/2+s^2/8)(1+3s/4-7s^2/32-7s^3/128)^2
$$
by the quadratic cosine and cubic sine lower bounds (the polynomial
in parentheses is positive by concavity and the endpoint values).
The polynomial on the right has integral $287891/46080>6$ from 0
to 2. Since $m(x_1-s)\ge m(x_1)$ and
$3v/(2(v+3))\ge 6/13$, this proves (7).

In forward time $s=x-x_1$, the equations for $D_0=W+d$ and $d$ are
$$
 D_0'=(1-2\lambda)D_0+2\lambda d,\qquad
 d'=-(1-\lambda)d-\lambda D_0.
$$
The maximum norm grows at most as $e^s$ by the row bounds, so
$|d(x_1+s)|\le e^s |d_1|$. Since $wm=e^{-2x}/E$, (5) gives
$$
 \int_{x_1}^{x_1+L}w I
 \le w_1 m_1 d_1^2\left[
      \frac{27}{40}(1-e^{-4L/3})-
      \frac{9}{13}(1-e^{-4L})\right]<0
 \qquad (L>0,\ x_1+L\le0).
$$
This contradicts the two zero values of $Z/E$ by (6), proving the
lemma.

## 3. Why testing first order alone fails

The profiles $\rho=(1+r^2/d_0^2)^{\gamma/2}$ with $\gamma=9/20$
give $\lambda=\gamma r^2/(r^2+d_0^2)$ as in X148. They permit
arbitrarily many distinct positive radii with $W=0$ as $d_0\downarrow0$.
Indeed the equation for $\sqrt\rho h$ is
$$
 (\sqrt\rho h)''+
 (3\lambda-1-\lambda^2/4-\lambda'/2)\sqrt\rho h=0 .
$$
The coefficient stays bounded below by a fixed positive number from
$x=\log d_0+10$ to zero, an interval of unbounded length. For instance
the phase of $(H',c H)$ with $H=\sqrt\rho h$ and $c^2$ any such lower
bound increases at least at rate $c$, by direct differentiation.
Successive zeros of $h$ have opposite derivative signs, hence bracket
a zero of $W$. All zeros of $W$ are simple since $W'=-8h$ there.
The positive bending mode is always nonzero. So the linear mechanism
can hide an asymmetric mode at arbitrarily many radii. The obstruction
(6) is nonlinear and depends essentially on regularity inward to the
centre.
