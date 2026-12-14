# Referee proposal on the last question of M187

**CLAIM for a fresh referee.** This generalization is separate from the verification of the four constructions in [interior.md](interior.md).

Suppose a smooth nonvanishing Euclidean field $B$ satisfies $\operatorname{div} B=0$ and $(\operatorname{curl}B)\times B=0$. Suppose every point under consideration has a neighborhood whose $B/|B|^2$ trajectories are defined in the interior for a common positive time and return at that time. Then $B$ is spatially real analytic there. The return need not be least. In particular this would apply to a smooth local circle product of field lines, without a symmetry cell or proximity to the spinning seed.

In the product case the action $\oint B^\flat$ is constant across the circles by Stokes on swept annuli, since $dB^\flat$ annihilates $B$. This is their period in the displayed flow. I do not infer a smooth product or uniform return from pointwise closure alone.

## 1. Time analyticity with all label derivatives on one strip

Choose an affine transverse plane patch $x(y)$ through the point. Take $X(y,t)$ to be the flow from that patch of $a B/|B|^2$, with $2\pi a$ the common return time for $B/|B|^2$. Thus $X(y,0)=x(y)$, $X$ is $2\pi$ periodic and its three columns $X_t,X_1,X_2$ stay independent by flow transport. A local immersion suffices even at a multiple return.

The proof of 6102a54e, rounds/R22/strategy/strategy.tex 622–646, bounds the Taylor coefficients of trajectories of $B$ uniformly on smaller interior balls. Cover the real trajectory cylinder of a closed subpatch by finitely many such balls. In magnetic time $s$ the action coordinate satisfies $dt/ds=|B|^2/a$. The right side along a trajectory is the squared speed of its analytic curve divided by $a$, continued bilinearly. Its positive real lower bound and uniform analytic bounds give uniform analytic inverses locally. Explicitly, shrink the complex radius until the derivative changes by less than half its positive real lower bound, then use the linear part and contraction for small complex output increments. Uniqueness on overlaps supplies a bounded strip for $X$ uniform on the real labels.

To get **all** label orders there is a short interpolation argument. The time Fourier coefficients $X_n(y)$ are bounded by $C e^{-b|n|}$ for some $b>0$. On a smaller label disk multiply by an interior cutoff. Every fixed derivative of the cut-off coefficients is bounded independently of $n$ by real smoothness. To bound derivatives of order $j>0$, use step $s_n=\exp(-b|n|/(2j))$ in a finite difference formula exact through degree $2j-1$ (interpolate on $2j$ equally spaced nodes along each required direction). Taylor's remainder using order $2j$ gives a bound
\[
 C_j(s_n^{-j}e^{-b|n|}+s_n^j)\le 2C_j e^{-b|n|/2}.
\]
Polarization gives all mixed derivatives. The cutoff is extended by zero, so no endpoints enter the differences. Consequently every fixed spatial and time derivative is bounded on the **same** strictly smaller strip. We need no growth bound on $C_j$.

## 2. The frozen symbol in label directions

Here $V=X_t$, $h=V\cdot V$, $B=aV/h$. Orient the plane positively and set
\[
 b_i=V\cdot X_i/h,\quad \mu=\log(\det(V,X_1,X_2)/h),\quad
 W_i=X_i-b_iV,\quad g_{ij}=W_i\cdot W_j/h.
\]
The flux and covector formulas as in interior.md §1 give $T\mu=Tb=0$ with $T=\partial_t$. Use $\mathcal E=(Q\mu,Q b,K\operatorname{curl}_y b)$ with $K=T^{-1}Q$ and jet $(X,TX,X_1,X_2)$. The argument of interior.md §2 gives its mixed estimate (3) since $b_i=(V/h)\cdot X_i$. To check the ball condition away from the seed, speed and determinant are bounded away from zero on the compact real patch. Their inverses and the real branch of the logarithm extend boundedly to a uniform smaller strip by continuity. Expand around the actual values there, using the algebra series and a further fixed shrink to control Fourier norms. This is uniform on small label disks.

