# The discrete exceptions on the original negative-shear branch are real

This file uses the notation and assumptions of [original.md](original.md), including (14),(15),(17),(18). Put $d=-1/e>0$, $x=r^2$, $U=a^2$, so $\sigma=-1/(8d)$ in the original units. Here $d$ is a continuous parameter, unrelated to the integer indicial index of the positive-shear pole test. The mixed amplitude is divided by the product of the first-mode amplitudes.

## 1. Uniform continuation and the other modes

In fact the energy root continues simply throughout $-1/40\le e\le0$ with $8<U<18$. The endpoint signs are verified in [intervals.py](intervals.py), [output](intervals.txt) using 2048 intervals in $x$ and 64 in $e$, just as in original.md §3. The derivative of $2E$ with respect to $U$ is positive. In this range $b\ge1$ on the disk, and the possible negative part of the integral term in the derivative is bounded by
\[
  2|e|\int_0^U xb\,(-g'(xb^2))_+\,dx\le\frac{2|e| U}{25}
       \le 0.036 <g(18)\le g(U).
\]
Here $y(y-5)/(1+y)^3<1/25$ for $y\ge0$ because $(1+y)^3-25 y(y-5)=y(y-11)^2+7y+1$. The analytic $M$ in original.md thus continues on the longer negative interval, still with discrete zeros away from zero.

For the wave $(1,-2)$ and the quadratic harmonic $(2,-4)$ we have $b<2$ and $V_1>0$, $V_2=V_1+3f^2(b-2)^2/r>0$ with $k=2$. The potential sign is checked by (18) over parameter boxes as described below. The regular homogeneous trace responses are therefore strictly negative in the normalization of matching.md §1. For $(2,0)$ the same conclusion follows by the elementary argument there. For $(0,-2)$ we have $F=f^2/r$, $r V/f^2=4-4b^2-4exb-2b^2 r f'/f$. We check
\[
              1-2r f'/f+x r V/f^2>0 .
\]
This makes the operator $(F y')'-V y$ negative on $y=r$. The Wronskian with the homogeneous solution starting at $r^2$ then proves that $y/r$ stays positive and increasing. In particular the response is nonzero.

For these interval checks use $x=U t$, $0\le t\le1$, with the full $U$ range for $d\ge100$. For $d$ in the successive ranges with endpoints $40,42,46,52,65,100$ the upper bounds on $U$ used are respectively $10,10.5,11,11.75,13$. These upper bounds follow by testing the energy signs with the same quadrature and 32 parameter intervals on each range. The script recursively bisects in $t,e,U$ until all inequalities hold and fails on reaching a depth limit. No assumption of monotone dependence of the shooting data on $d$ is needed.

## 2. Matrix for the radial transfer

The six-dimensional system in [radial.py](radial.py) integrates the first-order and mixed data together, so the forcing is not interpolated. Use $\mathcal D=r\partial_r=2x\partial_x$, $H=E/x$, $Y=y/r$, $B=y'$ for the wave, and $v$ for the additional mixed radial displacement times $r$ after the zero-radial particular solve of original.md §2. Set $p_v=(x-U)\mathcal Dv$. The system is
\[
                  2x(x-U) z_x=M(x)z,
         \qquad z=(Y,B,HY,HB,v,p_v)^t .                          \tag{52}
\]
The first four rows follow from
\[
  \mathcal D Y=B-Y,\quad
  \mathcal D B=\frac{r^2 V_1}{F_1}Y-
                             \frac{\mathcal D F_1}{F_1}B,
  \quad \mathcal D H=f^2(xb^2-2)-2H ,
\]
where $F_1$ denotes the wave $F$. For the last two rows put $A=1+x$, $D=1+x b^2$, $W_2=rV_2/f^2$ with mixed indices. They read
\[
 \begin{split}
 (x-U)\mathcal D v &=p_v,\\
 (x-U)\mathcal D p_v &=\frac{A}{e^2}(W_2 v-D^2 r\mathcal R)
  +\left[-2x+(x-U)(2\mathcal D D/D+\mathcal D A/A)\right]p_v .
 \end{split}
\]
Indeed the mixed $F=r f^2 e^2(x-U)^2/A$, giving these equations directly from (15).

The matrix entry function `WV` computes $rV_j/f^2$ by (18). For $r\mathcal R$ use (17), multiplying out all negative powers of $r$ first. The following table gives the precise scaling of the local variables in `coefficients.rR` against original.md §2.

| Code | Expression |
|---|---|
| `P,T0` | $P, rX_b'$ with $P=x+(D+H D^2)/b^2$ |
| `U0,W0,Z0` | $\widetilde U_b/r,\widetilde W_b/r,\widetilde Z_b$ |
| `J1,U1,W1,Z1` | $rJ_w,\widetilde U_w/r,\widetilde W_w/r,\widetilde Z_w$ |
| `Js,Ws,Us,Zs` | $xJ_*,W_*,U_*,r Z_*$ |
| `rz,J,u,Zi` | $rz,xJ_m,U_m,r Z_m/i$ |

The class `Jet` implements $1,\mathcal D,\mathcal D^2$ by the product and reciprocal rules. A call to `.d()` makes the last component unused. In (17) at most two such derivatives in total are needed along any path through the formulas. Factors $Y,B,H$ are initialized with their first two derivatives from the wave system. The result is linear in $(Y,B)$ with coefficients affine in $H$, so the four evaluations in the code extract its four entries in (52). These are rational analytic functions with no poles on $[0,U]$.

At zero the regular initial data are $(1,1,-1,-1,0,0)$ since $E=-x+O(x^2)$. Use the free coefficient $v[1]=0$ in $x$. The regular homogeneous solution has the first four components zero and $v[1]=1$. For both $p_v[1]=-2U v[1]$. Compatibility of this free row follows from the Cartesian $O(r^3)$ forcing in original.md. At $U$, the first two components are supplied by the independently bounded wave propagation of original.md §3 with the same normalization. There $H=p_v=0$, and the last row of $M z=0$ sets $v$. Taylor coefficients at either endpoint use the $2\times2$ diagonal blocks in order, with the one free axis row as just described. All other pivots are nonzero by the regular-singular equations. In the interior ordinary Taylor continuation applies.

## 3. A posteriori tail bounds

Here are the details of [tails.py](tails.py). On a step from $X$ by $h$ write the leading polynomial of (52) as $Q_0+Q_1(x-X)+2(x-X)^2$. Use $N$ coefficients of the solution, indexed from 0, computed by exact Taylor recurrence in ball arithmetic. Enclose each matrix coefficient tail
\[
   K_l=\sum_{i\ge l}|M[i]|\,|h|^i
\]
componentwise for $0\le l\le N$. Direct summation uses the first $N$ matrix terms. The remainder starting at $N$ is bounded by the supremum on a disk of radius $4|h|$ times $4^{1-N}/3$ by Cauchy. Complex ball arithmetic on the containing square with subdivision gives the supremum bounds, also checking the evaluated rational denominators. The step length for these majorants is rounded upward.

For clarity put $a_i=|z[i]|\,|h|^i$, $T=\sum_{i\ge N} a_i$ componentwise. The following inequalities apply first to any partial tail by dropping indices beyond its upper limit on the left and bounding all terms on the right by those from the same or earlier indices. At a singular endpoint $Q_0=0$ the coefficient recursion gives
\[
 (|Q_1|-2|h|)T
 \le 2|h| a_{N-1}+\frac1N\left(K_0 T+\sum_{i<N} K_{N-i}a_i\right).
\]
At an ordinary center let $u=|Q_1|\,|h|+2|h|^2$. Then
\[
 (|Q_0|-u)T
 \le u a_{N-1}+2|h|^2 a_{N-2}
            +\frac{|h|}{N}\left(K_0 T+\sum_{i<N}K_{N-1-i}a_i\right).
\]
These follow by dividing the row for $z[n]$ by $n$, shifting the convolution index by one in the ordinary case. Bring the term with $K_0 T$ to the left. The matrix is block lower triangular with nonpositive off-diagonal entries, and strictly positive diagonal entries and determinant in each $2\times2$ block as checked by the code. Thus inversion preserves componentwise inequalities. The resulting uniform bounds give convergence and enclose the actual Taylor tail. The estimates hold also at the ordinary steps close to a singular endpoint. At each step the resulting error is added to each component before propagation. In particular this calculation does not rely on agreement of two unvalidated integrations.

Both propagations meet at $X=U/2$. For inner particular data $z_i$, outer regular data $z_o$ and inner homogeneous data $z_w$, the determinant in the output uses their last two components and is
\[
             v_w (p_{v,o}-p_{v,i})-p_{v,w}(v_o-v_i).
\]
This is a nonzero continuous multiple of the scalar $M(e)$ in original.md §1. Thus its sign changes give actual zeros, without identifying the exact root locations. Agreement of the two wave intervals at the midpoint is checked separately.

## 4. Result and reproduction

**CLAIM from exact interval computations, internally checked.** There is at least one zero of the matching scalar in each of the five disjoint open $d$ intervals
\[
          (40,65),\quad (65,160),\quad (160,400),\quad
                        (950,1024),\quad(1296,1444).
\]
The endpoint signs in the saved [radial.txt](radial.txt) are respectively $(-,+),(+,-),(-,+),(+,-),(-,+)$. These tests prove neither uniqueness nor simplicity. In particular the final two intervals lie in the small-shear range of original.md. The sign test also gives a direct independent-of-the-pole proof of nontriviality of the negative-shear matching scalar, using the same cylinder equations.

At each such zero the mixed solution from the axis fits the unique analytic crossing solution on both sides. The pressure is strictly decreasing at positive radius by (14). Therefore the mixed trace holds by [value.md](value.md). By §1 the remaining rows can all be solved as in [matching.md §5](matching.md), giving the full second-order jet in the original family, through the magnetic axis and through an exterior collar. Both the pitch derivative and the pressure derivative are negative at the selected torus. No interval test here addresses orders beyond two or convergence.

To reproduce from the root use

    swarm/sw run X150 swarm/X150/intervals.py
    swarm/sw run X150 swarm/X150/radial.py

[intervals.py](intervals.py) and [radial.py](radial.py) use [pole.py](pole.py), [wave.py](wave.py) and [tails.py](tails.py). The second program reports the number of retained coefficients for each parameter. The interval bound on the longer shear range and the two sign changes in the small-shear interval are compatible with the positive pole test. In both cases the same radial equations supply the obstruction, so these are internal cross-checks only.

## 5. Internal algebra cross-check

Run `swarm/sw run X150 swarm/X150/audit.py` for [audit.txt](audit.txt). The script [audit.py](audit.py) verifies symbolic identities for (18), the scalar wave coefficients, (40) of layer.md and the first-order tuning of matching.md. It also checks the **full uneliminated radial and tangential equations** including the derivative of the tangential equation at three rational choices of $(r,U,e)$. At each it varies the energy, initial wave data and mixed data over a spanning set for the six-component transfer. In the ring with the squares of the two amplitudes set to zero it forms the physical determinant and dot products, solves the mixed tangential equation, and inserts the predicted mixed radial second derivative from (52). This uses the wave ODE through the third derivative because the mixed angular elimination differentiates the first-order tangential wave twice in total. All 36 tests are exact over the rationals. These probes are a transcription check. The derivation of the general matrix is in §2.
