# A monotone section test for bending a round straight cell

**Referee proposal, CLAIM for a fresh check.** I get the finite modulation conclusion of [phases.md](../phases.md) without its extremum or nonzero stream value hypotheses. I give a shorter large angular frequency test that also works for [cyclic.md](../cyclic.md) with a fixed cutoff. The submitted theorems have separate proofs and grades in [the review](../REVIEW.md).

## Precise extension

Retain the cylindrical scaling, $\delta=1/n\to0^+$, fixed finite longitudinal Fourier cutoff $K$, smooth convergence of vacuum potentials $t+v$ with periodic correction on a common neighborhood of the closed disk, and $C^1$ convergence of transverse section graphs at $t=0$ to $r=r_*>0$ as in [phases.md §1](../phases.md). The straight limit is $t+V$ with $V$ radial, regular at the center, and at least one nonzero temporal frequency. Assume only $L(r_*,0)=1+V_t(r_*,0)>0$ in place of the two additional hypotheses there. There is no sequence of such swept boundaries with $F$ common at fixed $\tau=t+v$ even in a neighborhood of the initial crossing. For the local statement use a common open interval of potential times around the limiting crossing on which all traces agree for each member of the sequence. A filled QP torus gives this condition.

## 1. Choosing the section

Write $J=V_r$, $b^2=L^2+J^2$, and $r'=J/L$. The limit line is nonconstant. Otherwise all Fourier coefficients of $V_r$ vanish at a positive radius, which forces all oscillatory amplitudes to vanish by positivity of $I_1$. Use $r$ as a local parameter on a nonstationary subinterval. The algebraic independence and irreducibility proof of [finite.md §§2–3](../finite.md) gives exactly the stream relation
$$
 \Psi=r^2/2+r\sum p_k Z_k=C
$$
in the notation of [phases.md (1)](../phases.md). This holds also for $C=0$. In particular the $X_k$ are free. Thus $J/L$ cannot be a nonzero constant on any interval, as $L$ has nonzero $X$ coefficients and $J$ has none. Consequently $J/b$ varies. Choose a nearby section strictly inside the trace interval with both $J$ and $(J/b)'$ nonzero on the reference line. This is possible by analyticity.

Shift all section times by this **fixed** amount, sufficiently small to keep a larger disk inside the common collar, and rename the section time zero. The actual transported sections still converge in $C^1$ by the ODE and positive limiting angular speed. The limit section is again circular. The derivative of the trace $F/2$ at fixed $\tau$ with respect to initial radius is $Lb(J/b)'$ times the nowhere zero scalar variational multiplier for the radius. This follows by differentiating at fixed physical time and including the time adjustment $-LJ\,\delta r/b^2$. At the new section the trace is therefore a regular level equation and gives smooth convergence of the section graphs by the implicit function theorem.

The normalization, centering, Dirichlet comparison and linearization of [finite.md §5](../finite.md) apply on a shorter interval, now with both phases and the mean as in [phases.md §5](../phases.md). In particular take $E$ the maximum of the bend $\delta$, the absolute shape coefficients and the absolute nonzero angular coefficients of the straight harmonic replacement at the mean radius. Use the varying centered radial reference and the straight metric at each step. On a small fixed collar the nonradial part and shape are $O(E^{3/4})$ in each needed fixed smooth norm by interpolation. The actual minus straight potential is $O(\delta)$ there. Thus the trace Taylor remainder divided by $E$ tends to zero. The limiting first variations for bounded modes satisfy [phases.md (2)–(3)](../phases.md). For an unbounded maximizing mode the direct bend has no such frequency, and the $O(\delta)$ correction divided by $E$ contributes $o(1)$ by its bounded smooth norms and angular Fourier decay. These estimates use the common interval, with no endpoint or return assumption.

## 2. Bounded modes

For two or more active frequencies the pole calculation in [phases.md §§2–3](../phases.md) through line 176 does not use the turn or $C\ne0$. In particular $C/r-r/2$ remains nonzero in the rational function field. We have $d=0$ and $W=\lambda L+\beta J$ **on the streamline**, with constant $\lambda,\beta$.

There is an extra normal derivative condition. In the meridional linear equations (3) the function $W_0=\lambda L+\beta J$ defined in the ambient $(r,t)$ variables solves them with $Y_0=\lambda J/L-\beta$. This follows by direct substitution, or by translations of time and radius in the line and waveform equations. No claim of harmonicity in the given angular mode is needed for this comparison. Since $DJ-\alpha J$ is generically nonzero, $Y=Y_0$. For $U=W-W_0$ we have $DU=0$ along the streamline, and tangency gives $U_r/L-JU_t/L^2=0$. Hence $U_r=U_t=0$ there. In particular if $U=A(r,z)(\Psi-C)$, where $z=e^{it}$, then $A=0$ since $\Psi_r=rL$.

For $m=1$ the $X$ coefficients give $\lambda=0$, and the remaining affine form in the $Z_k$ vanishes on the stream hyperplane, so $U$ has just this factorization. Thus $W=\beta J$ identically. For $m\ge3$ the $X$ recurrence in [phases.md](../phases.md) immediately kills $\lambda$ and all oscillatory amplitudes, and the free $J$ then kills the mean and $\beta$. For $m=2$ the $X$ coefficients give $f_k=\lambda k p_k$ and the identity in the ambient variables is
$$
 W-\lambda L=b_0r^2-2\lambda\Psi/r^2 .
