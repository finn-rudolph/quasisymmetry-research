# The critical surface $G=c-k^2/4$

This completes [Theorem M](norm_algebraicity.md). Suppose $e=0$,
so $G=c-K/4$ for a constant $c$, with $K=k^2$. On a real moving
arc with $G>0$ we have $c>0$. Continue to assume $p$ transcendental
over $\mathbb C(k)$. We will contradict this using just
$Q,C,M$ and the Riccati equation. This section uses a different
expansion, in $1/k$ **first**, with generic angular coordinate.

Put $f=-1+2b_{20}-4b_{02}-\mathrm{pp}$, $U=I^2-c$,
$h=1/K$ and define
$$
 A(x)=(d-3)x^2+6n B x+n^2(f+3/2).
$$
In this proof $A$ denotes this polynomial. The exact equation is
$$
\begin{aligned}
 0=3Q={}&K A(x)+4x(Up+3BT)+n\{(3-4d)T+(1-4ch)W\}\\
 &+2n^2(c-I^2)+6nI-2\mathrm{pp}\\
 &+h\{4n(I^2-3c)T-12n B p+n^2(d-4)-8ncI\}
       +8h^2 n^2 c .
\end{aligned} \tag{M5}
$$
Use $Dp=-K L p/(4G)-WT,\ DT=-K L T/(4G)+Wp$ and $L=p-x$.

## The angular coordinate

At $k=\infty$ put
$$
 F=(1-4c/K)^{1/2}\to1,\qquad p=kF P,\quad T=kF V,\qquad
 P^2+V^2=-1/4.
$$
Let $\partial P=-V,\ \partial V=P$ be the angular derivation.
Then $D$ acting on the base field $\mathbb C(k,F,P,V)$ is
$$
 D=L k\partial_k+W\partial .
$$
The coefficient field for Puiseux series in $k^{-1}$ is the
algebraic closure of the conic function field. Since $p$ is
transcendental over $k$, this gives a genuine place of the base
field. If $x$ is algebraic over that field take any extension to
include $x$. Differentiating the Puiseux series is justified by
the unique extension of the two partial derivations in characteristic
zero. If $x$ is independent, first take it as an extra generic
finite coefficient and include $(Dx)\partial_x$ in the derivation.
In this case the estimates for bounded $x$ below still apply.
We will rule it out before any coefficient comparison requiring
$x$ algebraic.

The conic has coordinate $P+JV$ with $J^2=-1$, on which
$\partial$ acts by multiplication by $J$. For every algebraic
element $v$ over the conic, $\partial v$ cannot be a nonzero
constant. Indeed one can take normalized trace to the rational
field and use the zero constant Laurent coefficient of a logarithmic
Euler derivative. The constants of the algebraic extension are
still the ground constants, by separability. This also works with
an extra independent coefficient $x$.

## Large angular velocity

Write $b=0$ if $x$ is bounded, otherwise $x\sim X k^b$, $b>0$.
Put $s=\max(1,b)$. Suppose $W\sim H k^a$ with $a>s$.
By $Dx=x^2+n^2(1-h^2)+2nhT$, if $b>0$ then $\partial X=0$
and $X$ is constant. Write $W_i=D^i W$.
The exact monomial weights of $C$ give, after division by $K/4$,
$$
 0=(1-4ch)W_2+[-3T+O(k^{-1})]W^2
       +O(k^s W_1)+O(k^{2s} W)+O(k^{1+2s}).
 \tag{M6}
$$
Here and below bounds on Puiseux expansions refer to exponents.

In fact
$$
 W_1=O(k^{a+s}),\qquad \partial H=0. \tag{M7}
$$
To see this, $W_1=O(k^{2a})$ by the field formula.
If $W_1\sim H_1 k^{a_1}$ with $a_1>a+s$, then
$[k^{a_1+a}]W_2=H\partial H_1=0$ by (M6).
On the other hand only $W\partial W$ can contribute to
$W_1$ above order $a+s$. The other terms are bounded by
that order, including the extra finite-coordinate derivative
in the independent case. Thus $H_1$ is the angular derivative
of a coefficient of $W^2/2$, impossible for a nonzero
constant. This proves the bound, and
$[k^{2a}]W_1=H\partial H$ gives the second assertion.

Two ranges are immediately impossible. They are $b=0,\ a>1$
and $b>0,\ a=2+2b$. In both cases $2a+1>a+2s$.
By (M6) we obtain $W_2\sim3T W^2$, while the top terms
of $M$ at order $3a+1$ are
$$
 2T W^3-WW_2.