For a variation $H=vV+W_i\eta_i$, write $z=Q\eta$, $u=Qv$ and $\lambda=\partial_1 b_2-\partial_2 b_1$. The variation in the source is $L=\eta\cdot\partial_y+(v-b\cdot\eta)T$. The metric is $h[(dt+b)^2+g_{ij}dy_i dy_j]$. Thus $\delta\log h=L\log h+2Tv$, and the logarithmic volume variation is $L\log(h e^\mu)+\operatorname{div}_{y,t} L$. For the covector $\theta=dt+b$ the metric variation gives
\[
 \delta\theta=\mathcal L_L\theta-(Tv)\theta+g_{ij}T\eta_j\,dy_i.
\]
Indeed the displacement changes the time column by $[T,L]$, whose $\theta$ component is $Tv$ and horizontal components are $T\eta$. Cartan's formula gives $\mathcal L_L\theta=dv+\iota_\eta d_yb$. The first two rows of the variation are therefore
\[
 \operatorname{div}z-b\cdot Tz-Tu+\nabla\mu\cdot z,\qquad
 \nabla u-bTu+Q(gTz)+\lambda Jz.
\]
Here $J$ is positive quarter turn. Apply $K\operatorname{curl}$ to the second row for the third, using $\operatorname{curl}\nabla u=0$. At a fixed $y$ the principal symbol in a real unit label direction $\xi$ (omit $i$), augmented with the gradient of the plane gauge, has outputs
\[
 \xi\cdot z,\qquad \xi u,\qquad
 \xi^\perp\cdot[K(gTz)-b u+\lambda KJz],\qquad \xi H(0),
 \qquad \xi^\perp=J\xi .
\]
Here $H(0)$ denotes evaluation in time. Horizontal and vertical decomposition is multiplication by a smooth, time-analytic invertible matrix. Derivatives of that matrix in $y$ contribute only lower label order. The displayed symbol acts on the whole time function and can mix frequencies.

Its norm controls $\|H\|_{B_b}$ uniformly for small widths in the notation of interior.md. The first two entries give $z_\parallel=\xi\cdot z$ and $u$. The $\lambda$ term uses only $z_\parallel$. Removing these known contributions leaves the scalar map
\[
 f\longmapsto K(c_\xi Tf),\qquad
 f=\xi^\perp\cdot z,\qquad c_\xi=(\xi^\perp)^t g\,\xi^\perp.
\]
It has a bounded inverse on mean-free functions. For output $p$ set
\[
 C=-\Pi(c_\xi^{-1}Tp)/\Pi(c_\xi^{-1}),\qquad
 f=K\big(c_\xi^{-1}(Tp+C)\big).
\]
The input to the primitive has zero mean and gives back $p$. Uniqueness follows by the same mean condition. Uniform positivity on the real compact set of labels, time and directions ensures uniform bounds for $c_\xi,c_\xi^{-1}$ on a slightly wider strip and a positive lower bound for the scalar denominator. Here $T$ maps $B_b$ to exponentially weighted Fourier $L^2$, $K$ maps that space back to $B_b$, and multipliers are bounded by their exponentially weighted Fourier $\ell^1$ norms. Finally evaluation at zero is bounded on $B_b$. The three missing constants $\Pi\eta,\Pi v$ follow by decomposing $H(0)$ in the frame at zero and subtracting $z(0),u(0)$.

## 3. Local estimate and conclusion

Apply Plancherel in the label plane to the frozen symbol bound for compactly supported variations. By homogeneity it controls the whole gradient. On a sufficiently small disk the principal coefficients change in operator norm by less than the reciprocal of twice this estimate's constant, uniformly for all these widths, by §1 and the mixed derivative formula. Absorb that difference. Lower terms cost $C\|(H,TH)\|$ by (3) of interior.md. Applying this estimate to $\chi H$ gives (5) there with evaluation at zero replacing the mean gauge, since cutoff errors only require $C\||\nabla\chi|H\|$. In particular no time derivative of a highest spatial derivative occurs in this estimate. The plane gauge is affine. Section 4 of interior.md now gives joint analyticity of $X$. Inverting locally gives analyticity of $B$.

A check of this proposal would cover the one-turn products of 93bf8dad and the $4\pi$ action cable 8f47a28f on the interior of its continued tube. The generalization does not classify the moduli of such fields or prove that boundary data determine them uniquely.
