# Finite angle at a pole of the first oscillator

This is the continuation of [Proposition I](early.md) from
[(7) and the zero at $i$](first_curves.md#what-remains-on-g).
Let $C_+=rY A_+\xi$, $J_{2,+}=r^3Y D_+\xi^2$. Use
$$
 H=1/C_+,\qquad B=\ell C_+,\qquad L=J_{2,+}/C_+ .
$$
In this file $H$ means the reciprocal, never the differentiated
quintic. Set $L=0$ when the quadratic pair is absent. These
coordinates replace $C,D_*,C_2,J_2$. Indeed retain $r,X,Y,t,a,b,s$
and recover
$$
 \ell=BH,\quad h=A_+rYH,\quad
 C=C_+(1+\epsilon h^2),\quad
 D_*=-I C_+(1-\epsilon h^2),\qquad \epsilon=A_-/A_+ .
$$
The quadratic formulas use $J_{2,+}=L C_+$ and powers $h^4$.
Generically on the old curve one divides by a nonzero $C_+$,
so the new image closure contains its reciprocal image. At
the pole it contains the point
$$
 H=B=L=0,\qquad r=Y=a=b=s=0,\qquad t=t_0
$$
over the same generic $X$. In particular $L=0$ since $U=0$
on the old curve and $\Lambda\ne0$.

## Regular equations and the first departures

The rates of $H,B,L$ respectively are
$$
 -2+2rX+2a+\lambda-Inr,\qquad -2a-\lambda+Inr,\qquad
 -2\lambda+Inr .
$$
The full field and the quartic divided by $j\Lambda C_+$
are regular here. For the original terms use the projection
in [W+](projection.md#dropping-the-extra-direction), with
$x=rX,\ W=\Pi X^3 r^2Y^2(1-t^2)/n$. The quadratic changes
there have $\ell J_{2,+}=BL$. The first changes are checked
by [first_chart.py](first_chart.py) in the [two charts](first_chart.txt).
For the reciprocal substitution its weights on $C,D_*,\ell$
are $-1,-1,1$. The two field changes have weight at least
zero, and the quartic change has weight at least $-1$.
At $r=0$ its weight $-1$ part is
$$
 j(X C/n-D_*)\bigl(\Omega-t\ell C/4\bigr).
$$
Consequently at $H=B=L=r=0$ the necessary row is $\Omega=0$
on the unchanged five-dimensional field. No quintic is needed
in this chart.

Use the [positive-curve argument](first_curves.md#why-a-nonconstant-algebraic-curve-is-required)
with $Y$ of rate 2. On the positive quotient $H,B,L$ vanish
by their nonpositive rates and $r$ by the norm equation. Thus
$X$ is fixed. The remaining field has eigenvalues
$2,2,0,0,-2$ with free first coefficients
$a_1'=[z]a,\ y_1=[z]Y$ for $\delta z=2z$. Here $a_1'$
is a series entry, unrelated to the oscillator. Either one
must be nonzero. The [short computation](first_d.py) gives
the following [defects](first_d.txt), writing $A=a_1',y=y_1$.

* The order-two coefficient of $\Omega$ is
  $-t_0(4A+y)(12A-y)/48$.
* At $y=12A$, the order-three coefficient is
  $6t_0 A^3(3t_0^2+1)$. If $3t_0^2=-1$ the order-four coefficient
  is $-64t_0 A^4/15$.

For $t_0\ne0$ this forces $a=-Y/4$ on the curve by the
homogeneous equation in [the graph calculation](first_curves.md#from-the-slots-to-graphs).
Then $s=s_0$ by its rate zero at the point, and $\Omega=0$
gives $4b+tY=0$ since $4tb+Y+16$ is a unit. Here $Y$ varies.
If $t$ varies, (6) again reaches the fast point. The coordinates
needed for the fast restriction are finite there since
$\ell C,\ell D_*,\ell C_2,\ell J_2$ all vanish on this curve.
Otherwise $t=1$ in our list. At $Y=-4$ this gives the base
of $B_1$. At that point the rates of $H,B,L$ are $0,-2,0$.
Apply the same positive argument with $t-1$. They again vanish
on the positive quotient. The only outgoing base line at $B_1$
reaches the fast point as before.

## The zero angle

At $t_0=0$ uniqueness of the positive series implies
$t=b=s=0$. This subspace is invariant and the remaining system is
$$
 \delta a=a(2-3a-Y/4),\qquad \delta Y=2(1-a)Y.            \tag{8}
$$
When $a,Y$ are both nonzero on the curve, put $u=a/Y$.
If $u$ varies, (8) gives
$$
 \frac{d}{du}\left(\frac{Y}{(u+1/4)^2}\right)
        =-\frac{2}{u(u+1/4)^3}.
$$
The right differential has nonzero residue at zero, impossible
for the derivative of an algebraic function even after ramification.
Thus $a=-Y/4$ and $Y=-4$ gives the fast point.

If $Y=0$ identically then $a$ varies. At $a=2/3$ the rates
of $H,B,L$ are $0,-2,-4/3$. The $Y$ rate is $2/3$, and the
linearization of the other four variables has eigenvalues
$0,-2,-4,-8/3$. Thus again a positive departure is required,
this time with $Y$ varying. The invariant subspace $t=b=s=0$
contains it by uniqueness, contradicting (8) and the residue
test just given.

## A divisor with $Y$ moving and $a=0$

It remains to consider $a=t=b=s=0$ identically, with $Y$
varying. Then the closure contains the two-dimensional locus
$$
 r=H=B=L=t=b=s=a=0
$$
at generic $X,Y$. Indeed, over a generic $X$ it contains the
entire indicated line in $Y$, and its defining equations are
over the original field of definition. In the threefold this is
a divisor. Take a branch on the normalization at its generic
point. Use Puiseux series in $h$ over the algebraic closure of
$\mathbb C(X,Y)$. These coordinates are independent because
$X,Y$ are independent in the residue field and $h$ vanishes.
The field is finite over these three variables. The derivation
on series preserves orders by $\delta\log h=-Inr$,
$\delta X=r(X^2+n^2(1-\ell^2))-2jn\ell t$ and
$\delta Y=2(1-rX-a)Y$. At every coefficient the diagonal
action is $E=2Y\partial_Y$.

Write $r\sim r_0 h^\rho$. Since $\delta\log r=-\lambda$,
$E r_0=0$ and $r_0\ne0$. Thus leading constants below belong
to $\overline{\mathbb C(X)}$. The other orders and leading
coefficients are
$$
\begin{array}{c|cc}
 & \operatorname{ord}_h &\text{leading coefficient}\\\hline
 \ell&2\rho&r_0^2/Y\\
 H&1-\rho&1/(A_+ r_0Y)\\
 B&3\rho-1&A_+ r_0^3\\
 L&2\rho-1&D_+r_0^2/A_+ .
\end{array}
$$
Omit the last row if the quadratic vanishes. In particular
$1/3<\rho<1$ and $\rho>1/2$ if the quadratic is present.

Put $\mu=\min(\rho,1-\rho,2\rho-1)$ with the same omission.
Then $t,b,s$ all have order at least $\mu$. To see this,
suppose their first joint coefficient occurs earlier, and use
the same letters for it. The angular equations and the divided
quartic give
$$
 Et=-b,\quad Eb=s,\quad
 Es=Yb/2-(Y/4+2)s-2Yt,\qquad 2b-s=0 .
$$
Indeed the first change to $\delta s$ at $r=0$ is
$B(3ta/4-tY/16-b/4)$ and the second pair contributes a
multiple of $BL$. Also $\Omega$ has linear part $2b-s$,
with all terms containing at least one of $b,t,s$. The
additional $-tB/4$ is higher. These equations give
$t=-4b/Y,\ Eb=2b$, contradicting $Et=-b$ unless all vanish.

If $\rho<1/2$ then $0<3\rho-1<\mu=\rho$. Before this order
the $a$ equation would require $(E-2+Y/4)a=0$ on its first
coefficient, impossible by the unbounded logarithmic rate at
$Y=\infty$. At order $3\rho-1$ the equation for the coefficient
$A$ becomes
$$
 (E-2+Y/4)A=-A_+ r_0^3/4
$$
by the $-B/4$ correction. A normalized field trace would give
a rational solution. It can have no finite pole away from zero
by the derivative, nor at zero by the multiplier $2m-2$ at a
negative exponent $m$. No polynomial solves it by degree.

Finally let $\rho\ge1/2$. Then $\mu\le\rho$ is the first
order of $H$ or $L$. At that order
$$
 Et=-b,\qquad
 (E-2)b=(3Y^2+4Y-32)\frac{[h^\mu]H}{j\Lambda}
                +\frac{2}{j}[h^\mu]L .                    \tag{9}
$$
Indeed $Eb=s$. The original quartic at rest is
$3Y^2+4Y-32$ by [the graph check](first_graph.txt), and
the projected quadratic contributes $2L/j$ after division.
The [weight check](first_chart.py) also verifies that the
order-$r$ part of weight $-1$ vanishes at $t=b=0$. This is
needed at equality $\rho=\mu=1/2$. All weight-zero changes
to the undivided row at rest have a factor $B$ or $r$, hence
are higher after division.

If $H$ occurs in (9), the right hand side has a nonzero
coefficient of $Y$, impossible in $(E-2)b$ for algebraic $b$
by Laurent expansion at zero. If only $L$ occurs it forces a
nonzero constant coefficient in $b$, impossible in $Et=-b$.
This removes the last finite-angle alternative.
