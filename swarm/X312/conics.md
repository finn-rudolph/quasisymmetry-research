# Reserve level six for the conics

**X312. CLAIM, internally checked.** The calculations in [conic.py](conic.py) are exact over $\mathbb Q$ with symbolic profiles, [output](conic.txt). They test a replacement for the **end** of the definite circle proof. This note uses reviewed P5 results for the reduction to two speeds. It gives no independent audit of those inputs and no Lean timings.

**Result.** In [29](../../lean-pressure/statements/PressureP6Rigidity.md) retain Riccati, the six P5 identities and the stated transport rule. At level six the following **conditional tests on moving conics** suffice for the conclusion about $k,\tau,\sigma$. The fifth shape need only be constructed after the reduction to a conic. The proof uses no general fifth-order table, no $C_{54}$ and no solve for the last free displacement. In particular it works for arbitrary signs of pressure slope and either sign of $n$.

## Reduction and precise replacement

Write $K=k^2$, $I=I_2$. With $a\in\{1,2\}$ write $\omega=n/a$ (a frequency, distinct from the profile in 19). The geometry and the two functions $w,Z$ used below are
$$
 K=A+\sqrt{A^2-1}\cos(2\omega(l-l_0)),\quad A>1,\quad
 w=Dk,\quad \sigma=w/(\omega k),\quad
 \tau=I+(1-a)A\omega-\omega/K,\qquad
 Z=K-A-i k w/\omega.
$$
Thus $DZ=2i\omega Z$ and $Z\bar Z=A^2-1$. There are four cases, organized into two tests.

| $a$ | Possible lower wave $a_{jm}+i b_{jm}$ through degree three | Same test also covers |
|---|---|---|
| 1 | $(j,m)=(2,2)$, wave $(U+iV)Z$ | particular through three |
| 2 | $(j,m)=(3,1)$, wave $(U+iV)Z$ | particular through three |

All other lower pairs vanish. The two quartic pairs have the form $(a_m^*+i b_m^*)Z^{am/2}$ for $m=2,4$. These expressions include every origin and both phases by the oscillator ODE. We need only $Vj_2=0$ once $U=0$ has been deduced, where $j_2$ is the first transform correction. As in 19, the wave is **added to the radial source** before reconstructing all subsequent shapes. The formulas of the test use that recursion also for formal inputs with wave and shear treated as symbols. Actual inputs satisfy the stronger selection rule.

Here is why one may postpone the fifth-order calculation.

