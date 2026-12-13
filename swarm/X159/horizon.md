# A finite transported sine in the tilt chart

**Lemma H (CLAIM, internal exact checks).** Suppose we have reached
the pole in [Lemma O](ordinary.md) with $G\to\infty$.
Use [X153 H](../X153/horizon.md), now always with $X$ as scale.
Write
$$
 u=p/X,\quad v=T/X,\quad a=\alpha/X,\quad b=\beta/X,\quad
 s=D\beta/X^2,\quad c=1/X,\quad m=1/k^2,\quad y=k^2/G,
 \quad w=\Pi c y/(n m).
$$
The profile $d_{\rm prof}$ and $\Pi$ are as there, written as
$d$ and Pi in the code. Denote the transported sine and cosine
by $d_2,c_2$. Keep
$$
 z=d_2 y c^2/n,\qquad z_c=c_2 y c^2/(j n),\qquad h=\xi^{-1}
$$
with $j^2=-1$. In the code $z_c,w$ are x,K. The difference of
$z_c$ and $(I/j)z$ is a constant times $h^2 y c^2$. Use
$\delta=D/X,\ \lambda=DX/X^2$ as in X153 H.
By [Lemma M](moments.md),
$u,v,a,b,s,c,y,w,h$ tend to zero over generic $k$.

In this lemma assume $z$ tends to zero as well. The invariant image
closure then contains either the pure $z$ line or one of the following
curves in $m=c=h=0$, in both cases with $u=v=w=0$:
$$
  a=d_{\rm prof} y/12,\quad b=j a,\quad s=-j a(1+2a),\quad
  z=C y^2/(1+a),\qquad \delta y=-2(1+a)y .                 \tag{H2}
$$
Here $C$ is a constant and both choices of the sign of $j$ are
allowed. On the pure line $a=b=s=y=0$.

## Regular rows

Use $R=k^2 Q_3/(G X^4)$ and $N$ for the reduced fifth-order row
divided by $G X^5$ with the direct cubic omitted. In addition to
the field of X153 H, the $s$ equation gains $-n c m z/2$, and
$$
 \delta z=(2u-2-2a-2\lambda)z+2jn c z_c,\qquad
 \delta z_c=(2u-2-2a-2\lambda)z_c+2jn c z .
$$
The quartic gains
$$
 2u z+2jn c (u-1)z_c+n c m[-8v-2b+(7nm-2I_2)c]z
       +2n^2c^2 z .
$$
[hfull.py](hfull.py) implements these formulas with the corrections
to $N$ from [X152's rows](../X152/transfer.txt), using the changed
$s$ equation also in all subsequent jets. The signed lift in
[hfront.py](hfront.py) uses the collection by signed factors and
derivative multipliers in [X153 S](../X153/boundary.md). It takes
one opposite pair out as $G$ wherever present, then replaces
$c^2/m$ by $y(u^2+v^2)$ as needed. The nonnegative remainder of
the exponent of $c$ is checked on every term. In particular the
rows are regular in the indicated chart. On $c=m=0$ the only
changes to $R,N$ are
$$
                2u z,\qquad 4((a-2u)u-bv)z/15 ,
$$
respectively, and $\delta z=(2u-4-2a)z$. The fifth row itself
vanishes on this section near $h=0$. In fact
$$
 |N|\le C_1 |m^2(u^2+v^2)|\,|y|^{1/2}|z|^{3/2}              \tag{1}
$$
on the open domain with $h$ small. This follows by bounding the
direct cubic Laurent polynomial by a constant times $|d_2|^{3/2}$
and using $c^2=m y(u^2+v^2)$. The same estimate holds separately
for each fixed number of $\delta$ derivatives by the multiplicative
laws. In particular both cubic harmonics can be present.

## Classification

By the assumption on $z$ the whole $m$ axis lies in the closure,
including the origin. Here $c$ has logarithmic derivative $-1$.
Use [the negative quotient](section.md#why-a-positive-formal-curve-must-exist)
with signs reversed to obtain an invariant curve through the origin.
Indeed $m=0$ on it by the positive exponent, so also $c=h=0$
by the norm relation and the clock equation. It is a proper section
of a surface. The boundary field in $u,v,a,b,s,y,w,z$ has the
eigenvalues of X153 H and the additional $-4$. All are strictly
negative with twice their values integral. The uniformizer argument
of X153 H gives series in powers of $t^{1/2}$ with $\delta t=-t$.

Shift $a$ by $d_{\rm prof} y/12$. Use the following free coefficients,
with subscripts denoting powers of $t$:
$$
 u_1=L,\quad v_1=V,\quad y_2=Y,\quad b_2=B,\quad
 b_{7/2}=J,\quad z_4=U .
$$
In the scripts $L$ is called X and the profile combination of
X153 H is H (called h in the recurrence). At every half-order the
field linear system and both residuals together with these slots
give full column rank. The slot for $w_5$ is already solved by
$R_5$. For higher orders this uniqueness continues by the spectrum.
The unused equations start with
$$
 [t^{9/2}]R=123JV/8,\qquad
 [t^{11/2}]R=J(5973LV+800B)/40
$$
among others. Thus $J\ne0$ forces $V=B=0$.
[hfseries.py](hfseries.py) uses [the same recurrence](wide.py)
as the signed section. [hcurves.py](hcurves.py) checks the surviving
curves in the field and both residuals ([transcript](hcurves.txt)).
[hfbase.py](hfbase.py) computes the following
rational bases through power nine, allowing nonzero slots to be
normalized by weighted scaling.

* $Y=0,L=1$ gives $U=J=6V+B=B^2+36=0$. These are precisely
  the two H1 curves of X153 H with $z=0$, by uniqueness. They
  reach the excluded point $J_*$ of [W'](wide.md) in the $p$
  chart at $u=-1/2$. The change of scale is regular at that point,
  $1/X=c=0$ there, and the two oscillator slots are zero.
* $Y=L=0,V=1$ gives the unit ideal. For $L=V=0$, $Y=0$ gives
  $J=B=0$ and $Y=1$ gives $J=144B^2+d_{\rm prof}^2=0$.
  These slots give exactly the pure line and (H2), by the formula
  above, direct substitution and uniqueness.
* When $Y\ne0$ and $L^2+V^2=0$ with $L=1$ we already have
  $J=0$. The basis with $Y$ inverted is the unit ideal.

For the mixed case $Y(L^2+V^2)\ne0$, the product
$w y (u^2+v^2)=0$ on the section from X153 H requires $w_5=0$.
In [hfmixed.py](hfmixed.py) the coefficient of the profile H in
$R_6$ is $(L^2+V^2)Y^2$. Eliminate H by polynomial subtraction
on the rows through power ten, checking divisibility. Replace
$d_{\rm prof}Y$ by a variable. Rational bases exclude
$L=0,V=1$ and $L=1,V=B=0,J\ne0$ with $Y$ inverted. For
$L=1,J=0$ the $w_5$ equation solves for $U$ with coefficient
$8/3$. In the remaining four variables the identity
$(1+V^2)^2=0$ follows by exact ideal membership.
[hfcert.py](hfcert.py) uses weights $2,1,2,2$ on
$d_{\rm prof}Y,V,Y,B$, reducing by the monic-up-to-scale
quadratic in the first variable. Use monomial multiples through
weight 15 and even parity in $V,B$. Two primes separately choose
a square pivot subsystem of order 178. The solution over the
rationals is verified by multiplying the original polynomials
and checking the remaining multiple of the initial quadratic.
This excludes the mixed case. See [bases](hfbase.txt) and
[certificate](hfcert.txt).