$$
The two equations are incompatible. For the second range
the degree estimate for $M$ includes $K x^3$ terms in the
profiles. The [checker](crit_cert.py) bounds all the coefficients
of $x^t W^i W_1^j W_2^l$ separately. For this range it checks
the endpoints $b=0,1$ and the slopes for $b\ge1$.

## Bounded tilt

We now have $W=O(k)$ and write $H=\lim W/k$,
$H_1=\lim W_1/k^2$, $H_2=\lim W_2/k^3$.
The derivation $\delta=D/k$ acts on residues by
$\delta_0=H\partial$. Thus
$$
 \delta_0H=H_1-PH,\qquad \delta_0H_1=H_2-2PH_1.
$$
The two equations from $16C/k^5,-4M/k^4$ are
$$
\begin{aligned}
 0={}&48V P^2-12V H^2+60P^2H+20P H_1+3H+4H_2,\\
 0={}&-108V P^2H-40V P H_1-8V H^3-3V H+120P^4
       +20P^2H^2+30P^2+20P H H_1-H^2+4H H_2+4H_1^2 .
\end{aligned} \tag{M8}
$$
Solve the first for $H_2$. Use the second and its first four
$\delta_0$ derivatives, then put $H_1=P u$ and reduce
$P^2=-1/4-V^2$. Remove units $P$ from odd-indexed equations.
Over $\mathbb Q(V)$ the lex basis in $u,H$ is
$$
 u+3H+3V,\qquad (H+V)(H+3V).
$$
In particular $H=\lambda V$ with $\lambda=-1$ or $-3$.

If $x$ is independent then $A(x)=0$ identically by (M5).
If $x$ is algebraic then $x_0=\lim x$ is constant since
$\delta_0 x_0=0$, and $A(x_0)=0$.
When $A$ is identically zero we have $d=3,B=0$ and
$H=9V-4Ux_0P/n$, impossible also for an independent $x_0$.
Hence $x$ is algebraic and $x_0$ is a root of multiplicity
$m=1$ or $2$.

### No intervening fractional exponents

Suppose the first term of $x-x_0$ is $\xi k^{-r}$.
Then $mr\ge1$ by (M5). For $0<r<1$, Riccati gives
$\delta_0\xi=rP\xi$. If $m=2,r=1/2$, equation (M5) at
order one in $k$ puts $\xi^2$ in the constant span of $P,V$.
No nonzero element $v$ of this span satisfies
$\lambda V\partial v=Pv$ for $\lambda=-1,-3$.
Indeed substitution of $v=aP+bV$ first gives $a=0$ and then $b=0$.

If $m=2,\ 1/2<r<1$, then $W/k$ has a first correction
$Z k^{-\rho}$ with $\rho=2r-1\in(0,1)$ and $Z$ a nonzero constant
multiple of $\xi^2$ by (M5). Hence $\delta_0 Z=(1+\rho)PZ$.
The same conclusion holds if $m=1,\ 1<r<2$ and $x_0^2+n^2=0$,
with $\rho=r-1$ and $Z$ a nonzero multiple of $\xi$.
These corrections are impossible. Indeed the corresponding
coefficients of $W_1/k^2,W_2/k^3$ obtained by differentiation are
$$
 (2+\lambda)P Z,\qquad
 [(2+\lambda)(3P^2-\lambda V^2)+
        \lambda(1+\lambda)(P^2-V^2)]Z .
$$
The exact expression for $16C/k^5$ differs from the first left
side of (M8) evaluated on the normalized variables by $O(k^{-1})$.
Substitute these first corrections into it. After dividing by $Z$,
the resulting polynomial at $V=0$ evaluates to $-20$ or $-10$.
This test evaluates the polynomial factor alone. It assumes no
regularity of $Z$ at $V=0$.

### Two Riccati residues

We have now shown $x=x_0+O(k^{-1})$. If $\xi_1=[k^{-1}]x$,
then
$$
 \lambda V\partial\xi_1-P\xi_1=x_0^2+n^2.
 \tag{M9}
$$
For $\lambda=-1$ the left side is $-\partial(V\xi_1)$, forcing
$x_0^2+n^2=0$. For $\lambda=-3$, take normalized trace onto
the conic. At $V=0$ a pole of the traced solution would require
exponent $-1/3$, impossible for a rational function. No pole can
occur at another affine point since the derivative term dominates.
At either point at infinity $V$ has a simple pole, and a term growing
as $V^l$ for $l\ge0$ gives coefficient $(-3l-1)P$ times this term,
so the trace tends to zero there. The trace is thus identically zero,
again forcing $x_0^2+n^2=0$.

