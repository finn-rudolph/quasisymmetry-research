# Clock endpoints on a surface

**Extension of Proposition I, CLAIM.** Use its hypotheses, now
with transcendence degree two. A bounded tilt $X$ at a place over
generic $k$ and $\xi=\infty$, $D\log\xi=In$, is impossible if
its [shifted residue](../X152/transcendental.md) $s_0$ differs
from $-In$. Both choices of growing endpoint are permitted.

[X152 U](../X152/signed.md) in the bounded-tilt case with
$s_0\ne-In$ gives exactly the same alternatives used in
[I](early.md#from-u-to-four-fixed-point-types) with $s_0$ constant.
The section argument there works without generic $X$ except for
two details. First, $\ell=0$ already cuts a surface to dimension
at most one. No further cut is needed. At the divisor in
[the zero-angle argument](first_reciprocal.md#a-divisor-with-y-moving-and-a0)
use Puiseux series over $\overline{\mathbb C(Y)}$ with
$X=s_0+o(1)$, and use $\mathbb C$ as the field of constants for
$E$. All the comparisons are unchanged. Second, the contradiction
at the fast point requires a stronger statement. We give it here.

## At the fast point the clock cannot tend to either endpoint

Assume the [fast hypotheses](early.md#the-fast-restriction-extends-to-degree-one)
including the vanishing products. Retain the endpoint as a limit
along an approaching arc from the original dense open as in
[X159 F](../X159/fast.md). In the projection keep
$\ell C_\pm=\ell rY A_\pm\xi^{\pm1}$ and the analogous quadratic
products. The projection and grading give
$\Delta=-\delta/(1-x)$, $\Delta z=z$,
$z^2=-4\ell$ as before. Let $L$ be the nilpotent part on the
graded ring. The leading weight-three coefficient of
$\ell C_+$ divided by that of $\ell rY A_+$ gives the leading
clock $\xi_0$. It is nonzero by the product with the other sign
and is killed by $L$.

If $\xi_0$ were a scalar then $\ell C_+$ would be divisible by
$z^3$ in the completion. Indeed the first weight-three term
is a constant times $z^3$ and modulo $(z^3)$ a higher first
term is impossible by the equation
$\Delta(\ell C_+)=(3+O(\mathfrak m))\ell C_+$.
Thus $\xi$ would extend as a unit on this branch, impossible
along the chosen arc. Hence $\xi_0$ is transcendental. Since
the graded fraction field has transcendence degree at most two,
its degree-zero field has transcendence degree one. The derivation
$L$ vanishes on that field by separability over
$\mathbb C(\xi_0)$. There are no logarithmic terms.

Use $\mathsf X=zX,\ V=z(p-X),\ T_*=zT$ and put $A=[z]\mathsf X$.
The low tests of [I](early.md) now give
$$
 0=P=n^2+2A^2,\quad b_{11}=0,\quad
 d_0=12E+7,\qquad E=b_{02}-b_{20},\quad
 d_0=2-4b_{20}+2b_{02}-\mathrm{pp}.
$$
Here the last two profile identities follow by separating the
real and imaginary parts of $P$ in [X153 F](../X153/fast.md#jet-comparison).
The weight-two changes in $M$ from [first_fast.txt](first_fast.txt)
all contain derivatives of $T$, so $M_3$ too is unchanged.
It gives $c_{21}=c_{03}=0$ in our gauge and
$c_{30}=c_{12}-6E^2/5-13E/5-47/60$ by the same comparison.

## Simultaneous first and second pairs

Write $a,b,c,d$ here for the leading oscillator cosines and
sines in order of degree (not polar variables). Use $W=nI_2$,
$T_0=W+3b_{20}+4c_{12}$. Use subscripts on $Q,C,M,N$ for
the coefficients after multiplication by $z^4,z^5,z^5,z^7$.
Extend [X159's combination](../X159/fast.md#a-combination-detecting-any-moving-clock)
with the first pair present. At order three use $M,C,N$ to
solve successively for $c_{30},[z]T_*,[z^2]V$. The pivots are
$-30n^2,n^2/2,32A/3$. At the subsequent orders use the
Riccati, $Q,C$ equations with $[z^3]T_*,[z^4]T_*$ free. The
remaining conditions include
$$
\begin{aligned}
 C_4&=-nA\,R/10,\\
 N_5-\tfrac85(M_6+A M_5)
 &=\text{constant}+n^2 a\,P_1+nA b\,P_2-(n^2c+nA d)/50,\\
 R&=3648E^3+2744E^2-(120E+110)T_0-1902E-1315,\\
 P_1&=T_0/200-19E^2/125+89E/1000+161/2000,\\
 P_2&=2P_1+89/600-3E/50 .
\end{aligned}
$$
The constant here uses only scalar profiles, $n,A$. In
particular both free coefficients cancel. The
[calculation](first_clock.py) uses X152's forced disk and
[ordinary power-series engine](../X152/ordinary.py) with
$V\,da/dz=nb,\ V\,db/dz=-na$ and twice the frequency in the
second pair. The direct cubic term starts only at seven in $N$.
See [transcript](first_clock.txt). Reproduce from the repository root.

    PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X158 swarm/X158/first_clock.py

Since $\xi_0$ is transcendental, the two Laurent coefficients
at powers $1,-1$ must vanish separately. Both amplitudes in
the first pair are nonzero in the exponential basis by reality.
Therefore $P_1=P_2=0$. This forces $E=89/36$, but
$$
 R+200(120E+110)P_1=1536E^2+1988E+456
$$
has value $398483/27$ there. This contradicts $C_4=0$ and
proves the fast assertion, regardless of the later pairs.
