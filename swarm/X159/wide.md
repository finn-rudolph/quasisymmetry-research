# Section at infinite tilt

Use [the signed chart](chart.md), replacing unscaled $X$ by $q_X=1/X$
and keeping $x=X/p$ as well as $h=1/\xi$. Thus
$$
 r=q_X x,\qquad
 \delta q_X=-x q_X-q_X^2(n^2r(1-\ell^2)-2jn\ell t).
$$
The coefficient of $U_-$ relative to $U_+$ is
$(D_-/D_+)h^4(1-In q_X)/(1+In q_X)$.
Also $(1+\epsilon In q_X)V_\epsilon=jn\ell q_X U_\epsilon$.
This eliminates $U_-,V_\pm$ regularly near $q_X=0,h=0$.
Keep $W=\Pi x^3 rY/(n\ell)$ as in [X153 S](../X153/boundary.md).
Here $q_X$ is unrelated to the denominator in the brief.

On $\ell=q_X=h=0$ the field on $x,t,a,b,s,Y,W$ and the two original
residual polynomials are those of X153 S. Write $U=U_+$.
The additions are
$$
 \delta U=(2-x-2a-3\lambda)U,\qquad
 \mathcal R\ \text{gains}\ 2U,\qquad
 \mathcal N\ \text{gains}\ 4(\lambda-2)U/15 .                    \tag{1}
$$
These are the projected equations of [X152 W](../X152/quadratic.md).
We use $\mathcal R=\mathcal H=0$, with
$\mathcal H=(\delta+2a+5\lambda)\mathcal N$ by [our chart](chart.md).
As there, $\mathcal N$ omits the direct cubic.

**Stronger vanishing.** In the open part where $x\ne0$ or $Y\ne0$,
also $\mathcal N=0$, including both cubic harmonics. Indeed on the
original open variety near $h=0$,
$|\mathcal N|^2\le C |r^{10}\ell^2Y^2 d_+^3|$ for a constant $C$.
Up to fixed factors and units the bound is
$$
 |U^3 r\ell^2 q_X^3/Y|.
$$
This tends to zero for $Y$ a unit. For $x$ a unit, replace $q_X$
by $r/x$. The factor $r^4/Y=\ell^2Y(1-t^2)^2$ gives the result
even at $Y=0$. All uses of this estimate are near $1+t\ne0$.


## Excluded points

**Lemma W' (CLAIM, exact internal checks).** In dimension two the
section $\ell=q_X=h=0$ of the image closure contains none of the
following points, in coordinates $(x,t,a,b,s,Y,W,U)$.

|name|coordinates|
|---|---|
|$P$|$(0,1,0,2,-4,0,0,0)$|
|$D_*$|$(0,i,0,0,0,0,0,0)$|
|$B_\gamma,\ \gamma=1,2,3$|$(0,1,1,\gamma,\gamma(1-\gamma),-4,0,0)$|
|$J_*$|$(-2,1,1,3,-6,0,0,0)$|

Replacing $i$ by $-i$ at $D_*$ gives the same exclusion by the
symmetry $(t,b,s)\mapsto(-t,-b,-s)$ or conjugation. All profiles
remain arbitrary. We also exclude the fast point $F$ by
[Lemma F](fast.md), since $q_X=0$ would require infinite $X$ there.

### Positive branches