The coefficients of $A$ are real and $x_0=\pm Jn$ is nonreal, so
$m=1$. Equation (M5) at order $k$ now puts $\xi_1$ in the span
of $P,V$ and (M9) gives $\xi_1=0$. By the intervening-exponent
argument above $x=x_0+O(k^{-2})$. With $\xi_2=[k^{-2}]x$,
Riccati requires
$$
 \lambda V\partial\xi_2-2P\xi_2=2nV .
$$
For $\lambda=-1$ multiply by $V$. The left side is
$-\partial(V^2\xi_2)$, while $2nV^2$ has nonzero constant
Laurent coefficient $-n/4$ in the coordinate $P+JV$.
This contradicts the trace argument. For $\lambda=-3$ the pole
test for the rational trace at $V=0$ requires exponent $-2/3$
and at infinity allows at most a finite limit. Thus the trace
is constant, incompatible with the right side. This finishes the
bounded case, including the independent-coordinate possibility.

## Unbounded tilt

Now $x\sim X k^b$ with $b>0$. If $d\ne3$ then (M5) gives
$a=2+2b$, already excluded. Put $d=3$. First suppose
$(U,B)\ne(0,0)$.

If $B\ne0$ then $a=2+b$. If $B=0,\ U\ne0$ the possible
leading terms of $W$ are
$$
 -n(f+3/2)K-4Uxp/n.
$$
Except for cancellation at $b=1$ we have $a>s$ and all
terms of (M5) are individually $O(k^a)$. The same is true when
$B\ne0$. Differentiate the expression for $W$ from (M5), viewing
$x,k,P,V$ as its arguments. Differentiation of $k$ and $x$
contributes $O(k^{a+s})$ by $Dk=k L$ and Riccati. Angular
differentiation gives the strictly larger leading term of order
$k^{a+1+b}$,
$$
 -4Wx k(-UV+3BP)/n.
$$
It is nonzero since $P,V$ are generic. This contradicts (M7).

For cancellation we need $b=1$, $X=D_*/P$ for a nonzero constant
$D_*$. Since $X$ is nonconstant we have $W=O(k)$ by the large
velocity calculation. With $H=\lim W/k$ the residue equation
is $\delta_0 X=X(2X-P)$ by Riccati applied to $x/k$, giving
$H=(2D_*-P^2)/V$. For general $X=\lim x/k$ the leading
equation of $16C/k^5$ at $d=3$ is the first row of (M8) plus
$$
 -30V P X-26P H X-2H X^2-6H_1X,
 \qquad H_1=\delta_0 H+(P-X)H,\quad
 H_2=\delta_0 H_1+2(P-X)H_1 .
 \tag{M10}
$$
After substitution the numerator has a nonzero constant
coefficient on $P^{10}$, independently of $D_*$, impossible.

It remains to handle $d=3,\ U=B=0$. In (M5) $W$ is then
independent of $x$. Substitute it and its two derivatives in $C$,
a polynomial of degree at most two in $x$. If $2f+3\ne0$ its
coefficients for $1,x,x^2$ have leading terms
$$
 -\tfrac78 V n^2(2f+3)^2 k^7,\qquad
 \tfrac{79}8 nP(2f+3)k^5,\qquad
 -\tfrac9{16} n(2f+3)k^4 .
$$
The only balance is $b=3/2$ with $X^2$ a nonzero multiple of $V$.
But $a=2>s$, so $X$ must be constant. For $2f+3=0$ the
corresponding three orders are $5,4,3$ with nonzero coefficients.
Hence $b=1$, $H=9V$ and (M10) requires
$$
 880P^2-172P X+3X^2+90=0.
$$
Take its derivative with $\delta_0P=-9V^2$ and
$\delta_0 X=X(2X-P)$. The resultant in $X$ is nonzero as a
function of generic $P$, again impossible. This proves Theorem M.

## Reproduction

Run `SW_MEM_GB=2 swarm/sw run X151 swarm/X151/crit_cert.py`.
[Checker](crit_cert.py) · [transcript](crit_cert.txt) ·
[angular substitution](crit_ring.py).
The checker obtains all three rows from the original exporter,
checks the exact identity (M5), the weight bounds, (M8), the basis,
the fractional coefficients, (M10) and the final specialization.
In the transcript lower-case $p,T$ label the residues $P,V$.
