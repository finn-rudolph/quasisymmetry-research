# X149 cell checks

These checks support verdicts 8–9 of [REVIEW.md](../REVIEW.md). They use the hypotheses in the four submitted cell proofs. The extension in [monotone.md](monotone.md) is separate.

## 1. The time endpoints

From $n\chi=t+a v$, in the scaled metric $dq^2+h^2dt^2$ write $L=1+a v_t$, $J=a\nabla v$. Then
$$
 q'=h^2J/L,\quad F=L^2/h^2+|J|^2,\quad
 \tau'=h^2 F/L,\quad d\tau/F=h^2dt/L .
$$
The last equality is useful because the period observable is an integral between **fixed potential**, hence moving physical, times. For $h=1$ I find pointwise
$$
 \frac1L=1-a\frac{d}{dt}v(q(t),t)+a^2H,\qquad H=(v_t^2+|\nabla v|^2)/L .
$$
The physical time span is $2\pi-a\Delta v$. Thus the two endpoint differences in [cyclic.md (2)](../cyclic.md) have the same sign and the factor two there is correct.

For the first variation about a straight radial field use scalar $J=aV_r$, $b^2=L^2+J^2$, $Y$ the change of radius at fixed $t$ and $W$ the Eulerian potential correction. At an endpoint the change in $\tau$ at fixed physical time is $a(W+V_rY)$. The required time change is therefore $-aL(W+V_rY)/b^2$. Since $v=(\tau-t)/a$, the total change of its endpoint value is $L(W+V_rY)/b^2$. Both endpoints have the same reference radius and angle by conservation of the straight radial stream function with positive radial derivative. Consequently
$$
 \delta_{\rm var}(\Delta v)=
        \frac{L(0)V_r(r_0,0)}{b(0)^2}\,[Y(2\pi)-A],
 \qquad
 \frac{Q_m}{E}=I-
        \frac{(1+b(0)^{-2})V_r(r_0,0)}{2\pi}\frac{R_m}{E}.       \tag{R}