At each point there must be a nonconstant formal branch on the
section with positive leading eigenvalue. Here are details of the
compactification issue. The function $\ell$ is nonzero on the
open domain, with negative logarithmic derivative at these points.
A function with positive logarithmic derivative there is $Y$ at
$P,D_*$, $t-1$ at $B_\gamma$, and $r$ at $J_*$. All are nonzero
on the original open domain. Use the generalized eigenspace quotient
of [Lemma S](section.md#why-a-positive-formal-curve-must-exist).
On it $\ell=r=0$ after reduction. Also $h=0$ by its zero derivative,
and $q_X=0$ since its logarithmic derivative is $-x$ there. At
$J_*$ use instead $q_X=r/x=0$. At all the other points $x=0$
at the center so the zero eigenvalue argument applies. The proper
section of this surface has dimension one. Thus one can just use
a reduced irreducible branch, invariant by characteristic zero.
The derivation on its uniformizer has positive leading eigenvalue
up to division by the multiplicity, by the tangent vector comparison
in [X153 S](../X153/boundary.md). We can linearize the parameter
formally since that eigenvalue is nonzero.

We give the coefficient tests explicitly. Use (1) with
$\mathcal R$ and either $\mathcal N$ or $\mathcal H$. The latter
is needed at $D_*$, and at $P$ if $x=Y=0$ identically. For
$B_\gamma,J_*$ the stronger vanishing holds in a neighbourhood.
At $P$ it holds on any branch on which $x$ or $Y$ is generically
nonzero. Each series uses $\delta z=\mu z$ for the rate in the
table. The linear matrix at order $i$ is the field linearization
minus $\mu i$ times the identity, augmented by both residual
rows. The slots stand for coordinates freely specifying the linear
kernel at that order. The admissible positive eigenvalues are
exactly the indicated slot orders times $\mu$. We check them by
restricting the field matrix $M$ to the joint kernel of $L M^j$,
$0\le j<8$, where $L$ consists of the linear residuals. Thus a
first nonintegral power is impossible, since it would have to solve
the homogeneous system at that order.

|point|$\mu$|slots|
|---|---|---|
|$D_*$|2|$Y_1$|
|$B_1$|2|$t_1$|
|$B_2$|1|$x_1$|
|$B_3$|2|$x_1,Y_1,t_3$|
|$J_*$|2|$Y_2,t_3$ subject to the profile test below|
|$P$|2|$x_1,Y_1,s_1,t_2,a_2$|

For $P$ integrality already follows from the ambient spectrum
$2,4,8,12$. For the alternatives using $\mathcal H$, the same
slots at $P$ suffice by the pivots of the quartic alone and the
ambient field as in X152 W. The linear and recurrence code uses
[wide.py](wide.py), [transcript](wide.txt). It reads X153's
polynomial field, with $v,y,K,u$ standing for $t,Y,W,U$. At each
order it solves an invertible subsystem including the free slots
and keeps every unused equation. The product recurrence uses only
already known orders for the nonlinear terms. In particular one
does not infer existence from consistency to finite depth.

### The four points at $x=0$ other than $P$

At $D_*$ and $B_1$ uniqueness gives the same graph or line as
[the last part of Lemma S](section.md). Indeed these solutions with
$x=W=U=0$ still solve the two equations. At $D_*$ the nonzero
direction is
$(0,i/4,-1/4,-i/4,-i/2,1,0,0)$, and at $B_1$ it is
$(0,1,0,1,0,0,0,0)$. The resulting curves reach $F$, which is
impossible. The same applies to the line at $B_3$ below. We use
here that the algebraic curve containing the formal solution is
in the closed section. The argument taking $Y$ to $-4$ on the
angular graph only involves the displayed section coordinates
and keeps $\ell=h=q_X=0$.

For the other two points [wideB.py](wideB.py) computes the unused
equations over $\mathbb Q$ ([transcript](wideB.txt)).
At $B_2$, $X_1=x_1$ must be nonzero. Orders three and four require
$$
 68224d_{\rm prof}+93609=0,\qquad
 12673024d_{\rm prof}^2+20055872d_{\rm prof}+3806883=0
$$
with $d_{\rm prof}=2-4b_{20}+2b_{02}-\mathrm{pp}$, impossible.
At $B_3$, give $x_1,Y_1,t_3$ weights $1,1,3$. For $x_1=1$ the
ideal through six in the other two slots and both boundary profile
variables is the unit ideal. At $x_1=0,Y_1=1$ this already holds
through five. Thus only $t_3$ can remain, giving the line with
$b=3t$ and $s=-6t$.

### The point $J_*$

[other.py](other.py), [transcript](other.txt) gives the following
checks. With $Y$ component zero, on the kernel of the linear quartic
and its iterates the eigenvalues are $-2,6$. A nonzero $Y$ starts
at eigenvalue 4 by its multiplicative equation. It must therefore
be leading, and on the corresponding eigenvector the linear
quartic is $4(4d_{\rm prof}+9)Y$. If $Y=0$ along the branch,
$d_{\rm prof}$ disappears from both residuals and the field.
Thus we may set $d_{\rm prof}=-9/4$ in all cases. The slots are now
exactly those in the table. The unused equations through six include
$$
             -Y_2^2/3,\qquad (2045 Y_2^3-8448 t_3^2)/6570.
$$
No nonconstant series remains. This uses the positive branch through
the equilibrium itself, dispensing with any normal calculation
along the moving isotropic curve.

### The point $P$

If $x$ or $Y$ varies on the branch, the stronger vanishing allows
the exact slot identities of [X152 W](../X152/quadratic.md) without
modification. In particular the oscillator $U$ is zero on the entire
branch. The relation needed in that argument is unchanged,
$n^2\ell W^2=\Pi^2 x^6 Y^3(1-t^2)$, with $W=0$ if $\Pi=0$.
The calculation there uses only the projected equations and this
relation, so it is immaterial that we discarded the separate
oscillator coordinates.

If $x=Y=0$ on the branch use [origin.py](origin.py),
[transcript](origin.txt). With $B=s_1,T=t_2,A=a_2$, the quartic
pivots on $U_4$ and $W_6$ and gives
$U_4=120TA-120A^2-4AB^2$. Imposing $\mathcal R,\mathcal H$
through order eleven gives the rational bases

|specialization|basis up to nonzero scalars|
|---|---|
|$B=1$|$A,16T-1$|
|$B=0,T=1$|$A-1$|
|$B=T=0$|$A^3$|

Thus $U_4=0$ again. Its homogeneous differential equation forces
$U=0$. With $U=0$ use [X152 V](../X152/cubic.md#3-the-remaining-surface-and-its-section)
or [X153 S](../X153/boundary.md#surviving-slots) where the stronger
vanishing holds. The surviving branches are as follows.

* A branch on the angular graph either reaches $F$ with varying
  $Y,t$, or fills the conic at $Y=0$ reaching $D_*$. The three
  branches at $t=1,x=0$ reach $B_\gamma$.
* The branch at $x_1\ne0$ has $Y=W=0$, $t=1$, $a=-x/(4+x)$,
  $b=2+a$, $s=\delta a-2b$, $\delta x=x(x+2)$.
  Its algebraic closure thus reaches $J_*$ at $x=-2$.
* The extra branch is given by $v_*=t-1$,
  $x=Y=0$, $a=2v_* /(v_*+2)$, $b=4/(v_*+2)$,
  $s=-8(3v_*+2)/(v_*+2)^2$, $W=-832v_*^3/[3(v_*+2)]$.
  It needs a modified normal test because $U$ is available.

At $t=2$ on that last curve, the first seven rows
$\mathcal R,\ldots,\delta^6\mathcal R$ have normal determinant in
$x,a,b,s,Y,W,U$ equal to
$14218277852847315877888000/243$ by [other.py](other.py).
The normal derivatives use the section field. In the check one can
truncate to first order in $(x,Y,U)$ since this ideal is invariant.
To transfer to the full chart, $W$ is a unit and
$$
 r=\Pi x^3Y^2(1-t^2)/(nW),\qquad
 q_X=\Pi x^2Y^2(1-t^2)/(nW),\qquad
 \ell=\Pi x^3 rY/(nW)
$$
by continuation from the dense open set. All three have zero
normal linear parts. Keep $h$ as an independent parameter near zero.
At $h=0$ the determinant is unchanged, since restriction to
$\ell=r=q_X=h=0$ commutes with differentiation. For every small $h$,
the displayed curve with $U=0$ still solves these rows, since then
both signs of every quadratic coordinate vanish and $\delta h=0$.
The implicit function theorem now gives only that curve times the
$h$ parameter locally, impossible since $r$ vanishes there.
This excludes the last branch and completes the lemma.

Reproduce sequentially from the root.

~~~sh
export PYTHONDONTWRITEBYTECODE=1 SW_THREADS=1 SW_MEM_GB=2
for s in wide wideB other origin
do
  swarm/sw run X159 -u swarm/X159/$s.py || exit 3
done
~~~

