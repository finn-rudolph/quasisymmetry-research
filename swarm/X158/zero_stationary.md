# Constant-angle curves with $B\ne0$

Consider a nonstationary algebraic curve on
[the section](zero_chart.md) with $t=1,\ B\ne0$ generically.
The curves needed here are invariant curves of the image
surface at $\ell=h=0,\ X=-In$. The fixed points referred to
below have coordinates in order $(Y,t,a,b,s,U,V,F,B)$.

## A second copy of the Euler equations

Use [the divisor construction](zero_angle.md#an-euler-variable-on-the-curve).
Take $K=k^2,\ EK=2K$, $P$ with $E\log P=v=\lambda$,
$g=1/(BP)$, $H_0=gY=K$ or zero, and $W=w_*K/P$.
If $Y\ne0$ these choices can also be made directly by taking
$g=K/Y$ and $P=1/(Bg)$. This construction does not use
a nonconstant angle. Define
$$
 Z=1+F/B,\quad A=gB=1/P,\quad F_2=-Vg,\quad L=g+H_0/4 .
$$
Then $U=(1-Z)V$. The field gives $E Z=2 Z$,
$E(F_2P^3)=0$ and $E(gP^5 N)=0$. Hence $Z$ is a constant
multiple of $K$ and the last two expressions are constants.
All equations of [X152 U §1](../X152/signed.md) hold, with
$a_*=1$ and with the constant from the last expression used
as the cubic source up to sign. Indeed $EL=W+A/4$ and, after
division by $g$, $\mathcal C$ vanishes and $\mathcal M,\mathcal N$
without the direct cubic are exactly $R,N$ in this chart.
[shift_euler.py](shift_euler.py) verifies these polynomial identities
by the substitutions
$$
  (L,H_0,W,A,F_2)/g=(1+Y/4,Y,2a+Y/2-B/4,B,-V)
$$
and the successive Euler derivatives of $v=a-b$.
See [output](shift_euler.txt).

When $Z\ne0$, the rest of U is a proof about these coefficient
equations alone. It gives
$$
 P=B_0/K,\qquad g=C_0-H_0/4+A/8+ZA/48,\qquad F_2=0.
$$
At $K=\infty$ we get $E_*=(0,1,2,4,-8,0,0,48,0)$,
excluded in [the zero-source cases](zero_chart.md#departures-with-b0).

When $Z=0$ use the [zero-shift comparisons](zero_shift.md).
There the exclusion of $F_2\ne0$ with $W=0$ used one
extra fact from the original growth exponents. Here we check
this case separately. If $m=\deg_k P<0$ at infinity and
$H_0=0$, then $F_2$ dominates as before. If $H_0=K$ the only
possible tie is $-3m=2$, since $L$ has degree $-m$ and the
coefficient $-m(m+1)(m+2)/2$ of $H_0$ in $\mathcal C$ is
nonzero for $-2/3<m<0$. At the tie $F_2\sim8K/27$,
$g\sim-K/4$ and the curve reaches
$$
 Q_*=(-4,1,1,5/3,-10/9,32/27,32/27,0,0),
$$
again excluded in the zero-source cases. The other comparisons
do not involve any relation on the oscillator sizes.

Consequently $Z=W=F_2=0$ and $m=-1$ or $-2$.
If $m=-1$ with $H_0=K$, $g\sim-K/4$ leads to
$B_2=(-4,1,1,2,-2,0,0,0,0)$, also excluded.
For $m=-1$ with $H_0=0$, $g\sim1/(4P)$. Here $\mathcal C=0$
integrates explicitly. Its formula in U §1 and $Eg=1/(4P)$ give
$$
        P\,E\{g P(v+2)\}=\text{constant}.
$$
Therefore $g P(v+2)$ is affine in $g$. At infinity $g$ diverges
and the left side of this affine relation tends to $1/4$.
This gives $v+2=B/4$, $a=B/8$ and $EB=(2-B/2)B$.
All coordinates are now determined by $B$.
A nonconstant curve reaches the point
$$
 D_4=(0,1,1/2,3/2,-3/2,0,0,-4,4).
$$

In the last case $m=-2$ we have exactly $P=B_0/K$,
$g=C_0+A/8-H_0/4=C_0+cK$. If $c\ne0$ the curve reaches
$$
 D_8(y)=(y,1,1,3,-6,0,0,-8-2y,8+2y),\qquad 8+2y\ne0 .
$$
Here $y=0$ if $H_0=0$ and $y=1/c$ otherwise. If $c=0$,
then $H_0=K,\ g=C_0\ne0,\ B=2Y$, $F=-B$ and
$a=0,\ b=2,\ s=-4$. Also $N=0$ by substitution or the
undriven $\mathcal N$ in the last row of the zero-shift table.
This is entry 2 of [the scale proof](zero_scale.md).

## No positive departure from $D_4,D_8(y)$

At each of these points the full field is zero, but $t-1$
is nonzero in the original domain and has strictly positive
logarithmic rate. The [positive quotient](zero_chart.md#positive-curves-on-a-surface)
thus yields a nonconstant invariant algebraic curve with $B\ne0$.
Its angle must be fixed by [the moving-angle proof](zero_angle.md)
and hence equal to one. Apply the preceding calculation to this
outgoing curve. At the starting point its local Euler variable
$K$ has a zero, since its rate is two and the curve is positive.
In particular $g$ has positive order there, since $a$ is
positive. In the case $m=-2$ this forces $C_0=0$, so
$g=cK$ and all coordinates are constant, impossible.
In the integrated $m=-1$ case, $Y=0,\ a=B/8,\ v=B/4-2$
rule out $D_8(y)$. At $D_4$ the rate of $B-4$ is $-2$,
so it must vanish identically on the positive curve, again
impossible. This argument does not use the scale proof.

Thus every remaining nonconstant constant-angle curve with
$B\ne0$ has $g$ nonzero constant and $Y=K/g$ in the last
case above. In particular, if $H_0=K$ and $g=o(K)$ at a
place above $K=0$, no curve is possible. This is the only
constant-angle consequence used *inside* the scale proof.
That proof then excludes the remaining $B=2Y$ curve itself.
