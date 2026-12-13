# Infinite angle on the exceptional conic

In [(7) of the proof of I](first_curves.md#what-remains-on-g)
the case $\kappa^2=4$ has no finite zero of $b$. The conic is
$$
 b^2-4bt+4=0,\qquad F=8(t^2-1)/b .
$$
Take its end $t\to\infty,\ bt\to1$. The following change of
coordinates at that end uses the **quartic alone** besides
the field. As before use $C_+=rY A_+\xi$, $J_{2,+}=r^3Y D_+\xi^2$
and $\Lambda=X/n+I$. Let
$$
\begin{aligned}
 &\zeta=1/t,\quad q=tb,\quad l=ts,\quad A=ta,\quad Z=t^2Y,
 \quad c=t^2r,\\
 &\bar C=\zeta^3 C_+,\quad \Phi=j\Lambda\bar C,\quad
 e=\ell/\zeta^5,\quad B=e\bar C,\qquad D=\Lambda\zeta^2 J_{2,+}.
\end{aligned}
$$
Keep $X$ finite and work with $\bar C$ a unit. The identities
$$
 c^2=\zeta e Z(\zeta^2-1),\qquad
 h=A_+\zeta^7cZ/\bar C                                    \tag{10}
$$
hold on the closure. The latter recovers the clock inverse,
so decaying parts are regular. At the indicated end of the
old curve the new image closure contains the point
$$
 \zeta=c=Z=A=B=D=0,\quad q=1,\quad l=-2,\quad \Phi=8 .
$$
To see this, first map the open curve where $t,C_+$ are
nonzero and then close it. We have $e=0$ along that curve.

## The first chart

The full field and $\zeta^2 R$, with $R$ the actual scaled
quartic, are regular. Use $\delta\log\zeta=-q(1-\zeta^2)$.
For the base and the first-pair terms the precise check in
[first_chart.py](first_chart.py) assigns weights
$$
\begin{array}{c|rrrrrrrrr}
 &t&b&s&a&r&\ell&Y&C&D_*\\\hline
 \operatorname{ord}_\zeta&-1&1&1&1&2&5&2&-3&-3.
\end{array}
$$
The resulting lower bounds for $\delta a,\delta s,R$ are
$1,1,-2$ as needed. The [transcript](first_chart.txt) gives
the leading polynomials. In the last one, before setting $c=0$,
there is also $-\Phi c X/2$. For the quadratic part use
[the formulas of W+](projection.md#dropping-the-extra-direction).
In them $\ell J_{2,+}=\zeta^3 eD/\Lambda$, so corrections from
that product drop, and the direct quartic term reduces to $2D$.

On $\zeta=0$ also $c=h=0$ by (10), and $X$ is constant.
Moreover if $D_+\ne0$, the common clock implies
$$
 c=\frac{A_+^2\zeta^4 ZD}{\Lambda D_+\bar C^2},\qquad
 e=\frac{A_+^4\zeta^7 ZD^2}{(\Lambda D_+)^2\bar C^4(\zeta^2-1)} .
$$
Cancel on the dense open set before closing. Thus $B=0$ on
the section in this case. If $D_+=0$ then $D=0$ instead. The
restricted equations are
$$
\begin{aligned}
 \delta q&=2q^2+l,& \delta l&=2q^2+(3q-2)l+(q-2)Z,\\
 \delta Z&=2(1+q)Z,& \delta A&=2(1+q)A,\\
 \delta\Phi&=2(1-q)\Phi,& \delta D&=(2+q)D,\quad
 \delta B=3qB,\\
 0&=-8q-32+\Phi(q^2+2q-l+q Z/4-A^2-B/4)+2D .
\end{aligned}                                                \tag{11}
$$

Use [positive weights](first_curves.md#why-a-nonconstant-algebraic-curve-is-required)
with $Z$ of rate four. The negative rate of $\zeta$ puts the
positive quotient on this section, hence on $\ell=0$ at fixed
$X$. With either choice of extra row $B=0$ or $D=0$, the
[exact calculation](first_infinity.py) gives allowed weights
$2,3,4,4$. For $\delta z=z$ take the slots
$$
 x=[z^2]q,\quad y=[z^3](D+B),\quad v=[z^4]Z,\quad w=[z^4]A .
$$
In both cases defects at orders six and eight are
$$
 y^2/16,\qquad (19xy^2-640w^2)/80
$$
by [the transcript](first_infinity.txt). Thus $D=B=A=0$
identically by their homogeneous equations. Put
$\Delta=l+2q+Z,\ C_0=q+Z/4$. Then
$$
 \delta\Delta=3q\Delta,\qquad
 \delta C_0=2(q-1)C_0+\Delta,\qquad
 (q+4)(\Phi C_0-8)=\Phi\Delta .
$$
The only possible slot of $\Delta$ is order three. At that
order $D=B=0$ forces the entire coefficient vector to vanish
by the linear system (there is no order-one perturbation).
Thus $\Delta=0$ and $\Phi C_0=8$.

If $Z=0$ then $q$ varies and $\Phi=8/q$ has a pole at $q=0$.
Otherwise put $w_0=Z/C_0$. We have
$$
 \delta w_0=4w_0,\qquad
 \delta(1/C_0)=2/C_0-2+w_0/2 .
$$
Hence $1/C_0=1+c_0\sqrt{w_0}+w_0/4$ with a scalar $c_0$,
working on a double cover if necessary. At $w_0=\infty$,
$Z\to4,\ q\to-1,\ l\to-2$ and $\Phi$ has a pole.

## The second chart

At these poles replace $\bar C,D$ by
$$
 H=1/\bar C,\qquad J=D/(\Lambda\bar C)
   =J_{2,+}/(\zeta C_+) ,
$$
keeping $B$ and recovering $e=BH$. The field and
$\zeta^2 H R$ are regular. Indeed the weight tests just used
and the reciprocal weights from [the finite-angle chart](first_reciprocal.md)
hold simultaneously, monomial by monomial. Replacing $\ell$
by $\zeta^5 BH$ and $C_+$ by $\zeta^{-3}/H$ implements those
two gradings. The quadratic product is $\ell J_{2,+}=\zeta^3 B J$.
The additional rates are
$$
\begin{aligned}
 \delta\log H&=-2+2rX+2a+\lambda-Inr+3q(1-\zeta^2),\\
 \delta\log B&=-2a-\lambda+Inr+2q(1-\zeta^2),\\
 \delta\log J&=-2\lambda+Inr+q(1-\zeta^2).
\end{aligned}
$$
Use the last equation only if there is a quadratic. The new
closure contains a point with
$H=B=J=\zeta=c=A=0$ and
$$
 (q,l,Z)=(0,0,0)\quad\text{or}\quad(-1,-2,4).
$$

At the first point apply the positive argument with $Z$.
The rates of $H,B,J,\zeta$ are $-2,0,0,0$, so all vanish on
the positive quotient. Hence $c=0$ by (10). Keep the first
two lines of (11), and the row now gives
$$
 q^2+2q-l+qZ/4-A^2=0 .
$$
Since $\Delta$ has rate zero and then $C_0$ has rate $-2$,
both are identically zero on the positive quotient. Consequently
$A=0$ and $Z$ must vary. Now $q=-Z/4,\ l=-Z/2$ and $Z=4$
gives exactly the second point.

At this second point $\zeta$ itself has positive rate one.
Here $H,B,J$ have rates $-4,-3,-3$ and are zero on the
positive quotient, again giving $c=\ell=0$ and constant $X$.
In the remaining coordinates only $\zeta$ has a positive
eigenvalue. Indeed the $(q,l,Z)$ block from (11) has eigenvalues
$-2,-3,-4$ and the $A$ rate on $\zeta=0$ is zero. The unique
positive series up to scale is explicit. In the old variables
it is on (5) with
$$
 t=1/\zeta,\qquad Y=\frac{4\zeta^2}{1-\zeta^2},\qquad
 b=-tY/4,\qquad a=-Y/4,\qquad
 s=(Y/4-2)b-t(Y^2/16+Y) .
$$
Indeed these equations give $\delta\zeta=\zeta$ by (6),
with the indicated limits in $(q,l,Z,A)$. For $\zeta\ne0$
the reciprocal row is $\Omega=0$ up to a nonzero factor, as
required. Hence this rational curve belongs to the closure.

Finally project it to the fast comparison coordinates where
$\ell C_+=\zeta^2B$ and $\ell J_{2,+}=\zeta^3 B J$ vanish,
retaining $X$. At $\zeta=\infty$ the five base coordinates
are $Y=-4,\ a=1,\ t=b=s=0$. This contradicts
[(3) of Proposition I](early.md#the-fast-restriction-extends-to-degree-one)
at the generic value of $X$. This concludes the proof.
