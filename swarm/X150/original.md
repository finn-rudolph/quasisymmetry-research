# An obstruction for the original profile by continuation in shear

**CLAIM, written proof with internally checked interval computation.** Use the small negative shear in [BRIEF_NOTES.md](BRIEF_NOTES.md), with the crossing on the design torus. In the normalization of [matching.md](matching.md) this means
\[
  b=1+e(r^2-a^2),\quad f=(1+r^2 b^2)^{-1},\quad
  p'=2e r^3 b f^2,\qquad E(a)=0.                                \tag{14}
\]
Here $e=8\sigma$ in the original units, $a$ is half the original radius and we use the root continuing from $a_0$. Take the bend and the nonzero first wave $(1,-2)$ in scaled units. On $-1/930<e<0$ a **necessary** condition for smooth second-order force balance from the regular axis through the crossing is that $e$ belong to a discrete subset of this interval. There may be exceptional values accumulating at zero. There is no assertion that any exceptional value works. The obstruction is independent of the second-order trace. For all sufficiently small negative $e$, allowing arbitrary additional first variations subject to a QH trace with the indicated nonzero fundamental does not change it, as shown below.

The strategy is to show that the analytic axis matching scalar is nontrivial by finding a pole on its continuation to positive shear. This avoids having to detect a very small mismatch directly on the negative real axis. A separate calculation in [zeros.md](zeros.md) now certifies sign changes directly, and hence the existence of exceptional matches for the second-order problem.

## 1. Continuation and the pole criterion

Write $U=a^2$ temporarily for the squared endpoint and $x=r^2$. Then
\[
 2 E(a)=\int_0^U g(x[1+e(x-U)]^2)\,dx,\qquad
                  g(y)=(y-2)/(1+y)^2 .
\]
For $|e|\le 1/930$ the endpoint signs at $U=14,18$ are negative and positive, and the derivative in $U$ is positive throughout this rectangle. These strict bounds are certified below. Hence $U(e)$ extends holomorphically to some complex neighborhood of the closed real segment by the implicit function theorem and uniqueness on overlaps. The profiles have $0<b<2$ on each real disk. The normalized first wave, and the bend up to translation, are holomorphic there in parameters, on shrinking the complex neighborhood if needed. Use $r=a(e)t$, $0\le t\le1$, with a single square root, to make the interval fixed. All statements about parameter continuation use the real spatial parameter $t$. There is no need to control all complex radii. The pressure and energy conditions hold by definition.

