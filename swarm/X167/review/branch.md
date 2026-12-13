# Independent check of the nonlinear branch

I used force in acceleration form, computed the high frequency term from the **mixed curl equation** and checked the radial inverse before using a geometric example. No fitted coefficient is required. I keep the signs of [closed.md](../closed.md) and take all circle and arclength integrals below divided by $2\pi$.

## Force and constraints

Write $T=X_t$, $A=X_\alpha$, $d=|T\times A|^{-1}$, $n=dT\times A$, $g$ the angular Gram matrix and $S=g^{-1}$. Use $B=b(s)T$ with $b>0$. The determinant $H$ must satisfy $\partial_t H=0$ by the flux of $B$. Then $X_s=Hd n+\gamma^j X_j$. This prescribes the volume, even for $H$ varying across the lines. In magnetic time the acceleration is $b^2 X_{tt}$. Dotting with $A$ and $X_s$ and subtracting the corresponding derivatives of $p+b^2|T|^2/2$ gives the two independent equations
$$
 Z=X_{tt}\cdot A-T\cdot X_{t\alpha}=0,\qquad
 R_t=-P/b^2,\qquad
 R_i=(b'/b)T\cdot X_i+X_{st}\cdot X_i-X_s\cdot X_{ti}.
$$
Here $P=p'$ and subscripts on $R$ denote components. The dot product with $T$ is automatic. In fact $bR_i=(dB^\flat)_{si}$ in pullback and $bZ=(dB^\flat)_{t\alpha}$. Consequently at $Z=0$ the other component $R_\alpha$ must be independent of $t$. Directly,
$$
 R_i=(b'/b)g_{ti}+2Hd n_t\cdot X_i+g_{ij}\partial_t\gamma^j+(-\gamma^\alpha,\gamma^t)_i Z.
$$
It suffices to set the first three terms equal to $(-P/b^2,-C)$ with $C_t=0$. Taking the exterior derivative then gives
$\partial_s(bZ)=\partial_i(\gamma^i bZ)$.
Smoothness up to the initial torus and ordinary transport give $Z=0$. In particular one does not prescribe a second independent radial initial condition for the curl.

Let $K=2d S(n_t\cdot X_i)_i$, $L=S e_\alpha$, $\zeta=P/b^2$. A bar means $t$ average. Eliminate $C$ by projecting the mean equation against
$\lambda=(1,-\bar L^t/\bar L^\alpha)^t$. This gives
$$
 H D=E,\qquad D=\lambda^t\bar K,\qquad E=-b'/b-\zeta\bar Q,\qquad Q=\lambda^t S\lambda.
$$
Indeed $\bar S\lambda=\bar Q e_t$. The other mean fixes $C$ because $\bar L^\alpha>0$. Integrating the oscillatory part and prescribing the reference mean shift gives $X_s=\mathcal A+H\mathcal G$ where
$$
 \mathcal A=v^i X_i,\quad G=\mathcal G=d n+\xi^i X_i,\quad
 v_t=\zeta(\bar Q e_t-S\lambda),\quad
 \xi_t=D e_t-U,\quad U=K-L\bar K^\alpha/\bar L^\alpha.
$$
Use $\bar\xi=0$. These formulas are defined off the scalar constraint too. The radial evolution has no derivative of $H$.

## Sign and size of the singular terms

All the following derivatives of the maps hold the profiles fixed, except a prime along the reference. Use cylindrical components in the frame rotating with the label. Write $\ell=\delta(E-H_0D)$, $L_k=\delta(\mathcal A+H_0\mathcal G)$ at frequency $k$ and $T_k=\ell_k'+\ell_k L_k$. For a rotational pure meridian $H_0=1/b$, $d=bu$ with $u=1/|\nabla s|$, $dt=b\rho u\,d\ell_{\rm arc}$. Now only $v^t,\xi^t,K^t$ occur, denoted $v,\xi,K$. Put $\sigma=|T|$, so
$$
 Q=\sigma^{-2},\qquad K=2d\kappa,\qquad D=\bar K.
$$
The extra derivative $ik$ of a meridional displacement contributes only off-diagonal metric and shape components. Neither enters $\ell$ at this diagonal base. Normal motion $d n$ changes $\log\sigma$ by $K/2$. Hence
$$
 \delta_G Q=(K-2D)Q+\xi Q_t,\qquad
 \delta_{\mathcal A} K=v K_t-K v_t .
$$
Since $X_0'=\mathcal A+H_0 G$ and $D$ has no explicit profile dependence, averaging gives
$$
 \ell_kG+D'=\delta_{\mathcal A}D-\zeta\delta_G\bar Q
 =2\zeta(\overline{KQ}-D\bar Q)-\zeta(2\overline{KQ}-3D\bar Q)
 =\zeta D\bar Q.
$$
At a triple zero, $(\ell_k G)'=0$ so $T_k G=\ell_k(L_kG-G')$.

Here is a way of finding the $k^2$ term without differentiating the inverse metric or shape operator in the azimuthal direction. Vary $X$ by $e^{ik\alpha}G$ at the joining torus. Suppress the exponential. The variation of $Z$ is
$$
 ik(X_{tt}\cdot G-T\cdot G_t)=-ik\sigma^2(2d\kappa+\xi_t)=0 .
$$
The mean defect has zero variation by $\ell_kG=0$, so the mixed row $R_\alpha$ varies by a quantity independent of $t$. The increment in $L_k G$ over $L_0G$ is azimuthal, say $ik w A$. This follows either from the diagonal splitting or from reflection in a vertical plane and affine dependence on $ik$. In $R_\alpha$, the increment contributes $ik\rho^2 w_t$ since the two terms containing $A_t\cdot A$ cancel. The other terms divided by $ik$ are
$$
 (b'/b) T\cdot G+X_{st}\cdot G-X_s\cdot G_t
 =(b'/b+v_t)\sigma^2\xi=-\zeta\xi .
$$
The first equality uses $X_s=vT+H_0G$ and the zero variation of $Z$. The second uses $E=0$. Periodicity now fixes
$$
 w_t=\zeta\rho^{-2}(\xi-\xi_*),\qquad
 \xi_*=\overline{\rho^{-2}\xi}/\overline{\rho^{-2}}.
$$
A displacement $e^{ik\alpha}wA$ is a change of azimuth. It leaves $Q$ and the meridian curvature unchanged at first order and multiplies the area by $1+ik w$ to first order. Thus $\ell_k(wA)=ikH_0\overline{K w}$. Integrating by parts gives
$$
 T_k G-T_0 G=-k^2 H_0\zeta\overline{\rho^{-2}(\xi-\xi_*)^2}.
$$
The square is strictly positive as $\xi_t=-2d\kappa$ and a closed plane curve cannot be straight. This checks the required sign directly from MHS, including the sign of the pressure term. No $k=0$ sign is needed for the two-strip proof.

I also checked the constant. For $k=0$ the difference $L_0G-G'$ is $\delta_G\mathcal A-\delta_{\mathcal A}\mathcal G$. Its normal part is $d v_t n$ and its tangential coefficient is $\delta_G v-\delta_{\mathcal A}\xi+v\xi_t-\xi v_t$. Differentiating this coefficient and using the two variations above leaves $-\zeta\bar Q K$ modulo a constant, which has to vanish by averaging. Thus modulo $G,T$ the difference is $-\zeta Q d n$, and both omitted vectors are killed by $\ell_0$. Under a normal displacement $z n$, one has $\delta Q=-2z\kappa Q$ and
$\delta K=-2d(z_{\ell\ell}+(2\kappa^2+\kappa n_\rho/\rho)z)$, here and below using arclength for these subscripts. Substitution gives [rates (9)](../rates.md#L102). For $u=1$ the extra terms integrate to $\oint (2\rho^2\rho_\ell)_\ell\,d\ell=0$. This gives
$$
 T_0G=-b^2 P\left(4\oint\rho^3\kappa^2\,d\ell+2P\oint\rho^5\kappa\,d\ell\right).
$$

As a check on the alternative [Eulerian calculation](../closed_geometry.md#L42), the off-constraint experiment adds $b g_{tt}r$ to the $st$ curl row, hence $-r/a$ to radial force. Its angular residual has mean with derivative $-ik\langle H_E r/a\rangle$ in the notation there. That cancellation is needed in (12). In (13) the row applied to $f$ gives $P\langle a\rangle D_E$. Three differentiations of the row constraint give $(3\mathcal L'+2\mathcal L\partial_s)f+\mathcal L\mathcal M_k f$ as the coefficient of $z'$ and hence $(\mathcal L'+\mathcal L\mathcal M_k)f$ at the join. The forced term is $\langle H_E\rangle r''$. I get the sign and both entries of (15). In particular $\partial_\theta\xi=-b^2 d$ there with $d$ now the Eulerian density of that file, so $\langle d\mathcal C d\rangle=b^{-5}\overline{\rho^{-2}(\xi-\xi_*)^2}$ in the notation above. The separate spike example works. After fixing the width of the cutoff for $u$, the divergent part in (17) divided by $J_3$ tends to $4\zeta^2-2 F_6/F_4>0$ with that file's spike height $\zeta$. The tangent angle stays uniformly close to the circular one in sup norm and the position in $C^1$. The simple root and strict signs survive approximation and then translation to large finite radius.

## A common width for the nonlinear equations

I checked both inverses. The following gives my estimates for the [two-angle version](../all_modes.md#L7), including the endpoints and the low frequencies. Write $D=s^3 d_0(s)$ on the reference, $d_0(0)\ne0$, $p_*=3/2$, $\tau=-2/\sqrt s$, $N=1+|k|$. For angular frequency $(j,k)$ set
$$
 R(s)=R_+-K_0 s\ge R_->0,\quad W=s^M e^{\sigma_*\tau},\quad
 w_{jk}=W e^{-R(s)(|j|+|k|)},\qquad M>3 .
$$
Use sums of the radial suprema of each coefficient divided by $w_{jk}$, multiplying by $N+|j|$ in norm 1 and dividing by a further $W$ in the source norm. Restrict first to fixed $k$. All estimates on scalar rows hold in norm 0. In particular, at a fixed strip the multiplier for the primitive or average of $a\partial_t z$ after convolution is bounded by
$$
 \frac{|j_2|}{\max(1,|j_1+j_2|)}
 e^{-R_-(|j_1|+|j_2|-|j_1+j_2|)} .
$$
Either the ratio is at most two or the exponential is at most $e^{-R_-|j_2|}$. This controls even the normal differentiated in $K$. The second angular weight is submultiplicative and the rotating frame adds bounded terms. Thus $L_k$ maps norm 1 to 0 uniformly. For a scalar output spend part of the fixed positive strip in $t$ for each differentiation. This gives bounds $C N,C N^2,C N^3$ for $\ell_k,T_k,T_k'+T_k L_k$ on norm 0, including coefficient derivatives along a smooth reference analytic on a common angular strip. There are no factors of $R'$ here.

Denote the first and second forcing by $f,e$, so $y'=L_k y+G h+f$ and $D h=\ell_k y+e$. For $u\le s$ the regular integral kernel in these norms is bounded by
$\exp[-(K_0(|j|+|k|)+\sigma_* s^{-p_*})(s-u)]$.
The gain to norm 1 is at most $\Delta=K_0^{-1}+b_*^{p_*}/\sigma_*$ on $(0,b_*]$. For given $h$ this gives
$N\|y\|_0\le\|y\|_1\le C\Delta(\|h\|_0+\|f\|_0)$
by the Neumann series. The order of supremum and summation matters.

Set $x_1=h-e/D$, $N s^{p_*}x_2=T_k y$. Evolve the two numerators by
$$
 (D x_1)'=N s^{p_*} x_2+\nu_k h+\ell_k f,\qquad
 (N s^{p_*}x_2)'=\omega_k h+(T_k'+T_k L_k)y+T_k f .
$$
Integration first gives $N s^{p_*}x_2=T_k y$ and then $D x_1=\ell_k y$ because the differences are constant and flat. In particular these are sufficient equations and the sources need no radial derivative. In $\tau$ the frozen matrix has off-diagonal entries $N/d_0(0)$ and $\omega_k(0)/N$. The rest has norm at most
$$
 CN\left[(\sqrt{b_*}+\Delta)\|x\|_0+\|e\|_*+\|f\|_*\right].
$$
Indeed $\nu_k/s^{p_*}$ and $\partial_\tau\log|D|$ are $O(\sqrt s)$ uniformly, the change in the off-diagonal entries costs $O(Ns)$, and $N^2\|y\|_0$ absorbs the row of degree three after the division by $N$. The factors $W/s^3$ and $W/s^{p_*}$ are bounded.

The sign test gives eigenvalues $\pm\lambda_k$, $\lambda_k\ge cN$, on the real hyperbolic modes and uniformly bounded projections there. The complementary set is finite, with at most linear growth of the frozen exponential. First take $0<\sigma_*<c/4$. For the scalar weight $w_{0k}$,
$$
 \partial_\tau\log w_{0k}=\sigma_*+M\sqrt s+K_0|k|s^{p_*}.
$$
For fixed $K_0$ this lies between $\sigma_*$ and $cN/2$ after shrinking $b_*$. The backward positive integral costs at most $2/\lambda_k$, the forward negative at most $1/\lambda_k$, times the projection bounds. On the finite remainder integrate forward with cost $C\int_0^\infty(1+r)e^{-\sigma_* r}dr$. Thus the common inverse costs $C/N$, independently of the ultimate choices of $K_0,b_*$. The positive homogeneous terms with endpoint $w_{0k}(b_*)a_k v_k^+$ have norm at most $|a_k|$. Choose $K_0$ large, then $b_*$ small. The error operator composed with the inverse has norm less than $1/2$. This order of choices works even when a fixed winding denominator is very large.

Summing the resulting bounds over $k$ allows the nonlinear remainders. In the scalar equation these include $-(D(X)-D(X_0))h$. All terms have at least two factors carrying $W$ and the analytic maps are bounded on a fixed small ball by the angular estimate. Thus the second contraction is in the summed norm 1 for $y$ and 0 for $h$, with analytic dependence on the small $\ell^1$ data and preserved reality. At $s>0$, $D(X)$ differs from the scalar reference by $O(W)$ in the angular algebra, so the quotient $E/D$ is valid even in a smaller complex strip. Each fixed number of radial derivatives of the subtracted equations costs finite inverse powers of $s$ and arbitrarily small fixed losses of strip. This proves smooth flat contact, uniformly on smaller parameter balls. Compact subcollars remain embeddings by openness in $C^1$. For an inward branch the substitution $s=-r$ negates both $L_k,G$ and the differentiated row $T_k$ while leaving $\omega_k$ fixed. The cubic coefficient reverses sign, so the indicated opposite initial jet works locally.

In [closed_convergence.md](../closed_convergence.md#L27) the other inverse uses $|k|\le mj$ at degree $j$ with fundamental $m$. For $j\ge2$ the maximum of $\lambda_k/j$ occurs at $j=2, |k|=2m$ if $c_0>0$. The open gap below $\lambda_m$ permits two forward integrals with cost $C/j$. The regular integral then gains $O(b_*^{3/2}/j)$ in norm 0, enough for the degree-three row divided by $N$. The factor $s^M$ per input pays for source divisions and the scalar majorant has a simple implicit root at zero. The degree-one solution cannot have degree-two decay even on a germ. A slightly smaller exponent still in the gap would force both homogeneous data at $-\infty$ to vanish and hence the whole linear solution to vanish. Uniqueness from a positive radius then contradicts its endpoint projection.

## Gauge, field and line averages

On compact positive intervals the evolution with $H=E/D$ is Lipschitz from a strip of width $r$ to $r'<r$ with cost $C/(r-r')$. This uses $D$ close to its scalar reference throughout the segment of the two solutions. Iterating a zero-data difference $j$ times costs at most $(Cj|\Delta s|/(r-r'))^j/j!$. Hence equality propagates to the prescribed endpoint by small steps, also for the linearized equation. This argument only compares members with a uniform positive angular strip away from the join.

Equality of the physical fields fixes pressure by the common inner data and then $s$ by $P\ne0$. A coordinate change preserving $b\partial_t$ and $s$ has the form $(t+u(s,\alpha),v(s,\alpha))$ on a lift. It must transport $\partial_s-\gamma^i\partial_i$ because this represents the physical normal flow of $s$. The average in $t$, with both mean shifts equal and azimuthal means zero, gives $u_s=v_s=0$. The initial identity fixes the lift. The same calculation works for infinitesimal changes. This proves detection of all endpoint inputs in the physical germ. The fixed phase of one positive input removes the infinitesimal rotation, and its stabilizer acts trivially on multiples. On a common active rotational torus any competing infinitesimal isometry has zero pressure derivative by zero flux and constancy of that derivative. Its bounded orbits force a rotation, and the area centroid and Lie bracket exclude a second axis. For the finite quotient, the common pressure level is unique in the increasing or decreasing examples, with pressure shift fixed by the constant region. On that level the two directed field components exclude both possible reversals. These arguments justify the rank assertions in [all_modes §2](../all_modes.md#L102).

For [waveform.md](../waveform.md), angular QS with line variation forces a nonzero phase speed for $B/|B|^2$. The time average of $|B|^4$ is then independent of the closed line by change of phase. At zero twist,
$\delta_G F=-KF+\xi F_t$ for $F=|B|^2$ at $D=0$, so $\delta_G\overline{F^2}=-\overline{KF^2}$. At unit $u$ this is $-2b^2 F_{-3}$ in the polygon notation below. Unlike a mere rotation defect this variation detects failure of the angular condition. To check the nonlinear asymptotic, restrict to multiples of $k_*$ as there and take $\max(\lambda/2,\beta_0)<\sigma_*<\lambda$. The zero harmonic now integrates forward on both projections, with the strict gap $\sigma_*-\beta_0$ even in the nilpotent case. On the others $\inf(\lambda_k-\sigma_*)/N>0$, so the same inverse works. At the chosen harmonic restrict all norms to $(0,s]$. Without an angular derivative the regular integral gains $O(s^{3/2})$, so the scalar remainder and negative projection at $s$ are bounded by
$$
 C\sqrt{s}|x_+(s)|+C\delta^2 s^{-3}W^2
$$
after using $x_+(s)$ as the new endpoint and absorbing the $O(\sqrt{s})$ multiple of the restricted norm. Here $\delta$ is the size of the nonzero input pair. For any $0<\eta<2\sigma_*-\lambda$ the forward upper differential inequality for $|x_+|$ gives a **lower** bound going back from the fixed endpoint, of size $c_{b_*}\delta e^{(\lambda+\eta)(\tau-\tau_b)}$ for small $\delta$. The integrated error is finite and quadratic by the strict gap. This works for complex $x_+$ and prevents zeros. Now $\dot x_+/x_+\to\lambda$, $h/x_+\to1$. The regular integral divided by $s^{3/2}x_+$ tends to $G(0)/\lambda$ by domination with $C e^{-\lambda v/2}$ at time lag $v$. A smaller strip gives the same with a $t$ derivative. All quadratic terms are negligible under this division. Thus every sufficiently near exterior leaf fails the time-average test, at once for all helicities.

## Independent construction of the rotational transition

I checked the [layer](../filling.md#L32) also by using the normalized field-strength expression as the unknown, including [finite winding](../winding.md#L116). This avoids differentiating an unknown mean in the existence proof. In right-handed $(\rho,z,\phi)$ with the physical vertical coordinate $-z$, use magnetic flux derivative $f$, toroidal coefficient $i$ and outward label $r$. Then
$$
 B^\flat=f(-r_z\,d\rho+r_\rho\,dz)/\rho+i\,d\phi .
$$
Taking its exterior derivative and contracting with $B$ gives force
$-(f^2\Delta^*r+ff_r x+ii_r)\,dr/\rho^2$, where $x=|\nabla r|^2$. Divergence vanishes by equality of mixed derivatives. Normal coordinates have $\Delta^*r=x_r/2+\sqrt x(\kappa-n_\rho/\rho)$. With $v=r/\epsilon$, $i_0^2+f^2=1$, set
$$
 z_*=(f^2 x+i^2-1)/f^2,\qquad i=i_0+\eta_0 q/M,\qquad
 M=\oint x^{-1/2}\,d\ell/\rho .
$$
Here the cutoff $\eta_0$ vanishes near $0$ and $q$ may be zero. With planar curve $X$ and $Y=X_\theta$ this is the equivalent system
$$
 \begin{aligned}
 x&=1+z_*-(2 i_0\eta_0 q/M+\eta_0^2q^2/M^2)/f^2,\\
 X_v&=\epsilon n/\sqrt x,\qquad Y_v=\epsilon\partial_\theta(n/\sqrt x),\\
 z_*&=-2\epsilon\mathcal K\left[\sqrt{x}(\kappa-n_\rho/\rho)+\rho^2 p_r/f^2\right].
 \end{aligned}
$$
Use value zero for the cutoff ratios at zero and $\mathcal K h=f(v)^{-2}\int_0^v f(w)^2h(w)\,dw$. The first equation solves analytically for $x$ near 1 in the strip algebra of [filling §3](../filling.md#L65). The derivative in $x$ of its right side is $O(q)$, since $M$ is bounded away from zero and the cutoff ratios are bounded. The angular derivative of $M$ is zero. Hence $\partial_\theta x=\partial_\theta z_*$. Initial data are $\Gamma_a,\partial_\theta\Gamma_a,0$.

Both integration kernels are bounded by one. With strip radius $R_0-\delta v>0$ integration gives $\min(1,1/(\delta|j|))$ at output frequency $j\ne0$. The product estimate above therefore bounds terms with one angular derivative, including the curvature $\det(Y,Y_\theta)/|Y|^3$. Denominators and square roots have convergent expansions about the initial functions on a narrow strip. This gives a contraction with constant $O(\epsilon)$ for small $|q|$, smooth even at zero thickness in all tuning parameters. The identity $Y=X_\theta$ follows by integrating with a strip loss. At the vacuum edge the substitution $1/w=1/v+t$ gives
$$
 \mathcal K h/v^2=\int_0^\infty e^{-2t}(1+vt)^{-2} h(v/(1+vt))\,dt .
$$
Together with $(\mathcal K h)'=h-2\mathcal K h/v^2$ this gains one radial derivative at every order, with smaller angular strips. There is no loss of normal regularity at this edge. The positive normal speed makes the close embedded curves ordered graphs in a tubular neighborhood. At the other edge $f=1,i_0=0,\eta_0=1$. The same square equation in physical $s=r-\epsilon$ is now an ordinary first order evolution of $z_*$ with no damping. The strip proof on a complex disk with integration along radii gains its small radius. This supplies an analytic continuation of the reference and smooth dependence of all endpoint jets with no factors $1/\epsilon$. It agrees to every order with the real layer by the equations. Direct differentiation of $M$ instead gives the denominator $1+i\eta_0 q\langle u^3/\rho\rangle_\ell/(f^2M^2)$ in [winding (6)](../winding.md#L136), also regular.

At $(\epsilon,q)=(0,0)$ the end data are the initial curve and $u=x^{-1/2}=1$. Let $\vartheta$ be the tangent angle, $d\vartheta=\kappa\,d\ell$ before normalization. Along the continued reference the angle derivative is $-u_\ell$ and
$u_s=u^2(\kappa-n_\rho/\rho)+P\rho^2 u^3$.
Writing $D/b^2=2\oint\rho u^2\,d\vartheta$ and differentiating at unit $u$ gives
$$
 (D/b^2)'=4\oint\rho\kappa^2\,d\ell+4P F_3,\qquad
 F_j=\oint\rho^j\kappa\,d\ell ,
$$
since $\oint\kappa n_\rho\,d\ell=0$. The $P$ coefficient recurs for the highest pressure jet at each step. The 12 corners contribute $6,2,-4$ signed quarter-turns at $1,R,a$, respectively. I obtain
$$
 (F_1,\partial_a F_1,F_3,F_5)=
 (0,-1,-363/64,186945/1024)\quad\hbox{or}\quad(0,-1,150,21750)
$$
at $(R,a)=(9/2,15/4)$ or $(9,6)$, with $F_{-3}>0$ in both. On a smoothed corner the velocity stays in the segment between adjacent nonzero perpendicular vectors, and in rescaled corner time both the turning density and its shape derivative are uniformly bounded. Thus the weighted turns converge in $C^1$ in $a$. Fourier approximation after smoothing preserves this property, reflection, and embedding. The Jacobian for $(D/b^2)^{(0,1,2,3)}$ at the adjusted simple root is triangular with diagonal $2\partial_a F_1,4F_3,4F_3,4F_3$. This check uses the *continued physical* equations at the limiting data. It does not differentiate zero-thickness fields. The implicit function theorem gives the claimed jets for all small thickness and advance. Taking the third derivative equal to $-\operatorname{sign}P$ gives the required sign of the squared high rates. For $P>0$ the constant term has the required sign too.

## Twisted coordinates and the filling

For $q=l/m$ in lowest terms use the angle lattice in [winding §1](../winding.md#L7). With $t$ increasing by $2\pi$, physical azimuth advances by $2\pi q$. The frame rotating by $\alpha+qt$ is single valued under $(t,\alpha)\mapsto(t+2\pi,\alpha-2\pi q)$. Components with frequencies $k\in m\mathbb Z$ are closed under products, averaging and the primitive used above. The $t$ derivative has only an extra constant matrix in this frame. Inverting the metric with azimuthal component $I/(b\rho^2)$ in $X_t$ gives $S^{\alpha\alpha}=(1+I^2u^2)/\rho^2$, $S^{t\alpha}=-b I u^2$. Resolving $n_t$ gives $K^t=2bu\kappa$, $K^\alpha=-2Iu(\kappa-n_\rho/\rho)/\rho^2$. These yield the stated Schur complement for $D/b^2$.

For completeness I checked that the first cancellation is exact at nonzero twist. Put $V=S\lambda$, $a=\bar K^\alpha/\bar L^\alpha$ and $K_\alpha=2d S(n_\alpha\cdot X_i)_i$. In $\delta\bar Q$ the derivative of $\lambda$ drops out by stationarity of $\overline{(1,z)S(1,z)^t}$ at $z=\lambda^\alpha$. In $\delta D$ use $\lambda^t\overline{\delta K-a\delta L}$. With $v_t,\xi_t$ as in the first section I get
$$
 \begin{aligned}
 \delta_G\bar Q
 &=\overline{-\xi_t^t Q-2(\lambda^t\xi_t)V^t
             -(\lambda^t K)V^t-(\lambda^t K_\alpha)V^\alpha},\\
 \delta_{\mathcal A}D
 &=\overline{-v_t^t\lambda^t U-U^t\lambda^t v_t
              +(\lambda^t K_\alpha+a V^t)v_t^\alpha}.
 \end{aligned}
$$
Here a superscript $t$ on a vector component means the first coordinate, and $\lambda^t$ denotes transpose. The first row comes from varying the inverse quadratic form and integrating tangential advection by parts. In the second, the change of the input index of the shape operator proportional to $v_t^t K$ cancels the area change. Substitution leaves $\delta_{\mathcal A}D-\zeta\delta_G\bar Q=\zeta\bar QD$. Simultaneous reversal of both coordinates and physical half-turn fixes the symmetric reference, with zero mean shifts. It interchanges $k,-k$ and keeps the two scalar outputs unchanged. Their degrees are at most one and two before this parity test. Thus the first is exactly its zero mode and the second has real constant and quadratic coefficients continuous in $q$ independently of the eventual frequency restriction. Continuity for a fixed frequency alone would have been insufficient.

In the disk $B=\nabla\phi$ is smooth since the disk is in $\rho>0$. Smooth planar disk coordinates exist by smooth Schoenflies. For any regular outward defining function on a collar, its difference from a disk radial label with the same edge value is $O(\mathrm{distance})$. The logarithmic cutoff in [filling §4](../filling.md#L99) therefore preserves a positive outward derivative. This gives the circle axis via squared radius and a regular first integral elsewhere. Field and pressure match by flatness. The closed leaf coframe has wedge $|B|^2 dA/|\nabla r|$ and its period normalization is a degree-one covering. Rotation on each inner torus acts by translation in these angles and is the zero-linking longitude. The strength varies throughout by closeness of $f^2x+i^2$ to one and nonconstant $\rho$, and in the vacuum by the radius alone. On the interval before the twist cutoff, $\iota=f/(i_0 M)=\tan\beta/M$ and $M_v=O(\epsilon)$ on a compact subinterval with $\beta'>0$. It has nonzero shear. For fixed small positive $q$, azimuthal speed stays positive on a short exterior by continuity, with line class $(m,l)$. A section at fixed azimuth is a single meridian by the positive $\alpha$ derivative at fixed $t$. Differentiating the section flux gives a positive integral by coarea, and averaging a smooth positive area density on small disks gives smooth flux in squared radius at the axis.