$$
On the streamline this must equal $\beta J$. Free $J$ gives $\beta=0$, and $b_0r^2-2\lambda C/r^2=0$. Thus $U=-2\lambda(\Psi-C)/r^2$ and the derivative condition forces $\lambda=0$ even when $C=0$.

With one active frequency $k$, shift **formal** time so $q_k=a_k\sin kt$. The rational equations hold in the stream field. The involution $z\mapsto z^{-1}$ fixing $r,X_j,Z_j$ preserves the relation and anticommutes with $D$. Thus the even and odd splitting of [phases.md §4](../phases.md) works in that field without the actual line reaching the formal section. The sine and metric test of [finite.md §4](../finite.md) uses only the generic section $z=1$, where $L,S$ are nonzero in the section field. The even test of [phases.md §4](../phases.md) then applies through line 230. In particular all inactive cosine amplitudes vanish. For $C\ne0$ the last comparison there finishes the proof.

When $C=0$, put $s=kr$ and $T_m=P_m(s)+(s/2)Q_m(s)$ using the Bessel recurrence coefficients of [phases.md](../phases.md). The remaining equation at $L=0$ is
$$
 b_0 r^m-\frac{f_k(0)}{k a_k}T_m=0.
$$
Here $T_1=s/2$, $T_2=0$, $T_3=s/2$, $T_4=-3$. For $m\ge3$ the lowest power is $s^{4-m}$ with nonzero coefficient, by $T_{m+1}=T_{m-1}-2m T_m/s$ starting with $m=4$. This excludes cancellation against $r^m$. For $m=1$ the equation gives $b_0=f_k(0)/(2a_k)$ and the even variation is $(f_k(0)/a_k)\Psi/r$. For $m=2$ it gives $b_0=0$ and the even variation is $(f_k(0)/(k a_k))(L-2\Psi/r^2)$. The normal derivative test above kills both possibilities. In all cases only the translation in mode one remains and it is removed by centering.

As in [finite.md §5](../finite.md), the first mode now gives $\delta/E\to0$, since $d=\lim\delta/(2E)$ after passing to a subsequence. The homogeneous first mode vanishes as well. No fixed higher mode can attain the maximum along a subsequence.

## 3. Large modes on a monotone interval

Here allow either $a=1$ as above or $a\to0$ as in [cyclic.md](../cyclic.md) with a fixed cutoff, in the case $am\to\infty$. In the weak case choose the shift **before** normalization so that both $\partial_r v_*$ and $\partial_{rt}v_*$ are nonzero at the circle at the new time origin. This uses the nonconstant trigonometric polynomial there and the exact cell invariance already proved in that file. Use its divided trace and normalization for weak modulation. The argument below uses only $o(1)$ normalized waveform error. The bounded $am$ cases in that file permit this shift.

In either case use the varying radial reference, $L=1+aV_t$, $J=aV_r$, $r'=J/L$, $b^2=L^2+J^2$, $r(0)=r_0$. On a sufficiently short fixed two-sided interval, $L,b,r$ are uniformly bounded above and bounded away from zero. Both
$$
  \frac{1}{a}\frac{r'}r,\qquad C_1=V_r'-(b'/b)V_r
$$
are uniformly bounded away from zero in absolute value by the choice of section and smooth convergence. Here $V_r'$ denotes the derivative along the line. Call the side where $r>r_0$ the growing side, the other the decreasing side. Put $M(t)=(r(t)/r_0)^m$. On the growing side $M$ grows at least as $\exp(c am |t|)$ from the section, with $|M'|\ge c am M$ on both sides.

For normalized data $A,w_k$, $-K\le k\le K$, write $w=\max_k|w_k|$. The maximum of $|A|$ and $w$ stays bounded above and away from zero by fixed finite dimension and maximality. Uniformly on this interval, by the power series [weak.md (2)](../weak.md),
$$
 W_m=M(t)(Q_m(t)+O(w/m)),\quad
 W_{m,r}=(m/r)W_m+O(wM/m),\quad W_{m,t}=O(wM),
 \qquad Q_m(t)=\sum_{k=-K}^K w_k e^{ikt}.
$$
The last derivative is partial. Indeed after removing the leading radial power, the normalized Bessel factors are $1+O(1/m)$ with radial derivative $O(1/m)$, and the mean has factor one.

By [weak.md (6)](../weak.md), $Y(0)=A$ and $Y'=c_2(t)Y+O(am wM)$ with $|c_2|\le C$. Thus for $D_2=\exp\int_0^t c_2$,
$$
 |Y-D_2 A|\le C w |M(t)-1|.
$$
This follows by integrating from zero and using monotonicity and the lower bound on $|M'|$. At fixed potential time [weak.md (7)](../weak.md) gives
$$
 W_{m,t}+r' W_{m,r}-(b'/b)W_m+C_1Y=o(1)
$$
uniformly. Divide at each fixed interior time on the growing side by $amM$. All terms vanish in the limit except $(r'/(a r))Q_m(t)$ up to $o(1)$. Thus every subsequential coefficient limit gives a trigonometric polynomial zero on an interval, and $w\to0$. At a fixed interior time on the decreasing side even $amM\to0$, and the same waveform equation without division forces $Y\to0$. The displacement bound now gives $A\to0$, a contradiction. This completes the proposed extension.

This proof uses fixed $K$ to recover all coefficients from the growing interval. A varying trigonometric polynomial could concentrate on the other side. It gives no claim for that case or for nonradial finite limits.