In the mixed harmonic $(2,-2)$ use an analytic particular displacement with zero radial part, solving the tangential equation on the disk. This only uses the nonvanishing tangential pivot in (3) of matching.md. Denote its mixed radial residual by $\mathcal R$, normalized for unit bend and wave amplitudes as in matching.md. The additional radial displacement times $r$, called $v$, solves
\[
                 (Fv')'-V_2 v=-\mathcal R                        \tag{15}
\]
using (4) of that file. The only positive zero of $F$ on the disk for $e\ne0$ is at $a$, of order two. The indicial ratio there is exactly
\[
 \frac{V_2(a)}{\lim_{r\to a} F/(r-a)^2}
      =\frac{2p'(a)}{a f(a)^2 b'(a)^2}=\frac1e .                \tag{16}
\]
At the axis the forcing is $O(r^3)$ as in matching.md §3. Normalize the regular inhomogeneous solution $v_i$ by zero coefficient of $r^2$, and the regular homogeneous solution $w$ by coefficient one. These exist holomorphically away from $e=0$ and continue to the midpoint. Let $v_o$ be the solution analytic at $a$ obtained by the recurrence in §2 below. The same series argument as in matching.md §4 constructs it and gives holomorphic dependence off
\[
            e=0,\qquad e=1/[d(d+1)],\quad d=1,2,\ldots .
\]
For negative shear any smooth solution at the crossing must equal $v_o$, including on its interior side. The scalar
\[
   M(e)= F [ w(v_o'-v_i')-w'(v_o-v_i)]\big|_{r=a/2}
\]
is thus zero for any smooth match. It is holomorphic on a connected open neighborhood of the real segment with the displayed points removed. Indeed one can use a sufficiently thin complex tube, and bypass even the accumulating sequence by a path above the real axis. The nonzero denominators needed in continuation at interior radii stay nonzero for the full tube after the factors $e$ and the fixed endpoint powers are taken out.

At $e_*=1/930$ the degree $d=30$ pivot is simple as a function of $e$. The previous degrees are regular. If the degree-30 right side is nonzero, $v_o$ has a simple pole. To see this for actual solutions, multiply the local series by $e-e_*$. The coefficient at degree 30 extends with nonzero value, and the subsequent recurrences are regular with the same convergent majorant on a neighborhood. The residue therefore solves the homogeneous equation and vanishes to order exactly 30 at $a$. Ordinary continuation gives this residue up to the midpoint. Its Wronskian against $w$ cannot vanish. Indeed $F>0$ on $(0,a)$ and $V_2>0$ there at $e_*$ by the bounds below. A homogeneous solution regular at the axis and vanishing to order 30 at $a$ would have zero boundary term in the integrated energy identity and thus vanish identically. Consequently $M$ has a pole with nonzero residue. The identity theorem proves discreteness of its zeros on the indicated negative interval.

## 2. Exact forcing calculation at the exceptional parameter

The following formulas specify the calculation in [pole.py](pole.py). Keep the Fourier conventions of matching.md, and write $\lambda=b-1$, $A=1+r^2$, $y=rY$ for the wave. All derivatives here are in $r$. Let
\[
 \begin{gathered}
 X_b'=-(E/r+rf)/(r^2 b^2 f^2),\quad P=r^2-rX_b',\quad z_b'=X_b'-P',
 \qquad z_w=\frac{(1+2r^2 b)y'-4rb y}{1+4r^2},\\
 R=Y-z_w,\qquad T=bY-(b-2)z_w,\qquad L=(b-2)Y-b z_w.
 \end{gathered}
\]
The two first planar velocity amplitudes of $DX$ are $(ibP,bP)$ and $(iL,T)$. Use tildes for $U/f,W/f,Z/(if)$ on Fourier amplitudes (here $U$ again denotes the covector component). By (3) of matching.md
\[
 \begin{array}{ll}
 J_b=2r,&J_w=Y'+R/r,\\
 \widetilde U_b=2rbP-r^2 bJ_b,&
 \widetilde U_w=r(T+bR)-r^2 bJ_w,\\
 \widetilde W_b=b\widetilde U_b,&
 \widetilde W_w=(b-2)\widetilde U_w,\\
 \widetilde Z_b=bP+rb z_b',&
 \widetilde Z_w=L+rb z_w'.
 \end{array}
\]
The product terms before including the new mixed displacement and the $J_m$ denominator terms are
\[
 \begin{split}
 J_*&=R+rJ_w+[(X_b'+z_b')R+P(Y'+z_w')]/r,\\
 W_*&=2R+2bP(T-L)-\widetilde W_b J_w-\widetilde W_w J_b,\\
 U_*&=P(T-L)-\widetilde U_b J_w-\widetilde U_w J_b,\\
 Z_*&=bP(Y'+z_w')+LX_b'+T z_b'-\widetilde Z_b J_w-\widetilde Z_w J_b .
 \end{split}
\]
They follow by the same determinant and dot products as (6) there. With zero radial part let $iz$ be the tangential mixed displacement. The elimination $W_m=\lambda U_m$ and residual give
\[
 \begin{split}
 z&=r[(1+r^2b)J_*-W_*+\lambda U_*]/(2A),\qquad J_m=J_*-2z/r,\\
 U_m&=f[U_*-2r(\lambda+b)z-r^2 b J_m],\qquad
 Z_m=if[Z_*-bz+rb z'],\\
 \mathcal R&=f\lambda(2iZ_m-U_m')-p'J_m .
 \end{split}                                                       \tag{17}
\]
No power of the crossing factor was divided out in computing these functions. Near $a$ the energy is the primitive with zero constant term and $E'=rf^2(r^2 b^2-2)$. The wave Taylor series is generated by its regular ODE from $y(a),y'(a)$.

Use bracket indices for Taylor coefficients in $r-a$. The compatibility row at degree $m$ for (15) is
\[
 h_m=\mathcal R[m]+\sum_{i=0}^{m-1}
       ((m+1)iF[m+2-i]-V_2[m-i]) v[i],
 \qquad
 (V_2[0]-m(m+1)F[2])v[m]=h_m .
\]
At $m=30$ the left side vanishes. Computing $h_{30}$ for the two initial pairs $(1,0),(0,1)$ gives a linear functional of the actual regular wave data. Both the $F$ and the $V$ in the wave recurrence use the wave indices, and only then are replaced by the mixed coefficients. Series retain at least the degrees needed after differentiation, with checks on the precision of the final Taylor inputs.

## 3. Interval verification

From the root run

    swarm/sw run X150 swarm/X150/pole.py

The script imports [wave.py](wave.py). The saved [output](pole.txt) is an **exact interval computation, internally checked**. It uses Arb balls at 320 bits.

* To bound the energy signs, partition the real $e$ interval into 32 subintervals, each integration interval into 2048 pieces, and enclose the integrand on the resulting rectangles. The derivative of $2E$ in $U$ is $g(U)$ plus the integral of $-2exb\,g'(xb^2)$, $g'(y)=(5-y)/(1+y)^3$. Bound its integral contribution in absolute value on the full parameter box by the same space subdivision up to 18. The strict bounds on $2E$ at 14 and 18 are respectively below $-0.054$ and above $0.053$, and the derivative is above $0.029$. At $e_*$ use Newton only to propose a narrow bracket, then certify its signs by Arb complex ball quadrature of the rational integrand. It is holomorphic wherever evaluated with finite denominator bound. The resulting squared radius is about $16.49862$.
* For both positive potentials check 2048 intervals in $x$ at $e_*$. To reduce cancellation use (4) in the form
\[
 \frac{r V_j}{f^2}=\left(j^2-\frac{4xb^2}{A_k D}\right)\lambda_k^2
    -\frac{4xb k^2\lambda_k}{A_k^2}
    +\frac{4xe[(\lambda_k-xbk^2)D-2xb^2(2\lambda_k-b A_k)]}{A_k D},       \tag{18}
\]
where $D=1+x b^2$, $\lambda_k=b-k$. This follows by $f'/f=-2r(b^2+2xbe)/D$.
* To propagate the normalized wave, put $x=r^2$, $G=F/r$, $L=G_x/G$ and $T=(rV_1/G-1-2xL)/(4x)$. Substitution gives
\[
       Y_x=P,\qquad xP_x+(2+x L)P=T Y,\qquad Y(0)=1 .
\]
Here $L,T$ are local ODE notation and the removable quotient in $T$ is canceled in the code using (4). The first disk has radius $\rho=1/64$. On its circumscribing complex box take bounds $L_0,T_0$ for the moduli. Integrating $(x^2 P)_x=x(TY-xLP)$ along radial segments gives $\|P\|\le T_0/[2-\rho(T_0+L_0)]$, $\|Y\|\le1+\rho\|P\|$. Existence throughout the disk follows either by this integral contraction with $Y=1+\int P$ or by continuation of the regular series. On subsequent disks use the box bound $R=1+|2/x+L|+|T/x|$ on the matrix norm. A bound for both components is $M=(|Y_{\rm center}|+|P_{\rm center}|)e^{R\rho}$. Finite bounds verify that the disks avoid poles. With the corresponding first-disk bound, Cauchy's estimate gives a tail at step $h$ bounded by $2M(|h|/\rho)^{64}$ for each component when $|h|/\rho<0.251$. The code adds this radius at every step and uses the enclosed $U$ for the final step.
* The required slope $y'(a)/y(a)$ is in $(2.81497543,2.81497544)$ while the actual regular slope lies in $(2.81495843,2.81495844)$. With $Y(0)=1$ the interval for $h_{30}$ is strictly negative, about $-2.98\,10^{-12}$. This sign has been certified without treating a small floating-point residual as zero. In particular (16) alone would have missed the contradiction.

## 4. Allowing all first-order modes for sufficiently small negative shear

Assume the same concentric leading labels and periodic Lagrangian bending setup, with a first-order QH wave of phase $\theta_B-2t_B$ having nonzero fundamental at order one. It may include all higher harmonics. We show that no first-order modes with zero trace, other than translation and means, can rescue the mixed row. The argument needs no bound on Fourier support.

Take $j>0$ by conjugation and $n\in 2\mathbb Z\setminus\{0\}$. This mode is unforced in the bulk at first order. If it has a crossing at positive radius in the disk, then $p'<0$ there and the homogeneous mode vanishes, by the indicial and flatness argument in [X144 §2](../X144/resonances.md). Otherwise we show $V_j>0$ on $0<r\le a$. We include $k=b(0)$, even if it occurs. Write $e=-\eta$, $\eta>0$.

First at $e=0$, for $k\ne1$, (18) is
\[
 \frac{rV_j}{f^2}
  =\left(j^2-\frac{4x}{A_k(1+x)}\right)(1-k)^2
       -\frac{4xk^2(1-k)}{A_k^2}.
\]
Use $4x/(A_k(1+x))\le4/(1+|k|)^2$ and $4xk^2/A_k^2\le1$. For $k>1$ positivity follows immediately. For $0<k<1$ we have $j\ge3$, $1-k\ge1/j$ and $|k|\ge2/j$, so $(j^2-4/(1+|k|)^2)(1-k)>1$. For $k<0$ use $1-k\ge1+2/j$ and the same $|k|$ bound, giving the last strict inequality even at $j=1$. The positive bounds persist for any finite list of such pairs.

Here is uniform control of the remaining pairs. In (18) the last fraction is bounded in absolute value by $C\eta(1+|\lambda_k|)$, using $x k^2/A_k\le1$ and $x\le18$. The other two errors from $j^2\lambda_k^2$ are bounded by $4b^2\lambda_k^2/(b+|k|)^2$ and $b|\lambda_k|$. Thus for sufficiently large $|k|$ positivity is uniform. For bounded $k<1$ and large $j$, $\lambda_k\ge1/j$, giving $rV_j/f^2>\lambda_k^2/A_k$ uniformly for small $\eta$. The remaining noncrossing case has $k\ge b(0)$, and the middle term of (18) is nonnegative. Set $q=k-b(0)\ge0$, so $|\lambda_k|=q+\eta x$. If $q\ge \eta a^2$, then $j|\lambda_k|\ge j(k-1)/2\ge1/2$, which suffices for large $j$. If $0\le q<\eta a^2$, then $j\ge1/(2\eta a^2)$. The last term of (18) obeys the sharper bound $C\eta x(|\lambda_k|+x)\le C'(1+1/\eta)\lambda_k^2$ for bounded $k$. The $j^2$ term dominates it uniformly. This proves positivity in all cases.

For any nonzero smooth regular homogeneous solution, take a real multiple or real part after normalization. Integrating $(F y y')'=F(y')^2+V_j y^2$ from zero gives $y y'>0$ at the design radius, since the boundary term at zero vanishes even for $k=b(0)$. Choose $y>0$. The trace in (4) is negative if $2\lambda_k\le A_k$ at $a$. For $2\lambda_k>A_k$ we have $k<1$ and $1-2k-a^2 k^2>0$. In particular $|k|<0.36$ by $a^2\ge14$, so $j\ge6$. In these cases $r V_j/f^2>\lambda_k^2/A_k$ throughout, by the large-$j$ bound or by the strict inequality at $e=0$ for finite $j\ge6$ using $j^2-4-j>1$. Also $F/r=f^2\lambda_k^2/A_k$ decreases in $r$ because $b>0$ decreases, $rb$ increases and $\lambda_k>0$. Thus $\mathcal L r=F'-rV_j<0$ and the Wronskian comparison gives $r y'> y$ at $a$. Substitution in (4) gives strict negativity since $2\lambda_k-A_k-\lambda_k^2\le0$.

At $j=0,n\ne0$ the limiting potential for $|n|=2$ is positive for $r>0$ and the regular solution has nonzero response, persisting by continuity. All $|n|\ge4$ have positive potentials uniformly by the formula in matching.md §5. For $n=0$ the same integrated equation there with $3$ replaced by $j^2-1$ excludes the higher meridional harmonics, and the first meridional harmonic is the bend plus translation.

It follows that the only remaining first-order nonconstant modes are this forced bend and multiples of $(1,-2)$. At order two the mixed $(2,-2)$ receives just the bend times the fundamental. A product of any two waveform harmonics stays on their line. Profile changes and translations do not affect the obstruction as explained in matching.md §4. This proves the extension claimed at the outset. The argument does not address a leading wave with absent fundamental, a different leading pitch or a change of limiting flux labels.