$$
Indeed $(2+a^2 H)L=1+b^2$. This corrects [cyclic.md lines 236–246](../cyclic.md#L236). The submitted multiplier inside the $V_r/(2\pi)$ factor exceeds the correct one by $(1+b^{-2})J^2/L^2$. The identity as printed does hold for $J(0)=0$ or zero return variation. In general the correct multiplier is uniformly bounded and $R_m/E=O(E^{1/2}+\delta/E)=o(1)$, since $\delta/E\le a^2$. Thus (6) and every use of it survive. [independent.py](independent.py) checks (R) by solving simultaneously for the two endpoint displacements and varying $dt/L$ directly.

For an explicit test of the discrepancy, take $V=I_0(r)\cos t$ at $r_0>0$ and small $a>0$, with pure mean perturbation $W=r^m$ in angular mode $m\ge2$, $A=0$. This is a regular straight harmonic variation. Here $J(0)=aI_1(r_0)>0$, and the radial velocity variation gives $Y(2\pi)=2\pi a m r_0^{m-1}+O(a^2)$. Thus neither factor that would remove the discrepancy vanishes. The derivative formula is being tested on the straight data space, before imposing the return constraint.

## 2. Weak modulation

**Mean and limiting circle.** The flux density through a cell section is $L/h$ up to a constant area factor. The union of the first $n$ section images is invariant by the one-cell map (the actual solid returns after a turn). There is no multiplicity factor of $n$ in an integral over this union. Integrating the mean potential increment $2\pi a h^2|\nabla v_0|^2+O(a^2)$ against the invariant density forces $\int_D|\nabla v_0|^2=O(a)$. This makes the limiting mean constant. The stress estimate gives $\delta/a^2=O(a)$. At first order the trace fixes all nonzero temporal coefficients on the limiting boundary. In the straight period formula the displacement is $2\pi a\nabla v_0+O(a^2)$, so periodicity and the endpoint time shift imply $\Delta v=o(a)$ there. At second order the limiting mean of $v_t^2+|\nabla v|^2$ is therefore constant. This uses one potential interval, with no closed-line assumption.

For each active real sine or cosine coefficient divide by its nonzero boundary value. The resulting $P_k$ solves $(\Delta-k^2)P_k=0$, is one at the boundary and strictly between zero and one inside. The weighted sum of squared outward derivatives is constant. Moving planes for $1-P_k$ gives nonnegative reflected differences. Vanishing in one component gives symmetry by reflecting its boundary and connectedness. At off-plane contact Hopf gives the same strict inequality of normal derivatives for every active term. At a right angle take the interior tangent disk centered on the plane. For $s$ measured from the plane, the barrier $s(e^{-A d^2}-e^{-A r^2})$ on the half annulus has image
$$
 s\{(4A^2d^2-8A-k^2)e^{-A d^2}+k^2e^{-A r^2}\}\ge0
$$
for large $A$ at each fixed $k$. The small positive multiplier exists by Hopf at the two inner endpoints. The two pure second derivatives of the odd reflected difference vanish at the corner and the barrier forces its mixed outward derivative strictly negative. This makes the tangential derivatives of all the positive normal derivatives strictly negative there. Both events contradict the weighted condition. For an infinite sum differentiate the original unnormalized squares, justified by smooth Fourier decay. No uniform Hopf constant in $k$ is needed. The disk follows from reflection in all directions and the Jordan hypothesis.

A nonzero limiting temporal coefficient has nonzero radial derivative on the limiting circle. The corresponding fixed-$\tau$ trace coefficient is uniformly radially monotone nearby. Its level curves for $D$ and its first image must coincide since distinct ones would be strictly nested with different positive flux. This proves invariance of the whole solid under the cell rotation, without imposing equality of profiles at shifted phases in advance.

**Uniform estimates and low modes.** The local scaled Euclidean charts of [cyclic.md §3](../cyclic.md) give uniform harmonic interior balls on the fixed collar. The Poisson kernel, local time inversion and implicit graph give analytic bounds on smaller fixed sets. For a fixed cutoff smooth bounds suffice. The straight replacement with the same larger-disk data costs $O(\delta)$ by the zero-boundary Poisson equation and interior estimates. After centering, $\rho_1=0$. For each nonzero angular mode $m$, the radial growth bound follows by comparing the logarithmic derivative to $m/r+|k|$. Thus the collar can consume strictly less than a quarter of the exponential decay exponent. Interpolating the coefficients between their supremum $E$ and the outer bound then gives $O(E^{3/4})$ for each needed derivative. The divided straight maps are smooth at $a=0$ by the total derivative formula, including $\Delta v/a$ by integration in $a$. The Taylor errors are $O(E^{3/2})$. For the period the zeroth order metric change is $2\delta(c+(r_0+\rho)\cos\theta)+O(\delta^2)$, so the complex first coefficient after division is $r_0\delta/a^2$ up to the errors in (4).

Differentiating the radial velocity and using the fixed-$\tau$ time change from §1 gives
$$
 Y'=\frac aL(W_r+V_{rr}Y)-\frac{aJ}{L^2}(W_t+V_{rt}Y),\qquad
 \frac{P_m}{E}=L\{W'+V_r'Y-(b'/b)(W+V_rY)\}.
$$
Primes here differentiate along the unperturbed line, and $W,Y$ are normalized. These are [weak.md (6)–(7)](../weak.md). Direct differentiation of $H$ at fixed $t$ gives (8), with (R) for nonreversible endpoints.

When $a\log n\to0$, analyticity and $E\ge1/(na^2)$ allow truncation at $N=C(1+\log(1/E))$ after normalization with negligible tails. A maximizing $m$ or the first mode satisfies $a(m+N)\to0$. Expand radial factors before inserting $r(t)-r_0=O(a)$. At order $j$ the radial ODE rescaled by $m+|k|$ gives coefficients bounded by $C[C'(m+|k|)]^j$. A radial derivative divided by $m$ costs at most another $C(1+|k|)$. Parseval at each order and the temporal $H^1$ bound give a convergent geometric tail tending to zero, with no count of frequencies. This proves (7) of [cyclic.md](../cyclic.md). The same applies at fixed cutoff with $am\to0$. Integrating the displacement equation first bounds $Y-A=o(1)$ and then, on dividing the endpoint difference by $2\pi a m$, gives $w_0/r_0=o(1)$. The waveform consequently fixes $W(r_0,\cdot)=-A V_r(r_0,\cdot)+o_{H^1}(1)$.

For $m=1$ centering gives $A=0$, so the time integral variation tends to zero and cannot supply the bend at a maximizing first mode. For $m\ge2$ the limit of $A$ must be nonzero. The remaining time variation per active real coefficient is $A(V_k')^2(\lambda_{k,1}-\lambda_{k,m})$. Its sign relative to $A$ is strict by the positive derivative of $r(R_m'R_1-R_1'R_m)$ for $R_j=I_j(kr)$. For $m\to\infty$ divide by $m$ first, giving the same weights times $-A/r_*$. The $H^1$ bound above controls the radial multiplier and the reference is smooth. No cancellation between different $k$ is possible. This proves the exponential restriction and the small-$am$ exclusion. In the sine-only proof the finite first-mode waveform matrix is diagonal with entries $k$ at $a=0$, so its uniform invertibility gives the stronger first-mode estimate stated there.

## 3. Finite modulation at fixed angular frequency

In the linearized Laplace equation with $a=1$ a mode $dr$ in $h$ gives radial forcing $-d a_k(k Z_k+2k^2 rX_k)$ in $m=1$ for a sine coefficient, with the same formula per phase. The order-one radial operator applied to $rX_k,r^2Z_k$ gives $2kZ_k,4krX_k$. This recovers [finite.md (1)](../finite.md). The time mean at nonzero angular mode is a multiple of $r^m$. In the radial velocity the metric contributes $2drJ/L$, and in $F/2$ it contributes $-drL^2$. This verifies (2) and [phases.md (3)](../phases.md) from the scaled metric. The displacement at a fixed time can be solved rationally since $J/b$ starts at zero and varies. This argument also supplies a regular trace level upgrading $C^1$ graph convergence.

The stream relation has derivatives $\Psi_r=rL,\Psi_t=-rJ$. The [Bessel field check](sources.md) permits using independent $X_k,Z_k$ after passing to a nonstationary piece of the line. Over $\mathbb C(r)$ the stream polynomial is primitive linear in the $Z_k$ with constant term $r^2/2-C$ a unit. Its nonzero Laurent width in $z=e^{it}$ prevents loss of irreducibility upon inverting nonzero functions of the Bessel variables. Hence it generates the full kernel after clearing denominators. Only identities in this field may be specialized. In particular generic formal sections are legitimate even if the physical initial point happens to have $L_r=0$.

**Sine phases.** At the section $q'=0$, $q''=h^2\nabla L/L$, $\tau'=L$. Differentiation along the line gives
$$
 F_{\tau\tau}/2=L_{tt}/(h^2L)+2|\nabla L|^2/L^2-\nabla h\cdot\nabla L/(hL).
$$
The first section equation is $\delta_{\rm var} L=drL$, including displacement. Using this in the curvature variation gives (5). With the notation there, multiplication by $S$ after solving for $Y$ gives three quadratic contributions in mode one, $-7dr S\ell P/2$, $3dr\ell^2 P_r/2$ and $-6dr S\ell P$. The sum at a single active index $i$ is $8dr i^2 S\ell^2$, forcing $d=0$. For $m\ge2$, changing the one active $Z_i$ left after specialization varies $P_r/S$ while preserving the free $X$ coefficients. This kills the linear part $u$ of $U$ when at least two indices are active. With one active index the equation $v_1=3i^2 u$ is incompatible with the coefficient ratios $-k^2$ except at zero. The recurrence for $I_m$ has a nonzero $X$ coefficient for every $m\ge2$. For $m=1,d=0$ the constant then linear terms give $S b_k=k a_k U$ and the only freedom is translation.

**General phases.** For two or more distinct active indices the linear parts of $L,U$ in $X$ are independent, since $p_k'/p_k$ cannot coincide at two distinct frequencies. The same observation gives free $J$ after imposing the stream relation on $Z$. With $D=\partial_t+(J/L)\partial_r$, the coefficient of displacement times $b^2$ is
$$
 L(L D J-J D L)=(L^2-J^2)S-2LJU-LJ^2/r=N.
$$
On $N=0$, $DJ/J=DL/L$. Differentiating there cancels the terms of common degree two in $L,J$ and leaves
$$
 DN=(L^2-J^2)DS-2LJ\,DU-J^2 DL/r+J^3/r^2.
$$
The specialization in [phases.md lines 111–125](../phases.md#L111) is attainable. The prescribed second linear value $-JS/2$ is generically nonzero and the third functional is independent of the first even for two indices. The term $-J^3\sum k^3p_k g_k/L^2$ comes only from $DS$. Thus $D$ raises pole order at this divisor, whereas the displacement ODE has regular coefficients there. The solved displacement must be regular.

The waveform on the divisor then has only one possible double pole as $L\to0$, from $-(DL) W$. Its vanishing forces the $X$ row of $W$ proportional to that of $L$, killing $d$ because $(q_k)$ and $(q_k')$ are independent. After subtracting that multiple of $L$, vary $X$ in the common kernel of the $L,U$ rows. Only the radial derivative of the remaining affine $Z$ part can respond. Its $Z$ coefficients must lie in the span of $p_k,kq_k$, so $W=\lambda L+\beta J+\gamma$ on the stream relation. The residual simple pole kills $\gamma$. The free $L,J$ coefficients give $\lambda_t=\beta_r=\lambda_r+\beta_t=0$, hence constants by rationality in $z$. Coefficient comparison leaves only translation. In particular at $m=2$ the residual $b_0 r^2-2\lambda C/r^2$ must vanish identically, using $C\ne0$. At one active frequency the odd part uses the sine proof. For the even part at the formal reflection section $D^2W=W_{tt}+SW_r/L$ and $D\alpha=L_{tt}/L+2S^2/L^2$. Differentiating the waveform therefore gives line 218. Setting $L=0$ after clearing denominators kills all inactive coefficients. The term of degree $-m$ from $C Q_m/r$ kills the remaining cosine amplitude. These tests work at fixed physical coefficients, with no genericity assumption on the amplitudes beyond the stated hypotheses.

## 4. Escaping angular frequencies and the nonlinear step

For finite modulation, division of the curved minus straight potential by $\delta$ gives a zero-boundary forced equation on the comparison disk. Its smooth limit has only modes zero and one by the radial limit. With $E\ge\delta$, the normalized metric coefficient in mode one tends on subsequences to $d=\lim\delta/(2E)$. The previous step forces $d=0$ and centering kills translation, excluding a maximizing bounded mode. At high modes the linear correction is $O_p(\delta m^{-p})$ for every fixed $p$ by smoothness. The normalized quadratic error is $O(E^{1/2})$, smaller than any fixed inverse power of a maximizing $m$ by interpolation. The same reasoning at weak modulation uses smooth angular bounds on the metric error $O(\delta/a)$ and $E\ge\delta/a^2$.

I checked the two limits of $\mu=am/r_0$ away from zero. For a finite positive limit in weak modulation the regular radial powers converge to $e^{\mu D}$, with $D$ the integrated limiting radial derivative. Substitution in the two variational equations gives [weak.md (9)](../weak.md). In (11) the highest index of $(H')^2 H''Q$ is the highest index of $Q$ plus three times the positive degree of real $H$. This is strictly larger than for all other terms, including for a one-sided complex $Q$.

For divergent $\mu$ the shifted origin with $J=0$ exists by sign change of the limiting radial velocity, at a strict analytic extremum in the finite case. The shift is chosen before the maximum defining $E$. Smooth convergence on the fixed disk permits shifting and recentering. The excursions have a nonzero coefficient of order 2 through $2K+1$ in the limit by the initial ODE and the finite Fourier multiplicity bound. In the sine case only even orders through $2K$ are needed. Consequently $\sigma\gtrsim\mu^{-1/2}$ and $\mu\sigma^{2K+1}=O(1)$ in the general case. The scaled excursion has a nonconstant polynomial limit of degree at least two. The Vandermonde normalization of the amplitudes costs at most $\sigma^{-2K}$ and the inverse overall normalization is at most polynomial in $m$.

The key cancellation is to expand the Bessel factor **after** extracting $(r/r_0)^m$ in the common variable $k^2/m$. The frequency-weighted sum at degree $j$ is the $2j$-th scaled derivative times $(-1)^j/(m\sigma^2)^j$. At weak modulation $m\sigma^2\to\infty$. At finite modulation it stays bounded below, and every positive coefficient in the remaining factor is $O(1/m)$ with one scaled derivative, by the uniform analytic series and $r-r_0=O(1/m)$ in scaled $C^1$. The remainder through degree $K$ costs $O(m^{-K-1}\sigma^{-2K})=o(1)$. For sine data the shorter expansion costs $O(m^{-K}\sigma^{-(2K-1)})=o(1)$. Thus cancellation of low temporal moments does not spoil (13).

The scaled displacement $Z$ satisfies $L_* Z'=e^H Q$, $(e^H Q)'+L_*H''Z=0$ by $\mu\sigma J=a L H_a'$ and the displacement equation, with $L_*=1$ in the weak case. If $Q=0$ the nonzero $H''$ forces $Z=0$, against normalization. Otherwise (11) fails by highest ordinary degree. This finishes the nonlinear exclusion without a differentiable branch assumption.
