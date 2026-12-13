# Curvature poles with growing logarithmic derivative

**Lemma 1, CLAIM with exact internal checks.** Use the hypotheses of
[the brief](BRIEF.md), with the dimension-two conclusion and $k,\xi$
independent. At **every** place over $k=\infty$ with $\xi$ transcendental
in the residue field, $P=D\log k=p-x$ is bounded.

Write $K=k^2$, $E=b_{02}-b_{20}$, $B=b_{11}$, $d_0=2-4b_{20}+2b_{02}-\mathrm{pp}$
and $W=nI_2$. Here $a,b$ are the first cosine and sine, $c,d$ the second.
Take the gauges and exact forced reconstruction of
[X152 A §1](../X152/axis.md#1-necessary-rows-directly-from-the-embedding).
In particular $c_{03}=0$ and these four oscillators are Laurent polynomials
in $\xi$ with scalar coefficients. Both coefficients of $a$ are nonzero
and $b$ has opposite ratios to them on its two terms.

## Transfer of the ordinary pole tests

Suppose $P$ has a pole. Take Puiseux series in $r=1/k$ over
$L=\overline{\mathbb C(\xi)}$. We work in a single ramification $r^{1/e}$
containing the functions needed. Initially
$$
 D=-P r\partial_r+I n\xi\partial_\xi,\qquad I=i\operatorname{sgn}(w).
$$
There is a copy of $L$ in the completed field killed by $D$, inducing
the identity on residues. Indeed $-D/P$ is $r\partial_r$ plus a
coefficient derivation with strictly positive order. Lift $\xi$ to
a constant with this residue, solving in increasing strictly positive
exponents $j/e$, with pivots $j/e$. Lift algebraic elements by the
simple-root recursion, using separability also for their derivatives.
This change of coefficient field gives a series representation by
successive subtraction of lifted residues. Thus all jet tests are
ordinary one-variable tests with the *initial* clock value transcendental
over $\mathbb C$. The actual clock still satisfies its transport equation.
This argument uses no algebraicity in a local time.

The [direct growth calculation](slopes.md) repeats the needed part
of [X152 M](../X152/firstplaces.md) for the present coefficient
field, using the forced polynomials throughout. It only uses
Puiseux jets and bounded oscillators with their derivatives.
There is no comparison with a logarithmic pole. The possibilities,
with $y=\lim P/k$, are
$$
\begin{array}{c|c|c}
 y^2 & x & Y\\\hline
 -1/4 & O(1) & O(1)\\
 -1/9,\ 5/583 & \sim yk & O(1)\\
 -3711/57904 & \sim yk & \sim Syk,\quad S^2=29/(16y^2)-4 .
\end{array}
$$
At linear tilt $d_0=8+20\lim (p^2+Y^2)/K$ and
$4c_{21}=-(12E-d_0+2)B$ by the vanishing weight-five coefficient of $M$.
The coefficient $S$ in the last row is a nonzero scalar. We use the
actual initial value of $a$, so already the weight-four coefficient of
$M$ there, a scalar plus $9Sa/(2n)$ in the normalization below, is
impossible.

## Remaining jet checks

Use the six differential subtractions of [X152 M](../X152/firstplaces.md)
and the ordinary lift in [ordinary.py](../X152/ordinary.py). Thus
$z=1/(yk)$, $X=zx$, $V=zP$, $U=zY$, $D=-V\partial_z$. Use subscripts
for coefficients of $z$ after multiplication of $Q,C,M,N,A_{42},\mathcal B$
by $z$ to powers $4,5,4,7,8,10$ respectively, using 5 on $M$ in
the fast case. For the three cases with bounded $Y$ perturb $X,V,U$
at rate $z^s$. If $w_i=z^{1+i}D^i f$ for $f=p,Y$ the rule is
$w_{i+1}=V(i+1-z\partial_z)w_i$. The Riccati equation becomes
$$
 V(X-z\partial_z X)=X^2+n^2 z^2(1-y^4z^4)+2ny^2z^3 U .
$$
The determinants from this equation and the scaled $Q,C$ agree with
[X151 I](../X151/affine.md#first-corrections-at-infinity). With
oscillators included the [direct check](growing.py) gives these
factors, up to nonzero constants.

| $y^2$ | determinant factors |
|---|---|
| $-1/4$ | $(s-1)^3(s-2)(s-3)(s-4)$ |
| $-1/9$ | $(s-5)(s+2)(8s^2-59s+65)(8s^2-11s-40)$ |
| $5/583$ | $(s+2)(s+3)(40s^2-1243s+5529)(40s^2-683s-200)$ |

There are no noninteger rational roots. The oscillator ODEs in $z$
have no singular denominator since $V$ is a unit. Thus no oscillator
can supply the first fractional contribution. Such a contribution
in $X,V,U$ would have to solve the homogeneous linear system, which
proves integrality. No integrality argument is needed for the case
with $S\ne0$ above.

At linear tilt with bounded $Y$, solve $M_0$ for $c_{30}$ and use
$\mathcal B_1=0$, which gives $B=0$ with nonzero pivot at both values
of $y^2$. With $m=n^2 M_1$, $t=n^2\mathcal B_3$ both expressions
are multiples of $a$. Using $\partial$ for coefficient extraction,
$$
 t\,\partial_a\partial_{c_{12}}m-m\,\partial_a\partial_{c_{12}}t
  = a\begin{cases}
   2106/7 &y^2=-1/9,\\
   34255157266/170246125 & y^2=5/583 .
  \end{cases}
$$
This extends [X152's linear check](../X152/lres.py) to both slopes
without prescribing $c_{30}$ from a different place.

At $y^2=-1/4$ we recheck the comparisons through order two with
$A=X_1,d_0,B,c_{21}$ still free. The equation $N_1=-32V_1=0$
gives $V_1=0$. Then $X_2=-A^2-n^2$, $U_2=0$, and $Q_2=0$ in
this expansion gives
$$
 E=(d_0+4)A^2/(6n^2)+AB/n+d_0/6-1/4 .
$$
After that substitution $N_2=-32(2A^2+n^2)/5=0$. Reality gives
$B=0,d_0=12E+7$. At order three $M$ gives
$$
 c_{30}=c_{12}-6E^2/5-13E/5-47/60-7A c_{21}/(5n).
$$
By reality $c_{21}=0$. Solve $C_3,N_3$ for $U_1,V_2$ respectively,
keeping $U_3,U_4$ free. The following computation rechecks
[X158's fast combination](../X158/first_surface.md#simultaneous-first-and-second-pairs).
Put $T=W+3b_{20}+4c_{12}$. Then
$$
\begin{aligned}
 C_4&=-nA R/10,\qquad
 R=3648E^3+2744E^2-(120E+110)T-1902E-1315,\\
 N_5-8(M_6+A M_5)/5
 &=\text{scalar}+n^2 a L+nA b H-(n^2c+nA d)/50,\\
 L&=T/200-19E^2/125+89E/1000+161/2000,\qquad
 H=2L+89/600-3E/50 .
\end{aligned}
$$
Both free coefficients cancel. Separating the Laurent terms of
frequencies $1,-1$ gives $L=H=0$. This sets $E=89/36$, where
$R+200(120E+110)L=398483/27$, impossible. This proves Lemma 1.

The [program](growing.py) regenerates the rows using X152's forced
engine, checks the cubic delays and carries out the comparisons
([output](growing.txt)). No fourth-degree input enters these rows.
Run from the repository root.

    SW_THREADS=1 swarm/sw run X161 -u swarm/X161/growing.py
