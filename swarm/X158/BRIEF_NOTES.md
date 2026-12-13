# X158 · Launch recommendation

**Launch.** Denominator three isolates a single cubic harmonic while
preserving all three level-four rows. The pilot shows that the same
test naturally covers both harmonics at denominator one if the first
two degrees are particular. This extension is secondary. No change to
the main target.

**Closest work and gap.** [X151](../X151/applications.md) settles a
definite disk with nonzero leading speed when degrees one to three
are particular. [X153](../X153/theorem.md) uses the particular
$C_{43}$ to exclude transcendental germs. [X152 R](../X152/theorem.md)
claims exclusion on algebraic curvature data with arbitrary transport,
and [S](../X152/transcendental.md) and [T](../X152/vertical.md) restrict
the remaining dimensions. Those claims await review. A general
moving germ with first activation in degree three remains open.
A circle would settle the global angular question in this case by
[X154](../X154/circle.md) and [X155](../X155/continuation.md#5-consequence-for-question-1).

## First test · exact, internally checked

[Script](brief/transport.py) · [transcript](brief/transport.txt).
From the repository root run

~~~sh
PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 swarm/X158/brief/transport.py --compare
~~~

Use $(N,A,B)=(C_{43},C_{42},Q_4)$ for the **particular residuals**,
$p=D\log k-n\sigma$, and $(a_m,b_m)$ for the two possible cubic pairs.
X152's meridian recurrence and Q5's disk agree on free jets through
level five. The printed variables `a3,b3,c3,d3` correspond to
$a_1,b_1,a_3,b_3$. The changes satisfy
$$
 5(\Delta N,\Delta A,\Delta B)=
 (3a_3-a_1,\ b_1-9b_3,\ 2p(a_1+9a_3)+4n(b_1+9b_3)).
$$
Thus at denominator three the forced level-five equations are equivalent to
$$
 DN=nA,\qquad DA=-9nN,\qquad B=6pN-4nA.
$$
Indeed $a_3=-5N/3$, $b_3=5A/9$. At denominator one the equivalent test is
$$
 DN=nA,\quad (D^2+n^2)(D^2+9n^2)N=0,\quad
 nB+p(3nN+DA)-5n^2A-D^2A=0 .
$$
Recover $a_1=5(9N+DA/n)/8$, $a_3=5(N+DA/n)/24$ and
$b_m=-Da_m/(mn)$. The fourth-order equation gives their transport.
A genuinely active pair requires $N\not\equiv0$.
The [six scalar columns](../../knowledge/graph/f485e47f.md) remain
available before this substitution.

**Controls.** On [X151's real B arc](../X151/constant_T.md#exact-certificate)
the particular $C_{42}$ grows like a nonzero multiple of $p^8$ at a
finite real tangent pole. The cubic correction stays bounded. An
identity on a subarc continues to that pole. On either [moving P5
control](../X151/ellipses.md) hold a particular completion fixed as a
reference. Changes of upper constants in $C_{43}$ span only frequencies
$0,2|\omega|$ by [X85's matrix](../X85/level5_structure.md#the-matrix).
This kills mode three in both families and mode one at $n=\omega$.

At $n=2\omega$, write $K=k^2$, $\xi=K-A_*$, $\eta=-K\sigma$ with
$A_*$ the shape parameter. Then $D(\xi+i\eta)=in(\xi+i\eta)$,
$p=n\eta/(2K)$. Put $a_1+ib_1=(U+iV)(\xi+i\eta)$.
In X85's scalar differences $(a,b,c,d,e,r)$, comparison of
$1,\xi,\eta$ in both $C$ rows gives
$3b+5d=0$, $n(3b-5d)=U=-18nb$, $2nc/3=-V$, $n(24a-c)=-V$.
Thus $b=d=U=0$, $a=-5V/(48n)$. In five times the $Q_4$ difference
the $K^{-1}$ coefficient is $48n^2a+nV=-4nV$, using
$\eta^2=2A_*K-K^2-1$. So the remaining pair also vanishes. These
comparisons keep the lower constants fixed and test the response
even if the reference has nonzero shear.

**Test of the leading equations.** On a solution of the three lower
rows, X151's reduced $N$ equals this $N$. A nonzero $N$ is Laurent
in $e^{ins}$ with constant coefficients. At any pole of $N$ the
quotient $DN/N$ is bounded, since one extreme power dominates.
Thus a scaled derivative that would raise a pole order must have
zero coefficient at that higher order.

Using [X153's signed polynomials](../X153/Gscaled.txt), the script
compares the eight [endpoint cases of Proposition G](../X153/G_algebraic.md#the-base-at-infinity).
In that notation write $t=2$ for $g$ finite and $t=h$ for $g$ divergent.
The derivative of the scale $k^2p^5$ (or $Gp^5$ when $g$ diverges),
divided by the scale times $p$, gives $5x+t(1-x)$ for type I and
$5w+t$ for II. For III use $X$ in place of $p$, giving $5-t$.
Euler derivatives of finite limiting coefficients vanish at the endpoint.
Multiplying the old leading $N$ row by these factors gives the **same
rational Gröbner bases** with $Q,C,M$ in all eight tests. Dropping $N$
entirely changes type I at finite nonzero $g$. The extra III case with
$g\to0$ and $gx$ finite uses $k^2pX^4$ and factor $w+2$, still giving
the unit ideal. These are endpoint checks only.

**Likely failure point.** On [X153's remaining surface](../X153/boundary.md)
put $F=N/(Gp^5)$ and $\delta=D/p$. At $P_*$ the values are
$a=0$, $\lambda=-2$. The necessary boundary transport equation
$(\delta+2a+5\lambda)F=0$ permits a leading $z^5$ when $\delta z=2z$.
Indeed the right side of $\delta F+(2a+5\lambda)F=DN/(Gp^6)$
vanishes on the section where $F,1/G$ are regular and $1/p=0$.
At poles use $DN/N$ bounded, and elsewhere $DN$ is bounded by the
Laurent form with both extreme powers present by reality.
The unforced argument sets $F=0$ and uses order five in both mixed
sectors. Its certificates cannot be assumed to transfer. This leaves
a concrete test of a possible surface with transcendental norm away
from the algebraic cases in X152.
