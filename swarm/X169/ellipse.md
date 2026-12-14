# The conic case of the congruent planar trace

**CLAIM for review.** In the setting of [pivot §1](pivot.md) any
congruent transverse angular trace with an elliptic orbit profile
forces a rotation symmetry of the analytic field preserving the
torus. This handles degree two in [degree.md](degree.md). Circles
are already impossible by [circular.md](circular.md). Here we
assume no particular location of the pivot in the ellipse.

Suppose symmetry fails. As in [algebraic §1](algebraic.md) take
an interval with $g\ne0,\ b\ne0$ and nonconstant projective
class of $h$. We work with the first variation of pivot.md.
Use an angular parameter $t$ on the ellipse, unrelated to flow
time. Put $X=\cos t,\ Y=\sin t$ and write
$$
 q=(a(X+u),c(Y+v_0)),\quad A=a^2,\quad B=c^2,\qquad
 a,c>0,\quad A\ne B,\quad u^2+v_0^2<1 .
$$
The last inequality holds since the pivot is interior. Write
$$
 K=\det(q,q_t)=ac L,\quad L=1+uX+v_0Y,\qquad
 F=q\cdot q_t=-A u Y+B v_0 X+(B-A)X Y,\quad S=|q_t|^2=A Y^2+B X^2 .
$$
In the notation of pivot.md we have
$$
    \theta_t=K/r^2,\qquad Z=K/F,\qquad
    1+Z^2=r^2 S/F^2,\qquad V=-Jq_t/K,\qquad p^2=K^2/S.
$$
The meromorphic variation $\Phi=(Z-G)/h$ has the form $N/F$
for a real trigonometric polynomial $N$ of degree at most two.
Indeed $K-G F$ has degree at most three and vanishes at both
zeros of $h$ by pivot (1). Those are the two distinct intersections
of a real line with the ellipse, hence simple and exhausting the
roots of this affine harmonic in the Laurent variable $e^{it}$
away from zero. Division gives the assertion.

Equations (1)–(2) of pivot.md become
$$
       K=h N+G F,\qquad
       N F_t-F N_t=(\lambda K-b\cdot Jq_t)S+d K^3 .                \tag{1}
$$
One can replace $N$ by $N+\ell F$, $G$ by $G-\ell h$, since
the first equation and $b=J(g\delta-w\beta)$ are unchanged.
Choose the unique gauge with no $XY$ term in $N$.

## 1. A small rank calculation

Write $W(N)=N F_t-F N_t$. The seven columns
$$
      W(1),\ W(X),\ W(Y),\ W(X^2),\ S,\ XS,\ YS
$$
in the basis $1,X,X^2,X^3,Y,XY,X^2Y$ have zero $XY$ row.
The minor removing that row and column $W(X^2)$ is
$$
       -AB(A-B)^3(Au^2-A+Bv_0^2-B)\ne0 .
$$
This follows by direct expansion using $Y^2=1-X^2$.
See [ellipse.py](ellipse.py), [log](ellipse.txt) for **exact**
polynomial verification. Reproduce by
`SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X169 swarm/X169/ellipse.py`.
The $XY$ coefficient of $L^3$ is $6u v_0$. Thus $d=0$ for
$u v_0\ne0$. In all cases the space of $N$ in (1) has dimension
at most two, and at most one if $d=0$, since the four coefficients
of $N$ and the three coefficients of the affine harmonic multiplying
$S$ have rank six in the homogeneous problem.

## 2. Both offsets nonzero

When $u v_0\ne0$, $F,K$ have no common Laurent roots. To see
this, at a common root the vector $q_t$ would be both orthogonal
and parallel to $q$. Neither vanishes even at complex parameters
by the ellipse formulas and the interior pivot. Hence $q_t$
is isotropic and $S=0$, requiring $X^2=A/(A-B)$ and
$Y^2=-B/(A-B)$. One is strictly negative and the other positive.
The imaginary part of $L$ is then nonzero, impossible.

Since the variation space after gauge is at most one-dimensional,
use $N=\alpha N_0$ for fixed nonzero $N_0$. Then
$K=\alpha h N_0+G F$ and $N_0$ has no common roots with $F$.
Subtract any two such equations. The difference of $\alpha h$
is divisible by $F$ as a Laurent polynomial. But $F$ has four
nonzero roots counted with multiplicity and that difference has
degree at most one as a trigonometric polynomial. Thus $\alpha h$
is fixed and nonzero, contrary to projective variation.

## 3. An offset along an axis

If both offsets vanish, the stationary radii on the two axes
are reflection points and have nonzero curvature. The second
equation of pivot (3) gives both components of $b$ zero, impossible.
Otherwise after a choice of axes write $v_0=0,\ u\ne0$. The same
reflection argument at $Y=0$ gives $b_2=0$. The terms of the
second equation in (1) are now even under $Y\mapsto-Y$, except
possibly for the contribution from $Y$ in $N$. As $W(Y)=(A-B)Y^3$,
$N=N(X)$ is a quadratic or lower. Write
$$
        F=-Y M,\quad M=A u+(A-B)X,\qquad
        h=h_e(X)+h_y Y,\qquad G=\ell h+\gamma Y .
$$
The last form follows from $b_2=0$ and $g\ne0$ by the formula
for $b$ in pivot §1.

First suppose $M$ and $L$ have distinct roots. The odd part
of the first equation of (1) gives $h_y N=\ell h_e M$.
If $h_y\ne0$ then $M$ divides $N$, so it would divide $K$,
impossible. Hence $h_y=0$ and $\ell=0$. The remaining identity
requires
$$
                  h_e N\equiv K\pmod{(1-X^2)M}.
$$
Since $K$ is invertible modulo this cubic, the varying affine
$h_e$ are all invertible there. But three distinct projective
$h_e$ give three independent reciprocals in this quotient.
Indeed each $h_e$ has nonzero slope since $\beta\ne0$.
Multiplying a dependence by their product gives a polynomial
of degree at most two divisible by the cubic, and evaluation
at the three distinct affine roots gives zero coefficients.
Thus the $N$ span at least three dimensions, contrary to §1.
This argument includes a multiple root of the cubic.

Finally suppose $M$ and $L$ are proportional. Their common
root $X=-1/u$ is outside the real interval $[-1,1]$, with
two distinct complex values of $Y$. At least one of these
points has $h\ne0$, since otherwise $h$ is proportional to $L$
and has no real zeros. Equation (1) then forces $N(X)=0$ there.
Thus $L$ divides both $N$ and $F$, and $L^2$ divides $W(N)$
by the product rule. But $A-B=A u^2$ and
$S=A(1-u X)L$ in this case. The right side of (1) can have
this double factor only if $b_1=0$, by evaluating after division
by $L$ at $X=-1/u$. This again contradicts $b\ne0$.

All cases of the required varying family have been ruled out.
The symmetry follows from the fixed pivot or proportional
theorem as in algebraic.md.