1. With degree one or two active use [28](../../lean-pressure/statements/IndependentClockExclusion.md) on $Q_2,C_{32},Q_3,C_{43}$. This already puts $k$ over the clock. [X152 D](../X152/algebraic.md) at P4 supplies nonconstant curvature and the finite curve field. Use just the **dependent** part of [X164's P5 review, items 3–6](../X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests), or the combined [accepted P5 theorem](../../knowledge/graph/cba99382.md). This kills the first pair and leaves $a=1$ with a quadratic pair and no cubic. The first pair still costs the ordinary-place and exceptional-profile analysis. In particular the reduction does **not** solve that mathematical problem by itself.
2. With first activity cubic, [X158 L](../X158/places.md) after the finite Fourier residual argument of [20](../../lean-pressure/statements/ParticularAlgebraicity.md) leaves $(a,m)=(4/3,3),(2,1)$. [X158 C](../X158/conics.md) rejects $4/3$ already at P5. The constant-$k$ alternative is dealt with in [X158 T](../X158/theorem.md). This uses only the necessity part of [the reviewed cubic result](../../knowledge/graph/ad58b373.md), without isolating the unique real survivor or integrating its Frenet frame. This route has a cost of its own in X158 L. It shares the lower tests in 21.
3. Otherwise [22](../../lean-pressure/statements/ParticularConics.md) gives the two particular conics on any moving arc. [X85](../X85/constant_curvature.md) deals with constant curvature already at P5. In that case 30 needs no conclusion about quartic transport. If wanted, vanishing of the quartic follows from a separate frequency comparison as in [X151 R](../X151/quartic.md#constant-data-and-higher-degrees).

These are applications to **smooth identities on an interval**, as in 29. For item 1 the P5 result at every real Taylor center implies $p_d=Y_c=0$ throughout the interval. Riccati then gives $D^2k=n^2(k^{-3}-k)$, so there is an actual conic. Items 2 and 3 need only a moving subarc for the contradiction. A smooth nonconstant $k$ has one, and an active pair persists at every center. No analytic continuation of arbitrary smooth functions is used.

For any reconstructed row write $Y[j,b]$ for the coefficient of $k^j w^b$ after reducing by
$$
 w^2=\omega^2(2A-k^2-k^{-2}),\qquad Dw=\omega^2(k^{-3}-k).
$$
A missing coefficient is zero. On a moving arc the two Laurent parts are unique. Otherwise squaring gives a rational square equal to a function with simple zeros, since $A>1$. Suppress the second index when zero. Use these additional tests only on the indicated geometry.

* **Full speed, $a=1$.** Require $H=L=0$ where
$$
 \begin{aligned}
 H&=Q_5[-4],\\
 L&=Q_5[0]-2\omega C_{52}[0]+\tfrac43A\omega C_{52}[2]
       -4A\omega^2 C_{53}[1,1]
       +\tfrac83(3A^2+1)\omega C_{52}[4].
 \end{aligned}
$$
* **Half speed, $a=2$.** Require just
$$
 B=C_{52}[4]-(5A^2+1)C_{52}[8]=0 .
$$

Thus these are two linear functionals of six individual coefficients in the first case, one of two in the second. They are necessary since 19 gives the full identities. An implementation could prove the corresponding projections of the physical equations directly. No assertion of minimality is intended.

## Where the projections come from

The relevant object is the **linear response to the last free profiles**. It is determined by the first disk metric. Pair an unsolved curl with a vector in the left kernel of that response. This is the principle of [X151 T](../X151/response.md) and [X31's two left vectors](../X31/fifth_theorem.md#L118). It survives both lower oscillators because a new shape of order five sees only the linear shape in the curl. A new constant in the longitudinal solve sees the fixed constant term as well. Earlier oscillators change the inhomogeneous part substantially.

For full speed start with X31's **second** vector. Even with the quadratic present, it annihilates the fifth strength, $I_6$, $j_4$ and the quartic mode of index two. In the first four terms of $L$, mode four adds $\frac{64}{3}(3A^2+1)\omega b_4^*$, and $C_{52}[4]$ adds $-8 b_4^*$. Their combination in $L$ cancels. At half speed the two contributions to $C_{52}[4],C_{52}[8]$ are $-32(5A^2+1)b_4^*,-32 b_4^*$. The other phase occurs in the odd Laurent part, so one need never solve for it. In particular this removes even the second highest-frequency comparison of [X250 §5](../X250/REVIEW.md) for this purpose. The formulas follow by expanding $Z^{2a}$ in $\Delta C_{52}=-4 b_{44}$ and using [19's other increments](../../lean-pressure/statements/PressureRows.md#terminal-increments). The program checks the cancellations on the actual rows.

### A frame for evaluating the shapes

Use the frame $E=(X_u,X_v)$ at the origin and the unit tangent $T$. In the oriented Frenet normal basis the matrix of $E$ is
$$
 M=\begin{pmatrix}1/k&0\\ k\sigma&k\end{pmatrix},\qquad
 G=M^\top M=\begin{pmatrix}2A-K&kw/\omega\\kw/\omega&K\end{pmatrix}.
$$
The determinant is one. Put $J(u,v)=(-v,u)$, $e_1=(1,0)^\top$ and $\alpha=I+(1-a)A\omega$. Differentiating $M$ and using $Dw$ gives
$$
 T'=E G^{-1}e_1,\qquad E'=-T e_1^\top+E(-\omega J+\alpha JG).
$$
For instance, the normal part is $M^{-1}(M'+\tau JM)$ and the tangential row is $-k(1/k,0)$. Thus for displacement $E z+T t$ the longitudinal components of the derivative of the position are
$$
 \left(Dz-\omega Jz+\alpha JGz+G^{-1}e_1 t,\ 1+Dt-z_1\right).
$$
This avoids choosing square roots in the metric calculations. The first shape is the identity. Dot products use $G$ and the volume determinant is unchanged. The pivots of the Euler pairing, longitudinal pairing and Jacobian are now $m,-2,1$. For the curl divided by $m+1$, let $c_i$ denote the coefficients before the free $f u^m$ is added to the second component. By substituting $k f$ into [19's variation](../../lean-pressure/statements/PressureRows.md#reconstruction-and-equations) the change is
$$
 \frac{m K}{m+1}
 \left[(D f+2n\sigma f)u^{m-1}-(m-1)n f u^{m-2}v\right].
$$
Consequently the combination
$$
 (m-1)n c_0+(D-2p_d)c_1=Q_m,\qquad p_d=D\log k-n\sigma
$$
is independent of the free coefficient. So are the $c_i$ with $i\ge2$. One must still reconstruct $f$ for every **earlier** step. At the final step no reinsertion is needed. This is a version of [X162's terminal calculation](../X162/disk.md#3-checking-the-level-six-dictionary). The implementation checks every Laurent coefficient against the Frenet recurrence **before** the lower solves, and also the first four shapes. The two calculations share [X87's sources and pairing machinery](../X87/boozer.py).

At full speed even the final differentiation can be moved to the test. Here $p_d=0$. Write $d_j=c_1[j,1]$ for the unsolved fifth-shape curl. By the product rule and the two equations for $w$,
$$
 Q_5[j,0]=4\omega c_0[j,0]+\omega^2
 \big(2(j+1)A d_{j+1}-j d_{j-1}-(j+2)d_{j+3}\big).
$$
At $j=-4,0$ these read just $d_{-5},d_{-3},d_{-1},d_1,d_3$. The code compares them with the solved rows. At half speed the two entries of $C_{52}$ are already unsolved curl entries. In particular there is no need to identify the Taylor series of the full fifth-order solution on either side of a free-coefficient solve.

## Elimination with exceptional values kept

The following is a reproducible arithmetic proof conditional on the conic inputs. Use the same fifteen lower pivots as [X151 Q](../X151/ellipses.md#fifteen-lower-constants), now with the extra wave. All pivots are rational units times Laurent monomials in $A,\omega$. Each inverse and all original Laurent coefficients after the substitutions are checked. The coefficient of $v^3$ in the strength is zero as in 19.

**Full.** $Q_3[1,1]=-4U$ and $j_2+V=\omega(1-2AI^2)/4$. Thus $U=0$ and $V$ is zero or the displayed value by $V j_2=0$. No division by the displayed value occurs. In either case $I=0$ makes $Q_4[-2]=(A-1/A)\omega^4+3\omega^2/2>0$. With $I\ne0$, use $Q_4[-4], C_{42}[0], H,L$. First put $x=I^2,\ r=\omega/I$. In a Laurent polynomial $\sum c_{ijh} A^i\omega^j I^h$ take the minima $i_0,j_0,d_0$ of $i,j,j+h$ on the support. Divide by $A^{i_0}r^{j_0}I^{d_0}$, then the exponents of $x$ are $(j+h-d_0)/2$. The code verifies the parity and uses primitive parts. Reduce the third by the first two, then the fourth by the preceding three by ordinary polynomial division in graded reverse lexicographic order $A,x,r$. Each quotient identity is checked by multiplication.

As in X151 set $R=A^2,\ u=Ax,\ v=r/A$. Remove common powers of $A$ by parity. Call the resulting four polynomials $F,D,J_0,B_0$ in order. At this stage and after each resultant, only $R,u,v,R-1$ and nonzero rational factors are removed. Write $[p,q]$ for the resultant in $R$ with those units removed. The two necessary equations
$$
 \operatorname{Res}_v([F,J_0],[F,D]),\qquad
 \operatorname{Res}_v([F,J_0],[J_0,B_0])
$$
have degrees 72 and 85 in $u$ and gcd one **in both branches**. The respective term counts of the four scaled polynomials are $12,22,11,43$ and $12,22,11,42$. The five determinant sizes are $3,5,5,15,18$. A tempting shorter option fails as a source of additional equations. In both branches $Q_5[-2]$ and $C_{52}[-2]$ already reduce to zero modulo the first three equations in the stated scaling.

**Half.** $C_{43}[2]=-2U/15$. At $U=0$ put $r=I/\omega-A,\ x=\omega^2$, and $S=A(r^2+13)-10r$. Direct substitution gives
$$
 B=-\tfrac23\omega^3(S x-2),\qquad
 \partial_V Q_4[-2]=-\tfrac85\omega,\quad
 \partial_V C_{42}[0]=-\tfrac{16}{15}A.
$$
In particular $S\ne0$. Eliminate $V$ without splitting by activity using
$$
 Q_3[0],\qquad 3\omega C_{42}[0]-2A Q_4[-2],\qquad
 j_2\, Q_4[-2]\big|_{V=0}.
$$
The last product follows from $j_2 V=0$. These three expressions have no $V$. Substitute $x=2/S$, clearing only powers of $A,\omega,S$ and nonzero rational factors, and removing factors $A\pm1$ if present. The bidegrees in $(A,r)$ are $(3,5),(4,7),(4,8)$. The resultants of the first polynomial with the others in $r$ have degrees 40, 44 in $A$. Their monic gcd is
$$
 A^2(A-1)^2(A+1)^2(36A^2+25)/36,
$$
which has no root for $A>1$. This single comparison covers the unforced and index-one cubic conics.

All resultants are over $\mathbb Q$ with degrees fixed **before** specializing the remaining variables. A common finite root annihilates the determinant even if the leading degree drops. The last Bézout identities are checked by multiplication. No inference uses a generic parameter sample.

## What this saves and what to verify next

A proof following this route can replace the use of general P6 comparisons in the bounded clock case of 25, the separate matched-frequency solve in X152 A, and the final two-family tests in 23 and 26 by a P5 classification plus three scalar projections. It retains the algebraicity, independence, ordinary poles, divergent spin and exceptional profiles needed **through P5**. The fourth row $C_{54}$ would still be useful if one retained the old all-pairs conclusion at a single Taylor point. The target here is 29 for smooth identities, as consumed by 30.

The arithmetic test computes the full rows to check the projections. It establishes mathematical sufficiency. It neither implements a small formal evaluation nor measures any build saving. A second implementation should derive the projected coefficients directly from the Cartesian residuals, ideally keeping only the requested Laurent ranges with certified discarded bounds as in X250. The full-speed functional with both signs of the Laurent exponent is the harder one.

From the repository root run

~~~sh
SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/conic.py
~~~

